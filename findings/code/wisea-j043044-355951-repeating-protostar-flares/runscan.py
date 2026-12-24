import scan,base,pandas as pd,numpy as np,healpy as hp,os,time,pickle,sys
from concurrent.futures import ProcessPoolExecutor,wait,FIRST_COMPLETED
K=pd.read_pickle('chosen.pkl').reset_index(drop=True); import regions; PT=set(regions.pats())
need=[set(int(p) for p in hp.query_disc(32,hp.ang2vec(a,b,lonlat=True),np.radians(1.8),inclusive=True,nest=True))&PT for a,b in zip(K.s_ra,K.s_dec)]
def go(i):
    try: return i,scan.scan(K.access_url[i],f'a{i}')
    except Exception as e: return i,repr(e)[:150]
done={}; run={}; t=time.time()
with ProcessPoolExecutor(3) as ex:
    left=list(range(len(K)))
    while left or run:
        have={int(f.split('_')[1][:-4]) for f in os.listdir('base') if f.endswith('.pkl')}
        for i in list(left):
            if len(run)>=6: break
            if need[i]<=have: run[ex.submit(go,i)]=i; left.remove(i)
        if run:
            d,_=wait(run,timeout=20,return_when=FIRST_COMPLETED)
            for f in d: run.pop(f); i,r=f.result(); done[i]=r; pickle.dump(done,open('done.pkl','wb')); (len(done)%20==0 or isinstance(r,str)) and print(len(done),r,round(time.time()-t),flush=True)
        else: time.sleep(5)
print('END',flush=True)
