
import io,time,tarfile,sys,numpy as np,pandas as pd,requests,threading,concurrent.futures as cf,multiprocessing as mp
C=sys.argv[1]; B='https://cygnus.astro.warwick.ac.uk/phsdaj/WhiteDwarfs'; loc=threading.local(); T0=time.time()
OFF={'b':0,'r':2751,'z':2751+2326}; NW={'b':2751,'r':2326,'z':2881}
def one(a):
    i,n=a; err='?'
    if not hasattr(loc,'s'): loc.s=requests.Session()
    for k in range(5):
        try:
            r=loc.s.get(f'{B}/J{n[3:7]}/{n}/{n}_DESI_DR1_spectra.tar.gz'.replace('+','%2B'),timeout=60)
            if r.status_code==404: return i,'404',0
            r.raise_for_status(); tf=tarfile.open(fileobj=io.BytesIO(r.content)); ne=0
            for m in tf:
                if 'coadd-' in m.name:
                    c=m.name[-5]; x=np.array(tf.extractfile(m).read().split(),float).reshape(-1,5)
                    if len(x)!=NW[c]: return i,'len',0
                    F[i,OFF[c]:OFF[c]+NW[c]]=x[:,1]; V[i,OFF[c]:OFF[c]+NW[c]]=np.where(x[:,4]==0,x[:,3],0)
                else: ne+=1
            return i,'ok',ne//3
        except Exception as e: err=repr(e)[:60]; time.sleep(1+k)
    return i,err,0
def work(j):
    global F,V
    F=np.lib.format.open_memmap(C+'/de2_f.npy',mode='r+');V=np.lib.format.open_memmap(C+'/de2_v.npy',mode='r+')
    with cf.ThreadPoolExecutor(6) as ex: o=list(ex.map(one,j))
    F.flush();V.flush(); return o
if __name__=='__main__':
    import os
    L=pd.read_csv(C+'/de2.csv'); old=pd.read_csv(C+'/de2_st.csv') if os.path.exists(C+'/de2_st.csv') else None
    if old is None:
     for n in 'fv': m=np.lib.format.open_memmap(f'{C}/de2_{n}.npy',mode='w+',dtype='f4',shape=(len(L),7958)); del m
    done=set() if old is None else set(old.i[old.st.isin(['ok','404','len'])]); J=[x for x in enumerate(L.WDJname) if x[0] not in done]; ch=[J[a:a+60] for a in range(0,len(J),60)]; R=[] if old is None else [tuple(x) for x in old[old.i.isin(done)].itertuples(index=False)]
    with mp.Pool(4) as p:
        for k,o in enumerate(p.imap_unordered(work,ch)):
            R+=o; pd.DataFrame(R,columns=['i','st','ne']).to_csv(C+'/de2_st.csv',index=False)
            if k%4==0: print(k,len(ch),round(time.time()-T0),pd.Series([x[1] for x in R]).value_counts().to_dict(),flush=True)
    print('END')
