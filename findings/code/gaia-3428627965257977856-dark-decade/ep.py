import sys; sys.path.insert(0,'.')
import io,os,re,time,requests,numpy as np,pandas as pd,pyarrow.parquet as pq
from concurrent.futures import ThreadPoolExecutor as TP
W='./'; BASE='https://cdn.gea.esac.esa.int/Gaia/gdr4/'
class RF(io.RawIOBase):
    def __init__(s,url,size): s.u=url; s.n=size; s.p=0
    def readable(s): return True
    def seekable(s): return True
    def seek(s,o,w=0): s.p=o if w==0 else (s.p+o if w==1 else s.n+o); return s.p
    def tell(s): return s.p
    def read(s,n=-1):
        if n<0: n=s.n-s.p
        n=min(n,s.n-s.p)
        if n<=0: return b''
        for k in range(3):
            try:
                r=requests.get(s.u,headers={'Range':f'bytes={s.p}-{s.p+n-1}'},timeout=40)
                if r.status_code==206 and len(r.content)==n: s.p+=n; return r.content
            except Exception: pass
            time.sleep(1)
        raise IOError('range read failed')
    def readinto(s,b): d=s.read(len(b)); b[:len(d)]=d; return len(d)
def table(fn):
    x=pd.read_csv(fn,sep='\t',header=None,names=['f','n']); x['reg']=x.f.str.extract(r'region=([0-9A-Z]+)/')[0]; return x.dropna().reset_index(drop=True)
DP='Photometry/EpochPhotometry/'; TB=table('ep.txt')
def path(sid): h=int(sid)>>35; return '0123456789AB'[h>>24]+''.join(str((h>>(2*(11-k)))&3) for k in range(12))
def openp(d,f,n): return pq.ParquetFile(io.BufferedReader(RF(BASE+d+f[2:],int(n)),1<<16),pre_buffer=False)
def rngs(pf):
    md=pf.metadata
    for k in range(md.num_columns):
        if md.row_group(0).column(k).path_in_schema=='source_id': j=k
    return [(md.row_group(r).column(j).statistics.min,md.row_group(r).column(j).statistics.max) for r in range(md.num_row_groups)]
def find(sid,d=DP,t=TB):
    p_=path(sid); rg=[r for r in t.reg.unique() if p_.startswith(r)]; sub=t[t.reg.isin(rg)].sort_values('f').reset_index(drop=True); lo,hi=0,len(sub)-1
    while lo<=hi:
        m=(lo+hi)//2; pf=openp(d,sub.f[m],sub.n[m]); q=rngs(pf)
        if sid<q[0][0]: hi=m-1
        elif sid>q[-1][1]: lo=m+1
        else:
            for g,(a,b) in enumerate(q):
                if a<=sid<=b:
                    ids=pf.read_row_group(g,columns=['source_id'])['source_id'].to_numpy(); i=np.where(ids==sid)[0]
                    if len(i): return pf,g,int(i[0]),len(i)
            return 'not in file'
    return 'gap'
PC=['source_id','g_obs_time','g_flux','g_flux_error','g_mag','bp_flux','bp_flux_error','bp_mag','rp_flux','rp_flux_error','rp_mag','g_n_obs']
def getp(k):
    n,s=k
    try:
        o=find(s)
        if isinstance(o,str): return n,o
        pf,g,i,c=o; return n,pf.read_row_group(g,columns=PC).slice(i,c).to_pandas()
    except Exception as e: return n,repr(e)[:200]

import sys,functools
_o=openp; _L={}
def openp(d,f,n):
    if f in _L: 
        return pq.ParquetFile(io.BufferedReader(RF(BASE+d+f[2:],int(n)),1<<16),pre_buffer=False,metadata=_L[f])
    p=_o(d,f,n); _L[f]=p.metadata; return p
def run1(s):
    p=f'lc/{s}.csv'
    if os.path.exists(p): return
    n,e=getp(('x',int(s)))
    if isinstance(e,str): print(s,e,flush=True); return
    e.to_csv(p,index=False)
if __name__=='__main__':
    _F=f'lc'
    os.makedirs('lc',exist_ok=True); ids=[int(l) for l in open(sys.argv[1])]; ids.sort(); t=time.time()
    with TP(int(sys.argv[2])) as ex: list(ex.map(run1,ids))
    print('done',len(ids),time.time()-t)
