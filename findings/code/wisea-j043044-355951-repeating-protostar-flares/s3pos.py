import s3list,re,sys,time,numpy as np,pandas as pd
from concurrent.futures import ThreadPoolExecutor,ProcessPoolExecutor
def one(k):
    for i in range(4):
        try:
            b=s3list.S().get(s3list.B+k,headers={'Range':'bytes=2880-20159'},timeout=12); assert b.status_code==206; t=b.content.decode('ascii','replace'); g=lambda n:float(re.search(r"%-8s=\s*'?([-+0-9.eE]+)"%n,t).group(1)); return k,g('CRVAL1'),g('CRVAL2'),g('MJD-AVG')
        except Exception as e: er=e; time.sleep(.2)
    return k,repr(er)[:80],0,0
def many(L):
    with ThreadPoolExecutor(40) as ex: return list(ex.map(one,L))
if __name__=='__main__':
    print(one(pd.read_pickle('keys.pkl').iloc[-1]))
    k=pd.read_pickle('keys.pkl'); d=pd.DataFrame(dict(k=k)); d[['wk','pt','sub']]=k.str.extract(r'level2_(\w+?)_(\d{4})_(\d)D5'); r=sys.argv[1]; d=d[d.k.str.startswith(r)].sort_values('k').drop_duplicates(['wk','pt'],keep='last'); L=d.k.tolist()[int(sys.argv[2])::int(sys.argv[3])]; t=time.time(); print(len(L))
    with ProcessPoolExecutor(4) as ex: R=[x for v in ex.map(many,[L[i::16] for i in range(16)]) for x in v]
    pd.DataFrame(R,columns=['k','ra','dec','mjd']).to_pickle(sys.argv[4]); print(len(R),sum(isinstance(x[1],str) for x in R),R[0],time.time()-t)
