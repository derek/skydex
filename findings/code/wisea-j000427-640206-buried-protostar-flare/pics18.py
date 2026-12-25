import sys; sys.path.insert(0,'.')
# WISE 4.6-micron pictures of one spot in five chosen half-years, from single exposures on the public Amazon copy
import erupt,io,requests,pickle,re,sys,numpy as np,pandas as pd,pyarrow.parquet as pq
from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import map_coordinates; from concurrent.futures import ThreadPoolExecutor
ra,de=1.11273,64.03517; p=int(erupt.hp.ang2pix(32,ra,de,nest=True,lonlat=True)); W=[(1,2014.07),(3,2016.59),(4,2017.04),(7,2020.02),(11,2024.02)]
B='https://nasa-irsa-wise.s3.us-west-2.amazonaws.com/wise/neowiser/images/p1bm_frm/'
def frames(w):
    y,t=w
    for yy in (y,y-1,y+1):
        if yy<1 or yy>11: continue
        f=pq.ParquetFile(erupt.Web(erupt.S3+f"year{yy}/neowiser-healpix_k5-year{yy}.parquet/healpix_k0={p>>10}/healpix_k5={p}/part0.snappy.parquet")); n=f.schema_arrow.names; c=[x for x in ('ra','dec','mjd','scan_id','frame_num','source_id','qual_frame') if x in n]
        T=f.read(columns=c,use_threads=False); r,q=T['ra'].to_numpy(),T['dec'].to_numpy(); j=np.where((abs(q-de)<3/3600)&(abs(r-ra)*np.cos(np.radians(de))<3/3600))[0]; d=T.take(j).to_pandas(); d['yr']=2000+(d.mjd-51544.5)/365.25; d=d[abs(d.yr-t)<.06]
        if len(d): return t,d
    return t,d
with ThreadPoolExecutor(3) as ex: F=dict(ex.map(frames,W))
off=(np.arange(121)-60)*1.5/3600; DD=de+off[:,None]*np.ones(121); RR=ra-off[None,:]*np.ones((121,1))/np.cos(np.radians(DD)); O={}
def one(a):
    s,n,b=a
    try:
        h=fits.open(io.BytesIO(requests.get(f'{B}{s[-2:]}/{s}/{n:03d}/{s}{n:03d}-w{b}-int-1b.fits',timeout=60).content)); d=h[0].data.astype('f4')*10**(-.4*(h[0].header['MAGZP']-20.5)); X,Y=WCS(h[0].header).all_world2pix(RR,DD,0); m=map_coordinates(np.nan_to_num(d,nan=float(np.nanmedian(d))),[Y,X],order=1,cval=np.nan); return m-np.nanmedian(m)
    except Exception as e: return repr(e)[:100]
for t,d in F.items():
    d=d[d.qual_frame>0]; print(t,len(d),list(d.columns)); d=d.iloc[:9]
    for b in (1,2):
        with ThreadPoolExecutor(6) as ex: L=list(ex.map(one,[(str(s),int(n),b) for s,n in zip(d.scan_id,d.frame_num)]))
        g=[m for m in L if not isinstance(m,str) and np.isfinite(m).mean()>.9]; O[(t,b)]=np.nanmedian(g,axis=0) if g else None; print(t,b,len(g),[m for m in L if isinstance(m,str)][:1],None if not g else float(np.nansum(O[(t,b)][55:66,55:66])))
pickle.dump(O,open('pics18.pkl','wb'))
