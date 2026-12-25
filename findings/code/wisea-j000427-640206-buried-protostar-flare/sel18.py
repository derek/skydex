
import glob,numpy as np,pandas as pd,erupt
from astropy.coordinates import SkyCoord
def load():
    L=[]; n=0
    for f in glob.glob('w2s/*.pkl'):
        r=pd.read_pickle(f); n+=r.attrs.get('ntot',0); L.append(r)
    d=pd.concat([x for x in L if len(x)],ignore_index=True); d.attrs={}; return d,n,len(L)
LIM=13.6   # an absent star counts as fainter than this at 4.6 um
def pick(d,lo=0.9):
    a,b,c=[d[f'w2_{y}'].where(d[f'n{y}']>=3) for y in (1,6,11)]; na,nb,nc=d.n1,d.n6,d.n11
    A=a.fillna(LIM);B=b.fillna(LIM);C=c.fillna(LIM); d=d.copy(); d['new1']=a.isna()
    d['rise']=np.maximum(A-B,np.maximum(A-C,B-C)); d['r11']=A-C; d['r6']=A-B; d['r611']=B-C
    m=(np.maximum(nb,nc)>=8)&(d.rise>=lo); return d[m].sort_values('rise',ascending=False)
