import sys,os; sys.path.insert(0,os.getcwd())
from gone import *
def one(pix):
    C=["ra","dec","w1mpro","w2mpro"]; old=load(pix,1,C+["cc_flags","qual_frame","n_allwise","w1mpro_allwise","w2mpro_allwise"]); 
    d=old[(old.qual_frame>0)&(old.w1mpro<13.6)&(old.w1mpro>5)&~old.cc_flags.str[:2].str.contains("[DPHO]")&(old.n_allwise>0)]
    d=d[(d.w1mpro_allwise-d.w2mpro_allwise)>.6]
    if not len(d): return pd.DataFrame()
    d=d.assign(spot=hp.ang2pix(2**15,d.ra,d.dec,lonlat=True))
    g=d.groupby(["spot","w1mpro_allwise","w2mpro_allwise"]).agg(n=("ra","size"),ra=("ra","median"),dec=("dec","median"),w1=("w1mpro","median"),w2=("w2mpro","median")).reset_index()
    g=g[(g.n>=6)&(g.w1<13)&((g.w1-g.w2)>.8)].reset_index(drop=True)
    if not len(g): return g
    now=load(pix,10,C); T=cKDTree(sky(now)); q=T.query_ball_point(sky(g),3.5*ARC); m1=now.w1mpro.to_numpy(float); m2=now.w2mpro.to_numpy(float)
    g["n24"]=[len(k) for k in q]; g["n1"]=[np.nanmedian(m1[k]) if k else np.nan for k in q]; g["n2"]=[np.nanmedian(m2[k]) if k else np.nan for k in q]; g["patch"]=pix; return g
import json,random
O=json.load(open('order.json')); O=[p[0] if isinstance(p,list) else p for p in O]; ps=O[-5000:]; random.Random(28).shuffle(ps); ps=ps[:900]
k,m=int(sys.argv[1]),int(sys.argv[2]); t=time.time(); out=[]
for p in ps[k::m]:
    try: out.append(one(p))
    except Exception as e: print(p,repr(e)[:80],flush=True)
    pd.concat(out).to_pickle(f'agnhi_{k}.pkl'); print(p,len(out),round(time.time()-t),flush=True)
    if time.time()-t>900: break
