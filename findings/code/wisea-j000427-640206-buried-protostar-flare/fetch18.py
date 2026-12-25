
import sys,os; sys.path.insert(0,'.'); os.environ['CS_WORKDIR']='.'; os.makedirs('.cache/spx',exist_ok=True); C='.cache/spx/'; import pickle,re,time,pandas as pd,cut17
from concurrent.futures import ThreadPoolExecutor as TP
tag,ra,de,lst=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
L=pd.read_pickle(lst); L['k']=L.uri.str.replace('ibe/data/spherex/','',regex=False); L['d']=L.band.str[-1]; print(len(L),L.d.value_counts().to_dict(),L.t0.min(),L.t0.max(),flush=True)
if not os.path.exists(C+'detector_tables.pkl'): cut17.tables({d:g.k.iloc[0] for d,g in L.groupby('d')}); print('tables',flush=True)
ns={}; exec(open('s3cut.py').read(),ns); t=time.time(); u=['x/ibe/data/spherex/'+k for k in L.k]; t0=dict(zip(u,L.t0))
with TP(28) as po: R=ns['galaxy'](po,tag,ra,de,u,9)
for r in R: r['t0']=t0[r['uri']]
pickle.dump(R,open(C+f'cut_{tag}.pkl','wb')); print(tag,len(R),sum('err' in r for r in R),[r['err'] for r in R if 'err' in r][:3],time.time()-t)
