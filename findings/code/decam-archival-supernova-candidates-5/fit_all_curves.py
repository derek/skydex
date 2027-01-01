"""Fits every published supernova curve in sncosmo at a list of redshifts (reference; needs sncosmo, pandas, scipy).
usage: fit_all_curves.py NAME z1,z2,... NSC_DR2_ID [...]   writes curves_NAME.csv"""

import sys,os,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import supernova_shapes as B, sncosmo
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
def data(o):
    q=pd.read_csv(HERE+'photometry.csv').rename(columns={'filter':'f','flux_nmgy':'flux','flux_err_nmgy':'err'}); q=q[(q.nsc_dr2_id==o)&(q.season=='own')&(q.used=='yes')]
    q=q.assign(n=np.floor(q.mjd-.67)); R=[]
    for (n,f),g in q.groupby(['n','f']):
        w=1/g.err**2; R.append(((g.mjd*w).sum()/w.sum(),f,(g.flux*w).sum()/w.sum(),w.sum()**-.5))
    q=pd.DataFrame(R,columns='mjd f flux err'.split()); c=q.mjd[q.flux>5*q.err]; return q[(q.mjd>c.min()-60)&(q.mjd<c.max()+60)]
def one(a):
    o,z,k,s=a; q=data(o)
    try: r=B.fit(q.mjd.values,q.flux.values,q.err.values,('des'+q.f).values,z,.02,sncosmo.get_source(s),s)
    except Exception as e: return None
    return r and dict(id=o,z=z,kind=k,tpl=s,chi2=round(r[0],1),n=len(q),peak=round(r[1]),dust=r[2],Mr=round(r[3],1))
from sncosmo.models import _SOURCES
ALL={}
for q_ in _SOURCES.get_loaders_metadata():
    n=q_['name']
    if (n.startswith('v19') and not n.endswith('-corr')) or n.startswith('snana-') or n.startswith('nugent-sn') or n in('salt3','hsiao'): ALL.setdefault(str(q_.get('type')),set()).add(n)
ALL={k:sorted(v) for k,v in ALL.items()}
if __name__=='__main__':
    tag=sys.argv[1]; zs=[float(x) for x in sys.argv[2].split(',')]
    J=[(o,z,k,s) for o in sys.argv[3:] for z in zs for k,v in ALL.items() for s in v]
    with Pool(3) as p: R=[r for r in p.imap_unordered(one,J,chunksize=2) if r]
    pd.DataFrame(R).to_csv(f'curves_{tag}.csv',index=False); print('END',len(R))
