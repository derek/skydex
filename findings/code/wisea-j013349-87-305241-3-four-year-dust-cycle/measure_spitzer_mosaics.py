
import pandas as pd,numpy as np,requests,io,os,sys,warnings
from astropy.io import fits; from astropy.wcs import WCS; from astropy.time import Time
from concurrent.futures import ThreadPoolExecutor
from photutils.aperture import CircularAperture,CircularAnnulus,aperture_photometry,ApertureStats
warnings.filterwarnings('ignore')
S=pd.read_pickle('.cache/sha_m33.pkl'); I=S[S.instrument_name.eq('IRAC')&S.access_url.str.contains('_maic.fits')&S.energy_bandpassname.isin(['IRAC1','IRAC2'])].drop_duplicates('access_url')
os.makedirs('.cache/irac',exist_ok=True)
RA,DE=23.4578,30.87818
def get(u):
    f='.cache/irac/'+u.split('/')[-1]
    if not os.path.exists(f):
        for k in range(4):
            try: b=requests.get(u,timeout=60); b.raise_for_status(); open(f,'wb').write(b.content); break
            except Exception as e: er=e
        else: return None
    return f
N=pd.read_pickle('.cache/nbw_m33.pkl')
# comparison stars: bright sources seen in the WISE lists near the star
g=N[(N.s<400)&(N.w1mpro<14.5)&(N.w1mpro>10.5)].copy(); g['k']=(g.ra*1800).round().astype(int).astype(str)+'_'+(g.dec*1800).round().astype(int).astype(str)
c=g.groupby('k').agg(ra=('ra','median'),dec=('dec','median'),n=('ra','size'),w1=('w1mpro','median'),sd=('w1mpro','std')).query('n>60&sd<0.12').reset_index(drop=True)
def one(r):
    u,b,prop=r; f=get(u)
    if f is None: return []
    h=fits.open(f,memmap=True); H=h[0].header; S0=h[0].section; w=WCS(H); ny,nx=H['NAXIS2'],H['NAXIS1']; out=[]
    px=abs(w.wcs.cd[0,0] if w.wcs.has_cd() else w.wcs.cdelt[0]) if 0 else np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3600
    for i,(a,e) in enumerate([(RA,DE)]+list(zip(c.ra,c.dec))):
        x,y=w.all_world2pix(a,e,0)
        if not(20<x<nx-21 and 20<y<ny-21): continue
        xo,yo=int(x)-20,int(y)-20; d=np.array(S0[yo:yo+41,xo:xo+41],float); x-=xo; y-=yo
        q=1.5/px; yy,xx=np.mgrid[0:41,0:41][:, int(y-q-1):int(y+q+2),int(x-q-1):int(x+q+2)]; z=d[int(y-q-1):int(y+q+2),int(x-q-1):int(x+q+2)]
        if not np.isfinite(z).all(): continue
        zz=np.clip(z-np.median(z),0,None); x1,y1=(xx*zz).sum()/zz.sum(),(yy*zz).sum()/zz.sum()
        ap=CircularAperture((x1,y1),2.4/px); an=CircularAnnulus((x1,y1),4.8/px,8.4/px); bg=ApertureStats(d,an).median; s=aperture_photometry(d,ap)['aperture_sum'][0]-bg*ap.area
        out.append(dict(i=i,band=b,mjd=H.get('MJDMEAN') or H.get('MJD_OBS') or Time(H['DATE_OBS']).mjd,f=s*23.5045*px**2,exp=H.get('EXPTIME'),prop=prop,file=os.path.basename(f),off=np.hypot(x1-x,y1-y)*px))
    return out
with ThreadPoolExecutor(6) as ex: R=[q for v in ex.map(one,zip(I.access_url,I.energy_bandpassname,I.proposal_id)) for q in v]
D=pd.DataFrame(R); D.to_pickle('.cache/irac_m33.pkl'); c.to_pickle('.cache/irac_comp.pkl'); print(len(I),len(D),len(c))
t=D[D.i==0].sort_values('mjd').copy(); t['mag']=-2.5*np.log10(t.f/1e6/t.band.map({'IRAC1':280.9,'IRAC2':179.7})); print(t[['band','mjd','f','mag','exp','prop','off','file']].round(2).to_string())
