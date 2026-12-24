"""Measures the star in any FITS cut-out (one photo) with the same fit as ph12.phot. work((path, band))"""
import os,numpy as np,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS
import ph12b as ph12
RA,DEC=23.565429,30.575842; CA=ph12.CACHE+'/dig/'; os.makedirs(CA,exist_ok=True)
def prep(p):
    q=CA+os.path.basename(p); hd=fits.open(p)
    for h in hd:
        if h.data is None or getattr(h.data,'ndim',0)!=2 or min(h.data.shape)<60: continue
        w=WCS(h.header)
        if not w.has_celestial: continue
        x,y=w.all_world2pix(RA,DEC,0)
        if 5<x<h.data.shape[1]-5 and 5<y<h.data.shape[0]-5:
            d=h.data.astype(np.float32); d=np.where(np.isfinite(d),d,np.nanmedian(d)); fits.PrimaryHDU(d,w.to_header(relax=True)).writeto(q,overwrite=True)
            return q,(h.header.get('MJD-OBS') or hd[0].header.get('MJD-OBS') or np.nan)
    return None,None
def work(a):
    if len(a)==3: return work2(a)
    p,band=a; b=os.path.basename(p)
    try:
        q,m=prep(p)
        if q is None: return dict(p=b,why='star not on chip')
        r=ph12.phot(q,band); return dict(p=b,band=band,mjd=m,**(r or {'why':'no fit'}))
    except Exception as e: return dict(p=b,why=repr(e)[:90])

def work2(a):
    """photos whose stored sky coordinates are wrong after cutting: every chip in the file is tried"""
    p,band,kw=a; b=os.path.basename(p); out=None
    for n,h in enumerate(fits.open(p)):
        if h.data is None or getattr(h.data,'ndim',0)!=2 or min(h.data.shape)<100: continue
        w=WCS(h.header)
        if not w.has_celestial: continue
        q=CA+f'{n}_{b}'; d=h.data.astype(np.float32); bad=~np.isfinite(d)|(d<=0 if np.median(d)>50 else False); d=np.where(bad,np.median(d[~bad]),d); fits.PrimaryHDU(d,w.to_header(relax=True)).writeto(q,overwrite=True)
        try: r=ph12.phot(q,band,**kw)
        except Exception as e: out=out or dict(p=b,why=repr(e)[:90]); continue
        if r: return dict(p=b,chip=h.name,band=band,vote=getattr(ph12.vote,'last',None),**r)
        out=out or dict(p=b,why='no fit',vote=getattr(ph12.vote,'last',None))
    return out or dict(p=b,why='no chip')
