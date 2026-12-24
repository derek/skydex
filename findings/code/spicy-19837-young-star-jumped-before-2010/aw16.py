
import sys,os,pickle,time; sys.path.insert(0,os.getcwd()); import erupt,pandas as pd,pyarrow.parquet as pq
from concurrent.futures import ProcessPoolExecutor
S="https://nasa-irsa-wise.s3.us-west-2.amazonaws.com/wise/allwise/catalogs/p3as_psd/healpix_k5/wise-allwise.parquet/"
C=["designation","ra","dec","w1mpro","w2mpro","w3mpro","w4mpro","w1sigmpro","w2sigmpro","w2rchi2","cc_flags","ph_qual","ext_flg","nb"]
def f(p):
    o=f"aw/{p}.pkl"
    if os.path.exists(o): return p,0,None
    er=None
    for k in range(4):
        for tail in ("part0.snappy.parquet",):
            try:
                d=pq.ParquetFile(erupt.Web(S+f"healpix_k0={p>>10}/healpix_k5={p}/{tail}")).read(columns=C,use_threads=False).to_pandas()
                d=d[d.w2mpro<11.3]; d.to_pickle(o); return p,len(d),None
            except Exception as e: er=repr(e)[:200]; time.sleep(2)
    return p,0,er
if __name__=="__main__":
    L=sorted(set(pd.read_csv("./spitzer_wise_patches.csv").patch)); t=time.time(); n=0; bad=[]
    with ProcessPoolExecutor(4) as ex:
        for i,(p,k,e) in enumerate(ex.map(f,L)):
            n+=k
            if e: bad.append((p,e)); 
            if i%20==0: print(i,n,round(time.time()-t),bad[-1:],flush=True)
    print("DONE",n,bad,flush=True)
