
import sys,os,time,numpy as np,pandas as pd,requests,threading,concurrent.futures as cf,multiprocessing as mp
D,tag,LIM=sys.argv[1],sys.argv[2],float(sys.argv[3]); T0=time.time(); G0,NP=3.5570,4400; loc=threading.local()
def url(r,h): f=int(r[0]); return f'https://{h}.sdss.org/sas/dr20/spectro/boss/redux/v6_2_1/spectra/daily/lite/{f//1000:03d}XXX/{f:06d}/{r[1]}/{r[2]}'
def hend(b,o):
    for k in range(o,len(b)-79,2880):
        blk=b[k:k+2880]
        if any(blk[j:j+8]==b'END     ' for j in range(0,len(blk),80)): return k+2880
def card(h,k):
    for j in range(0,len(h),80):
        if h[j:j+8]==k.ljust(8).encode(): return int(h[j+10:j+30])
def one(a):
    i,r=a
    if time.time()-T0>LIM: return i,'time'
    if not hasattr(loc,'s'): loc.s=requests.Session()
    e='?'
    for k in range(5):
        try:
            q=loc.s.get(url(r,['data','dr20'][(i+k)%2]),headers={'Range':'bytes=0-195000'},timeout=25)
            if q.status_code==404: return i,'404'
            q.raise_for_status(); b=q.content; o=hend(b,0); p=hend(b,o); h=b[o:p]; w,n=card(h,'NAXIS1'),card(h,'NAXIS2')
            if len(b)<p+w*n: n=(len(b)-p)//w
            x=np.frombuffer(b[p:p+w*n],'>f4').reshape(n,w//4); l=x[:,1].astype(float); j=np.round((l-G0)/1e-4).astype(int); g=(j>=0)&(j<NP)
            if g.sum()<3000: return i,'short%d'%n
            F[i,j[g]]=x[g,0]; V[i,j[g]]=x[g,2]; return i,'ok'
        except Exception as x: e=repr(x)[:60]; time.sleep(1+k)
    return i,e
def work(j):
    global F,V
    F=np.lib.format.open_memmap(f'{D}/{tag}_f.npy',mode='r+');V=np.lib.format.open_memmap(f'{D}/{tag}_v.npy',mode='r+')
    with cf.ThreadPoolExecutor(10) as ex: o=list(ex.map(one,j))
    F.flush();V.flush(); return o
if __name__=='__main__':
    L=pd.read_csv(f'{D}/{tag}.csv'); sp=f'{D}/{tag}_st.csv'; st=pd.read_csv(sp).set_index('i').st if os.path.exists(sp) else pd.Series(dtype=str)
    if not os.path.exists(f'{D}/{tag}_f.npy'):
        for n in 'fv': m=np.lib.format.open_memmap(f'{D}/{tag}_{n}.npy',mode='w+',dtype='f4',shape=(len(L),NP)); del m
    done=set(st.index[st.isin(['ok','404'])])
    J=[(i,r) for i,r in zip(L.index,L[['field','mjd','spec_file']].itertuples(index=False,name=None)) if i not in done]; ch=[J[a:a+80] for a in range(0,len(J),80)]; R=[(i,'ok') for i in st.index[st=='ok']]
    with mp.Pool(4) as p:
        for k,o in enumerate(p.imap_unordered(work,ch)):
            R+=o
            if k%4==0: print(k,len(ch),round(time.time()-T0),pd.Series([x[1] for x in R]).value_counts().head(4).to_dict(),flush=True); pd.DataFrame(R,columns=['i','st']).to_csv(sp,index=False)
    pd.DataFrame(R,columns=['i','st']).to_csv(sp,index=False); print('END',pd.Series([x[1] for x in R]).value_counts().head().to_dict())
