
import sys,os,time,random,numpy as np,pandas as pd,requests,threading,concurrent.futures as cf,multiprocessing as mp
D=sys.argv[1]; T0=time.time(); LIM=float(sys.argv[2])
W=7520+0.8*np.arange(2881); k0=(W>=8330)&(W<=8850); w=W[k0]
loc=threading.local()
def url(r,h): f=int(r[0]); return f'https://{h}.sdss.org/sas/dr20/spectro/boss/redux/v6_2_1/spectra/daily/lite/{f//1000:03d}XXX/{f:06d}/{r[1]}/{r[2]}'
def parse(b):
    for sh in range(0,36,4):
        n=(len(b)-sh)//36; a=np.frombuffer(b[sh:sh+36*n],'>f4').reshape(n,9); l=a[:,1]
        d=np.diff(l)
        if np.isfinite(l).all() and l.min()>3.5 and l.max()<4.1 and np.all(np.abs(d-1e-4)<2e-6): return l.astype(float),a[:,0].astype(float),a[:,2].astype(float)
    return None
def one(a):
    i,r=a
    if time.time()-T0>LIM: return i,'time'
    if not hasattr(loc,'s'): loc.s=requests.Session()
    e=''; A=157000; tries=0
    for k in range(5):
        try:
            q=loc.s.get(url(r,['data','dr20'][(i+k)%2]),headers={'Range':f'bytes={A}-{A+15500}'},timeout=20)
            if q.status_code==404: return i,'404'
            q.raise_for_status(); p=parse(q.content)
            if p is None: return i,'parse'
            l,f,v=p; x=10**l
            
            if x[0]>w[0] or x[-1]<w[-1]:
                if tries: return i,'range'
                tries=1; A=max(20000,int(A+36*round((3.92055-l[0])/1e-4)-360)); continue
            F[i]=np.interp(w,x,f); V[i]=np.interp(w,x,v)*(np.interp(w,x,(v>0)*1.)>.99); return i,'ok'
        except Exception as x: e=repr(x)[:60]; time.sleep(1+k)
    return i,e
def work(j):
    global F,V
    F=np.lib.format.open_memmap(D+'/flux.npy',mode='r+');V=np.lib.format.open_memmap(D+'/ivar.npy',mode='r+')
    with cf.ThreadPoolExecutor(24) as ex: o=list(ex.map(one,j))
    F.flush();V.flush(); return o
if __name__=='__main__':
    L=pd.read_pickle(D+'/list.pkl'); st=pd.read_csv(D+'/st.csv').set_index('i').st if os.path.exists(D+'/st.csv') else pd.Series(dtype=str)
    if not os.path.exists(D+'/flux.npy'):
        for n in('flux','ivar'): m=np.lib.format.open_memmap(D+f'/{n}.npy',mode='w+',dtype='f4',shape=(len(L),len(w))); del m
    J=[(i,r) for i,r in zip(L.index,L[['field','mjd','spec_file']].itertuples(index=False,name=None)) if st.get(i,'')!='ok']; ch=[J[a:a+320] for a in range(0,len(J),320)]; R=[]
    with mp.Pool(4) as p:
        for k,o in enumerate(p.imap_unordered(work,ch)):
            R+=o
            if k%5==0: print(k,len(ch),round(time.time()-T0),pd.Series([x[1] for x in R]).value_counts().head(4).to_dict(),flush=True)
    R+=[(i,'ok') for i in st.index[st=='ok']]; pd.DataFrame(R,columns=['i','st']).to_csv(D+'/st.csv',index=False); print('END',pd.Series([x[1] for x in R]).value_counts().head().to_dict())
