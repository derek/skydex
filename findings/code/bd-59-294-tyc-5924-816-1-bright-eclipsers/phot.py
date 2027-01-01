"""Own photometry from TESS full-frame cutouts: sum in an aperture on the star minus the local sky in the same frame."""
import numpy as np,glob
from astropy.io import fits
def cube(tt,sec):
    h=fits.open(glob.glob(f'tc/{tt}_{sec}/*.fits')[0]);d=h[1].data
    t=np.array(d['TIME'],float);F=np.array(d['FLUX'],float);q=np.array(d['QUALITY']);k=np.isfinite(t)&(t>0)&((q&0b1110111111)==0)&np.isfinite(F).all((1,2))&(F.sum((1,2))!=0);return t[k],F[k],q[k],h[1].header,h
def light(tt,sec,r=3.2,w=.0417):
    t,F,q,hd,h=cube(tt,sec);n=F.shape[1];b=np.floor(t/w).astype(int);u=np.unique(b);T=np.array([t[b==i].mean() for i in u]);G=np.array([np.median(F[b==i],0) for i in u])
    M=np.median(G,0);yy,xx=np.mgrid[:n,:n];c=(n-1)/2;box=(abs(yy-c)<2.6)&(abs(xx-c)<2.6);m=(M-np.percentile(M,20))*box;cy,cx=(m*yy).sum()/m.sum(),(m*xx).sum()/m.sum()
    D=np.hypot(yy-cy,xx-cx);ap=D<=r;sky=(D>r+1)&(M<np.percentile(M[D>r+1],45));bg=np.median(G[:,sky],1)
    f=G[:,ap].sum(1)-bg*ap.sum();return T,f,bg,G,ap,sky,(cx,cy),hd
