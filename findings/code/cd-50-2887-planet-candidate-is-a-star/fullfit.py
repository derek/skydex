"""CD-50 2887: joint fit of TESS eclipses and Gaia DR4 visit speeds. Two limb-darkened spheres on a Kepler orbit; exposure time and light travel time included."""
import numpy as np,os,sys,zipfile,io,pickle,warnings;warnings.filterwarnings('ignore')
from astropy.io import fits
from scipy.optimize import least_squares
H=os.environ.get('DATA_DIR','.')+'/'
NR=250;RR=(np.arange(NR)+.5)/NR;MU=np.sqrt(1-RR**2);WW=RR*2/NR
def lost(d,k,u):
    I=1-u[0]*(1-MU)-u[1]*(1-MU)**2;norm=(I*WW).sum();out=np.zeros(len(d));m=d<1+k
    if not m.any():return out
    D=d[m][:,None];r=RR[None];c=(D**2+r**2-k*k)/(2*D*r+1e-12);a=np.arccos(np.clip(c,-1,1))/np.pi
    out[m]=(a*I*WW).sum(1)/norm;return out
def orb(t,P,T0,ec,es):
    e=min(np.hypot(ec,es),.95);w=np.arctan2(es,ec);f0=np.pi/2-w;E0=2*np.arctan2(np.sqrt(1-e)*np.sin(f0/2),np.sqrt(1+e)*np.cos(f0/2));M0=E0-e*np.sin(E0)
    M=np.mod(2*np.pi*(t-T0)/P+M0+np.pi,2*np.pi)-np.pi;E=M+e*np.sin(M)
    for _ in range(8):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)),1-e*np.cos(E),e,w
LT=.00215 # light travel: star 2's eclipse arrives later (d)
def light(t,p,u1,u2=(.3,.3)):
    P,T0,rs,k,ci,J,ec,es=p;f,r,e,w=orb(t,P,T0,ec,es);s=np.sin(f+w);b=s<0
    if b.any(): f2,r2_,_,_=orb(t[b]-LT,P,T0,ec,es);f[b]=f2;r[b]=r2_;s=np.sin(f+w)
    d=r*np.sqrt(np.clip(1-s*s*(1-ci*ci),0,1));r1=rs/(1+k);r2=rs-r1;L2=J*k*k;L=1+L2;F=np.ones(len(t))
    F[~b]-=lost(d[~b]/r1,k,u1)/L;F[b]-=lost(d[b]/r2,1/k,u2)*L2/L;return F
def rv(t,P,T0,ec,es,K,g): f,r,e,w=orb(t,P,T0,ec,es);return g+K*(np.cos(f+w)+e*np.cos(w))
TA,TB,P0=2973.150,2995.921,51.7483
def spoc(fn):
    with fits.open(H+fn) as h:
        d=h[1].data;t=np.array(d['TIME'],float);f=np.array(d['PDCSAP_FLUX'],float);ok=np.isfinite(t+f)&(d['QUALITY']==0);t,f=t[ok],f[ok]/np.median(f[ok]);g=f>.9;return t[g],f[g]
def own(s,r=3.):
    z=zipfile.ZipFile(f'{H}cut_{s}.zip');n=z.namelist()[0]
    with fits.open(io.BytesIO(z.read(n))) as h:
        d=h[1].data;t=np.array(d['TIME'],float);c=np.array(d['FLUX'],float);q=np.array(d['QUALITY'])
        from astropy.wcs import WCS
        x,y=WCS(h[2].header).all_world2pix(114.467115,-50.630313,0)
    yy,xx=np.mgrid[:15,:15];ap=np.hypot(xx-x,yy-y)<=r;far=np.hypot(xx-x,yy-y)>5;med=np.nanmedian(c[:,:,:],0);dark=far&(med<np.nanpercentile(med[far],25))
    bg=np.nanmedian(c[:,dark],1);f=np.nansum(c[:,ap],1)-bg*ap.sum();ok=(q==0)&np.isfinite(t)&(f>0);return t[ok],f[ok]/np.median(f[ok]),c[ok],ap,bg[ok]
def build():
    S=[]
    for s,fn,ex in((7,'ts_7.fits',1800),(8,'ts_8.fits',1800),(9,'s0009.fits',120),(34,'s0034.fits',120),(61,'s0061.fits',120),(62,'s0062.fits',120),(87,None,200),(88,None,200),(89,None,200)):
        t,f=spoc(fn) if fn else own(s)[:2]
        for T,wh in((TA,1),(TB,2)):
            c=T+P0*np.round((np.median(t)-T)/P0);k=abs(t-c)<.7
            if ((abs(t-c)<.1).sum())<4: continue
            tt,ff=t[k],f[k];bw=1/144. if ex<1000 else None
            if bw:
                b=np.floor(tt/bw).astype(int);u,i,n=np.unique(b,return_inverse=True,return_counts=True);tt=np.bincount(i,tt)/n;ff=np.bincount(i,ff)/n;g=n>.6*np.median(n);tt,ff=tt[g],ff[g]
            o=abs(tt-c)>.13;p=np.polyfit(tt[o]-c,ff[o],2);r=ff[o]/np.polyval(p,tt[o]-c)-1;sg=1.4826*np.median(abs(r-np.median(r)));g=~((abs(ff/np.polyval(p,tt-c)-1)>5*sg)&(abs(tt-c)>.13));S.append(dict(sec=s,wh=wh,c=c,t=tt[g],y=ff[g],ex=(600 if bw else 1800)/86400,sg=sg,own=fn is None))
    return S
z=zipfile.ZipFile(H+'EPOCH_PARAMETERS_RVS_SINGLE.bin')
with fits.open(io.BytesIO(z.read(z.namelist()[0]))) as h: d=h[1].data;tv=np.array(d['obs_time_rv'],float)-1802.5;vv=np.array(d['radial_velocity'],float);ev=np.hypot(np.array(d['radial_velocity_error'],float),.3)
def model(s,p,u1,dil):
    n=5 if s['ex']>.01 else 3;o=(np.arange(n)-(n-1)/2)/n*s['ex'];m=np.mean([light(s['t']+x,p,u1) for x in o],0);return 1-(1-m)*(1-dil)
# q: P,T0,rs,k,ci,J,ec,es,K,g,u1a,u1b,dil_own
PR={10:(.42,.06),11:(.18,.08),12:(.06,.05)}
def res(q,S,parts=False):
    o=[]
    for s in S:
        m=model(s,q[:8],q[10:12],q[12] if s['own'] else 0);x=(s['t']-s['c'])/.7;V=np.vander(x,3)*m[:,None];c=np.linalg.lstsq(V,s['y'],rcond=None)[0];s['n']=s['y']/(np.vander(x,3)@c);s['m']=m;o.append((s['y']-V@c)/s['sg'])
    o.append((rv(tv,q[0],q[1],q[6],q[7],q[8],q[9])-vv)/ev);o.append(np.array([(q[i]-a)/b for i,(a,b) in PR.items()]))
    return o if parts else np.concatenate(o)
LO=np.r_[51.6,2973.1,.005,.08,0,.005,-.6,-.6,4,60,0,-.2,-.1];HI=np.r_[51.9,2973.2,.05,.4,.05,1,.6,.6,10,100,.9,.7,.5]
XS=np.r_[1e-4,1e-3,1e-3,.01,.003,.02,.005,.02,.2,.2,.05,.05,.03]
def fit(S,x,n=60): return least_squares(res,x,args=(S,),bounds=(LO,HI),x_scale=XS,loss='soft_l1',max_nfev=n)
