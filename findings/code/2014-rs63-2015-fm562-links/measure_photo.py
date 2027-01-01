import io,gzip,os,time,requests,numpy as np,warnings,zlib
from astropy.io import fits; from astropy.wcs import WCS
import sep; warnings.filterwarnings('ignore')
C='ccd_cache/'; os.makedirs(C,exist_ok=True)
def _get(kind,ex,cc):
    for k in range(3):
        try:
            x=requests.get(f'https://www.legacysurvey.org/viewer/{kind}/ls-dr10/decam-{ex}-{cc}',timeout=90)
            if x.ok and x.content[:2]==b'\x1f\x8b':
                H=fits.open(io.BytesIO(gzip.decompress(x.content))); return [h for h in H if h.data is not None and h.data.ndim==2][0]
            if x.status_code==404: return None
        except Exception: pass
        time.sleep(1)
def chip(ex,cc):
    fn=C+f'{ex}-{cc}.npz'
    if not os.path.exists(fn):
        a=_get('image-data',ex,cc)
        if a is None: return None
        b=_get('dq-data',ex,cc); q=b.data.astype('i4') if b is not None else np.zeros(a.data.shape,'i4')
        np.savez(fn,d=a.data.astype('f4'),h=a.header.tostring(),q=q)
    z=np.load(fn); return z['d'],fits.Header.fromstring(str(z['h'])),z['q']
def prepare(ex,cc,fwhm,spot=None,half=420):
    """Background-subtracted, PSF-filtered S/N and flux maps"""
    z=chip(ex,cc)
    if z is None: return None
    d,h,q=z; W=WCS(h)
    if spot is not None:
        try: x0,y0=[float(v) for v in W.all_world2pix(spot[0],spot[1],0)]
        except Exception: return None
        if not(-5<x0<d.shape[1]+5 and -5<y0<d.shape[0]+5): return None
        a=slice(max(0,int(y0)-half),max(0,int(y0)+half)),slice(max(0,int(x0)-half),max(0,int(x0)+half)); d=d[a].copy(); q=q[a].copy(); W=W.slice(a)
        if min(d.shape)<80: return None
    d=np.ascontiguousarray(d.astype('f4')); m=q!=0
    bk=sep.Background(d,mask=m,bw=64,bh=64,fw=3,fh=3); s=np.where(m,0,d-bk.back()); rms=np.median(bk.rms()[~m]); sg=fwhm/2.355
    n=int(3*sg)+1; x=np.arange(-n,n+1); g=np.exp(-x**2/2/sg**2); g/=g.sum()
    from scipy.ndimage import convolve1d
    if (~m).sum()<5000: return None
    f=lambda a,k:convolve1d(convolve1d(a,k,0,mode='constant'),k,1,mode='constant')
    num=f(s.astype('f8'),g); den=f((~m).astype('f8'),g**2); flux=num/np.maximum(den,1e-9); err=rms/np.sqrt(np.maximum(den,1e-9)); good=den>.7*(g**2).sum()**2
    sn=np.where(good,flux/err,np.nan)
    # real scatter of the filtered map on blank sky
    v=sn[50:-50:7,50:-50:7]; v=v[np.isfinite(v)]; sc=1.4826*np.median(abs(v-np.median(v))); sn=(sn-np.median(v))/sc
    return dict(sn=sn.astype('f4'),flux=flux.astype('f4'),err=(err*sc).astype('f4'),W=W,s=s.astype('f4'),q=q,fwhm=fwhm,h=h)
def at(P,ra,de,key='sn'):
    from scipy.ndimage import map_coordinates
    x,y=P['W'].all_world2pix(ra,de,0); x=np.atleast_1d(x);y=np.atleast_1d(y); v=map_coordinates(np.nan_to_num(P[key],nan=-99),[y,x],order=1,cval=-99); return np.where(v<-20,np.nan,v)
