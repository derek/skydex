"""Star Hunter erupt hunt 13: outbursts that came AND went between 2014 and 2024.
Compares NEOWISE survey years 3,5,7,9 (late 2016 to 2022) with BOTH year 1 (2014) and year 11 (2024).
Kept: W1 < 12.5 in a middle year, at least 1.5 mag brighter at 3.4 um and 1.0 mag at 4.6 um than in both end years (or unseen there)."""
import sys,os,time,pickle,numpy as np,pandas as pd,healpy as hp,pyarrow.parquet as pq,pyarrow.compute as pc,warnings
warnings.filterwarnings("ignore"); sys.path.insert(0,os.getcwd()); import erupt; from erupt import sky,ARC,cKDTree
def load(pix,y,lim=None):
    for k in range(4):
        try:
            f=pq.ParquetFile(erupt.Web(erupt.S3+f"year{y}/neowiser-healpix_k5-year{y}.parquet/healpix_k0={pix>>10}/healpix_k5={pix}/part0.snappy.parquet"))
            t=f.read(columns=["ra","dec","mjd","w1mpro","w2mpro","cc_flags","qual_frame"],use_threads=False); break
        except Exception as e: er=e; t=None; time.sleep(2+2*k)
    if t is None: raise er
    t=t.filter(pc.greater(t["qual_frame"],0))
    if lim: t=t.filter(pc.less(t["w1mpro"],lim))
    t=t.filter(pc.invert(pc.match_substring_regex(pc.utf8_slice_codeunits(t["cc_flags"].cast("string"),0,2),"[DPHO]")))
    return t.select(["ra","dec","mjd","w1mpro","w2mpro"]).to_pandas()
def scan(pix):
    G=[]
    for y in (3,5,7,9):
        d=load(pix,y,13.2); d["spot"]=hp.ang2pix(2**16,d.ra.values,d.dec.values,lonlat=True)
        g=d.groupby("spot").agg(n=("ra","size"),ra=("ra","median"),dec=("dec","median"),w1=("w1mpro","median"),w2=("w2mpro","median"),mjd=("mjd","median"))
        g=g[(g.n>=4)&(g.w1<12.5)&(g.w1>6)&g.w2.notna()]; g["year"]=y; G.append(g.reset_index())
    ns=max(len(g) for g in G); G=pd.concat(G,ignore_index=True)
    red=G[(G.year==5)&(G.w1-G.w2>.6)]
    E={}
    # coarse pass: drop stars that are about as bright in either end year; every middle star is tested by its brightest close reading
    for y in (1,11):
        d=load(pix,y); T=cKDTree(sky(d)); E[y]=(d.w1mpro.values,d.w2mpro.values,T)
        dd,ii=T.query(sky(G),k=3,distance_upper_bound=3*ARC); v=np.where(np.isfinite(dd),np.append(d.w1mpro.values,99.)[ii],99.); G=G[np.nanmin(v,axis=1)-G.w1>1.0]
        if not len(G): break
    out=[]
    for x in G.itertuples():
        r=[]
        for y in (1,11):
            a,b,T=E[y]; k=T.query_ball_point(erupt.hp.ang2vec(x.ra,x.dec,lonlat=True),3*ARC); r+= [len(k),np.median(a[k]) if len(k)>=3 else np.nan,np.nanmedian(b[k]) if len(k)>=3 else np.nan]
        r1=[(15.5 if r[i]<3 else r[i+1])-x.w1 for i in (0,3)]; r2=[(14.8 if r[i]<3 or not np.isfinite(r[i+2]) else r[i+2])-x.w2 for i in (0,3)]
        if min(r1)>=1.5 and min(r2)>=1.0: out.append((*x[1:],*r,min(r1),min(r2)))
    c=pd.DataFrame(out,columns=[*G.columns,"n14","w1_14","w2_14","n24","w1_24","w2_24","up1","up2"]).sort_values("up1",ascending=False); keep=[]
    for x in c.itertuples():
        if all(np.hypot((x.ra-k.ra)*np.cos(np.radians(x.dec)),x.dec-k.dec)*3600>6 for k in keep): keep.append(x)
    c=c.loc[[x.Index for x in keep]].copy()
    c["red_neighbours"]=[int((np.hypot((red.ra-x.ra)*np.cos(np.radians(x.dec)),red.dec-x.dec)<.15).sum())-int(x.year==5 and x.w1-x.w2>.6) for x in c.itertuples()]; c["exp_red"]=len(red)*.021; c["patch"]=pix
    return ns,len(red),c
if __name__=="__main__":
    t=time.time(); s=sys.argv[1]; fn=f"pk/{s}.pkl"
    r=scan(int(s)); pickle.dump(r,open(fn+".t","wb")); os.replace(fn+".t",fn); print(s,*r[:2],len(r[2]),round(time.time()-t),flush=True)
