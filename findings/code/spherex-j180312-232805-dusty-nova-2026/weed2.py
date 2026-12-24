import filt,erupt,glob,pandas as pd,numpy as np,time
from scipy.spatial import cKDTree
from weed import flux
def weed(minm=12,minup=1.0):
    d,n,_=filt.run(); k=d[(d['cov']>=25)&(d.brsep>40)&(d.b7sep>12)&(d.core>.2)&(d.meas>minm)].copy().reset_index(drop=True)
    A=pd.concat([pd.read_pickle(f) for f in glob.glob('aw/*.pkl')],ignore_index=True); X=erupt.sky(k); T=cKDTree(erupt.sky(A)); old=[];sep=[];w1=[];w2=[]
    for j,(q,l) in enumerate(zip(T.query_ball_point(X,8.5*erupt.ARC),k.lam)):
        if not q: old.append(0);sep.append(np.nan);w1.append(np.nan);w2.append(np.nan);continue
        s=A.iloc[q]; f=flux(s.w1mpro,s.w2mpro,l); i=int(np.argmax(f.values)); old.append(f.sum()); w1.append(s.w1mpro.values[i]);w2.append(s.w2mpro.values[i]); sep.append(np.linalg.norm(erupt.sky(s)[i]-X[j])/erupt.ARC)
    k['aw']=old;k['awsep']=sep;k['aww1']=w1;k['aww2']=w2
    B=A[A.w2mpro<4]; q,i=cKDTree(erupt.sky(B)).query(X); k['br10']=q/erupt.ARC; g=(k.br10>45).values.copy()
    C=A[(A.w2mpro<7)]; q,i=cKDTree(erupt.sky(C)).query(X); q=q/erupt.ARC; g&=(q>14)|(k.meas.values>1.5*flux(C.w1mpro,C.w2mpro,4.1).values[i]); have={int(f[3:-4]) for f in glob.glob('aw/*.pkl')}; g&=np.isin(erupt.hp.ang2pix(32,k.ra.values,k.dec.values,nest=True,lonlat=True),list(have)); k=k[g].copy()
    k['old']=k[['aw','pred']].max(axis=1); k['up2']=2.5*np.log10(k.meas/k.old.clip(.5)); return d,k,k[k.up2>minup].copy(),n
import sys
if __name__=='__main__':
    t=time.time(); r=weed(); pd.to_pickle(r,'weed.pkl'); d,k,s,n=r; print(n,len(d),len(k),len(s),time.time()-t); print(np.histogram(s.meas,[12,15,20,30,50,100,1000])); print(s.sort_values('meas',ascending=False)[['ra','dec','meas','pred','aw','up2','m2','core','lam','nim','cov','aww1','aww2','awsep','l','b']].round(3).head(75).to_string())
