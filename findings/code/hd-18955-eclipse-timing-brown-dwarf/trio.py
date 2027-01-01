"""HD 18955: three bodies moving under gravity (plus the leading relativistic term), fitted at once to
TESS eclipses, published speeds, published interferometer positions and Gaia DR4 visits.
Axes: x north, y east, z away from us. Times BJD-2450000. Lengths AU, masses Suns."""
import numpy as np, pandas as pd, os, sys, json
import rebound, reboundx
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here)
import pairmodel as pm
G=0.00029591220828559; CAU=173.14463; KMS=1731.456837; RSAU=1/215.032; MJ=1047.57
E=pd.read_csv(here+'/tess_eclipses.csv'); V=pd.read_csv(here+'/speeds.csv'); B=pd.read_csv(here+'/positions.csv'); GA=pd.read_csv(here+'/gaia_visits.csv')
EXP={4:120/86400,31:600/86400,109:200/86400}; ks=sorted(E.eclipse.unique()); EC={k:E[E.eclipse==k] for k in ks}
MID={k:g.bjd.mean() for k,g in EC.items()}; HW=.46; cheb=np.cos(np.pi*(np.arange(11)+.5)/11)
TREF=9133.
NAMES='P T e w inc m1 m2 Om plx P3 l3 h3 k3 inc3 Om3 m3 r1 r2 L2L1 ua1 ub1 ua2 ub2 beta'.split()
SC=dict(zip(NAMES,[1e-4,.01,1e-3,.1,.05,.01,.01,.1,.05,5,.05,.05,.05,2,2,.002,.01,.01,.03,.05,.05,.05,.05,.02]))
PRI=dict(L2L1=(.55,.04),ua1=(.38,.06),ub1=(.20,.06),ua2=(.43,.06),ub2=(.16,.06),beta=(.335,.03))
B['N']=B.rho*np.cos(np.radians(B.theta)); B['Ea']=B.rho*np.sin(np.radians(B.theta)); pa=np.radians(B.pa.values)
def build(q):
    s=rebound.Simulation(); s.G=G; s.integrator='ias15'; s.t=TREF; s.add(m=q['m1']); M=q['m1']+q['m2']
    a=(G*M*(q['P']/2/np.pi)**2)**(1/3); l=2*np.pi*(TREF-q['T'])/q['P']
    s.add(m=q['m2'],a=a,e=q['e'],inc=np.radians(q['inc']),Omega=np.radians(q['Om']),omega=np.radians(q['w'])+np.pi,M=l)
    if q['m3']!=0:
        e3=q['h3']**2+q['k3']**2; w3=np.arctan2(q['k3'],q['h3']); a3=(G*(M+q['m3'])*(q['P3']/2/np.pi)**2)**(1/3)
        s.add(m=q['m3'],a=a3,e=e3,inc=np.radians(q['inc3']),Omega=np.radians(q['Om3']),omega=w3,M=q['l3']-w3)
    s.move_to_com(); return s
def run(q,times,gr=True):
    times=np.asarray(times,float); o=np.argsort(times); ts=times[o]; n=3 if q['m3']!=0 else 2; out=np.zeros((len(ts),n,6))
    for sg in (1,-1):
        s=build(q); 
        if gr: rx=reboundx.Extras(s); f=rx.load_force('gr_potential'); rx.add_force(f); f.params['c']=CAU
        idx=np.where(ts>=TREF)[0] if sg>0 else np.where(ts<TREF)[0][::-1]
        if sg<0: s.dt=-abs(s.dt) if s.dt else -1e-3
        for i in idx:
            s.integrate(ts[i]); p=s.particles
            for j in range(n): out[i,j]=(p[j].x,p[j].y,p[j].z,p[j].vx,p[j].vy,p[j].vz)
    r=np.empty_like(out); r[o]=out; return r
TE=np.concatenate([MID[k]+HW*cheb for k in ks]); NE=len(TE); ALL=np.r_[TE,V.bjd,B.bjd,GA.t]; i1,i2,i3=NE,NE+len(V),NE+len(V)+len(B)
def eclipse(k,q,X,full=False,raw=False):
    j=ks.index(k); S=X[j*11:(j+1)*11]; g=EC[k]; t=g.bjd.values; ex=EXP[g.sector.iloc[0]]; n=7 if ex>.005 else 3; o=(np.arange(n)+.5)/n-.5
    d=S[:,1,:3]-S[:,0,:3]; zp=(q['m1']*S[:,0,2]+q['m2']*S[:,1,2])/(q['m1']+q['m2']); pf=[np.polynomial.chebyshev.chebfit(cheb,d[:,c],8) for c in range(3)]; zf=np.polynomial.chebyshev.chebfit(cheb,zp,3)
    def L(tt):
        u=(tt-MID[k])/HW; u=u-np.polynomial.chebyshev.chebval(u,zf)/CAU/HW; x,y,z=[np.polynomial.chebyshev.chebval(u,c) for c in pf]; s=np.hypot(x,y); L1=1/(1+q['L2L1']); r1,r2=q['r1']*RSAU,q['r2']*RSAU
        return 1-np.where(z<0,L1*pm.hidden(s,r1,r2,q['ua1'],q['ub1']),(1-L1)*pm.hidden(s,r2,r1,q['ua2'],q['ub2']))
    if raw: return L
    m=L((t[:,None]+o*ex).ravel()).reshape(-1,n).mean(1); x=(t-t.mean())/.4; A=np.c_[np.ones(len(x)),x,x**2]*m[:,None]; c=np.linalg.lstsq(A,g.flux.values,rcond=None)[0]; f=A@c
    return (t,g.flux.values/(f/m),m) if full else g.flux.values-f

