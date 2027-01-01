# helper functions used for the period search and folds (run on the output of tessffi.py)
import numpy as np,pandas as pd
from scipy.ndimage import median_filter
from astropy.timeseries import LombScargle

def prep(o,win=1.0,binm=30):
    s,t,c,bg,res,x,y=o
    if len(t)<500: return None
    k=int(round(binm/1440/np.median(np.diff(t)))) or 1
    b=np.floor((t-t[0])/(binm/1440)).astype(int); g=pd.DataFrame(dict(b=b,t=t,c=c,bg=bg,res=res)).groupby('b').median()
    T=g.t.values; C=g.c.values.copy(); 
    # remove background-correlated part locally, highpass
    ok=(g.res.values<np.median(g.res.values)*2.0)&(abs(g.bg.values-np.median(g.bg.values))<4*1.48*np.median(abs(g.bg.values-np.median(g.bg.values)))+5)
    T,C,B=T[ok],C[ok],g.bg.values[ok]
    w=int(win*48)|1; seg=np.cumsum(np.r_[0,np.diff(T)>.4]); out=np.zeros_like(C); keep=np.ones(len(C),bool)
    for j in np.unique(seg):
        m=seg==j
        if m.sum()<48: keep[m]=False; continue
        out[m]=C[m]-median_filter(C[m],w,mode='nearest'); i=np.where(m)[0]; keep[i[:12]]=False; keep[i[-12:]]=False
    T,C=T[keep],out[keep]; sd=1.48*np.median(abs(C)); m=abs(C)<4.5*sd; return s,T[m],C[m],sd

def psum(groups,fr):
    tot=np.zeros(len(fr)); 
    for g in groups:
        T=np.concatenate([p[1] for p in g]);C=np.concatenate([p[2] for p in g]);e=np.concatenate([np.full(len(p[1]),p[3]) for p in g])
        tot+=LombScargle(T,C,e).power(fr,normalization='psd',method='fast')
    return tot

def four(t,c,f,K=4):
    A=np.stack([np.ones_like(t)]+[g(2*np.pi*k*f*t) for k in range(1,K+1) for g in (np.sin,np.cos)],-1); co=np.linalg.lstsq(A,c,rcond=None)[0]; return ((c-A@co)**2).sum(),co

def bestP(t,c,lo=1.45,hi=1.58):
    f=np.arange(lo,hi,.0005); x=[four(t-t[0],c,q)[0] for q in f]; return f[int(np.argmin(x))]
