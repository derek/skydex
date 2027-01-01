"""Fit a free (any-shape) orbit to each object in sightings.csv and test it. Run: python fit_orbits.py sightings.csv orbits.csv
Needs numpy, pandas, numba, scipy, astropy. Forces: Sun and the four giant planets; light time and the observatory's place included."""
import numpy as np, numba as nb
from astropy.time import Time
from astropy.coordinates import get_body_barycentric, EarthLocation
from astropy.utils import iers
import astropy.units as u, warnings, os
iers.conf.auto_download=False; warnings.filterwarnings('ignore')
GM=0.00029591220828559; MU=np.array([1+6e-6,1/1047.3486,1/3497.898,1/22902.98,1/19412.24])*GM
CL=173.144632674; AS=180/np.pi*3600
G0=47000.; H=10.; NG=2930  # grid nodes G0+H*k/2
_t=Time(G0+H/2*np.arange(NG),format='mjd',scale='tdb')
PL=np.stack([get_body_barycentric(b,_t,ephemeris='builtin').xyz.to_value('au').T for b in ('sun','jupiter','saturn','uranus','neptune')],1).copy()
OC={'X05':(289.25058,0.864981,-0.500958)}   # Rubin Observatory, Minor Planet Center list of codes
def obspos(mjd,codes):
    mjd=np.atleast_1d(np.asarray(mjd,float)); T=Time(mjd,format='mjd',scale='utc'); E=get_body_barycentric('earth',T,ephemeris='builtin').xyz.to_value('au').T.copy()
    lo,rc,rs=OC['X05']; R=6378.137; L=EarthLocation.from_geocentric(R*rc*np.cos(np.radians(lo)),R*rc*np.sin(np.radians(lo)),R*rs,unit=u.km)
    return E+L.get_gcrs_posvel(T)[0].xyz.to_value('au').T.reshape(-1,3),T.tdb.mjd
@nb.njit(fastmath=True)
def acc(x,y,z,P,o):
    ax=ay=az=0.
    for j in range(5):
        dx=x-P[j,0];dy=y-P[j,1];dz=z-P[j,2]; r2=dx*dx+dy*dy+dz*dz; f=-MU[j]/(r2*np.sqrt(r2)); ax+=f*dx;ay+=f*dy;az+=f*dz
    o[0]=ax;o[1]=ay;o[2]=az
@nb.njit(fastmath=True)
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
@nb.njit(fastmath=True)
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
@nb.njit(fastmath=True)
def st(p,B):
    z=1/p[2]; y=np.empty(6)
    for j in range(3):
        y[j]=(p[0]*B[0,j]+p[1]*B[1,j]+B[2,j])*z; y[j+3]=(p[3]*B[0,j]+p[4]*B[1,j]+p[5]*B[2,j])*z
    return y
STEP=np.array([1e-6,1e-6,1e-5,1e-8,1e-8,1e-8])
@nb.njit(fastmath=True)
def resid(p,B,k0,t,X,ra,de,w,PL,pr,R):
    n=len(t); o=np.empty((n,3)); skyn(st(p,B),k0,t,X,PL,o); c=0.
    for i in range(n):
        d=(o[i,0]-ra[i]+np.pi)%(2*np.pi)-np.pi; R[i]=d*np.cos(de[i])*w[i]; R[n+i]=(o[i,1]-de[i])*w[i]
    R[2*n]=pr*p[5]/(0.5*np.sqrt(2*GM*p[2]**3))
    for i in range(2*n+1): c+=R[i]*R[i]
    return c
