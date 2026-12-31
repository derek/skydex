"""Six stars whose hidden partner blocked light instead of magnifying it.
Reads stars.csv, eclipse_light.csv, gaia_visits.csv, gaia_speeds.csv (same folder, or ../tables),
fits each dip with a trapezoid, then refits each orbit to Gaia's positions and speeds plus the dip time.
Prints and writes six_results.csv. Needs numpy, scipy, pandas. About a minute. Times are BJD - 2457000."""
import os,numpy as np,pandas as pd
from scipy.optimize import least_squares,brentq
here=os.path.dirname(os.path.abspath(__file__)); D=here if os.path.exists(here+'/stars.csv') else here+'/../tables'
rd=lambda n:pd.read_csv(f'{D}/{n}.csv')
ST,LC,VI,SP=rd('stars'),rd('eclipse_light'),rd('gaia_visits'),rd('gaia_speeds')
JIT=.06   # extra scatter per Gaia visit, mas
def kep(M,e):
    M=(M+np.pi)%(2*np.pi)-np.pi; E=np.where(e<.8,M,np.pi*np.sign(M+1e-12))
    for _ in range(60): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E
def nu(t,P,e,T): E=kep(2*np.pi*(t-T)/P,e); return 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2))
def lineup(P,e,T,w,ang):
    """time of a line-up: ang 90 partner in front, 270 star in front"""
    v=np.radians(ang)-w; v=(v+np.pi)%(2*np.pi)-np.pi; E=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(v/2)); return T+P*(E-e*np.sin(E))/(2*np.pi)
def dip(q):
    t0=q.btjd.values[np.argsort(q.flux.values)[:9]].mean(); t,y=q.btjd.values-t0,q.flux.values
    f=lambda p:1-p[1]*np.clip((p[2]/2-abs(t-p[0]))/(p[2]/2*np.clip(p[3],.02,1)),0,1)
    r=least_squares(lambda p:(f(p)-y)/q.err.values,[0,1-np.nanmin(y),.5,.8],bounds=([-.4,0,.05,.05],[.4,.9,2,1]),loss='soft_l1',x_scale=[.01,.01,.05,.1])
    s=np.sqrt(np.diag(np.linalg.inv(r.jac.T@r.jac))); return t0+r.x[0],s[0],r.x[1],s[1],r.x[2]*24
class Orbit:
    def __init__(s,i):
        V=VI[VI.source_id==i]; R=SP[SP.source_id==i]; s.t,s.psi,s.al=V.t.values,V.psi.values,V.al.values; yr=(s.t-936.875)/365.25
        s.base=np.column_stack([np.sin(s.psi),np.cos(s.psi),yr*np.sin(s.psi),yr*np.cos(s.psi),V.pf.values]); s.err=np.hypot(V.err.values,JIT); s.sc=1.
        s.tr,s.v,s.e=R.btjd.values,R.speed_km_s.values,R.err.values; s.ro=np.ones(len(s.v),bool)
    def parts(s,p):
        P,e,T,w=p; n=nu(s.t,P,e,T); u=(1-e*e)/(1+e*np.cos(n))*np.cos(n+w); X=np.column_stack([s.base,u*np.cos(s.psi),u*np.sin(s.psi)]); iw=1/s.err/s.sc
        a=np.linalg.lstsq(X*iw[:,None],s.al*iw,rcond=None)[0]; n=nu(s.tr,P,e,T); Y=np.column_stack([np.cos(n+w)+e*np.cos(w),np.ones(len(n))]); iv=s.ro/s.e
        b=np.linalg.lstsq(Y*iv[:,None],s.v*iv,rcond=None)[0]; return (X@a-s.al)*iw,(Y@b-s.v)*iv,a,b
    def fit(s,p0,ec=(),sig=.02):
        def f(p):
            ra,rb,a,b=s.parts(p); rb=rb*(1.5 if b[0]<0 else 1); return np.r_[ra,rb,[(lineup(*p,g)+n*p[0]-t)/sig for t,g,n in ec]]
        B=None
        for e0 in sorted({p0[1],min(.99,p0[1]+.03),max(.02,p0[1]-.04)}):
            for dw in (0,.15,-.15):
                try: q=least_squares(f,[p0[0],e0,p0[2],p0[3]+dw],x_scale=[1,.01,1,.05],bounds=([p0[0]*.8,0,-1e4,-20],[p0[0]*1.2,.997,1e4,20]))
                except Exception: continue
                if B is None or q.cost<B.cost: B=q
        return B
