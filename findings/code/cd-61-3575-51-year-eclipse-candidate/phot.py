import sys;sys.path.insert(0,'code')
import numpy as np,pandas as pd,glob,os
from astropy.io import fits;from astropy.wcs import WCS;import warnings;warnings.filterwarnings('ignore')
C=[]
for p in glob.glob('work/nb/mb441_*.pkl'):
    x,_,d=pd.read_pickle(p);C.append((x['ref_number'],float(x['ra_deg']),float(x['dec_deg']),float(x['stdmag']),float(x['color'])))
T=(191.067241,-61.93922)
def ap(im,x,y,r):
    x,y=float(x),float(y)
    n=int(np.ceil(r*5));xi,yi=int(round(x)),int(round(y))
    if xi-n<0 or yi-n<0 or xi+n+1>im.shape[1] or yi+n+1>im.shape[0]:return np.nan,(x,y)
    s=im[yi-n:yi+n+1,xi-n:xi+n+1].astype(float);Y,X=np.mgrid[-n:n+1,-n:n+1];
    b=np.median(s)
    for _ in range(3): # recentre
        cx,cy=x-xi,y-yi;w=(np.hypot(X-cx,Y-cy)<r)*np.clip(s-b,0,None)
        if w.sum()<=0:break
        x,y=xi+(w*X).sum()/w.sum(),yi+(w*Y).sum()/w.sum()
    R=np.hypot(X-(x-xi),Y-(y-yi));a=(R>2.5*r)&(R<5*r);b=np.median(s[a]);return (s[R<r]-b).sum(),(x,y)
R=[]
for p in sorted(glob.glob('work/cu/*.fits')):
    h=fits.open(p)[0];im=h.data.astype(float);w=WCS(h.header);sc=abs(np.linalg.det(w.pixel_scale_matrix))**.5*3600
    if np.median(im)>im.mean()*1.0 and (np.percentile(im,.1)-np.median(im))*-1>(np.percentile(im,99.9)-np.median(im)): im=-im
    r=max(8/ sc,3) if sc<4 else 3
    f0,_=ap(im,*w.all_world2pix(*T,0),r);F=[(m,ap(im,*w.all_world2pix(a,b,0),r)[0]) for _,a,b,m,c in C]
    F=np.array([(m,-2.5*np.log10(f)) for m,f in F if f>0]);m0=-2.5*np.log10(f0)
    o=np.argsort(F[:,1]);# calibrate: robust line instrumental->catalogue
    A=np.c_[F[:,1],np.ones(len(F))];q=np.ones(len(F),bool)
    for _ in range(5):
        c,*_x=np.linalg.lstsq(A[q],F[q,0],rcond=None);e=F[:,0]-A@c;s=1.48*np.median(abs(e[q]));q=abs(e)<3*max(s,.05)
    R.append((os.path.basename(p)[:-5],round(sc,2),im.shape[0],len(F),q.sum(),round(c[0],2),round(s,2),round(c[0]*m0+c[1],2)))
r=pd.DataFrame(R,columns='plate scale npx ncomp used slope rms mag'.split());print(r.to_string());r['tag']=r.plate.str.split('_').str[0];print(r.groupby('tag').mag.agg(['median','std','size']));r.to_csv('work/phot441.csv',index=False)
