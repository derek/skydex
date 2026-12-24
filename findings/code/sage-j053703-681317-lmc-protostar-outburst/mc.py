"""Star Hunter erupt hunt 15 search: stars in the Magellanic Clouds that are brighter in the last NEOWISE year (2023-24) than in the first (2013-14) or in 2010 (AllWISE).
Deeper than the card (which stops at W1 = 13), because the Clouds sit near the pole of WISE's orbit and get hundreds of visits a year."""
import sys,os,time,pickle,numpy as np,pandas as pd,healpy as hp,pyarrow.parquet as pq,pyarrow.compute as pc,warnings
warnings.filterwarnings("ignore"); sys.path.insert(0,os.getcwd()); import erupt; from erupt import sky,ARC,cKDTree
COLS=["ra","dec","mjd","w1mpro","w2mpro","w1snr","w2snr","cc_flags","qual_frame","n_allwise","w1mpro_allwise","w2mpro_allwise"]
def load(pix,y,cols=COLS):
    for k in range(5):
        try:
            f=pq.ParquetFile(erupt.Web(erupt.S3+f"year{y}/neowiser-healpix_k5-year{y}.parquet/healpix_k0={pix>>10}/healpix_k5={pix}/part0.snappy.parquet")); t=f.read(columns=cols,use_threads=False); break
        except Exception as e: er=e; t=None; time.sleep(2+2*k)
    if t is None: raise er
    t=t.filter(pc.greater(t["qual_frame"],0)); t=t.filter(pc.invert(pc.match_substring_regex(pc.utf8_slice_codeunits(t["cc_flags"].cast("string"),0,2),"[DPHO]")))
    return t.drop_columns(["cc_flags","qual_frame"]).to_pandas()
def spots(d):
    d["spot"]=hp.ang2pix(2**16,d.ra.values,d.dec.values,lonlat=True); return d.groupby("spot")
def scan(pix):
    now=load(pix,11); g=spots(now).agg(n=("ra","size"),ra=("ra","median"),dec=("dec","median"),w1=("w1mpro","median"),w2=("w2mpro","median"),s2=("w2snr","median"),aw1=("w1mpro_allwise","median"),aw2=("w2mpro_allwise","median"),na=("n_allwise","median"))
    vis=np.percentile(g.n[g.w1<13],75) if (g.w1<13).sum()>20 else 12; g=g[(g.n>=max(5,.12*vis))&(g.w1>5)]; ns=int((g.w1<15).sum())
    old=load(pix,1); o=spots(old).agg(o1=("w1mpro","median"),o2=("w2mpro","median"),no=("ra","size")); g=g.join(o); g["na"]=g.na.fillna(0)
    d1=g.o1-g.w1; d2=g.o2-g.w2; e1=g.aw1-g.w1; e2=g.aw2-g.w2
    c=g[((g.w2<14.6)|(g.w1<14.8))&(((d2>=.6)&(g.w2<14.6))|(d1>=.8)|((e2>=.7)&(g.w2<14.6))|(e1>=.9)|((g.no.fillna(0)<.1*vis)&(g.n>=.4*vis)))].copy()
    T=cKDTree(sky(old)); N=cKDTree(sky(now)); R=[]
    ow1,ow2,nw1,nw2=old.w1mpro.values,old.w2mpro.values,now.w1mpro.values,now.w2mpro.values
    med=lambda a: np.nanmedian(a) if np.isfinite(a).sum()>=3 else np.nan
    c=c.sort_values("w2").reset_index(); used=[]
    for x in c.itertuples():
        if any(np.hypot((x.ra-a)*np.cos(np.radians(x.dec)),x.dec-b)*3600<5 for a,b in used): continue
        used.append((x.ra,x.dec)); v=hp.ang2vec(x.ra,x.dec,lonlat=True); i=T.query_ball_point(v,2.5*ARC); j=N.query_ball_point(v,2.5*ARC)
        R.append(dict(ra=np.median(now.ra.values[j]),dec=np.median(now.dec.values[j]),w1=med(nw1[j]),w2=med(nw2[j]),n24=len(j),o1=med(ow1[i]),o2=med(ow2[i]),n14=len(i),aw1=x.aw1 if x.na else np.nan,aw2=x.aw2 if x.na else np.nan,patch=pix,visits=vis))
    c=pd.DataFrame(R)
    if len(c):
        c["d1"]=c.o1-c.w1; c["d2"]=c.o2-c.w2; c["e1"]=c.aw1-c.w1; c["e2"]=c.aw2-c.w2
        c=c[(c.d2>=.6)|(c.d1>=.8)|(c.e2>=.7)|(c.e1>=.9)|((c.n14<.1*c.visits)&(c.n24>=.4*c.visits))]
    return ns,vis,c
if __name__=="__main__":
    t=time.time(); s=sys.argv[1]; fn=f"pk/{s}.pkl"
    try: r=scan(int(s)); pickle.dump(r,open(fn+".t","wb")); os.replace(fn+".t",fn); print(s,r[0],round(r[1]),len(r[2]),round(time.time()-t),flush=True)
    except Exception as e: print(s,"ERR",repr(e)[:200],flush=True)