def run(i):
    o=ST[ST.source_id==i].iloc[0]; L=[]
    for S,q in LC[LC.source_id==i].groupby('sector'): L.append((S,90 if q.front.iloc[0]=='partner' else 270,q.star_share.iloc[0],*dip(q)))
    j=Orbit(i); w0=np.radians(o.gaia_omega); B=min((j.fit([o.gaia_period,o.gaia_e,o.gaia_tperi_btjd,w]) for w in (w0,w0+np.pi)),key=lambda q:q.cost)
    j.ro=abs(j.parts(B.x)[1])<4; q=j.fit(B.x); ra=j.parts(q.x)[0]; j.sc=np.sqrt((ra**2).sum()/(len(ra)-10)); f0=j.fit(q.x)
    near=lambda g:[(t,g if g else a,round((t-lineup(*f0.x,g if g else a))/f0.x[0])) for S,a,_,t,*_ in L]
    z=j.fit(f0.x,near(0)); C=np.linalg.inv(z.jac.T@z.jac)
    # dips assigned to the wrong line-up
    wrong=j.fit(f0.x,[(t,360-a,round((t-lineup(*f0.x,360-a))/f0.x[0])) for S,a,_,t,*_ in L])
    free=[t-(lineup(*f0.x,a)+round((t-lineup(*f0.x,a))/f0.x[0])*f0.x[0]) for S,a,_,t,*_ in L]
    C0=np.linalg.inv(f0.jac.T@f0.jac); g=np.random.default_rng(1); R0=g.multivariate_normal(f0.x,C0,400); R0[:,1]=R0[:,1].clip(0,.985); sf=[np.std([lineup(*p,a)+round((t-lineup(*f0.x,a))/f0.x[0])*p[0] for p in R0]) for S,a,_,t,*_ in L]
    R=g.multivariate_normal(z.x,C,400); R[:,1]=R[:,1].clip(0,.985); Q=[]
    lit=max([d/sh for S,a,sh,t,_,d,*_ in L if a==270] or [0])
    for p in R:
        _,_,a,b=j.parts(p); P,e=p[:2]; n=nu(j.tr,P,e,p[2]); Y=np.cos(n+p[3])+e*np.cos(p[3]); w=j.ro/j.e**2; K=b[0]+g.normal()/np.sqrt((w*(Y-np.average(Y,weights=w))**2).sum())
        a1=K*P*86400*np.sqrt(1-e*e)/(2*np.pi)/1.495979e8; a0=np.hypot(*a[5:7])/a[4]; m=o.m1*(1+.07*g.normal())
        h=lambda A,be:brentq(lambda x:((m+x)*(P/365.25)**2)**(1/3)*(x/(m+x)-be)-A,.01,8); m2v=h(a1,0); m2a=h(a0,lit); M=m+m2a; A=(M*(P/365.25)**2)**(1/3); r=[]
        for S,ang,sh,t,_,d,_,T14 in L: vt=29.785*np.sqrt(M/(A*(1-e*e)))*(1+e*np.cos(np.radians(ang)-p[3])); r.append(vt*T14*3600/695700/2)
        nx=[lineup(*p,ang)+np.ceil((4405.5-lineup(*z.x,ang))/z.x[0])*P for ang in (90,270)]; Q.append([K,m2v,m2a,A]+nx+[max(r)])
    m,sd=np.median(Q,0),np.std(Q,0); out=[]
    for k,(S,a,sh,t,ts,d,ds,T14) in enumerate(L):
        out.append(dict(source_id=i,tic=o.tic,sector=S,in_front='partner' if a==90 else 'star',dip_btjd=round(t,4),dip_err=round(ts,4),depth_seen=round(d,4),depth_err=round(ds,4),star_share_of_light=sh,depth_corrected=round(d/sh,4),hours=round(T14,2),gaia_only_forecast_minus_dip_days=round(-free[k],2),forecast_err=round(sf[k],2),period=round(z.x[0],2),period_err=round(C[0,0]**.5,2),e=round(z.x[1],4),e_err=round(C[1,1]**.5,4),tperi_btjd=round(z.x[2],2),omega_deg=round(np.degrees(z.x[3])%360,1),K_km_s=round(m[0],2),K_err=round(sd[0],2),
          partner_mass_from_speeds=round(m[1],3),mass_speeds_err=round(sd[1],3),partner_mass_from_wobble=round(m[2],3),mass_wobble_err=round(sd[2],3),misfit_added_by_dip=round(2*z.cost-2*f0.cost,1),misfit_if_other_lineup=round(2*wrong.cost-2*f0.cost,1),next_partner_in_front_btjd=round(m[4],1),npf_err=round(sd[4],1),next_star_in_front_btjd=round(m[5],1),nsf_err=round(sd[5],1),min_sum_of_radii_rsun=round(m[6],2)))
    return out
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(min(4,os.cpu_count() or 1)) as p: R=pd.DataFrame(sum(p.map(run,list(ST.source_id)),[]))
    R.to_csv('six_results.csv',index=False); print(R.T.to_string())
