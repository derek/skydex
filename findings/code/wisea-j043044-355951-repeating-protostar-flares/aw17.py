import sys; sys.path.insert(0,'.')
import os,time,erupt,base,pyarrow.parquet as pq,pyarrow.compute as pc
from concurrent.futures import ProcessPoolExecutor
def one(p):
    fn=f'./aw/{p}.pkl'
    if os.path.exists(fn): return 0
    for k in range(4):
        try:
            f=pq.ParquetFile(erupt.Web(f"https://nasa-irsa-wise.s3.us-west-2.amazonaws.com/wise/allwise/catalogs/p3as_psd/healpix_k5/wise-allwise.parquet/healpix_k0={p>>10}/healpix_k5={p}/part0.snappy.parquet"))
            t=f.read(columns=['ra','dec','w1mpro','w2mpro','w1sigmpro','w2sigmpro'],use_threads=False); t=t.filter(pc.less(t['w2mpro'],13.8)).to_pandas(); t.to_pickle(fn+'.t'); os.replace(fn+'.t',fn); return len(t)
        except Exception as e: er=e; time.sleep(1+k)
    return repr(er)[:100]
if __name__=='__main__':
    os.makedirs('./aw',exist_ok=True); import regions; P=list(regions.pats()); t=time.time(); print(len(P))
    with ProcessPoolExecutor(5) as ex:
        for i,r in enumerate(ex.map(one,P)):
            if isinstance(r,str) or i%50==0: print(i,r,round(time.time()-t),flush=True)
