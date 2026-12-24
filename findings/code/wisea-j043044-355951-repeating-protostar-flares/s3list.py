import requests,re,time,sys,threading,numpy as np,pandas as pd
from concurrent.futures import ThreadPoolExecutor
B='https://nasa-irsa-spherex.s3.us-east-1.amazonaws.com/'; loc=threading.local()
def S():
    if not hasattr(loc,'s'): loc.s=requests.Session()
    return loc.s
def ls(p,delim=''):
    K=[];P=[];tok=None
    while 1:
        q={'list-type':2,'prefix':p}; 
        if delim: q['delimiter']=delim
        if tok: q['continuation-token']=tok
        for i in range(5):
            try: t=S().get(B,params=q,timeout=30).text; break
            except Exception: time.sleep(1+i)
        K+=re.findall('<Key>([^<]*)',t); P+=re.findall('<Prefix>([^<]*)',t); m=re.search('<NextContinuationToken>([^<]*)',t)
        if not m: return K,[x for x in P if x!=p]
        tok=m.group(1)
def wk(p):
    out=[]
    for q in ls(p,'/')[1]:
        if 'l2b' in q: out+=ls(q+'5/')[0]
    return out
if __name__=='__main__':
    t=time.time(); W=[(r,x) for r in('qr2','qr3') for x in ls(r+'/level2/','/')[1]]
    with ThreadPoolExecutor(16) as ex: L=[k for v in ex.map(lambda a:wk(a[1]),W) for k in v]
    pd.Series(L).to_pickle('keys.pkl'); print(len(L),L[:1],L[-2:],time.time()-t)
