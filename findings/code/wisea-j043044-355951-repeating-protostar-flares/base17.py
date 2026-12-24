# NEOWISE survey year 11 (2023-24): W2-bright star list per patch
import sys,os,time,numpy as np,pandas as pd,healpy as hp,pyarrow.parquet as pq,pyarrow.compute as pc,warnings
warnings.filterwarnings('ignore'); sys.path.insert(0,'.'); import erupt
from scipy.spatial import cKDTree
from concurrent.futures import ProcessPoolExecutor,as_completed
from astropy.coordinates import SkyCoord
def one(pix,y=11):
    fn=f'./base/{y}_{pix}.pkl'
    if os.path.exists(fn): return pix,-1
    for k in range(4):
        try:
            f=pq.ParquetFile(erupt.Web(erupt.S3+f"year{y}/neowiser-healpix_k5-year{y}.parquet/healpix_k0={pix>>10}/healpix_k5={pix}/part0.snappy.parquet"))
            t=f.read(columns=["ra","dec","mjd","w1mpro","w2mpro","qual_frame"],use_threads=False); break
        except Exception as e: er=e;t=None;time.sleep(1+2*k)
    if t is None: return pix,repr(er)[:100]
    t=t.filter(pc.and_(pc.greater(t["qual_frame"],0),pc.less(t["w2mpro"],13.0))).to_pandas()
    nf=t.groupby(hp.ang2pix(256,t.ra.values,t.dec.values,lonlat=True)).mjd.nunique(); nfr=float(nf.median())
    t["spot"]=hp.ang2pix(2**16,t.ra.values,t.dec.values,lonlat=True)
    g=t.groupby("spot").agg(n=("ra","size"),ra=("ra","median"),dec=("dec","median"),w1=("w1mpro","median"),w2=("w2mpro","median"),w2min=("w2mpro","min"),t0=("mjd","min"),t1=("mjd","max")).reset_index(drop=True)
    g=g.sort_values("n",ascending=False).reset_index(drop=True); X=erupt.sky(g); prs=cKDTree(X).query_pairs(2.6*erupt.ARC,output_type='ndarray'); n=g.n.values.copy(); drop=np.zeros(len(g),bool)
    for a,b in prs[np.argsort(prs[:,0])] if len(prs) else []:
        a,b=min(a,b),max(a,b)
        if not drop[a]: drop[b]=True; n[a]+=n[b]
    g["n"]=n; g=g[~drop&(g.n>=5)]; g.attrs['nfr']=nfr; g.to_pickle(fn+'.t'); os.replace(fn+'.t',fn); return pix,len(g)
def pats(bmax):
    r,d=hp.pix2ang(32,np.arange(12*1024),nest=True,lonlat=True); b=abs(SkyCoord(r,d,unit='deg').galactic.b.deg); i=np.where(b<bmax)[0]; return i[np.argsort(b[i])]
if __name__=='__main__':
    import regions; P=list(regions.pats()); print(len(P),flush=True); t=time.time()
    with ProcessPoolExecutor(int(sys.argv[2])) as ex:
        for i,f in enumerate(as_completed([ex.submit(one,int(p)) for p in P])):
            r=f.result()
            if i%20==0 or isinstance(r[1],str): print(i,r,round(time.time()-t),flush=True)
