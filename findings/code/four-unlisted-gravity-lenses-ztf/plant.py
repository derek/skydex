"""Plant made-up lens flares in real curves and count how many the whole search returns. python plant.py <seconds>"""
import os,sys;os.environ['OPENBLAS_NUM_THREADS']='1';W=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,W)
import numpy as np,pandas as pd,pickle,csv,time
from multiprocessing import Pool
END=time.time()+float(sys.argv[1]) if len(sys.argv)>1 else 0
def par(ra,de):
    # same made-up lens for every filter of one star: seeded by its place in a 4 arcsec cell
    c=np.cos(np.radians(de));k=(np.floor(ra*c*900).astype(np.int64)*7919+np.floor(de*900).astype(np.int64)*104729)
    r=[]
    for m in range(5):
        x=(k*(2654435761+2*m*7907)+m*97531)&0xffffffff;x^=x>>15;x=(x*2246822519)&0xffffffff;x^=x>>13;r.append(x/4294967296)
    r=np.array(r);return r[0]<.04,58250+r[1]*(60930-58250),np.exp(np.log(5)+r[2]*np.log(30)),r[3]
def job(a):
    import scanlib as L,vet as V,triage as T
    from concurrent.futures import ThreadPoolExecutor
    if time.time()>END: return None
    o,p=a;tr=[]
    def inj(off,t,m,flt,oid,ra,de):
        s,t0,te,u0=par(ra,de);n=len(oid);k=np.repeat(np.arange(n),np.diff(off));w=s[k];kk=k[w];u=((t[w]-t0[kk])/te[kk])**2+u0[kk]**2;m[w]=m[w]-2.5*np.log10((u+2)/np.sqrt(u*(u+4)))
        for i in np.where(s&(flt==2)&(np.diff(off)>=40))[0]:
            a,b=off[i],off[i+1];mm=m[a:b]+2.5*np.log10((lambda u:(u+2)/np.sqrt(u*(u+4)))(((t[a:b]-t0[i])/te[i])**2+u0[i]**2));tr.append((int(oid[i]),ra[i],de[i],float(np.median(mm)),t0[i],te[i],u0[i],int((np.abs(t[a:b]-t0[i])<te[i]).sum())))
        return m
    try:R,I=L.process(o,p,ThreadPoolExecutor(6),inject=inj)
    except Exception as e:return ('err',repr(e))
    F={}
    T_=pd.DataFrame(tr,columns=['oid','ra','dec','med','t0','te','u0','npk']);T_['s1']=T_.oid.isin([r['oid'] for r in R]);ids=set(T_.oid)
    R=[r for r in R if r['oid'] in ids and r['lc'] is not None];
    if len(R)>400:R=[R[i] for i in np.random.default_rng(1).choice(len(R),400,replace=False)]
    T_['tried']=~T_.s1|T_.oid.isin([r['oid'] for r in R])
    Z=[]
    for r in R:
        try:z=V.one(r,par=False)
        except Exception:z=None
        if z:z['scat']=r['scat'];z['oid']=r['oid'];Z.append(z)
    O=pd.DataFrame(Z);O['noisy']=O.scat/T.typ(O.med);O['colour']=[(g-r)/np.hypot(np.hypot(ge,re),.05*max(abs(r),.1)) if g==g and r==r else np.nan for g,r,ge,re in zip(O.fs_g,O.fs_r,O.fse_g,O.fse_r)]
    C=T.clean(O);T_['ok']=T_.oid.isin(C.oid);M=C.set_index('oid')
    for a,b in (('t0','t0'),('te','te'),('u0','u0')):T_['fit_'+a]=T_.oid.map(M[b][~M.index.duplicated()])
    T_['p']=p;pickle.dump(T_,open(f'{W}/plant_{o}_{p}.pkl','wb'));return (p,len(T_),int(T_.s1.sum()),int(T_.ok.sum()),round(time.time()))
if __name__=='__main__':
    J=[(int(r['Norder']),int(r['Npix'])) for r in csv.DictReader(open(W+'/ranked.csv')) if abs(float(r['b']))>7.27][:300]
    J=[J[i] for i in np.random.default_rng(19).choice(300,16,replace=False)]
    with Pool(4,maxtasksperchild=1) as P:
        for z in P.imap_unordered(job,J,chunksize=1):print(z,flush=True)
