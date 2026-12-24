
import glob,os,sys,time,numpy as np,pandas as pd
from scipy.spatial import cKDTree
from concurrent.futures import ProcessPoolExecutor
D='.cache/bulk/'
R=lambda s:2*np.sin(np.radians(s/3600)/2)
def v3(ra,de): a,d=np.radians(ra),np.radians(de); return np.c_[np.cos(d)*np.cos(a),np.cos(d)*np.sin(a),np.sin(d)]
GF=[tuple(map(int,os.path.basename(f)[2:-8].split('_'))) for f in glob.glob(D+'g_*.parquet')]

def go(a):
    q,s=a; g=pd.read_parquet(f'{D}g_{q}_{s}.parquet'); 
    if not len(g): return None
    G=v3(g.ra.values,g.dec.values); c=G.mean(0); c/=np.linalg.norm(c); rad=np.max(np.linalg.norm(G-c,axis=1))+R(40)
    i=np.array(T.query_ball_point(c,rad),int)
    if not len(i): return None
    t=cKDTree(G); d,j=t.query(V[i],k=8,distance_upper_bound=R(20)); d=np.degrees(d)*3600; gm=np.r_[g.phot_g_mean_mag.values,99.]; m=gm[np.minimum(j,len(g))]
    ok=m<U.exp.values[i][:,None]+2; near=np.where(ok,d,99).min(1); w3=np.where(d<3,m,99).min(1)
    return i,near,w3
U=pd.read_parquet('.cache/deep1.parquet').reset_index(drop=True); V=v3(U.ra.values,U.decl.values); T=cKDTree(V)
if __name__=='__main__':
    t0=time.time(); near=np.full(len(U),99.); w=near.copy()
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(go,GF,chunksize=8):
            if r is not None: np.minimum.at(near,r[0],r[1]); np.minimum.at(w,r[0],r[2])
    U['near']=near; U['g3']=w; U['jk']=U.j_m-U.k_m; U.to_parquet('.cache/deep2.parquet'); print(len(U),round(time.time()-t0))
