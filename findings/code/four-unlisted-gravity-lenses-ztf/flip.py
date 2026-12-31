"""Control: turn every curve upside down (dips become rises) and run the whole search on it. A clean search should find no lenses."""
import os,sys;os.environ['OPENBLAS_NUM_THREADS']='1';W=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,W)
import numpy as np,pandas as pd,pickle,csv
from multiprocessing import Pool
def job(a):
    import scanlib as L,vet as V,triage as T
    from concurrent.futures import ThreadPoolExecutor
    o,p=a
    def inj(off,t,m,flt,oid,ra,de):
        for i in range(len(oid)):
            x=m[off[i]:off[i+1]];g=x>0
            if g.sum()>3:q=np.median(x[g]);m[off[i]:off[i+1]]=np.where(g,2*q-x,x)
        return m
    try:R,I=L.process(o,p,ThreadPoolExecutor(6),inject=inj)
    except Exception as e:return ('err',repr(e))
    if not R:return(p,I['ngood'],0,0)
    d=V.select(R);s=d[d.has&(d['same']<=4)];Z=[]
    for i in s.i:
        try:z=V.one(R[i],par=False)
        except Exception:z=None
        if z:z['scat']=R[i]['scat'];Z.append(z)
    if not Z:return(p,I['ngood'],0,0)
    O=pd.DataFrame(Z)
    for k in('fs_g','fs_r','fse_g','fse_r'):
        if k not in O:O[k]=np.nan
    O['noisy']=O.scat/T.typ(O.med);O['colour']=[(g-r)/np.hypot(np.hypot(ge,re),.05*max(abs(r),.1)) if g==g and r==r else np.nan for g,r,ge,re in zip(O.fs_g,O.fs_r,O.fse_g,O.fse_r)]
    C=T.clean(O);C=C.assign(gain=C.chi_flare-C.chi);C.to_pickle(f'{W}/flip_{o}_{p}.pkl');return (p,I['ngood'],len(C),int((C.gain>12).sum()),C[C.gain>12][['ra','dec','t0','te','Aobs','gain']].round(2).values.tolist())
if __name__=='__main__':
    J=[(int(r['Norder']),int(r['Npix'])) for r in csv.DictReader(open(W+'/ranked.csv')) if abs(float(r['b']))>7.27][:300]
    J=[J[i] for i in np.random.default_rng(19).choice(300,16,replace=False)]
    with Pool(4,maxtasksperchild=1) as P:
        for z in P.imap_unordered(job,J,chunksize=1):print(z,flush=True)
    n=[len(pd.DataFrame(V_)) for V_ in []]
    C=pd.read_pickle(W+'/clean.pkl');T_=pd.read_pickle(W+'/triage.pkl').set_index('oid').p;C['p']=C.oid.map(T_[~T_.index.duplicated()]);print('right way up, same patches:',len(C[C.p.isin([j[1] for j in J])]),(C[C.p.isin([j[1] for j in J])].gain>12).sum())
