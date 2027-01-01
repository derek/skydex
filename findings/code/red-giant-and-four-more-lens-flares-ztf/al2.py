import pickle,pandas as pd,numpy as np
R=pickle.load(open('all1.pkl','rb'));D=pd.DataFrame(R,columns=['oid','n','lens','flare']);print(len(D),(D.n==0).sum());D=D[D.n>0];D['lens']=D.lens.astype(float);D['better']=D.flare-D.lens;D['rc']=D.lens/D.n
N=pd.read_pickle('tns_all.pkl');ty=N[N['d:type'].astype(str).ne('nan')].drop_duplicates('d:internalname').set_index('d:internalname')['d:type'];at=N.drop_duplicates('d:internalname').set_index('d:internalname')['d:fullname']
Z=pd.read_pickle('fit1.pkl').drop_duplicates('oid').set_index('oid');D=D.join(Z[['ra','dec','te','t0','Aobs','mr','mi']],on='oid');D['type']=D.oid.map(ty);D['at']=D.oid.map(at)
from astropy.coordinates import SkyCoord
D['b']=SkyCoord(D.ra.values,D.dec.values,unit='deg').galactic.b.deg
D.to_pickle('al2.pkl');print('typed',D.type.notna().sum(),'typed better>6',(D.type.notna()&(D.better>6)).sum(), 'typed>6&rc<2.5',(D.type.notna()&(D.better>6)&(D.rc<2.5)).sum())
g=D[(D.better>6)&(D.rc<3)&(D.n>=12)].sort_values('better',ascending=False);print(len(g));print(g.round(2).head(60).drop(columns=['flare']).to_string())
