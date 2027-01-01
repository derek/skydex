"""Fast orbit fitter: RK4 under Sun + 4 giant planets, grid 10 d, numba; sky positions with light time."""
import numpy as np, numba as nb, re, json
from astropy.time import Time
from astropy.coordinates import get_body_barycentric, EarthLocation
from astropy.utils import iers
import astropy.units as u, warnings, os
iers.conf.auto_download=False; warnings.filterwarnings('ignore')
GM=0.00029591220828559; MU=np.array([1+6e-6,1/1047.3486,1/3497.898,1/22902.98,1/19412.24])*GM
CL=173.144632674; AS=180/np.pi*3600
G0=47000.; H=10.; NG=2930  # grid nodes G0+H*k/2
_f='data/planets.npy'
if os.path.exists(_f): PL=np.load(_f)
else:
    t=Time(G0+H/2*np.arange(NG),format='mjd',scale='tdb')
    PL=np.stack([get_body_barycentric(b,t,ephemeris='builtin').xyz.to_value('au').T for b in ('sun','jupiter','saturn','uranus','neptune')],1).copy(); np.save(_f,PL)
OC={}
for l in open('data/ObsCodes.html'):
    if re.match(r'^[0-9A-Z]\d\d ',l):
        try: OC[l[:3]]=(float(l[4:13]),float(l[13:21]),float(l[21:30]))
        except ValueError: pass
import os as _os
EUC=np.load('data/euclid_pos.npy') if _os.path.exists('data/euclid_pos.npy') else None
def obspos(mjd,codes):
    mjd=np.atleast_1d(np.asarray(mjd,float)); T=Time(mjd,format='mjd',scale='utc'); E=get_body_barycentric('earth',T,ephemeris='builtin').xyz.to_value('au').T.copy()
    codes=np.array(codes)
    for c in set(codes):
        if c in OC:
            lo,rc,rs=OC[c]; R=6378.137; m=codes==c; L=EarthLocation.from_geocentric(R*rc*np.cos(np.radians(lo)),R*rc*np.sin(np.radians(lo)),R*rs,unit=u.km); E[m]+=L.get_gcrs_posvel(T[m])[0].xyz.to_value('au').T.reshape(-1,3)
    m=codes=='273'
    if EUC is not None and m.any():
        for k in range(3): E[m,k]+=np.interp(mjd[m],EUC[:,0],EUC[:,k+1])
    return E,T.tdb.mjd
@nb.njit(cache=True,fastmath=True)
def acc(x,y,z,P,o):
    ax=ay=az=0.
    for j in range(5):
        dx=x-P[j,0];dy=y-P[j,1];dz=z-P[j,2]; r2=dx*dx+dy*dy+dz*dz; f=-MU[j]/(r2*np.sqrt(r2)); ax+=f*dx;ay+=f*dy;az+=f*dz
    o[0]=ax;o[1]=ay;o[2]=az
@nb.njit(cache=True,fastmath=True)
def traj(y0,k0,kmin,kmax,PL,Y):
    """states at full-step nodes kmin..kmax (node k = G0+H*k); y0 at k0"""
    Y[k0-kmin]=y0; a1=np.empty(3);a2=np.empty(3);a3=np.empty(3);a4=np.empty(3)
    for s in (1,-1):
        h=s*10.; y=y0.copy(); k=k0
        while (s==1 and k<kmax) or (s==-1 and k>kmin):
            i=2*k; r=y[:3]; v=y[3:]
            acc(r[0],r[1],r[2],PL[i],a1)
            x2=r+h/2*v; acc(x2[0],x2[1],x2[2],PL[i+s],a2); 
            x3=r+h/2*v+h*h/4*a1; acc(x3[0],x3[1],x3[2],PL[i+s],a3)
            x4=r+h*v+h*h/2*a2; acc(x4[0],x4[1],x4[2],PL[i+2*s],a4)
            y=np.concatenate((r+h*v+h*h/6*(a1+a2+a3),v+h/6*(a1+2*a2+2*a3+a4))); k+=s; Y[k-kmin]=y
@nb.njit(cache=True,fastmath=True)
def skyn(y0,k0,t,X,PL,out):
    n=len(t); kmin=k0;kmax=k0
    for i in range(n):
        k=int(np.floor((t[i]-47000.)/10.)); kmin=min(kmin,k-1); kmax=max(kmax,k+1)
    Y=np.empty((kmax-kmin+1,6)); traj(y0,k0,kmin,kmax,PL,Y); r=np.empty(3)
    for i in range(n):
        lt=0.
        for it in range(3):
            tt=(t[i]-lt-47000.)/10.; k=int(np.floor(tt)); s=tt-k; A=Y[k-kmin];B=Y[k-kmin+1]; s2=s*s;s3=s2*s
            for j in range(3): r[j]=(2*s3-3*s2+1)*A[j]+(s3-2*s2+s)*10*A[j+3]+(3*s2-2*s3)*B[j]+(s3-s2)*10*B[j+3]-X[i,j]
            d=np.sqrt(r[0]**2+r[1]**2+r[2]**2); lt=d/173.144632674
        out[i,0]=np.arctan2(r[1],r[0]); out[i,1]=np.arcsin(r[2]/d); out[i,2]=d
@nb.njit(cache=True,fastmath=True)
def st(p,B):
    z=1/p[2]; y=np.empty(6)
    for j in range(3):
        y[j]=(p[0]*B[0,j]+p[1]*B[1,j]+B[2,j])*z; y[j+3]=(p[3]*B[0,j]+p[4]*B[1,j]+p[5]*B[2,j])*z
    return y
