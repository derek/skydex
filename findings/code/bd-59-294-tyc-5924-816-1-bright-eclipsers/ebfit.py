"""Two limb-darkened spheres on a Kepler orbit, fitted to TESS eclipses. K1,K2 from Gaia DR4 speeds."""
import numpy as np,pandas as pd,pickle,glob,os,sys,warnings;warnings.filterwarnings('ignore')
from astropy.io import fits
from scipy.optimize import least_squares
from multiprocessing import Pool
NR=40;MU=np.sqrt(1-((np.arange(NR)+.5)/NR)**2);RR=(np.arange(NR)+.5)/NR;WW=RR*2/NR
def lost(d,k,u):
    """fraction of light lost by a unit disc when a disc of radius k sits at distance d (unit radii)"""
    I=1-u[0]*(1-MU)-u[1]*(1-MU)**2;norm=(I*WW).sum();out=np.zeros(len(d));m=d<1+k
    if not m.any():return out
    D=d[m][:,None];r=RR[None]
    c=(D**2+r**2-k*k)/(2*D*r+1e-12);a=np.arccos(np.clip(c,-1,1))/np.pi
    out[m]=(a*I*WW).sum(1)/norm;return out
def kep(M,e):
    E=M+e*np.sin(M)
    for _ in range(12):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E
def model(t,p,u):
    P,T0,rs,k,ci,J,ec,es,l3=p
    e=min(np.hypot(ec,es),.95);w=np.arctan2(es,ec);f0=np.pi/2-w
    E0=2*np.arctan2(np.sqrt(1-e)*np.sin(f0/2),np.sqrt(1+e)*np.cos(f0/2));M0=E0-e*np.sin(E0)
    M=np.mod(2*np.pi*(t-T0)/P+M0+np.pi,2*np.pi)-np.pi;E=kep(M,e)
    f=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));r=1-e*np.cos(E)
    si=np.sqrt(1-ci*ci);s=np.sin(f+w);d=r*np.sqrt(np.clip(1-(s*si)**2,0,1))
    r1=rs/(1+k);r2=rs-r1;L2=J*k*k;L=1+L2;F=np.ones(len(t));a=s>0
    F[a]-=lost(d[a]/r1,k,u)/L;F[~a]-=lost(d[~a]/r2,1/k,u)*L2/L
    return 1-(1-F)*(1-l3)
def read(f):
    h=fits.open(f);d=h[1].data;n=h[1].columns.names
    if 'PDCSAP_FLUX' in n:y,q,src=d['PDCSAP_FLUX'],d['QUALITY']==0,'T'
    else:y,q,src=d['SAP_FLUX'],(d['QUALITY']&4095)==0,'Q'
    t=np.array(d['TIME'],float);y=np.array(y,float);ok=np.isfinite(t)&np.isfinite(y)&np.array(q);t,y=t[ok],y[ok]
    dt=np.median(np.diff(t));nb=max(1,int(round(10/1440/dt)))
    if nb>1:
        b=np.floor(t/(nb*dt)).astype(int);un,i=np.unique(b,return_inverse=True);c=np.bincount(i);t=np.bincount(i,t)/c;y=np.bincount(i,y)/c
    return t,y/np.median(y),src,max(dt,nb*dt)
def ldc(col):  # rough TESS-band quadratic coefficients against colour (Claret 2017 trend)
    return (float(np.interp(col,[0,.4,.7,1,1.4,2],[.15,.20,.26,.33,.40,.42])),float(np.interp(col,[0,.4,.7,1,1.4,2],[.25,.30,.28,.25,.20,.20])))
