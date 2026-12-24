import conf,sys,time,numpy as np,pandas as pd,erupt
from scipy.spatial import cKDTree
from concurrent.futures import ProcessPoolExecutor,ThreadPoolExecutor
def allpos():
    a=pd.concat([pd.read_pickle('pos_qr2.pkl'),pd.read_pickle('pos_qr3.pkl')],ignore_index=True); a[['ra','dec','mjd']]=a[['ra','dec','mjd']].astype(float); a['id']=a.k.str.extract(r'level2_(\w+?_\d{4})_')[0]; return a.drop_duplicates('id',keep='last').reset_index(drop=True)
def jobs(z,D,mode,n):
    T=cKDTree(erupt.sky(D)); J=[]
    for i,x,q in zip(z.index,z.itertuples(),T.query_ball_point(erupt.sky(z),np.radians(1.68))):
        q=np.array(q); t=D.mjd.values[q]; q=q[np.argsort(t)]; t=np.sort(t); k0=pd.Series(D.k.values[q]); 
        if mode=='near': q=q[k0.values!=x.url] if hasattr(x,'url') else q; t=D.mjd.values[q]; q=q[np.argsort(abs(t-x.t0))][:n]
        else:
            v=np.round(t/90); s=[]
            for u in np.unique(v): w=q[v==u]; s+=list(w[np.unique(np.linspace(0,len(w)-1,min(n,len(w))).astype(int))])
            q=np.array(s)
        J+=[(D.k.values[k],x.ra,x.dec,i,D.mjd.values[k]) for k in q]
    return J
def part(J):
    with ThreadPoolExecutor(20) as ex: R=list(ex.map(conf.look,J))
    return [dict({k:v for k,v in r.items() if k!='img'},i=j[3],tm=j[4]) for j,r in zip(J,R) if r]
def go(J,np_=4):
    J=sorted(J); c=[J[i:i+300] for i in range(0,len(J),300)]
    with ProcessPoolExecutor(np_) as ex: return pd.DataFrame([x for v in ex.map(part,c) for x in v])
if __name__=='__main__':
    t=time.time(); z=pd.read_pickle('weed.pkl')[4]; D=allpos(); m=dict(zip(D.k,D.mjd)); z['t0']=z.url.map(m); print(len(z),len(D),z.t0.isna().sum(),flush=True); J=jobs(z,D,'near',4); print(len(J),flush=True); R=go(J); pd.to_pickle((z,R),'conf17.pkl'); print(len(R),R.err.notna().sum() if 'err' in R else 0,time.time()-t)
