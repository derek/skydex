
import sys,os; os.environ['OPENBLAS_NUM_THREADS']='1'; sys.path.insert(0,'work'); import numpy as np,pandas as pd,det,pickle
from multiprocessing import Pool
W='work/'; J=pd.read_csv(W+'jobs.csv')
def one(a):
    sid,s=a; fn=W+f'cut/{sid}_{s}.npz'
    if not os.path.exists(fn): return None
    try:
        t,y,b,F0=det.lc2(np.load(fn)); O={}
        for D in (.3,.5,.75,1.1):
            B=det.bump(t,y,D,step=.06,npoly=2)
            if len(B)<25: continue
            v=B[:,1]-np.median(B[:,1]); O[D]=(B[:,0],B[:,1],1.4826*np.median(abs(v)))
        return sid,s,F0,O
    except Exception as e: return None
if __name__=='__main__':
    with Pool(4) as p: R=[r for r in p.imap_unordered(one,list(zip(J.source_id,J.s)),chunksize=8) if r]
    pickle.dump(R,open(W+'grid2.pkl','wb')); print(len(R))
