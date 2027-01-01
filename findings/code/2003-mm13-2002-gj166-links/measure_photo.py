import io,gzip,os,time,requests,numpy as np,warnings
from astropy.io import fits; from astropy.wcs import WCS
import sep; warnings.filterwarnings('ignore')
C='ccd_cache/'; os.makedirs(C,exist_ok=True)
def ccd(ex,cc,layer='ls-dr10'):
    fn=C+f'{ex}-{cc}.npz'
    if os.path.exists(fn):
        z=np.load(fn,allow_pickle=True); return z['d'],fits.Header.fromstring(str(z['h'])),z['q']
    def get(kind):
        for k in range(3):
            try:
                x=requests.get(f'https://www.legacysurvey.org/viewer/{kind}/{layer}/decam-{ex}-{cc}',timeout=120)
                if x.ok and x.content[:2]==b'\x1f\x8b':
                    H=fits.open(io.BytesIO(gzip.decompress(x.content))); q=[h for h in H if h.data is not None and h.data.ndim==2][0]; return q
            except Exception as e: pass
            time.sleep(1)
    a=get('image-data')
    if a is None: return None
    b=get('dq-data'); q=b.data.astype('i4') if b is not None else np.zeros(a.data.shape,'i4')
    d=a.data.astype('f4'); np.savez(fn,d=d,h=a.header.tostring(),q=q); return d,a.header,q
def ls_cat(ra,dec,r=.03):
    """steady sources near a spot, from the Legacy Surveys DR10 catalogue service"""
    c=np.cos(np.radians(dec))
    for k in range(3):
        try:
            x=requests.get('https://www.legacysurvey.org/viewer/ls-dr10/cat.json',params=dict(ralo=ra-r/c,rahi=ra+r/c,declo=dec-r,dechi=dec+r),timeout=60).json()
            return x
        except Exception: time.sleep(1)
def measure(ex,cc,ra,dec,layer='ls-dr10',half=40,cat=None,zpref=None):
    z=ccd(ex,cc,layer)
    if z is None: return None
    d,h,q=z; W=WCS(h); d=np.ascontiguousarray(d.astype('f4')); m=(q!=0)
    bk=sep.Background(d,mask=m,bw=64,bh=64); s=d-bk.back(); rms=bk.globalrms
    # detections with a small matched filter
    fw=5.; yy,xx=np.mgrid[-4:5,-4:5]; K=np.exp(-(xx**2+yy**2)/2/(fw/2.355)**2)
    o=sep.extract(s,1.3,err=rms,mask=m,minarea=4,filter_kernel=K,deblend_cont=.005)
    a,b=W.all_pix2world(o['x'],o['y'],0)
    f,fe,fl=sep.sum_circle(s,o['x'],o['y'],4.,err=rms,gain=4.,mask=m)
    x,y=[float(v) for v in W.all_world2pix(ra,dec,0)]
    return dict(s=s,W=W,rms=rms,ra=a,dec=b,flux=f,ferr=fe,flag=o['flag'],a=o['a'],b=o['b'],x=x,y=y,q=q,det=o,h=h)
