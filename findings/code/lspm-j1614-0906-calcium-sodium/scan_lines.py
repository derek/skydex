
import os
for k in('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS'): os.environ[k]='1'
import sys,time,multiprocessing as mp,pandas as pd,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scanlib import *
OFFL=[0,-190,-165,-140,-90,-60,60,90,115]
FEAT={'Li':('Li',170,OFFL,[(6540,6590),(6860,6950)]),'NaD':('NaD',200,[0,-160,-130,-100,-70,70,100,130,160],[]),'CaI':('CaI',150,[0,-120,-90,-60,60,90,120],[]),'CaK':('CaK',120,[0,-90,-70,100,130],[(3955,3985)]),'Mgb':('Mgb',180,[0,-140,-110,-80,80,110,140],[]),'K':('K',130,[0,-90,90,110],[])}
def one(a):
    i,f=a; ft=FEAT[f]
    try: z=lin(W,F[i],V[i],LIN[ft[0]],half=ft[1],off=ft[2],mask=ft[3])
    except Exception: return None
    return None if z is None else (f,i,z[1],z[0][0][0],max(x[0] for x in z[0][1:]),*z[0][0][1:])
if __name__=='__main__':
    C,tag,fs=sys.argv[1:4]; W=GW_DE if tag.startswith('de') else GW_SV
    F=np.load(f'{C}/{tag}_f.npy',mmap_mode='r');V=np.load(f'{C}/{tag}_v.npy',mmap_mode='r'); s=pd.read_csv(f'{C}/{tag}_st.csv'); ii=s.i[s.st=='ok'].values; t=time.time()
    with mp.Pool(4) as p: R=p.map(one,[(int(i),f) for f in fs.split(',') for i in ii],chunksize=50)
    pd.DataFrame([r for r in R if r],columns=['f','i','snr','s','ctl','sg','v','A']).to_csv(f'{C}/{tag}_scan.csv',index=False); print(tag,len(ii),time.time()-t)
