# control: ten-year WISE light curves of every strongly changing young star in the published list of Park et al. 2021
import erupt,pandas as pd,numpy as np,pyarrow.parquet as pq,time
from concurrent.futures import ThreadPoolExecutor
d=pd.read_pickle('park.pkl'); d=d[d.DeltaW2>1.0].copy(); d['pix']=erupt.hp.ang2pix(32,d.RAJ2000.values,d.DEJ2000.values,nest=True,lonlat=True); J=[(p,y) for p in d.pix.unique() for y in range(1,12)]; C=["ra","dec","mjd","w1mpro","w2mpro","w2sigmpro","cc_flags","qual_frame"]
def f(a):
    p,y=a; g=d[d.pix==p]
    for k in range(4):
        try:
            t=pq.ParquetFile(erupt.Web(erupt.S3+f"year{y}/neowiser-healpix_k5-year{y}.parquet/healpix_k0={p>>10}/healpix_k5={p}/part0.snappy.parquet")).read(columns=C,use_threads=False); break
        except Exception as e: time.sleep(1); err=e
    else: print('fail',a,err); return []
    r,q=t["ra"].to_numpy(),t["dec"].to_numpy(); o=[]
    for z in g.itertuples():
        j=np.where((abs(q-z.DEJ2000)<3/3600)&(abs((r-z.RAJ2000)*np.cos(np.radians(z.DEJ2000)))<3/3600))[0]; x=t.take(j).to_pandas(); x['ID']=z.ID; o.append(x)
    return o
t=time.time()
with ThreadPoolExecutor(6) as ex: R=pd.concat([x for o in ex.map(f,J) for x in o],ignore_index=True)
R.to_pickle('ctl.pkl'); print(len(R),R.ID.nunique(),time.time()-t)
