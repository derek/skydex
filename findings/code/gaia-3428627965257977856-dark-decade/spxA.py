
import sys,os; sys.path.insert(0,'.'); os.environ['CS_WORKDIR']='.'
import requests,io,re,pickle,time,pandas as pd,numpy as np
import cut17
from concurrent.futures import ThreadPoolExecutor as TP
tag,ra,de=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); C='.cache/spx/'
U=[]
for c in ('spherex_qr2','spherex_qr3'):
    r=requests.get('https://irsa.ipac.caltech.edu/SIA',params=dict(COLLECTION=c,POS=f'circle {ra} {de} 0.002',RESPONSEFORMAT='CSV',MAXREC=20000),timeout=80); U+=re.findall(r'https?://[^,"\s]*_spx_[^,"\s?]*\.fits',r.text)
d=pd.DataFrame(dict(u=sorted(set(U)))); print(len(d),d.u.iloc[0]); d['det']=d.u.str.extract(r'D(\d)_spx')[0].astype(int); d['t_min']=0.
if not os.path.exists(C+'detector_tables.pkl'): cut17.tables({str(k):g.u.iloc[0].split('/ibe/data/spherex/')[1] for k,g in d.groupby('det')})
print('tables',d.det.value_counts().to_dict(),flush=True)
t=pickle.load(open(C+'detector_tables.pkl','rb')); print(list(t)[:6])
ns={}; exec(open('s3cut.py').read(),ns); t0=dict(zip(d.u,d.t_min)); u=list(d.u)
with TP(24) as po: R=ns['galaxy'](po,tag,ra,de,u,9)
for r in R:
    r['t0']=t0.get(r['uri'],0)
    if 'hdr' in r:
        m=re.search(r"MJD-AVG *= *([\d.]+)",r['hdr']); r['t0']=float(m[1]) if m else r['t0']
pickle.dump(R,open(C+f'cut_{tag}.pkl','wb')); g=[r for r in R if 'err' not in r]; print(tag,len(g),len(R)-len(g),[r['err'] for r in R if 'err' in r][:3]); print([r['t0'] for r in g][:3],g and g[0].keys())
