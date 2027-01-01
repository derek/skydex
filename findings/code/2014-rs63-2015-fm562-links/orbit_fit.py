"""Small orbit fitter: barycentric motion under the Sun and four giant planets, least squares on sky positions."""
import numpy as np, warnings
from astropy.time import Time
from astropy.coordinates import get_body_barycentric, EarthLocation, solar_system_ephemeris
from astropy.utils import iers
import astropy.units as u
from scipy.interpolate import CubicSpline
from scipy.integrate import solve_ivp
iers.conf.auto_download=False; warnings.filterwarnings('ignore')
GM=0.00029591220828559; MU=dict(sun=1.0*(1+6.0e-6),jupiter=1/1047.3486,saturn=1/3497.898,uranus=1/22902.98,neptune=1/19412.24)
C=173.144632674; AS=180/np.pi*3600
# MPC longitude, rho cos phi, rho sin phi
SITE=dict(W84=(289.1941,.864981,-.500973),T09=(204.5240,.941706,.337209),T14=(204.5309,.941714,.337236),**{'568':(204.5278,.941710,.337237),'309':(289.5972,.909943,-.414336),'807':(289.1941,.864981,-.500973)},X05=(289.25058,.864981,-.500958),G37=(248.5776,.822887,.567162),F51=(203.7441,.936241,.351543))
t_=np.arange(50000.,61600.,4.); _T=Time(t_,format='mjd',scale='tdb'); SP={}
for b in MU:
    SP[b]=CubicSpline(t_,get_body_barycentric(b,_T,ephemeris='builtin').xyz.to_value('au').T)
def obspos(mjd_utc,code):
    T=Time(mjd_utc,format='mjd',scale='utc'); E=get_body_barycentric('earth',T,ephemeris='builtin').xyz.to_value('au')
    if isinstance(code,tuple): E=E+np.array(code)  # a spacecraft: its place relative to Earth, au
    elif code in SITE:
        lo,c,s=SITE[code]; R=6378.137; L=EarthLocation.from_geocentric(R*c*np.cos(np.radians(lo)),R*c*np.sin(np.radians(lo)),R*s,unit=u.km)
        E=E+L.get_gcrs_posvel(T)[0].xyz.to_value('au')
    return E.reshape(3),float(T.tdb.mjd)
_mu=np.array(list(MU.values()))*GM; ALL=CubicSpline(t_,np.stack([SP[b](t_) for b in MU],1))
RT=[1e-11,1e-13]
def _rhs(t,y):
    y=y.reshape(-1,6); r=y[:,:3]; d=r[:,None,:]-ALL(t)[None]; q=np.einsum('ijk,ijk->ij',d,d); a=-np.einsum('j,ijk,ij->ik',_mu,d,q**-1.5)
    return np.concatenate([y[:,3:],a],1).ravel()
def _rhs_old(t,y):
    y=y.reshape(-1,6); r=y[:,:3]; a=np.zeros_like(r)
    for b,m in MU.items():
        d=r-SP[b](t); a-=GM*m*d/(np.sum(d*d,1)**1.5)[:,None]
    return np.concatenate([y[:,3:],a],1).ravel()
def prop(Y,t0,ts):
    """Y (k,6) states at t0 -> (k,len(ts),6)"""
    ts=np.asarray(ts,float); out=np.empty((len(Y),len(ts),6)); 
    for side in (ts>=t0,ts<t0):
        if not side.any(): continue
        q=np.unique(ts[side]); q=q if q[0]>=t0 else q[::-1]
        s=solve_ivp(_rhs,(t0,q[-1]+(1e-6 if q[-1]>=t0 else -1e-6)),Y.ravel(),method='DOP853',rtol=RT[0],atol=RT[1],t_eval=q)
        idx={v:i for i,v in enumerate(q)}; Z=s.y.T.reshape(len(q),len(Y),6)
        for j in np.where(side)[0]: out[:,j]=Z[idx[ts[j]]]
    return out
def sky(Y,t0,OP):
    """OP list of (obs xyz, tdb). returns ra,dec deg (k,n)"""
    ts=np.array([o[1] for o in OP]); X=np.array([o[0] for o in OP]); S=prop(Y,t0,ts); r,v=S[...,:3],S[...,3:]; d=r-X
    for _ in range(3): d=r-v*(np.linalg.norm(d,axis=-1)/C)[...,None]-X
    D=np.linalg.norm(d,axis=-1); return np.degrees(np.arctan2(d[...,1],d[...,0]))%360,np.degrees(np.arcsin(d[...,2]/D)),D
def parse80(l):
    import datetime as dt
    y,m=int(l[15:19]),int(l[20:22]); d=float(l[23:32].split()[0]); mjd=Time(f'{y}-{m:02d}-01').mjd+d-1
    a=l[32:44];b=l[44:56]; ra=15*(float(a[:2])+float(a[3:5])/60+float(a[6:].split()[0])/3600); sg=-1 if b[0]=='-' else 1
    de=sg*(float(b[1:3])+float(b[4:6])/60+float(b[7:].split()[0])/3600); return mjd,ra,de,l[77:80],l[65:70].strip(),l[70]