def midtimes(q,X):
    o=[]
    for j,k in enumerate(ks):
        S=X[j*11:(j+1)*11]; d=S[:,1,:2]-S[:,0,:2]; zp=(q['m1']*S[5,0,2]+q['m2']*S[5,1,2])/(q['m1']+q['m2']); s2=np.polynomial.chebyshev.chebfit(cheb,(d**2).sum(1),8); rt=np.polynomial.chebyshev.chebroots(np.polynomial.chebyshev.chebder(s2)); rt=np.real(rt[(abs(np.imag(rt))<1e-9)&(abs(np.real(rt))<1.3)])
        if len(rt)==0: o.append((MID[k]+HW*(1 if (d[0]**2).sum()<(d[-1]**2).sum() else -1),1.)); continue
        v=np.polynomial.chebyshev.chebval(rt,s2); i=np.argmin(v); o.append((MID[k]+HW*rt[i]+zp/CAU,np.sqrt(max(v[i],0))*215.032))
    return np.array(o)
def lin(X,y,w): c=np.linalg.lstsq(X*w[:,None],y*w,rcond=None)[0]; return c,(y-X@c)
def parts(p,cfg,full=False):
    q=dict(zip(NAMES,p)); q.update(cfg.get('fix',{})); X=run(q,ALL,cfg.get('gr',True)); R={}
    if 'tm' in cfg:
        mt=midtimes(q,X); R['tm']=np.array([np.clip((mt[j,0]-cfg['tm'][k][0])/np.hypot(cfg['st'],cfg['tm'][k][1]),-1e4,1e4) for j,k in enumerate(ks)]); R['bsep']=np.array([(mt[j,1]-cfg['tm'][k][2])/cfg.get('sb',.05) for j,k in enumerate(ks)])
    else:
        for k in ks: R[f'ecl{k}']=eclipse(k,q,X)/cfg['sig'][k]
    v1=X[i1:i2,0,5]*KMS; v2=X[i1:i2,1,5]*KMS; old=(V.new==0).values; rv=[]
    for nm,y,e,v in (('v1',V.v1.values,V.e1.values,v1),('v2',V.v2.values,V.e2.values,v2)):
        r=y-v
        for a in (old,~old): r[a]-=np.average(r[a],weights=1/e[a]**2)
        R['old_'+nm]=(r/e)[old]; R['new_'+nm]=(r/e)[~old]
    d=(X[i2:i3,1]-X[i2:i3,0])*q['plx']; dN,dE=B.N.values-d[:,0],B.Ea.values-d[:,1]; R['pos']=np.r_[(dN*np.cos(pa)+dE*np.sin(pa))/B.smax,(-dN*np.sin(pa)+dE*np.cos(pa))/B.smin]
    g=X[i3:]; S,C=np.sin(GA.psi.values),np.cos(GA.psi.values); ph=(1-q['beta'])*g[:,0]+q['beta']*g[:,1]; yr=GA.yr.values
    Rb=(q['m1']*g[:,0]+q['m2']*g[:,1])/(q['m1']+q['m2']); rb=q['plx']*(Rb[:,0]*C+Rb[:,1]*S); y=GA['al'].values-q['plx']*(GA.pf.values+ph[:,0]*C+ph[:,1]*S); w=1/np.hypot(GA.err.values,cfg.get('jit',.03)); c,r=lin(np.column_stack([S,C,yr*S,yr*C]+([GA.pf.values] if cfg.get('freeplx') else [])+([rb] if cfg.get('freescale') else [])),y,w); R['gaia']=r*w
    pr=[(q[k]-v[0])/v[1] for k,v in {**PRI,**cfg.get('pri',{})}.items()]; R['prior']=np.array(pr)
    return (R,q,X,c,r) if full else R
def resid(p,cfg): 
    try:
        R=parts(p,cfg); skip=cfg.get('skip',()); return np.concatenate([np.asarray(R[k],float) for k in R if k not in skip])
    except Exception as ex: return np.full(cfg['n'],1e3)
_P=None
def _one(a): return resid(*a)
def fit(p,cfg,pool,iters=12,free=None,verbose=False,tol=1e-4):
    """Levenberg-Marquardt with the numerical slopes shared between processes."""
    free=list(range(len(NAMES))) if free is None else free; sc=np.array([SC[NAMES[i]] for i in free]); p=np.array(p,float); r=resid(p,cfg); c=r@r; lam=1e-3
    for it in range(iters):
        js=[]
        for i,s in zip(free,sc):
            for sg in (1,-1): x=p.copy(); x[i]+=sg*.1*s; js.append((x,cfg))
        Y=pool.map(_one,js); J=np.array([(Y[2*i]-Y[2*i+1])/.2 for i in range(len(free))]).T; A=J.T@J; g=J.T@r; dn=False
        for lams in (np.array([.1,1,10,100])*lam,np.array([1e3,1e4,1e5,1e6])*lam):
            ps=[]
            for l in lams: x=p.copy(); x[free]-=sc*np.linalg.solve(A+np.diag(np.diag(A)*l+1e-9),g); ps.append(x)
            Rs=pool.map(_one,[(x,cfg) for x in ps]); cs=[z@z for z in Rs]; b=int(np.argmin(cs))
            if cs[b]<c: gain=c-cs[b]; p,r,c,lam,dn=ps[b],Rs[b],cs[b],max(lams[b],1e-9),True; break
        if verbose: print(it,round(c,2),lam,flush=True)
        if not dn or gain<tol*c*.1+.02: break
    C=np.linalg.inv(A+np.eye(len(A))*1e-9); return p,c,np.sqrt(np.diag(C))*sc,C*np.outer(sc,sc),r
