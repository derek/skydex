import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
"""Star Hunter vanish hunt 20: which stars have gone dark in INFRARED light?
For one patch of sky (healpix order 5) read NEOWISE single readings of year 1 (Dec 2013-Dec 2014) and year 11 (2024).
Old star: >=6 clean readings in 2014, 3.4 um brighter than 13, and within 0.25 mag of its 2010 (AllWISE) brightness in both colours = steady for four years.
Kept: at least 1.2 mag fainter at 3.4 um and 0.9 mag at 4.6 um in 2024, or no reading at all within 3.5 arcsec, where 2024 photos do cover the spot."""
import sys,os,time,pickle,numpy as np,pandas as pd,healpy as hp,pyarrow.parquet as pq,warnings
from concurrent.futures import ThreadPoolExecutor
warnings.filterwarnings("ignore"); sys.path.insert(0,os.getcwd()); import erupt; from erupt import sky,ARC,cKDTree
def load(pix,y,cols):
    f=pq.ParquetFile(erupt.Web(erupt.S3+f"year{y}/neowiser-healpix_k5-year{y}.parquet/healpix_k0={pix>>10}/healpix_k5={pix}/part0.snappy.parquet"))
    return f.read(columns=cols,use_threads=False).to_pandas()
def scan(pix,plant=0):
    C=["ra","dec","w1mpro","w2mpro"]
    with ThreadPoolExecutor(2) as ex:
        a=ex.submit(load,pix,1,C+["cc_flags","qual_frame","n_allwise","w1mpro_allwise","w2mpro_allwise"]); b=ex.submit(load,pix,11,C); old,now=a.result(),b.result()
    d=old[(old.qual_frame>0)&(old.w1mpro<13.4)&(old.w1mpro>5)&~old.cc_flags.str[:2].str.contains("[DPHO]")&(old.n_allwise>0)]
    # one star = one AllWISE match: group by the AllWISE brightness pair plus a coarse place
    d=d.assign(spot=hp.ang2pix(2**15,d.ra,d.dec,lonlat=True))
    g=d.groupby(["spot","w1mpro_allwise","w2mpro_allwise"]).agg(n=("ra","size"),ra=("ra","median"),dec=("dec","median"),w1=("w1mpro","median"),w2=("w2mpro","median")).reset_index()
    g=g[(g.n>=6)&(g.w1<13)]; nall=len(g); g=g.rename(columns={"w1mpro_allwise":"aw1","w2mpro_allwise":"aw2"})
    g=g[((g.w1-g.aw1).abs()<.25)&((g.w2-g.aw2).abs()<.25)].reset_index(drop=True); nst=len(g)
    T=cKDTree(sky(now)); m1=now.w1mpro.to_numpy(float); m2=now.w2mpro.to_numpy(float); q=T.query_ball_point(sky(g),3.5*ARC)
    g["n24"]=[len(k) for k in q]
    f1=np.array([np.nanmedian(m1[k]) if k else np.nan for k in q]); f2=np.array([np.nanmedian(m2[k]) if k else np.nan for k in q]); g["n1"]=f1; g["n2"]=f2
    # planted test: pretend each star vanished; is anything else bright within the circle? (counted from the 2014 list)
    d1=f1-g.w1; d2=f2-g.w2
    c=g[(g.n24<=2)|((d1>=1.2)&((d2>=.9)|~np.isfinite(d2)))].copy()
    if len(c):
        # do 2024 photos cover the spot? readings within 3 arcmin, then and now
        To=cKDTree(sky(old)); v=sky(c); c["cov14"]=[len(k) for k in To.query_ball_point(v,180*ARC)]; c["cov24"]=[len(k) for k in T.query_ball_point(v,180*ARC)]
        c=c[c.cov24>.4*c.cov14]
        # nearest 2024 light as bright as the old star within 15 arcsec (moved star or glare)
        r=[]
        for x,vv in zip(c.itertuples(),sky(c)):
            k=[j for j in T.query_ball_point(vv,15*ARC) if m1[j]<x.w1+.5]
            if len(k)>=4: h=np.hypot((now.ra.values[k]-x.ra)*np.cos(np.radians(x.dec)),now.dec.values[k]-x.dec)*3600; r.append(float(np.median(h)))
            else: r.append(np.nan)
        c["near_bright"]=r
    c["patch"]=pix; return nall,nst,c.reset_index(drop=True)
if __name__=="__main__":
    t=time.time()
    for s in sys.argv[1:]:
        fn=f"pk/{s}.pkl"
        if os.path.exists(fn): continue
        try: r=scan(int(s)); pickle.dump(r,open(fn+".t","wb")); os.replace(fn+".t",fn); print(s,*r[:2],len(r[2]),round(time.time()-t),flush=True)
        except Exception as e: print(s,"ERR",repr(e)[:200],flush=True)
