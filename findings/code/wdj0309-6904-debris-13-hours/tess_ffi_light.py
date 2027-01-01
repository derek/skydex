# light of one (faint) star from the TESS full-frame cubes on AWS, by byte ranges
import sys; sys.path.insert(0,'./')
import numpy as np,pickle,io,struct,warnings; warnings.filterwarnings('ignore')
from cubewcs import rng,B,D
from astropy.io import fits; from astropy.wcs import WCS
from concurrent.futures import ThreadPoolExecutor
C={k:v for k,v in pickle.load(open(D+'cubes.pkl','rb')).items() if v}
SZ={'D':8,'J':4,'E':4,'L':1,'K':8,'I':2}
def parse(d):
    h=fits.Header(); o=0; 
    for n,f in d['cols']:
        t=f[-1]; m=int(f[:-1] or 1)
        if t=='A': v=d['row'][o:o+m].split(b'\0')[0].decode('ascii','replace').strip(); o+=m
        else:
            s=SZ[t]*m; v=np.frombuffer(d['row'][o:o+s],{'D':'>f8','J':'>i4','E':'>f4','L':'S1','K':'>i8','I':'>i2'}[t])[0]; o+=s
        if n in('CTYPE1','CTYPE2','CRVAL1','CRVAL2','CRPIX1','CRPIX2','CD1_1','CD1_2','CD2_1','CD2_2','CUNIT1','CUNIT2','RADESYS','EQUINOX','LONPOLE','LATPOLE') or (n[:2] in('A_','B_','AP','BP') and n.split('_')[-1].isdigit()) or n in('A_ORDER','B_ORDER','AP_ORDER','BP_ORDER'):
            if t!='A' and not np.isfinite(float(v)): continue
            h[n]=v if t=='A' else (int(v) if t=='J' else float(v))
    h['NAXIS']=2;h['NAXIS1']=2136;h['NAXIS2']=2078; return WCS(h)
WC={k:parse(v) for k,v in C.items() if v['row']}
_c={k:w.wcs_pix2world([[1068,1039]],0)[0] for k,w in WC.items()}
K=list(_c); V=np.radians(np.array([_c[k] for k in K])); V=np.c_[np.cos(V[:,1])*np.cos(V[:,0]),np.cos(V[:,1])*np.sin(V[:,0]),np.sin(V[:,1])]
def where(ra,de):
    r,d=np.radians([ra,de]); c=V@[np.cos(d)*np.cos(r),np.cos(d)*np.sin(r),np.sin(d)]; o=[]
    for i in np.where(c>np.cos(np.radians(10)))[0]:
        try: x,y=WC[K[i]].all_world2pix(ra,de,0,quiet=True)
        except Exception: continue
        if 44+8<x<2092-8 and 8<y<2048-8: o.append((K[i],float(x),float(y)))
    return sorted(o)
_T={}
def times(k):
    s=k[0]
    if k in _T: return _T[k]
    d=C[k]; off={}; o=0
    for n,f in d['cols']: off[n]=o; o+=int(f[:-1] or 1)*(1 if f[-1]=='A' else SZ[f[-1]])
    b=np.frombuffer(rng(B+'tess-s%04d-%d-%d-cube.fits'%k,d['toff'],d['toff']+d['w']*d['nr']),'u1').reshape(d['nr'],d['w'])
    g=lambda n,t,l: np.frombuffer(b[:,off[n]:off[n]+l].tobytes(),t)
    _T[k]=((g('TSTART','>f8',8)+g('TSTOP','>f8',8))/2,g('DQUALITY','>i4',4).astype(int)); return _T[k]
def cut(k,x,y,h=5):
    d=C[k]; x0,y0=int(round(x))-h,int(round(y))-h; n=2*h+1; nf=d['nf']; u=B+'tess-s%04d-%d-%d-cube.fits'%k; rw=8*nf*d['nx']
    with ThreadPoolExecutor(n) as e: R=list(e.map(lambda j:rng(u,d['off']+(y0+j)*rw+x0*8*nf,d['off']+(y0+j)*rw+(x0+n)*8*nf),range(n)))
    F=np.stack([np.frombuffer(r,'>f4').reshape(n,nf,2)[:,:,0] for r in R]).transpose(2,0,1).astype(float); return F,x-x0,y-y0
def light(k,x,y):
    t,q=times(k); F,xx0,yy0=cut(k,x,y); ok=np.isfinite(t)&(q==0)&np.isfinite(F).all((1,2))&(abs(F).sum((1,2))>0); t=t[ok];F=F[ok]; n,ny,nx=F.shape
    yy,xx=np.mgrid[:ny,:nx]; P=np.exp(-((xx-xx0)**2+(yy-yy0)**2)/2/.85**2); P/=P.sum(); M=np.median(F,0); gy,gx=np.gradient(M); r=np.hypot(xx-xx0,yy-yy0); use=(M<np.percentile(M,97))&(r<5.5)
    A=np.stack([P,np.ones_like(M),xx-xx0,yy-yy0,M-np.median(M),gx,gy],-1)[use]; R=(F-M)[:,use]; c=R@np.linalg.pinv(A).T; bg=np.median(F[:,~(M>np.percentile(M,50))],1); res=(R-c@A.T).std(1)
    return dict(k=k,t=t,c=c[:,0],bg=bg,res=res,F=F.astype('f4'),x=xx0,y=yy0)
