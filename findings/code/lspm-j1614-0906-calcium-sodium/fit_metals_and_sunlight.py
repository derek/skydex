import os
for k in('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS'): os.environ[k]='1'
import sys,numpy as np,pandas as pd,multiprocessing as mp
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scanlib import GW_SV,GW_DE
WIN={'Ca': (3800, 4060, 4), 'CaI': (4100, 4460, 4), 'Mgb': (5040, 5300, 3), 'Na': (5770, 6010, 3)}
LN={'CaK': ('Ca', [3934.8]), 'CaH': ('Ca', [3969.6]), 'CaI': ('CaI', [4227.9]), 'Mgb': ('Mgb', [5168.7, 5174.1, 5185.0]), 'NaD': ('Na', [5891.58, 5897.56])}
D=os.path.dirname(os.path.abspath(__file__)); z=np.load(D+'/sun.npz'); gw,sf=z['gw'],z['sf']
def joint(w,f,iv,sig=(2,4,8),vs=np.arange(-150,201,50),suncs=True,lines=('CaK','CaH','CaI','Mgb','NaD'),rows=False):
    w,f,iv=(np.asarray(q,float) for q in(w,f,iv)); M=np.zeros(len(w),int)-1; B=[]
    for j,(k,(a,b,o)) in enumerate(WIN.items()):
        m=(w>a)&(w<b)&(iv>0); M[m]=j
        u=(w-(a+b)/2)/((b-a)/2); B+=[np.where(m,u**p,0) for p in range(o+1)]
    g=M>=0; w,f,iv,M=w[g],f[g],iv[g],M[g]; P=np.array(B).T[g]; 
    def fit(X,s):
        c,_,_,sv=np.linalg.lstsq(X*s[:,None],f*s,rcond=None); r=(f-X@c)*s; return c,(r*r).sum(),r
    s=np.sqrt(iv)
    for _ in range(3):
        c,x2,r=fit(P,s); bad=abs(r)>6*1.48*np.median(abs(r)); 
    sc=np.array([1.48*np.median(abs(r[M==j]))if (M==j).any() else 1 for j in range(4)]); s=s/np.maximum(1,sc)[M]   # inflate
    c0,x0,_=fit(P,s); cont=P@c0
    def L(k,sg,v): 
        z=sum(np.exp(-.5*((w-l*(1+v/299792.458))/sg)**2) for l in LN[k][1]); return z*cont*(M==list(WIN).index(LN[k][0]))
    def S(v): return np.interp(w,gw*(1+v/299792.458),sf)
    bs=min(((fit(np.c_[P,S(v)],s)[1:2]+(v,)) for v in (-60,-30,0,30,60)),key=lambda q:q[0])
    bm=min(((fit(np.c_[P,np.array([L(k,sg,v) for k in lines]).T],s)[1],sg,v) for sg in sig for v in vs),key=lambda q:q[0])
    bb=min(((fit(np.c_[P,S(bs[1]),np.array([L(k,sg,v) for k in lines]).T],s)[1],sg,v) for sg in sig for v in vs),key=lambda q:q[0])
    out=dict(x0=x0,dSun=x0-bs[0],sunv=bs[1],dMet=x0-bm[0],sg=bm[1],v=bm[2],dMetgivenSun=bs[0]-bb[0],dSungivenMet=bm[0]-bb[0])
    X=np.c_[P,S(bs[1]),np.array([L(k,bb[1],bb[2]) for k in lines]).T]; c,_,_=fit(X,s); C_=np.linalg.pinv((X*s[:,None]).T@(X*s[:,None])); n=P.shape[1]; e=np.sqrt(np.diag(C_)); m5=np.median(f[(w>5100)&(w<5250)])
    out['sunfrac']=c[n]/m5; out['sunfrac_e']=e[n]/m5
    for q,k in enumerate(lines): out[k]=-c[n+1+q]*bb[1]*2.507*len(LN[k][1]); out[k+'_e']=e[n+1+q]*bb[1]*2.507*len(LN[k][1])
    return out

def one(a):
    i,sh=a; base={k:list(v[1]) for k,v in LN.items()}
    try:
        for k in LN: LN[k]=(LN[k][0],[l+sh for l in base[k]])
        r=joint(W,F[i],V[i]); r.update(i=i,shift=sh); return r
    except Exception as e: return None
    finally:
        for k in LN: LN[k]=(LN[k][0],base[k])
if __name__=='__main__':
    C,tag=sys.argv[1:3]; W=GW_DE if tag.startswith('de') else GW_SV
    F=np.load(f'{C}/{tag}_f.npy',mmap_mode='r');V=np.load(f'{C}/{tag}_v.npy',mmap_mode='r'); s=pd.read_csv(f'{C}/{tag}_st.csv'); ii=s.i[s.st=='ok'].values
    if len(sys.argv)>3: ii=np.intersect1d(ii,np.loadtxt(sys.argv[3],dtype=int))
    with mp.Pool(4) as p: R=p.map(one,[(int(i),sh) for sh in (0,-45,60) for i in ii],chunksize=20)
    pd.DataFrame([r for r in R if r]).to_csv(f'{C}/{tag}_joint.csv',index=False); print(tag,len(ii))
