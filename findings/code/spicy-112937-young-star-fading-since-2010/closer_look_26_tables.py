"""Closer look at SPICY 112937: tables behind the pictures. Run in a folder whose .cache/ holds the measured files."""
import numpy as np,pandas as pd,pickle,os
C='.cache/'; TB='out26/tables/'; os.makedirs(TB,exist_ok=True)
yr=lambda m:2000+(np.asarray(m)-51544.5)/365.25
rows=[]
def add(y,b,m,e,src): rows.append((round(float(y),3),b,round(float(m),3),round(float(e),3),src))
# survey readings: AB for g r i z y, Vega for J H K and longer
for y,v in ((2003.497,dict(g=(22.31,.145),r=(19.54,.022),i=(18.325,.012),z=(17.209,.014))),(2003.718,dict(g=(22.376,.118),r=(20.047,.026),i=(18.705,.012),z=(17.528,.014)))):
    for b,(m,e) in v.items(): add(y,b,m,e,'SDSS')
add(yr(53226.935),'r',19.77,.02,'IPHAS (IGAPS, AB)'); add(yr(53226.935),'i',18.41,.02,'IPHAS (IGAPS, AB)'); add(yr(53937.169),'r',19.77,.06,'UVEX (IGAPS, AB)')
for b,m,e in (('J',14.949,.048),('H',13.547,.033),('K',12.423,.025)): add(1998.48,b,m,e,'2MASS')
for b,m,e in (('J',14.99,.02),('H',13.72,.02),('K',12.54,.02)): add(2007.4,b,m,e,'UKIRT monitoring, Roquette+ 2020 (mean of about 100 nights)')
for b,m,e in (('J',15.355,.005),('H',13.940,.003),('K',12.745,.002)): add(2008.769,b,m,e,'UKIDSS')
for b,m,e in (('3.6',11.374,.004),('4.5',10.747,.004),('5.8',10.246,.008),('8.0',9.281,.009),('24',6.195,.101)): add(2007.6,b,m,e,'Spitzer Cygnus X survey, Guarcello+ 2013 (date approximate)')
for b,m,e in (('W1',11.59,.03),('W2',10.71,.03),('W3',8.44,.04)): add(2010.40,b,m,e,'WISE, 27 readings')
d=pd.read_csv(C+'ps1_det26.csv'); d=d[d.psfQfPerfect>.7]; d['s']=np.floor((d.yr-.2)*1)
for (b,s),g in d.groupby(['band','s']): f=np.average(g.psfFlux,weights=1/g.psfFluxErr**2); add(g.yr.mean(),b,8.9-2.5*np.log10(f),max(1.086*(1/np.sqrt((1/g.psfFluxErr**2).sum()))/f,.02 if len(g)>1 else .05),f'Pan-STARRS, {len(g)} visits')
for b,m in (('r',22.969),('i',21.200),('z',20.403),('y',20.129)): add(2017.7,b,m,.03,'Subaru HSC, Gupta+ 2021 (date approximate)')
w=pickle.load(open(C+'wfit.pkl','rb'))
for _,q in w.iterrows(): add(q.yr,f'W{int(q.b)}',q.m_diff,q.e_mag,'NEOWISE, fit on stacked pictures')
z=pd.concat([pd.read_csv(C+f) for f in ('ztf26.csv','ztf26i.csv') if os.path.exists(C+f)]).drop_duplicates(['jd','filt','field','ccd']); z['yr']=yr(z.jd-2400000.5); z['y']=z.yr.astype(int); Z=[]
for (f,s),g in z.groupby(['filt','y']):
    if len(g)<8: continue
    q=lambda c:(np.median(g[c]),1.25*1.48*np.median(abs(g[c]-np.median(g[c])))/np.sqrt(len(g))); a,e=q('f0'); c0,ce=q('f7'); n1,_=q('f1'); n2,_=q('f2'); L=a if a>2*e else a+2*e
    Z.append(dict(band=f[1],year=s,yr=g.yr.mean(),photos=len(g),flux_uJy=a,err_uJy=e,empty_spot_uJy=c0,empty_err=ce,mag=23.9-2.5*np.log10(L),err=1.086*e/a if a>2*e else np.nan,limit=a<=2*e,neighbour_7N_mag=23.9-2.5*np.log10(n1),neighbour_7S_mag=23.9-2.5*np.log10(n2)))
