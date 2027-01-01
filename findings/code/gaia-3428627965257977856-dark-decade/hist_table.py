# One table of every brightness reading of the star (Gaia DR3/DR4 3428627965257977856)
import numpy as np,pandas as pd
yr=lambda m:2000+(m-51544.5)/365.25
R=[]
def add(t,tel,band,mag,err,sys,note=''): R.append(dict(year=round(t,3),telescope=tel,band=band,mag=round(mag,3),err=round(err,3),system=sys,note=note))
p=pd.read_csv('plates.csv')
for x in p.itertuples():
    t=pd.Timestamp(x.date); t=t.year+t.dayofyear/365.25
    if x.band=='B': continue
    add(t,'photographic plate','R' if x.band=='R' else 'I' if x.band=='I' else 'V (read as Gaia G)',x.mag,x.err,'Vega',x.plate)
for b,m,e in(('J',14.856,.031),('H',13.705,.031),('Ks',12.980,.028)): add(1997.96,'2MASS',b,m,e,'Vega')
add(2001.97,'UKIRT/UFTI','K',12.46,.07,'Vega','nine frames calibrated on 2MASS stars')
add(2005.835,'Hubble ACS','F606W',22.98,.03,'AB'); add(2005.835,'Hubble ACS','F814W',21.10,.03,'AB')
a=pd.read_pickle('ps1_A.pkl') if 0 else None
for t,b,m,e in((2009.938,'r',22.06,.19),(2010.809,'z',20.85,.17),(2013.728,'z',20.94,.21),(2013.728,'y',20.22,.17),(2013.898,'i',21.26,.13),(2014.321,'z',20.68,.18)): add(t,'Pan-STARRS',b,m,e,'AB')
add(2015.97,'INT (IGAPS)','i',20.18,.09,'AB','two exposures')
for t,w1,w2 in((2010.19,12.56,10.72),(2010.72,12.48,10.66)): add(t,'WISE','W1',w1,.02,'Vega'); add(t,'WISE','W2',w2,.02,'Vega')
n=pd.read_csv('nw_A2.csv'); n=n[n.qual_frame>0]; n['t']=yr(n.mjd)
for _,g in n.groupby(((n.t-2014.15)*2).round()):
    for b in '12': add(g.t.median(),'NEOWISE','W'+b,g[f'w{b}mpro'].median(),1.25*g[f'w{b}mpro'].std()/len(g)**.5,'Vega',f'{len(g)} exposures')
e=pd.read_csv('lc/3428627965257977856.csv'); e['t']=2010+e.g_obs_time/365.25
for x in e.itertuples(): add(x.t,'Gaia','G',x.g_mag,1.086*x.g_flux_error/x.g_flux,'Vega')
z=pd.read_csv('ztf_A.csv'); z['t']=yr(z.mjd)
for (b,k),g in z.groupby(['filtercode',(z.t*4).round()/4]): add(g.t.median(),'ZTF',b[1],g.mag.median(),1.25*g.mag.std()/len(g)**.5 if len(g)>1 else .05,'AB',f'{len(g)} nights')
for b,l,f in(('J',2.123,1594),('H',3.915,1024),('Ks',5.664,666.7),('W1',8.097,309.5),('W2',13.612,171.8)): add(2026.69,'SPHEREx',b+' (from spectrum)',-2.5*np.log10(l/1e3/f),.05,'Vega')
d=pd.DataFrame(R).sort_values(['year','band']); d.to_csv('history.csv',index=False); print(len(d)); print(d[(d.telescope!='Gaia')&(d.telescope!='ZTF')&(d.telescope!='NEOWISE')].to_string())
