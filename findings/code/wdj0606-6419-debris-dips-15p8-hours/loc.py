
import numpy as np,pickle,glob,warnings
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import median_filter as mf
from concurrent.futures import ProcessPoolExecutor
warnings.filterwarnings('ignore')
RA,DE=91.603884,-64.323731; f=1.518
M2={m[0]:m for m in pickle.load(open('ffi2.pkl','rb'))}
gr=np.arange(-45,45.1,3.)
def go(s):
    h=fits.open(f'data/tc/s{s}.fits'); T=h[1].data; q=(T['QUALITY']==0)&np.isfinite(T['TIME'])&np.isfinite(T['FLUX']).all((1,2)); t=T['TIME'][q]; F=T['FLUX'][q].astype(float)
    b=np.floor((t-t[0])*24).astype(int); u=np.unique(b); tt=np.array([t[b==k].mean() for k in u]); G=np.array([F[b==k].mean(0) for k in u])
    bg=np.median(G.reshape(len(G),-1),1); ok=bg<np.median(bg)+3*1.48*np.median(abs(bg-np.median(bg)))+2; tt,G,bg=tt[ok],G[ok],bg[ok]
    G=G-np.percentile(G.reshape(len(G),-1),25,axis=1)[:,None,None]; G=G-mf(G,(49,1,1),mode='nearest'); sd=1.48*np.median(abs(G),0)+1e-6; G=np.clip(G,-4*sd,4*sd)
    w=WCS(h[2].header); x0,y0=map(float,w.all_world2pix(RA,DE,0)); yy,xx=np.mgrid[:13,:13]; r=np.hypot(xx-x0,yy-y0)
    # split half: phase template from even-time half applied to odd half and vice versa is overkill; use complex amplitude maps
    A=np.stack([np.sin(2*np.pi*f*(tt-tt[0])),np.cos(2*np.pi*f*(tt-tt[0])),np.ones_like(tt)],-1); co=np.linalg.lstsq(A,G.reshape(len(G),-1),rcond=None)[0][:2].reshape(2,13,13)
    e=sd*np.sqrt(2/len(tt)); use=r<4.5; C=np.zeros((len(gr),len(gr)))
    for i,dy in enumerate(gr):
        for j,dx in enumerate(gr):
            X,Y=w.all_world2pix(RA+dx/3600/np.cos(np.radians(DE)),DE+dy/3600,0); p=np.exp(-((xx-X)**2+(yy-Y)**2)/2/.85**2)
            B=np.stack([p/e,1/e],-1)[use]; 
            for k in (0,1):
                v=(co[k]/e)[use]; s2=np.linalg.lstsq(B,v,rcond=None); C[i,j]+=s2[1][0] if len(s2[1]) else 0
    sc=C.min()/(2*(use.sum()-4)); return s,C,sc
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex: pickle.dump((gr,list(ex.map(go,list(M2)))),open('loc.pkl','wb'))
