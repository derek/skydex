
import sys,os;W=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,W)
os.environ['OPENBLAS_NUM_THREADS']='1'
import vet as V,pandas as pd,numpy as np
from multiprocessing import Pool
K=pd.read_csv(W+'/../known.csv')
def known(ra,de,r=3.):
    c=np.cos(np.radians(de));k=K[(np.abs(K.dec-de)<r/3600)&(np.abs(K.ra-ra)*c<r/3600)];return '; '.join(sorted(set(f'{a}|{b}' for a,b in zip(k.list,k.name))))
def typ(m): return np.interp(m,[13,16,17,18,19,20,21],[.013,.015,.02,.035,.06,.12,.22])
def job(x):
    try: return V.one(x)
    except Exception as e: return None
def go(R,n=2):
    d=V.select(R);s=d[d.has&(d['same']<=4)]
    import pickle
    cf=W+'/fitcache.pkl';C=pickle.load(open(cf,'rb')) if os.path.exists(cf) else {}
    todo=[i for i in s.i if R[i]['oid'] not in C]
    with Pool(n) as p:
        for i,z in zip(todo,p.imap(job,[R[i] for i in todo],chunksize=4)): C[R[i]['oid']]=z
    pickle.dump(C,open(cf,'wb'))
    O=pd.DataFrame([dict(C[R[i]['oid']],idx=int(i)) for i in s.i if C[R[i]['oid']]])
    O['scat']=[R[i]['scat'] for i in O.idx];O['p']=[R[i].get('p') for i in O.idx];O['o']=[R[i].get('o') for i in O.idx]
    O['noisy']=O.scat/typ(O.med);O['known']=[known(a,b) for a,b in zip(O.ra,O.dec)]
    O['colour']=[(g-r)/np.hypot(np.hypot(ge,re),.05*max(abs(r),.1)) if g==g and r==r else np.nan for g,r,ge,re in zip(O.fs_g,O.fs_r,O.fse_g,O.fse_r)]
    return O
def clean(O):
    c=np.minimum(O.chi_flare,O.chi+99);bad=O.cin/O.cout.clip(1,None)
    return O[(O.noisy<2.2)&(bad<2)&(O.nl>=3)&(O.nr>=3)&(O.npk>=2)&(O.nin>=12)&(O.Aobs>.2)&(O.u0<1.2)&(O.colour.abs().fillna(0)<4)&(O.chi-O.chi_flare<35)&(O.te<400)&(O.second<12)]
if __name__=='__main__':
    R,I=V.loadall();O=go(R);O.to_pickle(W+'/triage.pkl');C=clean(O).sort_values('t0')
    print(len(I),I[['nr','ngood','n1','n2']].sum().to_dict(),len(O),len(C))
    pd.set_option('display.width',330);pd.set_option('display.max_columns',60);pd.set_option('display.max_colwidth',90)
    print(C[['ra','dec','med','noisy','t0','te','te_err','u0','Aobs','fs_g','fs_r','cin','cout','nin','nl','nr','npk','second','chi','chi_flare','chi_par','known']].round(2).to_string())