STEP=np.array([1e-6,1e-6,1e-5,1e-8,1e-8,1e-8])
@nb.njit(cache=True,fastmath=True)
def resid(p,B,k0,t,X,ra,de,w,PL,pr,R):
    n=len(t); o=np.empty((n,3)); skyn(st(p,B),k0,t,X,PL,o); c=0.
    for i in range(n):
        d=(o[i,0]-ra[i]+np.pi)%(2*np.pi)-np.pi; R[i]=d*np.cos(de[i])*w[i]; R[n+i]=(o[i,1]-de[i])*w[i]
    R[2*n]=pr*p[5]/(0.5*np.sqrt(2*GM*p[2]**3))
    for i in range(2*n+1): c+=R[i]*R[i]
    return c
@nb.njit(cache=True,fastmath=True)
def lm(p,B,k0,t,X,ra,de,w,PL,pr,nit,stop):
    n=len(t); R0=np.empty(2*n+1);R1=np.empty(2*n+1);J=np.empty((2*n+1,6)); lam=1e-4; c=resid(p,B,k0,t,X,ra,de,w,PL,pr,R0); N=np.zeros((6,6))
    for it in range(nit):
        for a in range(6):
            q=p.copy(); q[a]+=STEP[a]; resid(q,B,k0,t,X,ra,de,w,PL,pr,R1); J[:,a]=(R1-R0)/STEP[a]
        N=J.T@J; g=J.T@R0; ok=False; c1=c; q=p.copy()
        for _ in range(8):
            M=N.copy()
            for a in range(6): M[a,a]*=1+lam
            # scaled solve
            s=np.sqrt(np.diag(N))+1e-30; S=np.empty((6,6))
            for a in range(6):
                for b in range(6): S[a,b]=M[a,b]/s[a]/s[b]
            dp=-np.linalg.solve(S,g/s)/s; q=p+dp
            if not (1/3000<q[2]<1/3.): lam*=10; continue
            c1=resid(q,B,k0,t,X,ra,de,w,PL,pr,R1)
            if c1<c: ok=True; break
            lam=max(lam*10,1e-6)
        if not ok: break
        dc=c-c1; p=q; c=c1; R0[:]=R1; lam=max(lam/10,1e-12)
        if dc<max(1e-3,1e-4*c): break
        if it>=5 and c>stop: break
    return p,c,N
def basis(ra,de):
    a0=np.arctan2(np.sin(ra).mean(),np.cos(ra).mean()); d0=de.mean(); n=np.array([np.cos(a0)*np.cos(d0),np.sin(a0)*np.cos(d0),np.sin(d0)]); A=np.array([-np.sin(a0),np.cos(a0),0.]); return np.array([A,np.cross(n,A),n])
def fit(t,X,ra,de,sig,x0=None,t0=None,pr=1.,nit=25,stop=1e99,B=None,dists=(8,15,30,42,60)):
    """t tdb, X observer, ra/de rad, sig arcsec; returns p,chi2,N,B,k0"""
    k0=int(round(((np.median(t) if t0 is None else t0)-G0)/H)); w=AS/np.broadcast_to(sig,len(t)).astype(float)
    if B is None: B=basis(ra,de)
    best=None
    for g in ([x0] if x0 is not None else [np.array([0,0,1/z,0,0,0.]) for z in dists]):
        try: p,c,N=lm(np.array(g,float),B,k0,t,X,ra,de,w,PL,pr,nit,stop)
        except Exception: continue
        if best is None or c<best[1]: best=(p,c,N,B,k0)
    return best
def topar(y,B):
    z=y[:3]@B[2]; return np.r_[y[:3]@B[0],y[:3]@B[1],1,y[3:]@B[0],y[3:]@B[1],y[3:]@B[2]]/z
def sky(F,t,X):
    o=np.empty((len(t),3)); skyn(st(F[0],F[3]),F[4],np.asarray(t,float),np.asarray(X,float),PL,o); return o
def jac(F,t,X):
    o=sky(F,t,X); J=np.empty((len(t),2,6))
    for a in range(6):
        p=F[0].copy(); p[a]+=STEP[a]; q=sky((p,)+F[1:],t,X); d=(q[:,0]-o[:,0]+np.pi)%(2*np.pi)-np.pi; J[:,0,a]=d*np.cos(o[:,1])/STEP[a]*AS; J[:,1,a]=(q[:,1]-o[:,1])/STEP[a]*AS
    return o,J
def elements(F):
    y=st(F[0],F[3]); mu=MU.sum(); r=y[:3];v=y[3:]; rn=np.linalg.norm(r); a=-mu/2/(v@v/2-mu/rn); h=np.cross(r,v); ev=np.cross(v,h)/mu-r/rn; e=np.linalg.norm(ev); ob=np.radians(23.43929); hz=h[2]*np.cos(ob)-h[1]*np.sin(ob)
    return dict(a=a,e=e,i=np.degrees(np.arccos(hz/np.linalg.norm(h))),q=a*(1-e),r=rn)
def parse80(l):
    """mjd,ra,de(rad),code,mag,band or None"""
    if len(l)<80 or l[14] in 'RrSsVvXx' and l[14] in 'srvRVX': return None
    try:
        d=l[15:32]; y,m=int(d[:4]),int(d[5:7]); dd=float(d[8:].split()[0]); import datetime as dt
        mjd=dt.date(y,m,1).toordinal()-678576+dd-1
        a=l[32:44];b=l[44:56]; ra=15*(float(a[:2])+float(a[3:5])/60+float(a[6:].split()[0])/3600); sg=-1 if b[0]=='-' else 1
        de=sg*(float(b[1:3])+float(b[4:6])/60+float(b[7:].split()[0])/3600)
        return mjd,np.radians(ra),np.radians(de),l[77:80],l[65:70].strip(),l[70]
    except Exception: return None
