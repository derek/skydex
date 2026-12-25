import sys; sys.path.insert(0,'/root/cold/code'); import warnings; warnings.filterwarnings('ignore')
import sel,numpy as np,pandas as pd; from astropy.coordinates import SkyCoord,search_around_sky; import astropy.units as u
t=sel.known(sel.load('ptiles').copy()); g=sel.pre(t)
c=SkyCoord(g.ra.values*u.deg,g.dec.values*u.deg); i,_,_,_=search_around_sky(c,c,.2*u.deg); g=g.assign(crowd=np.bincount(i,minlength=len(g)))
o=pd.read_csv('/root/cold/t1/checked_objects.csv'); g=g[(g.crowd<=6)&~('CWISE '+g.source_name).isin(o.object)&~((abs(g.ra-351)<4)&(abs(g.dec-59)<2))]
g=g.assign(motion_sigma=g.sn,rank=g.sn*g.c/(1+g.crowd/4)).sort_values('rank',ascending=False)
q=g.assign(object='CWISE '+g.source_name)[['object','ra','dec','w1mpro','w2mpro','pmra','pmdec','pm','motion_sigma','known','glat','crowd','w2snr','rchi2_pm']].rename(columns=dict(w1mpro='w1',w2mpro='w2')); q.to_csv('/root/cold/new.csv',index=False)
import glob; print(len(glob.glob('/root/cold/ptiles/*.csv')),'circles',len(t),'rows',len(q),'pass',(q.known!='').sum(),'listed')
print(q.head(25)[['object','w1','w2','pmra','pmdec','motion_sigma','known','glat','crowd']].round(2).to_string())
