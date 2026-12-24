"""Star Hunter erupt hunt 11 search: which stars are brighter now than WISE saw them in 2010?
For one patch, reads NEOWISE year 1 (2014) and year 11 (2024). Each reading carries the matched AllWISE (2010) brightness.
Set A: at least 1 magnitude brighter in 2024 than in 2010 at 3.4 um, but NOT caught by the card's 2014-to-2024 test.
Set B: very faint or cocooned stars (3.4 um from 13 to 15.2 now), at least 1 magnitude brighter at 4.6 um since 2014 or 2010."""
import sys,os,time,pickle,numpy as np,pandas as pd,healpy as hp,pyarrow.parquet as pq,warnings
from concurrent.futures import ThreadPoolExecutor
warnings.filterwarnings("ignore"); sys.path.insert(0,os.getcwd()); import erupt; from erupt import sky,ARC,cKDTree
COLS=["ra","dec","w1mpro","w2mpro","cc_flags","qual_frame","n_allwise","w1mpro_allwise","w2mpro_allwise","r_allwise"]
def load(pix,y):
    f=pq.ParquetFile(erupt.Web(erupt.S3+f"year{y}/neowiser-healpix_k5-year{y}.parquet/healpix_k0={pix>>10}/healpix_k5={pix}/part0.snappy.parquet"))
    d=f.read(columns=COLS,use_threads=False).to_pandas()
    d=d[(d.qual_frame>0)&~d.cc_flags.str[:2].str.contains("[DPHO]")].drop(columns=["cc_flags","qual_frame"]); return d
def scan(pix):
    with ThreadPoolExecutor(2) as ex: old,now=ex.map(lambda y:load(pix,y),(1,11))
    now["spot"]=hp.ang2pix(2**16,now.ra,now.dec,lonlat=True); now=now[now.w1mpro<16]
    g=now.groupby("spot").agg(n=("ra","size"),ra=("ra","median"),dec=("dec","median"),w1=("w1mpro","median"),w2=("w2mpro","median"),aw1=("w1mpro_allwise","median"),aw2=("w2mpro_allwise","median"),na=("n_allwise","median"),r_aw=("r_allwise","median"))
    g=g[(g.n>=4)&g.w2.notna()&(g.w1>6)]; ns=int((g.w1<13).sum()); red=g[(g.w1<13)&(g.w1-g.w2>.6)]; nb=int(((g.w1>=13)&(g.w1<15.2)&(g.w2<12.5)).sum())
    g["new10"]=g.na.fillna(0)==0; g["r10"]=np.where(g.new10,16,g.aw1)-g.w1; g["r10b"]=np.where(g.new10,15,g.aw2)-g.w2
    a=g[(g.w1<13)&(((g.r10>=1)&(g.r10b>=.7)&~g.new10)|(g.new10&(g.n>=8)&(g.w1<12)&(g.w1-g.w2>.4)))]
    b=g[(g.w1>=13)&(g.w1<15.2)&(g.w2<12.5)&(g.w1-g.w2>.8)&(g.n>=6)]
    o1=old.w1mpro.values; o2=old.w2mpro.values; T=cKDTree(sky(old))
    def add(c):
        c=c.copy(); k=T.query_ball_point(sky(c),3*ARC) if len(c) else []
        c["n14"]=[len(x) for x in k]; c["old1"]=[np.median(o1[x]) if len(x)>=3 else np.nan for x in k]; c["old2"]=[np.nanmedian(o2[x]) if len(x)>=3 else np.nan for x in k]; return c
    a=add(a); b=add(b); a["rise14"]=np.where(a.n14==0,15.5,a.old1)-a.w1; a["card"]=(a.rise14>=1)&((a.old2-a.w2>=.7)|(a.n14==0)); a["kind"]="A"
    b["rise14"]=np.where(b.n14==0,15,b.old2)-b.w2; b["card"]=False; b["kind"]="B"; b=b[((b.rise14>=1)&(b.n14>0))|((b.r10b>=1)&~b.new10)|((b.n14==0)&b.new10&(b.w2<11.5))]
    c=pd.concat([a,b]).reset_index().sort_values("w2"); keep=[]
    for x in c.itertuples():
        if all(np.hypot((x.ra-k.ra)*np.cos(np.radians(x.dec)),x.dec-k.dec)*3600>6 for k in keep): keep.append(x)
    c=c.loc[[x.Index for x in keep]]
    c["red_neighbours"]=[int((np.hypot((red.ra-x.ra)*np.cos(np.radians(x.dec)),red.dec-x.dec)<.15).sum())-int(x.kind=="A" and x.w1-x.w2>.6) for x in c.itertuples()]; c["exp_red"]=len(red)*.021; c["patch"]=pix
    return ns,nb,len(red),c
if __name__=="__main__":
    t=time.time()
    for s in sys.argv[1:]:
        fn=f"pk/{s}.pkl"
        if os.path.exists(fn): continue
        try: r=scan(int(s)); pickle.dump(r,open(fn+".t","wb")); os.replace(fn+".t",fn); print(s,*r[:3],len(r[3]),round(time.time()-t),flush=True)
        except Exception as e: print(s,"ERR",repr(e)[:200],flush=True)
