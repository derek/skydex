import os,sys,numpy as np,pandas as pd,time,traceback
import weigh; from weigh import *
m=pd.read_csv(C+'/ml.csv',dtype={'source_id':str}).drop_duplicates('source_id').set_index('source_id')
km=pd.read_csv(C+'/kmt_match.csv',dtype={'source_id':str})
def setup(sid,kmt=True,extra=()):
    r=m.loc[sid]; tp=r.paczynski0_tmax+5197.5
    p=load_positions(sid)
    if p is None:
        d=pd.read_csv(f'{C}/ea/{sid}.csv'); p=positions(d); p.to_csv(f'{C}/pos/{sid}.csv',index=False)
    a=p[(p.bad==0)&p.w.notna()&(p.n>=5)].reset_index(drop=True)
    g=load_gaia(sid)['g']; g['e']=np.hypot(g.e,.003*g.f)
    # drop brightness visits flagged as mixed with another star
    badtr=set(p.transit_id[p.bad>0]); g2=g[~g.tr.isin(badtr)]; g=g2 if len(g2)>=15 else g
    ph=[('Gaia G',g[['t','f','e']])]
    if kmt:
        for n in km.kmt[km.source_id==sid]:
            if os.path.exists(f'{C}/kmt/{n}.tgz'): ph+=[(f'{n} {l}',d) for l,d in load_kmt(n)]
    ph+=list(extra); return r,tp,ph,a,p
def weigh_event(sid,kmt=True,extra=(),fs=1.0,verbose=False):
    r,tp,ph,a,p=setup(sid,kmt,extra)
    ev=Event(r.ra,r.dec,tp,ph,a)
    if len(a)<15: return dict(source_id=sid,note='few positions',na=len(a))
    ev.clean_ast([tp,np.log(r.paczynski0_te),r.paczynski0_u0,.1,.1]) if False else None
    te=np.clip(r.paczynski0_te,10,400); u=abs(r.paczynski0_u0)
    st=[[tp,np.log(te*f),u0] for f in (.7,1,1.6) for u0 in (max(u,.05),max(.4*u,.03),min(u*1.5+.1,1.5))]
    f0=ev.fit(st,joint=False,par=False); ev.scale_phot(f0.q); f0=ev.fit([f0.q]+st[:3],joint=False,par=False)
    # astrometry clip with best simple model
    sig=[]
    for pn,pe in [(.15*np.cos(x),.15*np.sin(x)) for x in np.arange(0,2*np.pi,np.pi/4)]: sig.append([*f0.q[:3],pn,pe])
    ev.clean_ast(min(sig,key=lambda q:(ev.ast(q)**2).sum()))
    S=[]
    for sg in (1,-1):
        for q in sig: q=np.array(q); q[2]*=sg; S.append(q); S.append(np.r_[q[:3],q[3:]*.3])
    fp=ev.fit(S[::2],joint=False); fj=ev.fit(sorted(S,key=lambda q:(ev.ast(q)**2).sum())[:12]+[fp.q],joint=True)
    q=fj.q; ra,c,e=ev.ast(q,full=True); r0=ev.ast(q,lens=False); J=fj.jac; cov=np.linalg.pinv(J.T@J)
    R,co=ev.phot(q,True); pi=np.hypot(q[3],q[4]); th=c[5]
    # samples: brightness+position Gaussian for the shape, exact linear theta_E given shape
    o=dict(source_id=sid,G=r.phot_g_mean_mag,l=r.l,b=r.b,n_phot=len(ev.P),na=len(ra),nbad=int(p.bad.sum()),ntr=len(p),ascale=ev.ascale,t0=q[0],te=np.exp(q[1]),u0=q[2],piN=q[3],piE=q[4],pi=pi,thE=th,ethE=e[5],M=th/K/pi if pi>0 else np.nan,
        dchi_ast=(r0**2).sum()-(ra**2).sum(),fsG=co[0][0]/co[0][1],dchi_par=f0.chi2-fp.chi2,phot_pi=np.hypot(*fp.q[3:]),phot_te=np.exp(fp.q[1]),chi_phot=sum((x**2).sum() for x in R),nph=sum(map(len,R)),
        h_dchi=((ev.ast(q,lens=False,harm=True)**2).sum()-(ev.ast(q,harm=True)**2).sum()),harm_gain=(ra**2).sum()-(ev.ast(q,harm=True)**2).sum())
    if verbose: return o,ev,fj,fp
    return o
