
import sys,os,time,threading,collections,requests,warnings; import numpy as np,pandas as pd
warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS
from concurrent.futures import ThreadPoolExecutor
from requests.adapters import HTTPAdapter; from urllib3.util.retry import Retry
W='work/';B='https://stpubdata.s3.amazonaws.com/tess/public/mast/'
jobs,out,k,n=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); H=int(sys.argv[5]) if len(sys.argv)>5 else 5; BIN=float(sys.argv[6]) if len(sys.argv)>6 else 1800
os.makedirs(out,exist_ok=True)
SS=requests.Session(); SS.mount('https://',HTTPAdapter(pool_maxsize=32,max_retries=Retry(5,backoff_factor=.5,status_forcelist=[500,502,503,504])))
def rng(u,a,b):
    r=SS.get(u,headers={'Range':f'bytes={a}-{b}'},timeout=120); assert r.status_code==206; return r.content
E=b'END'+b' '*77
def info_(s,cam,ccd):
    u=B+f'tess-s{s:04d}-{cam}-{ccd}-cube.fits'; h=rng(u,0,2880*20-1); n0=(h.find(E)//2880+1)*2880; j=h.find(E,n0); eh=fits.Header.fromstring(h[n0:j+80].decode('latin1')); d0=(j//2880+1)*2880
    size=2*eh['NAXIS2']*eh['NAXIS3']*eh['NAXIS4']*4; a=d0+((size+2879)//2880)*2880; tot=int(SS.head(u,timeout=60).headers['Content-Length'])
    T=fits.HDUList.fromstring(fits.PrimaryHDU().header.tostring().encode()+rng(u,a,tot-1))[1]; d=T.data
    ok=np.where(np.isfinite(d['CRVAL1'].astype(float))&np.isfinite(d['A_2_0'].astype(float))&(d['DQUALITY']==0)&(d['WCSAXES']==2))[0]; m=ok[np.argmin(abs(ok-len(d)//2))]
    hd=fits.Header()
    for c in T.columns.names:
        if c in ['RADESYS','EQUINOX','WCSAXES','CTYPE1','CTYPE2','CRVAL1','CRVAL2','CRPIX1','CRPIX2','CD1_1','CD1_2','CD2_1','CD2_2'] or (c.split('_')[0] in('A','B','AP','BP') and 'DMAX' not in c):
            v=d[c][m]; hd[c]=v.item() if hasattr(v,'item') else str(v)
    return u,d0,(eh['NAXIS2'],eh['NAXIS3'],eh['NAXIS4']),{c:np.array(d[c]).astype(float) for c in ['TSTART','TSTOP','DQUALITY','BARYCORR']},WCS(hd,relax=True)
CI={};L=collections.defaultdict(threading.Lock)
def info(q):
    with L[q]:
        if q not in CI: CI[q]=info_(*q)
        return CI[q]
def cut(j):
    fn=f'{out}/{j.source_id}_{j.s}.npz'
    if os.path.exists(fn): return 'have'
    for tr in range(3):
        try:
            u,d0,(nt,nx,ny),tt,w=info((j.s,j.cam,j.ccd)); yr=2018.6+(j.mid-1340)/365.25-2017.5
            x,y=w.all_world2pix(j.ra+j.pmra*yr/3.6e6/np.cos(np.radians(j.dec)),j.dec+j.pmdec*yr/3.6e6,0,quiet=True); x=float(x);y=float(y); ix,iy=int(round(x)),int(round(y))
            if not(44+H<=ix<2092-H and H<=iy<2048-H): return 'edge'
            A=np.empty((2*H+1,2*H+1,nt),'f4')
            for a,yy in enumerate(range(iy-H,iy+H+1)):
                o=d0+(yy*nx+ix-H)*nt*8; A[a]=np.frombuffer(rng(u,o,o+(2*H+1)*nt*8-1),'>f4').reshape(2*H+1,nt,2)[:,:,0]
            t=(tt['TSTART']+tt['TSTOP'])/2; q=tt['DQUALITY'].astype(int); S=A.sum((0,1)); good=np.isfinite(S)&(S!=0)&((q&~(4096|1024|2048))==0)&np.isfinite(t)
            dt=np.nanmedian(np.diff(t)); nb=max(1,int(round(BIN/(dt*86400)))); b=np.floor(np.nan_to_num((t-np.nanmin(t))/(nb*dt))).astype(int); G=np.unique(b[good]); idx=[np.where(good&(b==g))[0] for g in G]
            np.savez_compressed(fn[:-4]+'.tmp.npz',t=np.array([t[i].mean() for i in idx]),f=np.stack([A[:,:,i].mean(-1) for i in idx]).astype('f4'),n=np.array([len(i) for i in idx])/nb,sl=np.array([((q[i]&(4096|2048))>0).mean() for i in idx]),x=x-ix,y=y-iy,ix=ix,iy=iy); os.replace(fn[:-4]+'.tmp.npz',fn); return 'ok'
        except Exception as e: r='err '+repr(e)[:90]
    return r
if __name__=='__main__':
    J=list(pd.read_csv(jobs).itertuples(index=False)); J=J[k::n]
    with ThreadPoolExecutor(10) as ex: R=list(ex.map(cut,J))
    print(k,collections.Counter(R).most_common(6))
