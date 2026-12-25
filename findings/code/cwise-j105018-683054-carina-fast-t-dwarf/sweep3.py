# the circles hunt #1 did not read, same query, IRSA copy of CatWISE2020, least crowded first
import sys; sys.path.insert(0,'/root/cold/code')
import os,time,urllib.request,urllib.parse,pandas as pd
from concurrent.futures import ThreadPoolExecutor
import sweep_plane as S
p=pd.read_csv('/root/cold/t1/patches.csv'); old={(round(a,2),round(b,2)) for a,b in zip(p.ra,p.dec)}
T=[t for t in S.tiles if (round(t[0],2),round(t[1],2)) not in old and not os.path.exists(f'/root/cold/ptiles/{t[0]}_{t[1]}.csv')]
easy=[t for t in T if 50<S.gl(*t)<310 and abs(S.gb(*t))>=3]; T=easy if len(sys.argv)<3 else [t for t in T if t not in easy]
print(len(T),flush=True); t0=time.time()
def get(t):
    f=f'/root/cold/ptiles/{t[0]}_{t[1]}.csv'
    q=f"SELECT {S.COL} FROM catwise_2020 WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{t[0]},{t[1]},2.0))=1 AND w2mpro<16.5 AND w1mpro-w2mpro>1.4 AND pmra*pmra+pmdec*pmdec>0.04"
    d=urllib.parse.urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q)).encode(); e=''
    for k in range(5):
        try:
            r=urllib.request.urlopen('https://irsa.ipac.caltech.edu/TAP/sync',d,timeout=150).read().decode()
            if r.startswith('source_name'): open(f+'.p','w').write(r); os.rename(f+'.p',f); return 1
            e=r[:200]
        except Exception as x: e=repr(x)[:100]
        time.sleep(2+2*k)
    print('FAIL',t,e,flush=True); return 0
ok=0
with ThreadPoolExecutor(int(sys.argv[1])) as ex:
    for i,x in enumerate(ex.map(get,T)):
        ok+=x
        if i%5==0: print(i,ok,round(time.time()-t0),flush=True)
print('DONE',ok,len(T),flush=True)
