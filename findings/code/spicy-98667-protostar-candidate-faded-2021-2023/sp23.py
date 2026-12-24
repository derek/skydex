"""Star Hunter vanish hunt 23: which stars that the Spitzer telescope saw shining in 2004-09 are faint or missing in NEOWISE?
One healpix order-5 patch at a time. Old star: Spitzer [4.5] between 6.8 and 11.5, with no Spitzer star of similar brightness (within 1 mag) inside 6 arcsec.
Compared with NEOWISE survey year 1 (2014) and year 11 (2024): middle of all readings within 3 arcsec.
WISE is blurrier, so blending can only make a star look BRIGHTER there. Kept: at least 1.0 mag fainter at 3.4 and 0.8 mag at 4.6 microns in 2014 or 2024, or no readings at all."""
import sys,os,time,pickle,glob,numpy as np,pandas as pd,healpy as hp,warnings
from concurrent.futures import ThreadPoolExecutor
warnings.filterwarnings("ignore"); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from erupt import sky,ARC,cKDTree; from gone import load
import erupt,pyarrow.parquet as pq
def allwise(pix):
    f=pq.ParquetFile(erupt.Web(f"https://nasa-irsa-wise.s3.us-west-2.amazonaws.com/wise/allwise/catalogs/p3as_psd/healpix_k5/wise-allwise.parquet/healpix_k0={pix>>10}/healpix_k5={pix}/part0.snappy.parquet"))
    return f.read(columns=["ra","dec","w1mpro","w2mpro"],use_threads=False).to_pandas()
def med(T,m,q): return np.array([np.nanmedian(m[k]) if len(k) else np.nan for k in q])
def scan(pix,s):
    C=["ra","dec","w1mpro","w2mpro"]
    with ThreadPoolExecutor(3) as ex: w=ex.submit(allwise,pix); a=ex.submit(load,pix,1,C); b=ex.submit(load,pix,11,C); Y={1:a.result(),11:b.result()}; aw=w.result()
    s=s.reset_index(drop=True); v=sky(s); S=cKDTree(v); m45=s.mag4_5.to_numpy()
    s["crowd"]=[any(j!=i and m45[j]<m45[i]+1 for j in k) for i,k in enumerate(S.query_ball_point(v,6*ARC))]
    out=s[~s.crowd].reset_index(drop=True); v=sky(out); n=len(s)
    del a,b,w
    for y in (1,11):
        d=Y[y]=Y[y].dropna(subset=["w2mpro"]).astype({"w1mpro":"f4","w2mpro":"f4"}).reset_index(drop=True)
        T=cKDTree(sky(d)); m1=d.w1mpro.to_numpy(float); m2=d.w2mpro.to_numpy(float); q=T.query_ball_point(v,3*ARC)
        out[f"n{y}"]=np.array([len(k) for k in q],np.int32); out[f"w1_{y}"]=med(T,m1,q); out[f"w2_{y}"]=med(T,m2,q)
        Y[y]=(T,m1,m2,d)
    ok={y:out[f"n{y}"]>=5 for y in (1,11)}; both=(ok[1]&ok[11]).sum()
    # typical offset for ordinary stars here
    off1=np.nanmedian((out.w1_1-out.mag3_6)[ok[1]]); off2=np.nanmedian((out.w2_1-out.mag4_5)[ok[1]])
    f=np.zeros(len(out),bool)
    for y in (1,11):
        d1=out[f"w1_{y}"]-out.mag3_6; d2=out[f"w2_{y}"]-out.mag4_5; out[f"d1_{y}"]=d1; out[f"d2_{y}"]=d2
        f|=((d1>1.0)&(d2>.8)).to_numpy()|(out[f"n{y}"]<=1).to_numpy()
    c=out[f].copy()
    if len(c):
        v=sky(c)
        for y in (1,11):
            T,m1,m2,d=Y[y]; c[f"cov{y}"]=T.query_ball_point(v,180*ARC,return_length=True); r=[];rr=d.ra.values;dd=d.dec.values
            for x,k in zip(c.itertuples(),T.query_ball_point(v,18*ARC)):
                k=[j for j in k if m2[j]<x.mag4_5+.7]
                r.append(float(np.median(np.hypot((rr[k]-x.ra)*np.cos(np.radians(x.dec)),dd[k]-x.dec))*3600) if len(k)>=4 else np.nan)
            c[f"near{y}"]=r
        k=S.query_ball_point(v,18*ARC); c["sp_bright"]=[min([m45[j]-x.mag4_5 for j in q if np.hypot((s.ra[j]-x.ra)*np.cos(np.radians(x.dec)),s.dec[j]-x.dec)*3600>.5] or [9]) for x,q in zip(c.itertuples(),k)]
    if len(c):
        T=cKDTree(sky(aw)); dd,ii=T.query(sky(c)); c["aw_sep"]=dd/ARC; c["aw1"]=aw.w1mpro.values[ii]; c["aw2"]=aw.w2mpro.values[ii]
    c["patch"]=pix; return n,len(out),int(both),round(off1,2),round(off2,2),c.reset_index(drop=True)
if __name__=="__main__":
    t=time.time(); s=pd.read_pickle(sys.argv[2]); r=scan(int(sys.argv[1]),s); pickle.dump(r,open(sys.argv[3]+".t","wb")); os.replace(sys.argv[3]+".t",sys.argv[3]); print(sys.argv[1],*r[:5],len(r[5]),round(time.time()-t),flush=True)
