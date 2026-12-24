
import io,re,time,os,sys,requests,numpy as np,pandas as pd,pyarrow.parquet as pq,pyarrow.compute as pc
from concurrent.futures import ProcessPoolExecutor
class HF(io.RawIOBase):
    S=None
    def __init__(s,u):
        if HF.S is None: HF.S=requests.Session()
        s.u=u; s.p=0
        for k in range(8):
            try: s.n=int(s.S.head(u,timeout=60).headers['Content-Length']); break
            except Exception: time.sleep(1+k)
    def seekable(s): return True
    def readable(s): return True
    def seek(s,o,w=0): s.p=o if w==0 else (s.p+o if w==1 else s.n+o); return s.p
    def tell(s): return s.p
    def read(s,n=-1):
        if n<0: n=s.n-s.p
        if n==0: return b''
        for k in range(8):
            try:
                r=s.S.get(s.u,headers={'Range':f'bytes={s.p}-{s.p+n-1}'},timeout=120)
                if r.status_code in(200,206) and len(r.content)==n: s.p+=n; return r.content
            except Exception: pass
            time.sleep(1+k)
        raise IOError(s.u)
    def readinto(s,b): d=s.read(len(b)); b[:len(d)]=d; return len(d)
B2='https://data.lsdb.io/hats/two_mass/two_mass/'; B4='https://data.lsdb.io/hats/gaia_dr4/gaia/'
def url(b,k,p): return f'{b}dataset/Norder={k}/Dir={p//10000*10000}/Npix={p}.parquet'
D='.cache/bulk2/'; os.makedirs(D,exist_ok=True)
def two(a):
    k,p=a; o=f'{D}t_{k}_{p}.parquet'
    if os.path.exists(o): return 0
    P=pq.ParquetFile(HF(url(B2,k,p)),pre_buffer=False); L=[]
    for g in range(P.metadata.num_row_groups):
        t=P.read_row_group(g,columns=['_healpix_29','ra','decl','j_m','h_m','k_m','ph_qual','cc_flg','pts_key'],use_threads=False)
        L.append(t.filter(pc.and_(pc.greater_equal(t['j_m'],13.0),pc.less(t['j_m'],14.5))))
    import pyarrow as pa; t=pa.concat_tables(L); pq.write_table(t,o+'.t'); os.replace(o+'.t',o); return t.num_rows
def gaia(a):
    k,p=a; o=f'{D}g_{k}_{p}.parquet'
    if os.path.exists(o): return 0
    P=pq.ParquetFile(HF(url(B4,k,p)),pre_buffer=False); L=[]
    for g in range(P.metadata.num_row_groups):
        t=P.read_row_group(g,columns=['_healpix_29','ra','dec','phot_g_mean_mag'],use_threads=False)
        L.append(t.filter(pc.less(t['phot_g_mean_mag'],18.5)))
    import pyarrow as pa; t=pa.concat_tables(L); pq.write_table(t,o+'.t'); os.replace(o+'.t',o); return t.num_rows
if __name__=='__main__':
    w=sys.argv[1]; b,f=(B2,two) if w=='two' else (B4,gaia)
    pi=pd.read_csv(io.StringIO(requests.get(b+'partition_info.csv',timeout=60).text)); J=[(int(x),int(y)) for x,y in pi[['Norder','Npix']].values]; t0=time.time(); n=0
    with ProcessPoolExecutor(int(sys.argv[2])) as ex:
        for i,r in enumerate(ex.map(f,J,chunksize=1)):
            n+=r
            if i%50==0: print(w,i,len(J),n,round(time.time()-t0),flush=True)
    print(w,'DONE',n,round(time.time()-t0),flush=True)
