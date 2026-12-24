
import glob,os,sys,time,numpy as np,pandas as pd
from scipy.spatial import cKDTree
from concurrent.futures import ProcessPoolExecutor
D='.cache/bulk/'
R=lambda s:2*np.sin(np.radians(s/3600)/2)
def v3(ra,de): a,d=np.radians(ra),np.radians(de); return np.c_[np.cos(d)*np.cos(a),np.cos(d)*np.sin(a),np.sin(d)]
GF=[tuple(map(int,os.path.basename(f)[2:-8].split('_'))) for f in glob.glob(D+'g_*.parquet')]
def one(a):
    k,p=a; t=pd.read_parquet(f'.cache/bulk2/t_{k}_{p}.parquet'); 
    sel=(t.ph_qual.str[0].isin(list('AB')))&(t.cc_flg=='000'); n0=len(t); t=t[sel].reset_index(drop=True)
    fs=[(q,s) for q,s in GF if (s>>2*(q-k)==p if q>=k else p>>2*(k-q)==s)]
    G=[]
    for q,s in fs:
        g=pd.read_parquet(f'{D}g_{q}_{s}.parquet')
        if q<k: g=g[(g._healpix_29.values>>2*(29-k))==p]
        G.append(g)
    if not len(t): return n0,0,t
    if not G: t['g']=np.nan; t['sep']=np.nan; return n0,len(t),t
    g=pd.concat(G); T=cKDTree(v3(g.ra.values,g.dec.values)); gm=g.phot_g_mean_mag.values
    d,i=T.query(v3(t.ra.values,t.decl.values),k=3,distance_upper_bound=R(3.0)); m=np.where(np.isfinite(d),np.r_[gm,99][np.minimum(i,len(gm))],99)
    t['g']=m.min(1); t['sep']=np.degrees(d[:,0])*3600
    exp=t.j_m+0.3+1.9*(t.j_m-t.k_m).clip(0.2,None)           # rough expected Gaia G
    u=t[(t.g-exp>3.0)&(t.ph_qual=='AAA')&(t.j_m-t.k_m<1.6)].copy(); u['exp']=exp[u.index]; h=np.histogram((t.g-exp)[t.g<90],np.arange(-6,8,.25))[0]
    return n0,len(t),u,h
if __name__=='__main__':
    J=[tuple(map(int,os.path.basename(f)[2:-8].split('_'))) for f in glob.glob('.cache/bulk2/t_*.parquet')]; J.sort(key=lambda a:a[0]); t0=time.time(); U=[]; n=c=0; H=0
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(one,J):
            n+=r[0]; c+=r[1]; U.append(r[2]); H=H+(r[3] if len(r)>3 else 0)
    U=pd.concat(U); U.to_parquet('.cache/deep1.parquet'); np.save('.cache/hist2.npy',H); print(n,c,len(U),round(time.time()-t0)); print(H)
