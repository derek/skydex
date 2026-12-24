# Moving-light fit on time-resolved unWISE pictures. Everything that stays still is removed first
# (mean picture per scan direction), so only a light that really moves can score.
import numpy as np, wv
from astropy.wcs import WCS
from scipy.optimize import minimize
def cube(ra,dec,band=2,size=66,lo=-60,hi=600):
    m=wv.meta(ra,dec,size=size,band=band,window=0,lo=lo,hi=hi)
    f=wv.frames(m); ny=f.shape[1]; sat=f>=254
    d=lo+f/255*(hi-lo)
    w=WCS(naxis=2); w.wcs.ctype=['RA---TAN','DEC--TAN']; w.wcs.crval=[m['CRVAL1'],m['CRVAL2']]; w.wcs.crpix=[m['CRPIX1'],m['CRPIX2']]; w.wcs.cdelt=[-2.75/3600,2.75/3600]
    t=np.array([np.mean(x) for x in m['mjds']]); s=np.array([x[0] for x in m['scandirs']])
    return dict(d=d[:,::-1],sat=sat[:,::-1],t=t,s=s,w=w,ny=ny)
def fit(c,ra,dec,pmra,pmdec,mjd=57170.,sig=1.05,half=9,free=True):
    d=c['d'];t=(c['t']-mjd)/365.25; x0,y0=[float(v) for v in c['w'].wcs_world2pix(ra,dec,0)]
    Y,X=np.mgrid[:d.shape[1],:d.shape[2]]
    tm=(c['t'].min()+c['t'].max())/2; r=np.hypot(X-x0,Y-y0)<half; bad=c['sat'].any(0)
    r&=~bad; D=d[:,r];xx=X[r];yy=Y[r]
    D=D-np.median(D,axis=1)[:,None]
    def proj(M):
        M=M.copy()
        for k in (0,1):
            g=c['s']==k
            if g.any(): M[g]-=M[g].mean(0)
        return M
    R=proj(D); s=1.4826*np.median(np.abs(R))*np.sqrt(len(t)/(len(t)-2))
    def model(p):
        px=x0+p[0]-p[2]*t/2.75; py=y0+p[1]+p[3]*t/2.75
        return proj(np.exp(-((xx[None]-px[:,None])**2+(yy[None]-py[:,None])**2)/2/sig**2)/2/np.pi/sig**2)
    def sn(p):
        M=model(p); q=(M*M).sum()
        return ((R*M).sum()/np.sqrt(q)/s, (R*M).sum()/q) if q>1e-6 else (0,0)
    p0=np.array([0,0,pmra,pmdec]); best=p0; b0=sn(p0)
    if free:
        def cost(p):
            pen=max(0,np.hypot(p[0],p[1])-1.5)*20+max(0,np.hypot(p[2]-pmra,p[3]-pmdec)-max(.3,.5*np.hypot(pmra,pmdec)))*50
            return -sn(p)[0]+pen
        o=minimize(cost,p0,method='Nelder-Mead',options=dict(initial_simplex=p0+np.vstack([np.zeros(4),np.diag([.4,.4,.1,.1])]),maxiter=400,xatol=.005,fatol=.01)); best=o.x
    b=sn(best); M=model(best); 
    # share of picture-to-picture change left over
    chi=((R-b[1]*M)**2).sum()/s**2/R.size
    return dict(sn_cat=b0[0],sn_mv=b[0],f=b[1],mag=22.5-2.5*np.log10(b[1]) if b[1]>0 else 99,pmra_f=best[2],pmdec_f=best[3],dx=best[0],dy=best[1],chi=chi,sig=s,n=len(t))
def vet(ra,dec,pmra,pmdec,**k): return fit(cube(ra,dec),ra,dec,pmra,pmdec,**k)
