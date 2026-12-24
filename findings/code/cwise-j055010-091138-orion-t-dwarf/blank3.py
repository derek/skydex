# Control: the same spectrum fit at blank spots near the target, same SPHEREx pictures; score = match to a mean T dwarf spectrum
import sys; sys.path.insert(0,'work/code')
import pickle,numpy as np,pandas as pd,h3base as h3,warnings,json; from multiprocessing import Pool
warnings.filterwarnings('ignore')
tag,ra,dec,N=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4])
o=pickle.load(open(f'work/sx/{tag}.pkl','rb')); nb=o['near'].copy(); nb.loc[len(nb)]=dict(source_name='target',ra=ra,dec=dec,w1=16.8,w2=15.2,sep=0)
rg=np.random.default_rng(5); S=[]; k=0
while len(S)<N and k<200000:
    k+=1; r0=rg.uniform(12,34); a=rg.uniform(0,2*np.pi); c=np.cos(np.radians(dec)); x=ra+r0*np.cos(a)/3600/c; y=dec+r0*np.sin(a)/3600
    s=np.hypot((nb.ra-x)*c,nb.dec-y)*3600
    if s.min()>(8 if k<100000 else 6) and all(np.hypot((x-p[0])*c,y-p[1])*3600>4 for p in S): S.append((x,y))
def ctl(p):
    F=[]
    for r in o['raw']:
        if 'err' in r: continue
        try: q=h3.fit(r,p[0],p[1],nb)
        except Exception: q=None
        if q: F.append((q['lam'],float(q['f'][0])*1000,float(q['e'][0])*1000))
    return p,np.array(F)
MT={t:pd.read_csv(f'work/known/mean/mean_spectra/spherex_mean_{t}.csv',comment='#') for t in ('T5','T6','T7','T8','T9','Y0-Y1')}
def score(F):
    L,A,E=F.T; ok=np.isfinite(A)&(E>0)&(L>.75); L,A,E=L[ok],A[ok],E[ok]; e=E*max(1,1.4826*np.median(abs(A/E-np.median(A/E))))
    out={}
    for t,m in MT.items():
        c=[x for x in m.columns if 'lam' in x.lower() or 'wave' in x.lower()][0]; fc=[x for x in m.columns if x!=c][0]
        T=np.interp(L,m[c],m[fc]); g=np.ones(len(L),bool)
        for _ in range(3):
            a=(A*T/e**2)[g].sum()/(T*T/e**2)[g].sum(); g=abs(A-a*T)<4*e
        out[t]=(round(a*np.sqrt((T*T/e**2)[g].sum()),2),round((((A-a*T)/e)[g]**2).sum(),1))
    return out
if __name__=='__main__':
    T=np.array([(q['lam'],q['f'][0]*1000,q['e'][0]*1000) for q in o['F']]); print('target',len(T),score(T),flush=True)
    with Pool(4) as P: R=P.map(ctl,S,chunksize=1)
    for p,F in R: print(np.round(p,5),{k:v[0] for k,v in score(F).items()})
    print('best blank',max(max(v[0] for v in score(F).values()) for p,F in R),len(R)); pickle.dump((T,R),open(f'work/fig/blank_{tag}.pkl','wb'))
