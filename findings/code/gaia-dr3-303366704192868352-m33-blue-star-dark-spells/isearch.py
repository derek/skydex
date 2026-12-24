import pyarrow.parquet as pq,glob,numpy as np,pandas as pd,os,sys
from scipy.spatial import cKDTree
CACHE='.cache/vanish12'
yr=lambda m:2000+(np.asarray(m)-51544.5)/365.25
def load(p,extra=()):
    t=pq.read_table(p,columns=['objectid','objra','objdec','nepochs','hmjd','mag','magerr','catflags'])
    h=t['hmjd'].combine_chunks(); n=t['nepochs'].to_numpy(); off=np.r_[0,np.cumsum(h.value_lengths().to_numpy())]
    o=pd.DataFrame(dict(id=t['objectid'].to_numpy(),ra=t['objra'].to_numpy().astype(float),dec=t['objdec'].to_numpy().astype(float)))
    v=pd.DataFrame(dict(k=np.repeat(np.arange(len(o)),np.diff(off)),t=h.values.to_numpy(),m=t['mag'].combine_chunks().values.to_numpy().astype(float),e=t['magerr'].combine_chunks().values.to_numpy().astype(float),fl=t['catflags'].combine_chunks().values.to_numpy()))
    return o,v
def search(p,split=(2022.5,2023.45),minlate=8,maglim=20.9):
    o,v=load(p); s=np.sort(v.t.unique()); g=np.r_[0,np.cumsum(np.diff(s)>.0015)]; v['x']=g[np.searchsorted(s,v.t.values)]
    E=v.groupby('x').agg(t=('t','median'),n=('m','size'),bad=('fl',lambda q:(q>=32768).mean()),lim=('m',lambda q:np.percentile(q,85))); E['y']=yr(E.t)
    ok=E[E.n>.12*E.n.max()]; v=v[v.x.isin(ok.index)]
    y=yr(v.t.values); late=y>split[1]; early=y<split[0]
    a=v[early].groupby('k').m.agg(['median','size','std']); b=v[late].groupby('k').m.agg(['median','size'])
    o['me']=a['median']; o['n0']=a['size']; o['sd']=a['std']; o['ml']=b['median']; o['n1']=b['size'].reindex(o.index); o['n0']=o.n0.fillna(0); o['n1']=o.n1.fillna(0)
    le=np.sort(ok[ok.y<split[0]].lim.values); ll=np.sort(ok[ok.y>split[1]].lim.values)
    m=o.me.fillna(99).values+.1; o['xe']=len(le)-np.searchsorted(le,m); o['xl']=len(ll)-np.searchsorted(ll,m)
    o['fe']=o.n0/o.xe.clip(lower=1); o['fl']=o.n1/o.xl.clip(lower=1); o['drop']=o.ml-o.me
    c=np.cos(np.radians(o.dec.median())); P=np.c_[o.ra*c,o.dec]*3600
    # expected late counts: the 25 nearest list entries of similar brightness (cube of place and magnitude)
    b0=((o.n0>=8)&(o.me<maglim)).values; ib=np.where(b0)[0]; r=((o.n1+0.)/o.n0).values; Z=np.c_[P/150.,o.me.values*3.]; TZ=cKDTree(Z[ib]); dd,ii=TZ.query(Z[ib],k=26); loc=np.median(r[ib][ii[:,1:]],1); dl=(o['drop'].fillna(0)).values; ld=np.median(dl[ib][ii[:,1:]],1)
    o['exp']=np.nan; o.loc[o.index[ib],'exp']=loc*o.n0.values[ib]; o['ld']=0.; o.loc[o.index[ib],'ld']=ld
    base=b0&(o.exp>=minlate).values; T=cKDTree(P)
    c1=o[base&((o.n1<.2*o.exp)|((o['drop']-o.ld>.6)&(o.n1>=3)))].copy(); tk=[]
    for i in c1.index:
        j=[q for q in T.query_ball_point(P[i],2.0) if q!=i and o.n1[q]>=.3*o.exp[i] and o.ml[q]<o.me[i]+.5]; tk.append(len(j))
    c1['taken']=tk; c1['q']=os.path.basename(p)[4:20]
    return c1,int(base.sum()),len(ok),o,E
def job(p):
    c,n,x,o,E=search(p); b=os.path.basename(p)[4:20]; o.to_pickle(CACHE+'/iobj_'+b+'.pkl'); E.to_pickle(CACHE+'/iexp_'+b+'.pkl'); return b,c,n,x
