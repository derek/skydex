# Independent motion test: where is the light in the 2025-26 SPHEREx pictures (3.75-4.7 um)? Fit its position, and that of steady neighbours as a control
import sys; sys.path.insert(0,'work/code')
import pickle,numpy as np,h3base as h3,warnings,itertools; from multiprocessing import Pool
warnings.filterwarnings('ignore')
tag,ra0,dec0,lo,hi=sys.argv[1],*map(float,sys.argv[2:6]); o=pickle.load(open(f'work/sx/{tag}.pkl','rb')); nb=o['near']
R=[r for r in o['raw'] if 'err' not in r and lo<r['lam']<hi]
def chi(a):   # chi2 of all pictures with the light at offset (E,N) from (ra,dec); neighbours c fixed
    ra,dec,c,dx,dy=a; X=[]
    for r in R:
        try: q=h3.fit(r,ra+dx/3600/np.cos(np.radians(dec)),dec+dy/3600,c)
        except Exception: q=None
        X.append((q['f'][0],q['e'][0]) if q else (np.nan,np.nan))
    return X
if __name__=='__main__':
    g=np.arange(-6,6.1,1.); G=list(itertools.product(g,g)); T=[('target',ra0,dec0,nb)]
    for k in range(3): T.append((nb.source_name[k],nb.ra[k],nb.dec[k],nb.drop(k)))
    import pandas as pd
    print(len(R),'pictures, mean date',np.mean([r['t0'] for r in R]))
    with Pool(4) as P:
        for n,ra,dec,c in T:
            if n!='target':
                c=pd.concat([c,pd.DataFrame([dict(source_name='t',ra=ra0,dec=dec0,w1=16,w2=15,sep=0)])])
            X=np.array(P.map(chi,[(ra,dec,c,a,b) for a,b in G],chunksize=4)); w=1/X[:,:,1]**2
            sn=(np.nansum(X[:,:,0]*w,1)/np.sqrt(np.nansum(w,1))).reshape(len(g),-1)   # matched S/N at each trial position
            i,j=np.unravel_index(sn.argmax(),sn.shape); i=min(max(i,1),len(g)-2); j=min(max(j,1),len(g)-2)
            A=[];B=[]
            for a in (-1,0,1):
                for b in (-1,0,1): A.append([1,a,b,a*a,b*b,a*b]); B.append(sn[i+a,j+b]**2)
            p=np.linalg.lstsq(np.array(A),np.array(B),rcond=None)[0]; H=np.array([[2*p[3],p[5]],[p[5],2*p[4]]]); d=-np.linalg.solve(H,p[1:3]); cov=np.linalg.inv(-H/2)
            print(n,'S/N',round(sn.max(),1),'offset E,N "',round(g[i]+d[0],2),round(g[j]+d[1],2),'+-',np.round(np.sqrt(np.diag(cov)),2),flush=True)
