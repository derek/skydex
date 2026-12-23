
import numpy as np, os, warnings
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
from scipy.spatial import cKDTree
warnings.filterwarnings('ignore')
class Fr:
    def __init__(s,path):
        h=fits.open(path); x=[k for k in h if k.data is not None][0]
        s.im=np.array(x.data,np.float32); s.w=WCS(x.header); s.ny,s.nx=s.im.shape
def fitall(o,F,hw=9):
    """fit each old star and its listed neighbours together, on a tilted sky; returns new/old brightness ratio"""
    ra=o.raMean.values; de=o.decMean.values; m=o.rMeanPSFMag.values; cr=o.crowded.values
    x,y=F.w.all_world2pix(ra,de,0); ins=(x>12)&(y>12)&(x<F.nx-13)&(y<F.ny-13)
    PX=np.c_[x,y]; T=cKDTree(PX); n10=np.array([len(j) for j in T.query_ball_point(PX,10)])
    iso=np.where(ins&~cr&(m>15.5)&(m<17.5)&(n10==1))[0]; iso=iso[:: max(1,len(iso)//150)]
    g=np.arange(-hw,hw+.01,.5); GY,GX=np.meshgrid(g,g,indexing='ij'); rr=np.hypot(GX,GY); st=[]
    for i in iso:
        x0,y0=int(x[i])-11,int(y[i])-11; c=F.im[max(y0,0):y0+24,max(x0,0):x0+24]
        if c.shape!=(24,24) or not np.isfinite(c).all(): continue
        p=map_coordinates(c,[GY+y[i]-y0,GX+x[i]-x0],order=3); p=p-np.median(p[rr>7]); f=p[rr<3].sum()
        if f>0: st.append(p/f)
    Pf=np.nanmedian(st,0); Pf[rr>8.5]=0
    fl=np.full(len(o),np.nan); k=7
    for i in np.where(ins&(m>14))[0]:
        x0,y0=int(round(x[i])),int(round(y[i])); yy,xx=np.mgrid[y0-k:y0+k+1,x0-k:x0+k+1]; d=F.im[y0-k:y0+k+1,x0-k:x0+k+1].astype(float)
        nb=[i]+[j for j in T.query_ball_point(PX[i],14) if j!=i]
        A=np.array([map_coordinates(Pf,[(yy-y[j]+hw)*2,(xx-x[j]+hw)*2],order=1).ravel() for j in nb]+[np.ones(d.size),(xx-x[i]).ravel(),(yy-y[i]).ravel()]).T
        w=(np.hypot(xx-x[i],yy-y[i]).ravel()<6.5)&np.isfinite(d.ravel())
        if w.sum()<100: continue
        fl[i]=np.linalg.lstsq(A[w],d.ravel()[w],rcond=None)[0][0]
    good=ins&~cr&(m>15.5)&(m<19)&(fl>0); zp=np.median(m[good]+2.5*np.log10(fl[good]))
    return fl/10**(-.4*(m-zp)),len(st)
def job(a):
    q,o,p=a; return q,os.path.basename(p),fitall(o,Fr(p))
