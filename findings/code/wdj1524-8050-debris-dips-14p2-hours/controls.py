import sys; import period_search_and_map as fs, tess_ffi_light as ffi,numpy as np,pandas as pd
from concurrent.futures import ProcessPoolExecutor
SS=[14,19,20,21,40,47,48,59,60,86]
c=pd.read_csv('control_stars.csv',dtype={'gaia_dr3':str}); n=pd.read_csv('neighbours_wide.csv',dtype={'source_id':str}).set_index('source_id')
def stat(T,Y):
    b=np.floor(T*48).astype(int);u,ix=np.unique(b,return_inverse=True);k=np.bincount(ix);t=np.bincount(ix,T)/k;y=np.bincount(ix,Y)/k; best=0
    for f in np.arange(1.55,1.85,.004):
        M=np.stack([fn(2*np.pi*h*f*(t-t[0])) for h in(1,2,3) for fn in(np.sin,np.cos)],-1); q=np.linalg.lstsq(M,y,rcond=None)[0]; best=max(best,(1-((y-M@q)**2).sum()/(y**2).sum())*len(t))
    return best
def job(a):
    i,k=a; r=n.loc[i]
    for L in ffi.where(r.ra,r.dec):
        if L[0][0]==k:
            try: p=fs.prep(ffi.light(*L)); return i,k,round(stat(p[0],p[1]),1)
            except Exception: pass
    return i,k,np.nan
if __name__=='__main__':
    J=[(i,k) for i in c.gaia_dr3 for k in SS]
    with ProcessPoolExecutor(6) as ex: R=list(ex.map(job,J))
    d=pd.DataFrame(R,columns=['gaia_dr3','sector','s']).pivot(index='gaia_dr3',columns='sector',values='s'); d.columns=[f'strength_s{k}' for k in d]; d['sum']=d.sum(axis=1)
    o=c[['gaia_dr3','G','arcsec']].merge(d.reset_index(),on='gaia_dr3'); o.to_csv('control_stars.csv',index=False); print(o.to_string())
