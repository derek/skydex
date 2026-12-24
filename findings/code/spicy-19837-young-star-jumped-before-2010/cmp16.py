"""Star Hunter erupt hunt 16 search: stars at least 0.9 magnitudes brighter at 4.6 um in WISE (2010, AllWISE) than in Spitzer (2004-09, 4.5 um).
Spitzer lists: all stars brighter than 12.1 at 4.5 um. WISE: 7 < W2 < 11.1. Spitzer light within 7 arcsec is added up, because WISE blurs it together."""
import glob,os,sys,numpy as np,pandas as pd,healpy as hp
from scipy.spatial import cKDTree
from multiprocessing import Pool
V=lambda r,d: hp.ang2vec(np.asarray(r,float),np.asarray(d,float),lonlat=True); A=np.pi/180/3600
def load_sp():
    L=[]
    for p in glob.glob("gl/*.pkl"):
        d=pd.read_pickle(p)[["ra","dec","mag3_6","mag4_5"]].astype("f8"); d["src"]=os.path.basename(p)[:-4]; L.append(d)
    s=pd.concat(L,ignore_index=True); s=s[(s.mag4_5>0)&(s.mag4_5<30)]; s["pix"]=hp.ang2pix(32,s.ra.values,s.dec.values,nest=True,lonlat=True); return s
def one(p):
    f=f"aw/{p}.pkl"
    if not os.path.exists(f): return p,0,0,None
    nb=[G[x] for x in [p]+list(hp.get_all_neighbours(32,p,nest=True)) if x in G]; s=pd.concat(nb); a=G[p]
    s=s[(s.dec>a.dec.min()-.06)&(s.dec<a.dec.max()+.06)]; w=pd.read_pickle(f)
    w=w[(w.w2mpro>7)&(w.w2mpro<11.1)&w.w2sigmpro.notna()&~w.cc_flags.str[1].isin(list("DPHO"))&(w.w1mpro>6)].copy()
    if len(w)==0 or len(s)<50: return p,0,0,None
    # surveyed area: this 3.4-arcmin cell and its neighbours hold Spitzer stars (at least 7 of the 9)
    occ=np.unique(hp.ang2pix(2048,s.ra.values,s.dec.values,nest=True,lonlat=True)); q=hp.ang2pix(2048,w.ra.values,w.dec.values,nest=True,lonlat=True)
    n9=np.isin(q,occ).astype(int)+np.isin(hp.get_all_neighbours(2048,q,nest=True),occ).sum(0); w=w[n9>=8]
    if len(w)==0: return p,0,0,None
    T=cKDTree(V(s.ra,s.dec)); P=V(w.ra,w.dec); d,i=T.query(P,k=12,distance_upper_bound=7*A); ok=np.isfinite(d)
    z=lambda c: np.where(ok,np.nan_to_num(10**(-.4*np.append(s[c].values,99)))[np.minimum(i,len(s))],0).sum(1)
    f4,f3=z("mag4_5"),z("mag3_6"); w["sp45"]=np.where(f4>0,-2.5*np.log10(np.maximum(f4,1e-9)),np.nan); w["sp36"]=np.where(f3>0,-2.5*np.log10(np.maximum(f3,1e-9)),np.nan)
    w["n_sp"]=ok.sum(1); w["near_as"]=d[:,0]/A; w["rise45"]=np.where(w.sp45.isna(),12.1,w.sp45)-w.w2mpro; w["rise36"]=w.sp36-w.w1mpro; w["patch"]=p
    return p,len(w),int((w.near_as<2.5).sum()),w[w.rise45>=.9]
if __name__=="__main__":
    s=load_sp(); print("spitzer rows",len(s)); G=dict(list(s.groupby("pix"))); del s
    with Pool(4) as po: R=po.map(one,sorted(G),chunksize=4)
    N=pd.DataFrame([r[:3] for r in R],columns=["patch","compared","matched"]); C=pd.concat([r[3] for r in R if r[3] is not None],ignore_index=True).drop_duplicates("designation")
    N.to_csv("patch_counts.csv",index=False); C.to_pickle("flags.pkl"); print(N[["compared","matched"]].sum().to_dict(),(N.compared>0).sum(),"flags",len(C))
    print("by rise",[(t,int((C.rise45>=t).sum())) for t in(.9,1.2,1.5,2)]," no Spitzer star",int(C.sp45.isna().sum())," good fit",int((C.w2rchi2<3).sum()))
