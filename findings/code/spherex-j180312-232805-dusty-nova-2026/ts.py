import pandas as pd,numpy as np,conf,runconf,time,sys
from concurrent.futures import ThreadPoolExecutor
def series(s,D,cap=30):
    s=s[['ra','dec']+(['url'] if 'url' in s else [])].copy(); s['url']=''; J=runconf.others(s,D,999); R=[]
    J=pd.DataFrame(J,columns=['u','ra','dec','i','t']); J['day']=(J.t/3).round(); J=J.groupby(['i','day']).head(2).groupby('i').apply(lambda g:g.iloc[np.unique(np.linspace(0,len(g)-1,min(cap,len(g))).astype(int))],include_groups=False).reset_index(level=0)
    J=[tuple(x) for x in J[['u','ra','dec','i','t']].values]; J.sort()
    with ThreadPoolExecutor(28) as ex: R=list(ex.map(conf.look,J))
    return pd.DataFrame([dict({k:v for k,v in r.items() if k!='img'},i=j[3],tm=j[4]) for j,r in zip(J,R) if r and 'err' not in r]),sum(1 for r in R if r and 'err' in r),len(J)
def show(q,T):
    for i,x in q.iterrows():
        g=T[(T.i==i)&(T.nan==0)].copy(); g['v']=(g.tm/12).round(); h=g.groupby('v').agg(t=('tm','median'),f=('f','median'),n=('f','size')); print(i,round(x.ra,4),round(x.dec,4),'l%.1f b%.1f old%.1f up%.1f'%(x.l,x.b,x.old,x.up3),' '.join(f"{2000+(a.t-51544)/365.25:.2f}:{a.f:.0f}({int(a.n)})" for a in h.itertuples()),flush=True)
if __name__=='__main__':
    a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; q=pd.read_pickle('ok.pkl').iloc[a:b]; t=time.time(); T,e,n=series(q,runconf.planes()); T.to_pickle(o); print(n,len(T),e,time.time()-t); show(q,T)
