import s3list,s3pos,re,time,numpy as np,pandas as pd,sys
from concurrent.futures import ThreadPoolExecutor,ProcessPoolExecutor
if __name__=='__main__':
    t=time.time(); Wk=[x for r in('qr2','qr3') for x in s3list.ls(r+'/level2/','/')[1]]
    with ThreadPoolExecutor(16) as ex: Q=[q for v in ex.map(lambda x:s3list.ls(x,'/')[1],Wk) for q in v if 'l2b' in q]
    for det,fn in ((5,'keys.pkl'),(6,'keys6.pkl'),(4,'keys4.pkl')):
        with ThreadPoolExecutor(24) as ex: K=[k for v in ex.map(lambda q:s3list.ls(q+f'{det}/')[0],Q) for k in v]
        pd.Series(K).to_pickle(fn); print(det,len(K),round(time.time()-t),flush=True)
        k=pd.DataFrame(dict(k=K)); k[['wk','pt','sub']]=k.k.str.extract(r'level2_(\w+?)_(\d{4})_(\d)D%d'%det)
        for r in('qr2','qr3'):
            d=k[k.k.str.startswith(r)].sort_values('k').drop_duplicates(['wk','pt'],keep='last'); L=d.k.tolist()
            with ProcessPoolExecutor(4) as ex: R=[x for v in ex.map(s3pos.many,[L[i::16] for i in range(16)]) for x in v]
            R=[x for x in R if not isinstance(x[1],str)]; pd.DataFrame(R,columns=['k','ra','dec','mjd']).to_pickle(f"pos_{r}{'' if det==5 else '_%d'%det}.pkl"); print(det,r,len(L),len(R),round(time.time()-t),flush=True)
