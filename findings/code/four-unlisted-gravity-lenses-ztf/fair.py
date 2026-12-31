"""Fair comparison: the lopsided flare may now rise as high as it likes (vet.py capped it at 2.05 times rest, which made bright flares look too much like lenses)."""
import os,sys;os.environ['OPENBLAS_NUM_THREADS']='1';W=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,W);sys.path.insert(0,'.')
import numpy as np,pandas as pd,pickle
from multiprocessing import Pool
def job(r):
    import vet as V,fit_flares as F
    try:
        p0=[r['t0_'],np.log(r['te_']),r['u0_']];C=[(d['t'],d['F'],d['sg']) for d in V.prep(r['lc'],p0)];t0,te=r['t0_'],r['te_']
        a=F.fit(F.lens,C,[p0,[t0,np.log(te*.6),.3],[t0,np.log(te*1.5),.3]],[t0-1.5*te-10,0,0],[t0+1.5*te+10,6.8,2]);p=a.x;T=np.exp(p[1])
        q=F.fit(F.flare,C,[[p[0],np.log(T*.6),np.log(T*.6),1.2],[p[0]-T/4,np.log(T*.2),np.log(T*.8),1.],[p[0]+T/4,np.log(T*.8),np.log(T*.3),1.5]],[p[0]-T-10,-1,-1,.5],[p[0]+T+10,6.5,6.5,4])
        return r['oid'],2*a.cost,2*q.cost
    except Exception:return r['oid'],np.nan,np.nan
if __name__=='__main__':
    import vet as V
    C=pd.read_pickle(W+'/clean.pkl').drop_duplicates('oid').set_index('oid');R,_=V.loadall();J=[]
    for r in R:
        if r['oid'] in C.index and r['lc'] is not None:
            c=C.loc[r['oid']];r.update(t0_=c.t0,te_=c.te,u0_=c.u0);J.append(r)
    print(len(C),len(J))
    with Pool(4) as P:X=pd.DataFrame(P.map(job,J,chunksize=4),columns=['oid','chi_l','chi_f']).drop_duplicates('oid').set_index('oid')
    C['fair']=X.chi_f-X.chi_l;C['chi_l']=X.chi_l;C['chi_f_fair']=X.chi_f;C.reset_index().to_pickle(W+'/fair.pkl')