@nb.njit(fastmath=True)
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
def lsq(t,X,ra,de,sig,x0=None,t0=None,pr=1.,nit=25,stop=1e99,B=None,dists=(8,15,30,42,60)):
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
import pandas as pd
from astropy.coordinates import get_body_barycentric_posvel
from scipy.integrate import solve_ivp
ob=np.radians(23.43929); ROT=np.array([[1,0,0],[0,np.cos(ob),np.sin(ob)],[0,-np.sin(ob),np.cos(ob)]])
SIG=.15   # arcsec, assumed error of one Rubin position
def load(rows):
    rows=sorted(rows); m=np.array([r[0] for r in rows]); ra=np.array([r[1] for r in rows]); de=np.array([r[2] for r in rows]); mg=np.array([float(r[4] or 'nan') for r in rows])
    X,t=obspos(m,['X05']*len(m)); return dict(m=m,t=t,X=X,ra=ra,de=de,mag=mg,band=np.array([r[5] for r in rows]),night=np.floor(m-.67).astype(int))
def fit(a,j=slice(None),f0=None):
    s=np.full(len(a['m'][j]),SIG); f=f0 or lsq(a['t'][j],a['X'][j],a['ra'][j],a['de'][j],s)
    return lsq(a['t'][j],a['X'][j],a['ra'][j],a['de'][j],s,x0=f[0],B=f[3],t0=G0+H*f[4],pr=0.,nit=80)
def cov(f): N=f[2]; s=np.sqrt(np.diag(N)); return np.linalg.inv(N/s[:,None]/s)/s[:,None]/s
def elem(p,f):
    """heliocentric ecliptic elements at the fit's epoch"""
    t0=G0+H*f[4]; mu=GM; y=st(p,f[3]); S=get_body_barycentric_posvel('sun',Time(t0,format='mjd',scale='tdb')); r=ROT@(y[:3]-S[0].xyz.to_value('au')); v=ROT@(y[3:]-S[1].xyz.to_value('au/d'))
    h=np.cross(r,v); hn=np.linalg.norm(h); rn=np.linalg.norm(r); ev=np.cross(v,h)/mu-r/rn; e=np.linalg.norm(ev); q=h@h/mu/(1+e); n=np.array([-h[1],h[0],0]); nu=np.arctan2(np.cross(ev,r)@h/hn,ev@r)
    if e<1: E=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(nu/2)); dt=(E-e*np.sin(E))*np.sqrt((q/(1-e))**3/mu)
    else: F=2*np.arctanh(np.sqrt((e-1)/(e+1))*np.tan(nu/2)); dt=(e*np.sinh(F)-F)*np.sqrt((q/(e-1))**3/mu)
    return dict(q=q,e=e,i=np.degrees(np.arccos(h[2]/hn)),node=np.degrees(np.arctan2(n[1],n[0]))%360,peri=np.degrees(np.arctan2(np.cross(n,ev)@h/hn,n@ev))%360,tp=t0-dt,r=rn,epoch=t0)
def draws(f,n=300,seed=1): return np.random.default_rng(seed).multivariate_normal(f[0],cov(f),n)
def pred(f,m,code='X05'):
    m=np.atleast_1d(m); X,t=obspos(m,[code]*len(m)); o,J=jac(f,t,X); S=np.einsum('kab,bc,kdc->kad',J,cov(f),J); return np.degrees(o[:,0])%360,np.degrees(o[:,1]),o[:,2],np.sqrt(np.linalg.eigvalsh(S)[:,-1])
