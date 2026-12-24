import sys,io,requests,gzip,pickle,threading,numpy as np,pandas as pd,warnings
from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import map_coordinates; from concurrent.futures import ThreadPoolExecutor as TP
warnings.filterwarnings('ignore'); RA,DE=304.649267,40.918871; LK=threading.Lock()
F=pd.read_pickle('look/frames.pkl'); B='https://nasa-irsa-wise.s3.us-west-2.amazonaws.com/wise/neowiser/images/p1bm_frm/'
J=[]
for e,g in F.groupby('ep'):
    if e<16 and e not in (8,12): continue
    n=26 if e>=23 else 12
    for q in g.sort_values('mjd').sample(min(n,len(g)),random_state=1).itertuples(): J+=[(str(q.scan_id),int(q.frame_num),q.mjd,e,b) for b in (1,2)]
off=(np.arange(81)-40)*1.5/3600; DD=DE+off[:,None]*np.ones(81); RR=RA-off[None,:]*np.ones((81,1))/np.cos(np.radians(DD))
def one(j):
    s,n,m,e,b=j
    for k in range(3):
        for x in ('','.gz'):
            try:
                r=requests.get(f'{B}{s[-2:]}/{s}/{n:03d}/{s}{n:03d}-w{b}-int-1b.fits{x}',timeout=60); r.raise_for_status(); c=r.content; c=gzip.decompress(c) if c[:2]==b'\x1f\x8b' else c
                with LK:
                    h=fits.open(io.BytesIO(c)); d=h[0].data.astype('f4')*10**(-.4*(h[0].header['MAGZP']-22.5)); X,Y=WCS(h[0].header).all_world2pix(RR,DD,0)
                bad=~np.isfinite(d); d[bad]=np.nanmedian(d); q=map_coordinates(d,[Y,X],order=1,cval=np.nan); q[map_coordinates(bad.astype('f4'),[Y,X],order=1,cval=1)>.3]=np.nan
                return dict(mjd=m,ep=e,b=b,d=(q-np.nanmedian(q)).astype('f4'))
            except Exception as ex: er=repr(ex)[:100]
    return dict(ep=e,b=b,err=er)
with TP(10) as ex: R=list(ex.map(one,J))
pickle.dump(R,open('look/wst.pkl','wb')); print(len(R),sum('err' in r for r in R),[r['err'] for r in R if 'err' in r][:2])
