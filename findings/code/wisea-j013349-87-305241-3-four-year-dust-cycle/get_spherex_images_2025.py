import os,sys,re; os.environ['CS_WORKDIR']=os.getcwd(); sys.path[:0]=['.cache','.cache/s3']; import pandas as pd,numpy as np
from astropy.coordinates import SkyCoord; import astropy.units as u
r=pd.read_pickle('.cache/s3/m33pt.pkl'); c=SkyCoord(r.ra.values.astype(float),r.dec.values.astype(float),unit='deg'); s=c.separation(SkyCoord(23.4578,30.87818,unit='deg')).deg; r=r[s<6]; print(len(r))
L=[]
for k,m in zip(r.k,r.mjd):
    for d in '123456':
        L.append(dict(uri='https://irsa.ipac.caltech.edu//ibe/data/spherex/'+re.sub(r'/5/level2_(\w+?_\d{4}_\d)D5',lambda q:f'/{d}/level2_{q.group(1)}D{d}',k),t0=m,band=''))
pd.DataFrame(L).to_csv('.cache/spx/list_m33b.csv',index=False); print(len(L))
print("start",flush=True)
import sphx_get as S
R=S.grab('m33b',23.4578,30.87818); ok=[x for x in R if 'err' not in x]; print(len(R),len(ok),[x['err'] for x in R if 'err' in x][:2]); print(pd.Series([round(x['t0'],-1) for x in ok]).value_counts().sort_index())
