"""Is the visible star the lens?  Fits one microlensing event with KMTNet I-band brightness, Gaia DR4 brightness and
Gaia DR4 visit-by-visit positions.  Needs weigh.py (from lens hunt 4) beside it.
Times are days since JD 2450000; angles in mas; trajectory with the Earth's motion as in Gould (2004)."""
import numpy as np, pandas as pd, weigh as W4
from scipy.optimize import least_squares
K=8.144
def mag(al,be):
    u2=al*al+be*be+1e-10; return (u2+2)/np.sqrt(u2*(u2+4)), u2
class Lens:
    def __init__(s,sid,ra,dec,tp,kmt=None,cache='.cache',bands=('g',),drop=()):
        p=pd.read_csv(f'{cache}/ep/{sid}.csv'); s.P=[]
        if kmt: s.P+=[[l,d.t.values,d.f.values,d.e.values.copy()] for l,d in W4.load_kmt(kmt) if l not in drop]
        for b in bands:
            x=p[p[b+'_flux'].notna()&(p[b+'_flux_over_error']>5)]; f=x[b+'_flux'].values; m=np.median(f)
            s.P.append(['G_'+b,x[b+'_obs_time'].values+5197.5,f/m,np.hypot(x[b+'_flux_error'].values/m,.004*f/m)])
        q=W4.positions(pd.read_csv(f'{cache}/ea/{sid}.csv')).dropna(subset=['w','e'])
        s.t,s.psi,s.pf,s.w,s.e=[q[c].values.copy() for c in ('t','psi','pf','w','e')]; s.e=np.hypot(s.e,.08)
        s.cp,s.sp=np.cos(s.psi),np.sin(s.psi); s.y=(s.t-7936.875)/365.25; s.ra,s.dec=ra,dec; s.tp=tp
        s.S=[W4.shifts(p_[1],tp,ra,dec) for p_ in s.P]; s.SA=W4.shifts(s.t,tp,ra,dec)
        M=np.c_[s.sp,s.cp,s.y*s.sp,s.y*s.cp,s.pf]
        for _ in range(6):      # clip wild visits against a plain star, then scale the errors
            c=np.linalg.lstsq(M/s.e[:,None],s.w/s.e,rcond=None)[0]; z=(s.w-M@c)/s.e; k=abs(z)<5*max(1,1.4826*np.median(abs(z)))
            if k.all(): break
            for n in ('t','psi','pf','w','e','cp','sp','y'): setattr(s,n,getattr(s,n)[k])
            s.SA=[v[k] for v in s.SA]; M=M[k]
        s.M5=M; s.ka=1.
    def track(s,q,S,t):
        t0,lte,u0,pn,pe=q[:5]; al=(t-t0)/np.exp(lte)+pn*S[0]+pe*S[1]; be=u0-pn*S[1]+pe*S[0]; return al,be
    def phot(s,q):
        R=[];fs=[]
        for (l,t,f,e),S in zip(s.P,s.S):
            A,_=mag(*s.track(q,S,t)); X=np.c_[A-1,np.ones(len(A))]/e[:,None]; c=np.linalg.lstsq(X,f/e,rcond=None)[0]
            R.append(f/e-X@c); fs.append(c[0]/c[1])
        return R,fs
    def scale(s,q,clip=5):
        for i,r in enumerate(s.phot(q)[0]):
            k=abs(r)<clip*1.4826*np.median(abs(r)); s.P[i]=[s.P[i][0]]+[v[k] for v in s.P[i][1:]]; s.S[i]=[v[k] for v in s.S[i]]
            s.P[i][3]=s.P[i][3]*max(np.sqrt(np.mean(r[k]**2)),.3)
    def h(s,q,fs):
        """share of the light that comes from the magnified star at each Gaia visit, and its track"""
        al,be=s.track(q,s.SA,s.t); A,u2=mag(al,be); return fs*A/(fs*A+1-fs),al,be,u2
    def fitphot(s,starts,par=True):
        best=None; f=(lambda z:np.concatenate(s.phot(z)[0])) if par else (lambda z:np.concatenate(s.phot([*z,0,0])[0]))
        for x0 in starts:
            try: r=least_squares(f,x0 if par else x0[:3],x_scale=[1,.1,.05,.05,.05][:5 if par else 3],loss='soft_l1',f_scale=3,max_nfev=150)
            except Exception: continue
            if best is None or r.cost<best.cost: best=r
        return best
    def linear(s,q,fs,cols='offset'):
        """where was the extra light?  5 usual parameters of the visible star + offset (N,E) of the magnified light, constant or moving"""
        hh=s.h(q,fs)[0]; c=[s.M5,(hh*s.cp)[:,None],(hh*s.sp)[:,None]]; X=np.hstack(c)/s.e[:,None]; Y=s.w/s.e
        x5=np.linalg.lstsq(s.M5/s.e[:,None],Y,rcond=None)[0]; c5=((Y-s.M5/s.e[:,None]@x5)**2).sum()
        b=np.linalg.lstsq(X,Y,rcond=None)[0]; r=Y-X@b; k=max(1,np.sqrt((r**2).sum()/(len(r)-7))); cv=np.linalg.inv(X.T@X)*k*k
        return dict(dN=b[5],dE=b[6],sN=cv[5,5]**.5,sE=cv[6,6]**.5,chi5=c5,chi=(r**2).sum(),n=len(r),plx=b[4],splx=cv[4,4]**.5,pmra=b[2],pmdec=b[3],hmax=hh.max())
    def joint(s,z,full=False):
        """star = lens.  z: t0, ln tE, u0, phi, ln M, piL, piS"""
        t0,lte,u0,phi,lM,pL,pS=z; pr=max(pL-pS,1e-3); M=np.exp(lM); th=np.sqrt(K*M*pr); pE=pr/th; c,d=np.cos(phi),np.sin(phi); q=[t0,lte,u0,pE*c,pE*d]
        R,fs=s.phot(q); gi=[i for i,p in enumerate(s.P) if p[0]=='G_g'][0]; hh,al,be,u2=s.h(q,np.clip(fs[gi],1e-4,.999))
        pN,pE_=al*c+be*d,al*d-be*c; sh=-(pN*s.cp+pE_*s.sp)*th*(u2+3)/(u2+2)*hh*s.sign
        Y=(s.w-sh-pL*s.pf)/s.e; X=s.M5[:,:4]/s.e[:,None]; co=np.linalg.lstsq(X,Y,rcond=None)[0]; ra=Y-X@co
        if full: return R,fs,ra,co,sh,th,pE
        return np.concatenate(R+[ra,[(pS-.13)/.04]])
    sign=1.

