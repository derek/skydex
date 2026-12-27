
# measure 8 empty spots 3.2 arcsec around each light with the very same static-sky method, after taking the light itself out
import sys,os,pickle,math,copy; C=os.environ['CS_WORKDIR']+'/.cache/'; sys.path.insert(0,C+'code')
import numpy as np,pandas as pd,vet,smp
from multiprocessing import Pool
M=pd.read_csv(C+'master.csv',dtype={'id':str}).set_index('id')
def job(a):
    o,k=a; z=M.loc[o]; S=pickle.load(open(C+f'st_{o}.pkl','rb')); T=pd.read_csv(C+f'lc_{o}.csv'); inf=pickle.load(open(C+f'inf_{o}.pkl','rb')); q0=np.array([inf['e'],inf['n']]); t=k*math.pi/4; off=np.array([3.2*math.cos(t),3.2*math.sin(t)]); R=[]
    for s in S:
        r=T[(T.exp==s['exp'])&(T.kind=='on')]
        if len(r):
            h=s['im'].shape[0]; yy,xx=np.mgrid[0:h,0:h]; q=s['J']@q0; P=smp.spline_filter(s['P'],order=3); s=dict(s); s['im']=s['im']-r.flux.iloc[0]*smp.psf_at(P,xx-s['x']-q[0],yy-s['y']-q[1])
        d=s['J']@off; s=dict(s); [s.pop(k_,None) for k_ in ('Pf','_A','_B')]; s['x']+=d[0]; s['y']+=d[1]; R.append(s)
    B,_,_=vet.run(o,None,z.ra,z.dec,z.lo,z.hi,S=R); B['spot']=k; return B
if __name__=='__main__':
    J=[(o,k) for o in sys.argv[1:] for k in range(8)]
    with Pool(3) as p: pd.concat(p.map(job,J,chunksize=1)).to_csv(C+'blank_spots.csv',index=False)
    print('END')