Z=pd.DataFrame(Z); Z.round(3).to_csv(TB+'star_ztf_by_year.csv',index=False); z.round(5).to_csv(TB+'star_ztf_by_photo.csv',index=False); print(Z.round(2).to_string())
for _,q in Z[~Z.limit].iterrows(): add(q.yr,q.band,q.mag,q.err,f'ZTF, {q.photos} photos fitted')
S=pd.read_csv(C+'spherex26.csv'); S['yr']=yr(S.mjd); sg=lambda v:1.25*1.48*np.median(abs(v-np.median(v)))/np.sqrt(len(v)); SP=[]
for b,l1,l2,zp in (('J',1.17,1.33,1594),('H',1.5,1.8,1024),('K',2.0,2.3,666.8),('W1',3.1,3.7,309.5),('W2',4.3,4.95,171.8)):
    v={p:S[(S.pos==p)&S.lam.between(l1,l2)].f for p in S.pos.unique()}; s=v['star'].median(); c=np.array([v[p].median() for p in v if p!='star']); hi=s-c.min()+2*sg(v['star']); SP.append(dict(band=b,images=len(v['star']),star_mJy=s,err_mJy=sg(v['star']),empty_1=c[0],empty_2=c[1],empty_3=c[2],highest_mJy=hi,brighter_than_this_excluded_mag=-2.5*np.log10(hi/1e3/zp),mag_as_measured=-2.5*np.log10(s/1e3/zp) if s>2*sg(v['star']) else np.nan))
SP=pd.DataFrame(SP); SP.round(3).to_csv(TB+'star_spherex_limits.csv',index=False); S.round(4).to_csv(TB+'star_spherex_by_image.csv',index=False); print(SP.round(3).to_string())
H=pd.DataFrame(rows,columns=['year','band','mag','err','source']).sort_values(['band','year']); H.to_csv(TB+'star_history.csv',index=False); print(H[H.band.isin(list('grizy'))].to_string())
# fades by colour
zp=dict(g=3631,r=3631,i=3631,z=3631,y=3631,J=1594,H=1024,K=666.8,W1=309.5,W2=171.8); lam=dict(g=.477,r=.62,i=.76,z=.89,y=.97,J=1.235,H=1.65,K=2.16,W1=3.35,W2=4.6); AX=dict(g=1.17,r=.87,i=.68,z=.51,y=.43,J=.28,H=.18,K=.115,W1=.06,W2=.05)
m=lambda b,a,c:H[(H.band==b)&H.year.between(a,c)&~H.source.str.contains('ZTF')].mag.mean(); F=[]
for b in 'grizyJHK': F.append(dict(band=b,first=m(b,1998,2009),y2010=m(b,2010,2010.99),y2017=m(b,2017,2018)))
for b in ('W1','W2'): x=w[w.b==int(b[1])].set_index('ep').m_diff; F.append(dict(band=b,first=np.nan,y2010=m(b,2010,2011),y2014=x[7],y2017=x[14],y2023=x[[26,27]].mean()))
F=pd.DataFrame(F).set_index('band'); F['wavelength_um']=pd.Series(lam); F['fade_first_to_2010']=F.y2010-F['first']; F['fade_first_to_2017']=F.y2017-F['first']; F.loc[['W1','W2'],'fade_first_to_2017']=F.y2017-F.y2010; F['fade_to_2023']=F.y2023-F.y2010; F['ordinary_dust_fade_scaled_to_r']=pd.Series(AX)/AX['r']*F.fade_first_to_2017['r']; F.round(3).to_csv(TB+'fade_by_colour.csv'); print(F.round(2).to_string())
nw=pd.read_csv(C+'nw26.csv'); nw=nw[nw.r>8]; nv=pd.read_csv(C+'nb_visible26.csv'); nw.round(3).to_csv(TB+'neighbour_stars_wise.csv',index=False); nv[['RAJ2000','DEJ2000','rmag','imag','zmag_s','r2mag','i2mag','zmag','dr','di','dz','sep']].round(4).to_csv(TB+'neighbour_stars_visible.csv',index=False); print(len(nw),nw[['d1','d2']].abs().median().tolist(),nw.d1.max(),nw.d2.max(),len(nv))
q=pd.read_csv('control_histories.csv').sort_values('mjd'); O=pd.DataFrame([(i,g.w1.iloc[-2:].mean()-g.w1.iloc[0],g.w2.iloc[-2:].mean()-g.w2.iloc[0]) for i,g in q.groupby('ID')],columns=['ID','change_3.4um','change_4.6um']); O.round(3).to_csv(TB+'other_variable_young_stars.csv',index=False); a,b=F.y2023['W1']-F.y2014['W1'],F.y2023['W2']-F.y2014['W2']; print('ours',a,b,'others as large',(O['change_3.4um']>=a).sum(),(O['change_4.6um']>=b).sum(),'both',((O['change_3.4um']>=a)&(O['change_4.6um']>=b)).sum(),len(O))
