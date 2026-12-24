# injection-recovery: Betelgeuse-shaped fades into the real plate series of every star
import sys;sys.path.insert(0,'code')
from det import *;import glob,os
from multiprocessing import Pool
def shape(t,D,T):  # t days from minimum; fall ~0.55T, rise ~0.45T FWHM-like asymmetric gaussian (Betelgeuse 2019-20: ~150-200 d FWHM)
    s=np.where(t<0,T*0.6,T*0.4)/1.1774
    return D*np.exp(-0.5*(t/s)**2)
def f(p):
    k=os.path.basename(p)[:-4]
    try:
        x,_,d=pd.read_pickle(p);c=clean(d)
    except Exception:return []
    if c is None:return []
    g=c[1].sort_values('jd');rng=np.random.default_rng(int(k[2:]));o=[]
    for D,T in((0.6,170),(1.0,170),(1.5,170),(1.0,600)):
        for _ in range(4):
            C=rng.uniform(g.jd.min()+1000,g.jd.max()-1000);h=g.copy();h['m']=h.m+shape(h.jd-C,D,T)
            e,_=events(win(h));o.append((k,D,T,2000+(C-2451545)/365.25,any(abs(q['jd']-C)<max(200,T/2) for q in e)))
    return o
if __name__=='__main__':
    with Pool(4) as p:R=[x for r in p.imap_unordered(f,sorted(glob.glob('work/lc/mb*.pkl')),chunksize=6) for x in r]
    r=pd.DataFrame(R,columns='k D T yr ok'.split());r.to_csv('work/inj.csv',index=False)
    print(r.groupby(['D','T']).ok.agg(['mean','size']));print(r.assign(dec=(r.yr//10)*10).pivot_table(index='dec',columns=['D','T'],values='ok').round(2))
