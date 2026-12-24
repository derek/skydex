"""Brightness of a star in one image, measured against reference stars in the same image (used for VISTA Ks and ZTF)."""
import numpy as np
def apf(im,x,y,r,ra_=(2.2,3.6)):
    n=int(r*ra_[1])+3; xi,yi=int(x),int(y); s=im[max(0,yi-n):yi+n+1,max(0,xi-n):xi+n+1]; Y_,X_=np.mgrid[max(0,yi-n):max(0,yi-n)+s.shape[0],max(0,xi-n):max(0,xi-n)+s.shape[1]]
    d=np.hypot(X_-x,Y_-y); q=(d>r*ra_[0])&(d<r*ra_[1])&np.isfinite(s); 
    if q.sum()<8: return np.nan
    b=np.median(s[q]); return (np.clip(r+.5-d,0,1)*(np.nan_to_num(s)-b)).sum()

def force(im,w,cat,band,lo,hi,r_as,ra=111.540166,de=-19.045807,iso=4):
    ps=np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3600; r=r_as/ps; c=cat[(cat[band]>lo)&(cat[band]<hi)]
    cr,cd=c.RAJ2000.values,c.DEJ2000.values; AR,AD=cat.RAJ2000.values,cat.DEJ2000.values
    k=[np.sum(np.hypot((AR-a)*np.cos(np.radians(d)),AD-d)*3600<iso)==1 for a,d in zip(cr,cd)]; c=c[np.array(k,bool)]
    X_,Y_=w.all_world2pix(c.RAJ2000.values,c.DEJ2000.values,0); z=[]
    for x,y,m in zip(X_,Y_,c[band]):
        if 6*r<x<im.shape[1]-6*r and 6*r<y<im.shape[0]-6*r:
            f=apf(im,x,y,r)
            if f>0: z.append(m+2.5*np.log10(f))
    z=np.array(z)
    if len(z)<4: return None
    zp=np.median(z); sc=1.4826*np.median(abs(z-zp)); x,y=[float(v) for v in w.all_world2pix(ra,de,0)]; f=apf(im,x,y,r); rg=np.random.default_rng(1)
    e=np.array([apf(im,x+rg.uniform(-30,30)/ps,y+rg.uniform(-30,30)/ps,r) for _ in range(150)]); e=e[np.isfinite(e)]; sg=1.4826*np.median(abs(e-np.median(e))) if len(e)>20 else np.nan
    return dict(mag=zp-2.5*np.log10(f) if f>0 else np.nan,snr=f/sg,lim5=zp-2.5*np.log10(5*sg),scat=sc,n=len(z))
