
import requests,io,os,time,numpy as np,math
from astropy.io import fits
from astropy.wcs import WCS
import warnings; warnings.filterwarnings('ignore')
CACHE='.cache/vanish12/lco'; os.makedirs(CACHE,exist_ok=True)
RA,DE=23.565429,30.575842
def one(a):
    bn,url=a; p=CACHE+'/'+bn+'.fits'
    if os.path.exists(p): return bn,1
    err=''
    for k in range(3):
        try:
            b=requests.get(url,timeout=90).content; hh=fits.open(io.BytesIO(b)); h=[x for x in hh if x.data is not None and getattr(x.data,'ndim',0)==2][0]; w=WCS(h.header); x,y=w.all_world2pix(RA,DE,0); pix=np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3600; n=int(210/pix); ny,nx=h.data.shape
            if not(20<x<nx-20 and 20<y<ny-20): return bn,0
            x0,x1,y0,y1=max(int(x)-n,0),min(int(x)+n,nx),max(int(y)-n,0),min(int(y)+n,ny)
            hd=w[y0:y1,x0:x1].to_header(relax=True)
            for kk in ('EXPTIME','L1FWHM','MJD-OBS','GAIN','L1MEAN','FILTER'):
                if kk in h.header: hd[kk]=h.header[kk]
            fits.writeto(p,np.array(h.data[y0:y1,x0:x1],np.float32),hd,overwrite=True); return bn,1
        except Exception as e: err=repr(e)[:160]; time.sleep(1)
    return bn,err
