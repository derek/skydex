
# W2-selected search: stars too buried for the card's W1<13 cut. Compares NEOWISE survey years 1 (2014) , 6 (2019) and 11 (2024) at 4.6 um
import sys,os,time,numpy as np,pandas as pd,healpy as hp,pyarrow.parquet as pq,warnings
warnings.filterwarnings('ignore'); sys.path.insert(0,'.'); import erupt
from scipy.spatial import cKDTree
from concurrent.futures import ProcessPoolExecutor,as_completed,ThreadPoolExecutor
from astropy.coordinates import SkyCoord
C=["ra","dec","w1mpro","w2mpro","w2sigmpro","w1sigmpro","cc_flags","qual_frame"]
def load(pix,y):
    er=None
    for k in range(5):
        try:
            f=pq.ParquetFile(erupt.Web(erupt.S3+f"year{y}/neowiser-healpix_k5-year{y}.parquet/healpix_k0={pix>>10}/healpix_k5={pix}/part0.snappy.parquet"))
            t=f.read(columns=C,use_threads=False); break
        except Exception as e: er=e; time.sleep(1+k)
    else: raise er
    w2=t["w2mpro"].to_numpy(); s2=t["w2sigmpro"].to_numpy(); q=t["qual_frame"].to_numpy()
    m=np.where((q>0)&np.isfinite(s2)&(w2<14.5))[0]; d=t.take(m).to_pandas(); del t
    c=d.cc_flags.astype(str).str[1:2]; d=d[~c.isin(list("DPHO"))]; d["lim1"]=d.w1sigmpro.isna(); return d.drop(columns=["cc_flags","qual_frame","w2sigmpro","w1sigmpro"]).reset_index(drop=True)
def spots(d):   # one row per star, middle values
    s=hp.ang2pix(2**16,d.ra.values,d.dec.values,lonlat=True); g=d.groupby(s).agg(n=("ra","size"),ra=("ra","median"),dec=("dec","median"),w1=("w1mpro","median"),w2=("w2mpro","median"),lim1=("lim1","mean"))
    g=g[g.n>=4]; return g
def one(pix,ys=(1,6,11)):
    fn=f"w2s/{pix}.pkl"
    if os.path.exists(fn): return pix,-1,0
    try:
        t0=time.time()
        with ThreadPoolExecutor(3) as ex: D=dict(zip(ys,ex.map(lambda y:load(pix,y),ys)))
        T={y:cKDTree(erupt.sky(D[y])) for y in ys}; M=[]; ntot=0
        for y in ys:
            g=spots(D[y]); ntot=max(ntot,len(g)); r=g[(g.w2<12.5)&((g.w1>12.8)|(g.lim1>.5))&(((g.w1-g.w2)>1.0)|(g.lim1>.5))].copy(); r["src"]=y; M.append(r)
        r=pd.concat(M,ignore_index=True).sort_values("n",ascending=False).reset_index(drop=True)
        if len(r):
            X=erupt.sky(r); drop=np.zeros(len(r),bool)
            for a,b in sorted(cKDTree(X).query_pairs(4*erupt.ARC)):
                if not drop[a]: drop[b]=True
            r=r[~drop].reset_index(drop=True); X=erupt.sky(r)
            for y in ys:
                d=D[y]; w1,w2,l=d.w1mpro.values,d.w2mpro.values,d.lim1.values; q=T[y].query_ball_point(X,3.2*erupt.ARC)
                r[f"n{y}"]=[len(k) for k in q]; r[f"w1_{y}"]=[np.median(w1[k]) if len(k)>=3 else np.nan for k in q]; r[f"w2_{y}"]=[np.median(w2[k]) if len(k)>=3 else np.nan for k in q]; r[f"l1_{y}"]=[np.mean(l[k]) if len(k)>=3 else np.nan for k in q]
        r["patch"]=pix; r.attrs["ntot"]=ntot; r.to_pickle(fn+".t"); os.replace(fn+".t",fn); return pix,len(r),ntot,round(time.time()-t0)
    except Exception as e: return pix,repr(e)[:150],0
def pats(bmax=3.5):
    r,d=hp.pix2ang(32,np.arange(12*1024),nest=True,lonlat=True); g=SkyCoord(r,d,unit="deg").galactic; b=abs(g.b.deg); i=np.where(b<bmax)[0]; return i[np.argsort(b[i])]
if __name__=="__main__":
    os.makedirs("w2s",exist_ok=True); P=[int(p) for p in (pats(float(sys.argv[1])) if sys.argv[1]!="reg" else __import__("regions").pats())]; t=time.time(); print(len(P),flush=True)
    with ProcessPoolExecutor(int(sys.argv[2])) as ex:
        for i,f in enumerate(as_completed([ex.submit(one,p) for p in P])):
            r=f.result()
            if i%10==0 or isinstance(r[1],str): print(i,r,round(time.time()-t),flush=True)
    print("END",flush=True)