def segs(tic,P,T1,T2,hw1,hw2,skip=()):
    S=[]
    for f in sorted(glob.glob(f'lc/{tic}_*.fits')):
        sec=int(f.split('_')[-1][:-5])
        if sec in skip:continue
        try:t,y,src,ex=read(f)
        except Exception:continue
        if len(t)<50:continue
        for T,hw in ((T1,hw1),(T2,hw2)):
            for n in range(int((t[0]-T)/P)-1,int((t[-1]-T)/P)+2):
                c=T+n*P;k=abs(t-c)<hw*2.2
                inn=abs(t-c)<hw;lo=(t-c<-hw)&k;hi=(t-c>hw)&k
                if inn.sum()<max(3,.75*2*hw/ex) or lo.sum()<3 or hi.sum()<3:continue
                tt,yy=t[k],y[k];o=abs(tt-c)>hw;q=np.polyfit(tt[o]-c,yy[o],1)
                yy=yy/np.polyval(q,tt-c);sg=1.48*np.median(abs(yy[o]-np.median(yy[o])))+2e-4
                S.append(dict(t=tt,y=yy,s=sg,c=c,ex=ex,sec=sec,src=src,which=1 if T==T1 else 2))
    return S
def smear(t,p,u,ex):
    if ex<.012:return model(t,p,u)
    return sum(model(t+x*ex,p,u) for x in (-.333,0,.333))/3
def fit(tic,P,T1,T2,hw1,hw2,ec,es,see,u,l3=0.,k0=1.,free_l3=False,es_prior=True,skip=(),nboot=0,seed=0,kprior=None):
    S=segs(tic,P,T1,T2,hw1,hw2,skip);
    if not S:return None
    d1=np.median([1-np.min(s['y']) for s in S if s['which']==1] or [.1]);d2=np.median([1-np.min(s['y']) for s in S if s['which']==2] or [d1])
    N=len(S)
    def res(q,S=S,full=False):
        P_,T0,rs,k,ci,J,ecw,esw=q[:8];l=q[8] if free_l3 else l3;o=[]
        for s in S:
            m=smear(s['t'],(P_,T0,rs,k,ci,J,ecw,esw,l),u,s['ex']);r_=(s['y']-m)
            w=1/s['s']**2;r_=r_-r_.mean();se=np.hypot(s['s'],.0015);o.append(r_/se)
        if full:return o
        pr=[(esw-es)/see] if es_prior else []
        if kprior:pr.append((k-kprior[0])/kprior[1])
        return np.r_[np.concatenate(o),np.array(pr)]
    best=None
    rs0=np.clip(np.pi*hw1*.8/P,.01,.5)
    for k in (k0,.8*k0,1.25*k0):
        for b in (.2,.7):
            x0=[P,T1,rs0,k,b*rs0,np.clip(d2/d1,.05,2),ec,es]+([.03] if free_l3 else [])
            lo=[P*(1-3e-4),T1-.3,.003,.25,0,.01,-.95,-.95]+([0.] if free_l3 else []);hi=[P*(1+3e-4),T1+.3,.7,4,.6,5,.95,.95]+([.7] if free_l3 else [])
            x0=np.clip(x0,np.array(lo)+1e-6,np.array(hi)-1e-6)
            try:r=least_squares(res,x0,bounds=(lo,hi),x_scale=[1e-5*P,.003,.01,.1,.02,.1,.01,.03]+([.03] if free_l3 else []),loss='soft_l1',max_nfev=60)
            except Exception as ex:continue
            if best is None or r.cost<best.cost:best=r
    if best is None:return None
    n=sum(len(s['t']) for s in S);chi=2*best.cost/n
    boot=[]
    rng=np.random.default_rng(seed)
    for _ in range(nboot):
        i=rng.integers(0,N,N);x=best.x*(1)
        try:r=least_squares(lambda q:res(q,[S[j] for j in i]),x,bounds=(lo,hi),x_scale=[1e-5*P,.003,.01,.1,.02,.1,.01,.03]+([.03] if free_l3 else []),loss='soft_l1',max_nfev=25);boot.append(r.x)
        except Exception:pass
    return dict(x=best.x,chi=chi,n=n,S=S,N1=sum(s['which']==1 for s in S),N2=sum(s['which']==2 for s in S),boot=np.array(boot),d1=d1,d2=d2)
def phys(x,P,e,K1,K2):
    si=np.sqrt(1-x[4]**2);M1=1.036149e-7*(1-e*e)**1.5*(K1+K2)**2*K2*P/si**3;M2=M1*K1/K2
    a=.0197657*np.sqrt(1-e*e)*(K1+K2)*P/si;r1=x[2]/(1+x[3]);return M1,M2,a*r1,a*(x[2]-r1),a
