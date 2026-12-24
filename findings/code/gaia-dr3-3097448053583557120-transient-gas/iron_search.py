
import os,sys
for k in('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS'): os.environ[k]='1'
C=sys.argv[1]; sys.path.insert(0,C)
import numpy as np,pandas as pd,multiprocessing as mp,crumbs_lib as cl
cl.LINES.update({'Fe4924':(4925.31,4890,4958,3),'Fe5018':(5019.84,4985,5055,3),'Fe5169':(5170.47,5136,5205,3),'Si6347':(6348.86,6315,6385,3)})
cl.ARMOF.update({'Fe4924':'B','Fe5018':'B','Fe5169':'B','Si6347':'R'})
F=np.load(C+'/flux.npy',mmap_mode='r');V=np.load(C+'/ivar.npy',mmap_mode='r');F2=np.load(C+'/extra/flux.npy',mmap_mode='r');V2=np.load(C+'/extra/ivar.npy',mmap_mode='r')
A=pd.read_pickle(C+'/all.pkl')[['row','src','snB']]; vg=np.arange(-1500,1501,20.)
def job(a):
    r=A.loc[a]; f,v=(F,V) if r.src=='main' else (F2,V2); f=np.array(f[r.row]);v=np.array(v[r.row]); o={'A':a}
    s=[];
    for n in ('Fe4924','Fe5018','Fe5169'):
        x=cl.scan(f,v,n,sig=1.1,vg=vg)
        if x is None: return o
        s.append(x[0]/x[1]); o[n]=x
    S=np.array(s); c=S.sum(0)/np.sqrt(3); k=np.abs(vg)<=300; j=np.nanargmax(np.where(k,c,-99)); o['fe']=c[j];o['v']=vg[j];o['mn']=S[:,j].min()
    kk=np.abs(vg)>600; o['fake']=np.nanmax(np.where(kk&(np.abs(vg)<=1200),c,np.nan)); o['neg']=np.nanmax(np.where(k,-c,np.nan))
    for n in ('Fe4924','Fe5018','Fe5169'): x=o[n]; o[n]=x[0][j]; o[n+'e']=x[1][j]
    x=cl.scan(f,v,'CaK',sig=1.0,vg=vg); 
    if x is not None: o['K'],o['Ke']=x[0][j],x[1][j]
    x=cl.scan(f,v,'Si6347',sig=1.1,vg=vg)
    if x is not None: o['Si'],o['Sie']=x[0][j],x[1][j]
    return o
if __name__=='__main__':
    ix=A.index[A.snB>4]
    with mp.Pool(4) as p: R=p.map(job,ix,chunksize=100)
    pd.DataFrame(R).to_pickle(C+'/fe.pkl'); print('done',len(R))
