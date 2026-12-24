"""NEOWISE readings for the flagged stars, from the public Amazon copy, one patch and year at a time."""
import sys,os,time; sys.path.insert(0,os.getcwd()); import erupt,numpy as np,pandas as pd,pyarrow.parquet as pq,pyarrow.compute as pc
from concurrent.futures import ProcessPoolExecutor
C=["ra","dec","mjd","w1mpro","w2mpro","w1sigmpro","w2sigmpro","w2rchi2","cc_flags","qual_frame"]
def f(a):
    y,p,s=a; o=f"hs/{p}_{y}.pkl"
    if os.path.exists(o): return
    for k in range(4):
        try:
            t=pq.ParquetFile(erupt.Web(erupt.S3+f"year{y}/neowiser-healpix_k5-year{y}.parquet/healpix_k0={p>>10}/healpix_k5={p}/part0.snappy.parquet")).read(columns=C,use_threads=False)
            ra,de=t["ra"].to_numpy(),t["dec"].to_numpy(); L=[]
            for i,r,d in s:
                j=np.where((abs(de-d)<3/3600)&(np.hypot((ra-r)*np.cos(np.radians(d)),de-d)<3/3600))[0]
                if len(j): L.append(t.take(j).to_pandas().assign(id=i))
            (pd.concat(L) if L else pd.DataFrame()).to_pickle(o); return
        except Exception as e: er=e; time.sleep(2)
    print(p,y,repr(er)[:120],flush=True)
if __name__=="__main__":
    from weed16 import weed
    K,AA,A1,A2=weed(); Q=pd.concat([A1,A2]); G={p:list(zip(g.index,g.ra,g.dec)) for p,g in Q.groupby("patch")}; n=A1.groupby("patch").size().sort_values(ascending=False)
    J=[(y,int(p),G[p]) for ys in ((11,1),(7,4),(9,2),(5,3),(10,6,8)) for p in n.index for y in ys]; t0=time.time()
    with ProcessPoolExecutor(5) as ex:
        for i,_ in enumerate(ex.map(f,J)):
            if i%20==0: print(i,len(J),round(time.time()-t0),flush=True)
