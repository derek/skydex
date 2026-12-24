# NEOWISE + 2010 visits of one spot from the public Amazon copy
import erupt,sys,pandas as pd,numpy as np,pyarrow.parquet as pq
from concurrent.futures import ThreadPoolExecutor
def nw(ra,de,rad=3,years=range(1,12)):
    p=int(erupt.hp.ang2pix(32,ra,de,nest=True,lonlat=True))
    def f(y):
        t=pq.ParquetFile(erupt.Web(erupt.S3+f"year{y}/neowiser-healpix_k5-year{y}.parquet/healpix_k0={p>>10}/healpix_k5={p}/part0.snappy.parquet")).read(columns=["ra","dec","mjd","w1mpro","w2mpro","w1sigmpro","w2sigmpro","w2rchi2","cc_flags","qual_frame"],use_threads=False); r,d=t["ra"].to_numpy(),t["dec"].to_numpy(); j=np.where((abs(d-de)<rad/3600)&(np.hypot((r-ra)*np.cos(np.radians(de)),d-de)<rad/3600))[0]; return t.take(j).to_pandas()
    with ThreadPoolExecutor(3) as ex: d=pd.concat(ex.map(f,years))
    return d.sort_values('mjd').reset_index(drop=True)
def vis(d):
    d=d[d.qual_frame>0].copy(); d['v']=(d.mjd.diff()>40).cumsum(); g=d.groupby('v'); return pd.DataFrame(dict(yr=(2000+(g.mjd.median()-51544.5)/365.25).round(2),w1=g.w1mpro.median(),w2=g.w2mpro.median(),n=g.size(),s=g.w2mpro.std().round(2)))
if __name__=='__main__':
    ra,de=float(sys.argv[1]),float(sys.argv[2]); d=nw(ra,de); d.to_pickle(f'hs/{ra:.4f}.pkl'); v=vis(d); print(ra,de,' '.join(f'{a.yr}:{a.w1:.2f}/{a.w2:.2f}' for a in v.itertuples()))