def fromelem(ra,dec,t0,op,dist,ecirc=True):
    ra,dec=np.radians([ra,dec]); n=np.array([np.cos(ra)*np.cos(dec),np.sin(ra)*np.cos(dec),np.sin(dec)]); r=op+n*dist; return r
QUICK=0; QC=4e3
def fit(OBS,sig,x0=None,t0=None,prior=True,it=30):
    """OBS list (mjd,ra,dec,code). Parameters: direction (2), 1/dist, angular rates (2), radial rate/dist. returns dict"""
    OP=[obspos(o[0],o[3]) for o in OBS]; ra=np.array([o[1] for o in OBS]); de=np.array([o[2] for o in OBS]); sig=np.broadcast_to(sig,len(OBS)).astype(float)
    if t0 is None: t0=float(np.median([o[1] for o in OP]))
    a0,d0=np.radians(ra.mean()),np.radians(de.mean()); n=np.array([np.cos(a0)*np.cos(d0),np.sin(a0)*np.cos(d0),np.sin(d0)]); A=np.array([-np.sin(a0),np.cos(a0),0]); D=np.cross(n,A)
    E0=SP['sun'](t0)*0
    def state(p):
        g=p[2]; z=1/g; r=(p[0]*A+p[1]*D+n)*z; v=(p[3]*A+p[4]*D+p[5]*n)*z; return np.r_[r,v]
    def res(P):
        Y=np.array([state(p) for p in P]); r,d,_=sky(Y,t0,OP); dr=((r-ra+180)%360-180)*np.cos(np.radians(de)); return np.concatenate([dr*3600/sig,(d-de)*3600/sig],1)
    def pri(p):  # weak pull towards a bound, moderate orbit: radial speed/dist against escape speed
        vesc=np.sqrt(2*GM*p[2]**3); return np.array([p[5]/(vesc*.5)])
    best=None
    for g0 in ([x0] if x0 is not None else [np.r_[0,0,1/z,0,0,0] for z in (30,40,50,70)]):
        p=np.array(g0,float); st=np.array([1e-6,1e-6,1e-5,1e-8,1e-8,1e-8]); lam=1e-3; c=None
        for k in range(it):
            P=np.vstack([p]+[p+np.eye(6)[i]*st[i] for i in range(6)]); R=res(P); 
            if prior: R=np.hstack([R,[pri(q) for q in P]])
            J=((R[1:]-R[0])/st[:,None]).T; c0=(R[0]**2).sum(); N=J.T@J; g=J.T@R[0]; ok=False
            for _ in range(8):
                dp=-np.linalg.solve(N+lam*np.diag(np.diag(N)),g); q=p+dp
                if not(1/3000<q[2]<1/5): lam*=10; continue
                r1=res(q[None])[0]; c1=(r1**2).sum()+(pri(q)**2).sum()*prior
                if c1<c0: ok=True; break
                lam*=10
            if not ok: break
            p=q; lam=max(lam/10,1e-12)
            if c0-c1<max(1e-4,QUICK*c1): break
            if QUICK and k>=3 and c1>QC*len(OBS): break
        r=res(p[None])[0]; c=(r**2).sum()+(pri(p)**2).sum()*prior
        if best is None or c<best['chi2']: best=dict(p=p,chi2=c,res=r.reshape(2,-1)*sig,cov=np.linalg.inv(N),t0=t0,state=state)
    return best
def predict(F,mjd,code,draws=0,seed=1):
    OP=[obspos(m,code) for m in np.atleast_1d(mjd)]; r,d,D=sky(F['state'](F['p'])[None],F['t0'],OP); o=dict(ra=r[0],dec=d[0],dist=D[0])
    st=np.array([1e-6,1e-6,1e-5,1e-8,1e-8,1e-8]); R=[];Q=[]
    Y=np.array([F['state'](F['p']+np.eye(6)[i]*st[i]) for i in range(6)]); r2,d2,_=sky(Y,F['t0'],OP)
    J=np.stack([(r2-r)*3600*np.cos(np.radians(d))/st[:,None],(d2-d)*3600/st[:,None]]) # 2,6,n
    o['cov']=np.einsum('ain,ij,bjn->nab',J,F['cov'],J); o['J']=J
    if draws:
        X=np.random.default_rng(seed).multivariate_normal(F['p'],F['cov'],draws); X=X[(X[:,2]>1/3000)]; Y=np.array([F['state'](x) for x in X]); rr,dd,_=sky(Y,F['t0'],OP); o['dra']=(rr-r)*3600*np.cos(np.radians(d)); o['ddec']=(dd-d)*3600
    return o
def elements(F):
    y=F['state'](F['p']); t=F['t0']; M=1+1/1047.35+1/3497.9+1/22903+1/19412; mu=GM*M
    bc=y; r=bc[:3]; v=bc[3:]; rn=np.linalg.norm(r); en=v@v/2-mu/rn; a=-mu/2/en; h=np.cross(r,v); ev=np.cross(v,h)/mu-r/rn; e=np.linalg.norm(ev)
    ob=np.radians(23.43929); hz=h[2]*np.cos(ob)-h[1]*np.sin(ob); return dict(a=a,e=e,i=np.degrees(np.arccos(hz/np.linalg.norm(h))),q=a*(1-e),r=rn)
