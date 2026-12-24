# Control: repeat the spectrum fit at blank spots near the target, using the same SPHEREx pictures
import sys; sys.path.insert(0,'./code')
import pickle,numpy as np,h3base as h3,warnings; from multiprocessing import Pool
warnings.filterwarnings('ignore')
tag,ra,dec,w1,w2=sys.argv[1],*map(float,sys.argv[2:6]); N=int(sys.argv[6])
o=pickle.load(open(f'./sx/{tag}.pkl','rb')); nb=o['near'].copy(); nb.loc[len(nb)]=dict(source_name='target',ra=ra,dec=dec,w1=w1,w2=w2,sep=0)
rg=np.random.default_rng(5); S=[]
while len(S)<N:
    r0=rg.uniform(14,33); a=rg.uniform(0,2*np.pi); c=np.cos(np.radians(dec)); x=ra+r0*np.cos(a)/3600/c; y=dec+r0*np.sin(a)/3600
    s=np.hypot((nb.ra-x)*c,nb.dec-y)*3600
    if s.min()>10 and all(np.hypot((x-p[0])*c,y-p[1])*3600>4 for p in S): S.append((x,y))
def ctl(p):
    F=[]
    for r in o['raw']:
        if 'err' in r: continue
        try: q=h3.fit(r,p[0],p[1],nb)
        except Exception: q=None
        if q: F.append((q['lam'],float(q['f'][0])*1000,float(q['e'][0])*1000))
    return p,np.array(F)
if __name__=='__main__':
    with Pool(4) as P: R=P.map(ctl,S,chunksize=1)
    pickle.dump(R,open(f'./fig/blank_{tag}.pkl','wb')); print(len(R))