def orig(f,n=12,seed=3):
    """barycentric 1/a (1e-6 / au) 330 years before the fit, beyond the planets, and its error"""
    t0=G0+H*f[4]; P=[get_body_barycentric_posvel(b,Time(t0,format='mjd',scale='tdb'),ephemeris='builtin') for b in ('sun','jupiter','saturn','uranus','neptune')]
    X=np.array([p[0].xyz.to_value('au') for p in P]); V=np.array([p[1].xyz.to_value('au/d') for p in P]); mu=MU; y=np.array([st(p,f[3]) for p in np.vstack([f[0],draws(f,n,seed)])]); k=len(y)
    def rhs(t,s):
        q=s.reshape(2,5+k,3); d=q[0][None,:5]-q[0][:,None]; r=np.sqrt((d**2).sum(2)); r[r==0]=1e30; return np.r_[q[1].ravel(),(d/r[...,None]**3*mu[None,:,None]).sum(1).ravel()]
    S=solve_ivp(rhs,(0,-365.25*330),np.r_[np.vstack([X,y[:,:3]]).ravel(),np.vstack([V,y[:,3:]]).ravel()],method='DOP853',rtol=1e-10,atol=1e-13).y[:,-1].reshape(2,5+k,3)
    c=(S[:,:5]*mu[:,None]).sum(1)/mu.sum(); r=S[0,5:]-c[0]; v=S[1,5:]-c[1]; w=(2/np.linalg.norm(r,axis=1)-(v**2).sum(1)/mu.sum())*1e6; return w[0],w[1:].std()
def holdout(a,f,frac=.75):
    """fit the first nights only, forecast the later ones: largest miss and 1-sigma forecast error (arcsec)"""
    j=a['m']<=a['m'].min()+frac*np.ptp(a['m']); h=~j; g=fit(a,j,f0=(f[0],0,0,f[3],f[4])); o=sky(g,a['t'][h],a['X'][h]); d=np.hypot(((o[:,0]-a['ra'][h]+np.pi)%(2*np.pi)-np.pi)*np.cos(a['de'][h]),o[:,1]-a['de'][h])*206265
    return dict(fitted=int(j.sum()),held=int(h.sum()),miss=d.max(),err=pred(g,a['m'][h])[3].max(),e_early=elem(g[0],g)['e'])

if __name__=='__main__':
    import sys
    S=pd.read_csv(sys.argv[1]); out=[]
    for z,g in S.groupby('object'):
        a=load([(r.mjd_utc,np.radians(r.ra_deg),np.radians(r.dec_deg),'X05',r.mag,r.band) for r in g.itertuples()])
        f=min((fit(a,f0=lsq(a['t'],a['X'],a['ra'],a['de'],np.full(len(a['m']),SIG),dists=(d,))) for d in (2,4,9,22)),key=lambda f:f[1])
        E=elem(f[0],f); D=pd.DataFrame([elem(p,f) for p in draws(f)]); w,ws=orig(f); h=holdout(a,f); o=sky(f,a['t'],a['X'])
        rms=np.sqrt(((((o[:,0]-a['ra']+np.pi)%(2*np.pi)-np.pi)*np.cos(a['de']))**2+(o[:,1]-a['de'])**2).mean())*206265; p=pred(f,61406.0)
        out.append(dict(object=z,path='comet-like' if E['e']>.9 else 'asteroid-like',sightings=len(g),nights=len(set(a['night'])),first=Time(a['m'][0],format='mjd').iso[:10],last=Time(a['m'][-1],format='mjd').iso[:10],mag=round(np.nanmedian(a['mag']),2),sun_au=round(E['r'],3),q_au=round(E['q'],4),q_err=round(D.q.std(),4),e=round(E['e'],5),e_err=round(D.e.std(),5),i_deg=round(E['i'],4),node_deg=round(E['node'],4),peri_deg=round(E['peri'],4),perihelion=Time(E['tp'],format='mjd').iso[:10],perihelion_err_d=round(D.tp.std(),2),epoch_mjd_tdb=E['epoch'],rms_arcsec=round(rms,3),original_inv_a_1e6=round(w),original_err=round(ws),sightings_fitted_early=h['fitted'],held_back=h['held'],largest_miss_arcsec=round(h['miss'],2),expected_err_arcsec=round(h['err'],2),e_from_early=round(h['e_early'],4),ra_2027jan1=round(p[0][0],4),dec_2027jan1=round(p[1][0],4),place_err_arcsec=round(p[3][0],1)))
    T=pd.DataFrame(out); T.to_csv(sys.argv[2],index=False); print(T.to_string())
