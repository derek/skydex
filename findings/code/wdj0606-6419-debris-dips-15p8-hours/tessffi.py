
import numpy as np,sys,glob,warnings,pickle
from astropy.io import fits
from astropy.wcs import WCS
from concurrent.futures import ProcessPoolExecutor
warnings.filterwarnings('ignore')
RA,DE=91.603884,-64.323731
def one(s,ra=RA,de=DE,d='data/tc/'):
    h=fits.open(f'{d}s{s}.fits'); T=h[1].data; t=T['TIME']; F=T['FLUX'].astype(float); q=T['QUALITY']
    ok=np.isfinite(t)&(q==0)&np.isfinite(F).all((1,2))&(np.abs(F).sum((1,2))>0); t=t[ok];F=F[ok]
    w=WCS(h[2].header); x,y=w.all_world2pix(ra,de,0); n,ny,nx=F.shape
    yy,xx=np.mgrid[:ny,:nx]; sg=.85; P=np.exp(-((xx-x)**2+(yy-y)**2)/2/sg**2); P/=P.sum()
    M=np.median(F,0); gy,gx=np.gradient(M)
    r=np.hypot(xx-x,yy-y); use=(M<np.percentile(M,97))&(r<5.5)
    A=np.stack([P,np.ones_like(M),xx-x,yy-y,M-np.median(M),gx,gy],-1)[use]
    C=np.linalg.pinv(A); R=(F-M)[:,use]; c=R@C.T
    bg=np.median(F[:,~(M>np.percentile(M,50))],1)
    res=(R-c@A.T).std(1)
    return s,t,c[:,0],bg,res,float(x),float(y)
if __name__=='__main__':
    S=sorted(int(f.split('/s')[-1][:-5]) for f in glob.glob('data/tc/s*.fits'))
    with ProcessPoolExecutor(4) as ex: out=list(ex.map(one,S))
    pickle.dump(out,open('ffi.pkl','wb'))
    for o in out: print(o[0],len(o[1]),round(o[5],2),round(o[6],2),'std',np.round(1.48*np.median(abs(o[2]-np.median(o[2]))),2),'cad',np.round(np.median(np.diff(o[1]))*1440,1))
