
import os,sys
for k in('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ[k]='1'
import numpy as np,pandas as pd,multiprocessing as mp
cK=299792.458
W=7520+0.8*np.arange(2881); L0=np.array([8500.35,8544.44,8664.52]); LO,HI=8330,8850
MM=(W>=LO)&(W<=HI); w=W[MM]; SG=np.array([1.8,3.5,6.,9.,13.])
OFF=np.array([0,-80.,80.,-140.,150.]); DV=np.arange(-300,301,50.)
x=(w-w.mean())/(np.ptp(w)/2); P=np.vander(x,5)
TT=np.array([[[np.exp(-.5*((w[:,None]-(l*(1+DV/cK)+o))/sg)**2) for l in L0] for o in OFF] for sg in SG]).transpose(0,1,2,4,3) # sg,off,line,v,pix
sh=TT.shape; TF=TT.reshape(-1,len(w)).T
def sl(A,i): return A[i] if A.shape[1]==len(w) else A[i,-2881:][MM]
def norm(f,iv):
    f=f.astype(float); iv=iv.astype(float); s=np.sqrt(np.where(np.isfinite(iv)&(iv>0),iv,0)); f=np.where((s>0)&np.isfinite(f),f,0)
    if (s>0).mean()<.8: return None
    k=s>0
    for _ in range(4):
        c=np.linalg.lstsq(P[k]*s[k,None],f[k]*s[k],rcond=None)[0]; r=(f-P@c)*s; q=max(1,1.48*np.median(np.abs(r[k]))); k=(s>0)&(np.abs(r)<3*q)
    c=P@c
    if np.min(c)<=0: return None
    return f/c-1,s*c
def scan(y0,ss,sysm=None):
    if sysm is not None: y0=np.where(ss>0,y0-sysm[0],0); ss=ss/sysm[1]
    Q,_=np.linalg.qr(P*ss[:,None]); y=y0*ss; y=y-Q@(Q.T@y); T=TF*ss[:,None]; T=T-Q@(Q.T@T); tt=(T*T).sum(0); ok=tt>1e-10
    A=np.where(ok,(T.T@y)/np.where(ok,tt,1),0).reshape(sh[:-1]); E=np.where(ok,1/np.sqrt(np.where(ok,tt,1)),1e9).reshape(sh[:-1])
    S=(A/E**2).sum(2)/np.sqrt((1/E**2).sum(2)); M=(A/E).min(2)  # sg,off,v
    o={'snz':np.median(ss)}
    for j in range(len(OFF)):
        # score requires all three lines: total limited by weakest line
        c=np.where(M[:,j]>1.0,S[:,j],-99); a,b=np.unravel_index(np.argmax(c),c.shape); n='s%d'%j
        o[n]=S[a,j,b]; o[n+'min']=M[a,j,b]; o[n+'sg']=SG[a]; o[n+'v']=DV[b]; o[n+'tot']=S[:,j].max(); o[n+'neg']=-S[:,j].min()
        if j==0:
            k=np.sqrt(2*np.pi)*SG[a]
            for q in range(3): o['ew%d'%q]=A[a,j,q,b]*k; o['er%d'%q]=E[a,j,q,b]*k
    return o
def job(i):
    try:
        z=norm(np.array(sl(F,i)),np.array(sl(V,i)))
        if z is None: return {'i':i}
        return dict(i=i,**scan(z[0],z[1],SYS))
    except Exception as e: return {'i':i,'err':repr(e)}
def nj(i):
    z=norm(np.array(sl(F,i)),np.array(sl(V,i))); return None if z is None else np.array([z[0],z[1]],'f4')
if __name__=='__main__':
    D=sys.argv[1]; SYS=None; F=np.load(D+'/flux.npy',mmap_mode='r'); V=np.load(D+'/ivar.npy',mmap_mode='r'); idx=np.load(D+'/idx.npy')
    if sys.argv[2]=='sys':
        with mp.Pool(4) as p: R=p.map(nj,idx,chunksize=100)
        R=np.array([r for r in R if r is not None]); y=np.where(R[:,1]>0,R[:,0],np.nan); med=np.nanmedian(y,0); z=(y-med)*R[:,1]; mad=1.48*np.nanmedian(np.abs(z),0); np.save(sys.argv[3],[med,np.maximum(mad,1)]); print(len(R),mad.min(),np.median(mad),mad.max())
    else:
        SYS=np.load(sys.argv[3])
        with mp.Pool(4) as p: R=p.map(job,idx,chunksize=50)
        pd.DataFrame(R).to_pickle(D+'/score.pkl'); print('done',len(R))