KY=365.25
def geo(L):
    v=(W4.sun(np.array([L.tp+2450001.]))[0]-W4.sun(np.array([L.tp+2449999.]))[0])/2*KY
    a,d=np.radians(L.ra),np.radians(L.dec); Ee=np.array([-np.sin(a),np.cos(a),0]); Nn=np.array([-np.sin(d)*np.cos(a),-np.sin(d)*np.sin(a),np.cos(d)]); return np.array([v@Nn,v@Ee])
def track_of(L,z,pm):
    """z: t0,u0,ln M,piL,piS,source motion E,N (mas/yr); pm = star's own Gaia motion (E,N).  Gives the whole track, no free time scale."""
    vg=geo(L) if not hasattr(L,'vg') else L.vg; L.vg=vg; pr=max(z[3]-z[4],1e-3); th=np.sqrt(K*np.exp(z[2])*pr); mug=np.array([pm[1]-z[6],pm[0]-z[5]])+pr*vg; m=np.hypot(*mug)
    return [z[0],np.log(th/m*KY),z[1],*(mug/m*pr/th)],th,m
def starlens(L,t0,u0,plx,eplx,pm,Mph,sM=.15,pmprior=(-3,-5,3,3),src0=((-3,-5),(-6,-8),(0,-2),(-6,-2),(0,-8)),usefs=False):
    def f(z):
        q,th,m=track_of(L,z,pm); R=L.phot(q)[0]
        return np.concatenate(R+[[(z[3]-plx)/eplx,(z[4]-.13)/.03,(z[2]-np.log(Mph))/sM,(z[5]-pmprior[0])/pmprior[2],(z[6]-pmprior[1])/pmprior[3]]])
    S=[]
    for u in (u0,-u0):
        for s0 in src0:
            try: S.append(least_squares(f,[t0,u,np.log(Mph),plx,.13,*s0],x_scale=[.3,max(.1*u0,.003),.2,.1,.03,1,1],max_nfev=60))
            except Exception: pass
    S.sort(key=lambda s:s.cost); return S
def chiphot(L,q): return sum((r**2).sum() for r in L.phot(q)[0])
