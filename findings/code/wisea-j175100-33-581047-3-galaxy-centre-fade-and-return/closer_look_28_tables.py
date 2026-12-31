"""Tables for the galaxy WISEA J175100.33-581047.3, Star Hunter vanish hunt 28. Reads the downloads in .cache, writes out28/tables."""
import os,glob,io,requests,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
W=os.environ.get('CS_WORKDIR','.'); K=W+'/.cache/'; O=W+'/out28/'; T=O+'tables/'; os.makedirs(T,exist_ok=True); RA,DE=267.75138,-58.17984
yr=lambda m:2000+(np.asarray(m)-51544.5)/365.25
# 1. NEOWISE single readings, grouped by visit (public Amazon copy)
H=pd.read_pickle(K+'H267.pkl'); H=H[(H.qual_frame>0)&(H.s<2.5)].sort_values('mjd'); H['visit']=(H.mjd.diff()>30).cumsum(); r=[]
for v,g in H.groupby('visit'):
    d=dict(mjd=g.mjd.median(),year=float(yr(g.mjd.median())))
    for b in (1,2):
        x=g[f'w{b}mpro'].astype(float).dropna(); d.update({f'w{b}':x.median(),f'w{b}_err':1.4826*np.median(abs(x-x.median()))/np.sqrt(max(len(x),1)),f'w{b}_n':len(x)})
    r.append(d)
V=pd.DataFrame(r); V.round(4).to_csv(T+'infrared_by_visit.csv',index=False)
# 2. Independent measurement of the same pictures: Legacy Surveys DR11 forced photometry on co-added WISE pictures, 2010 to 2024
q='select * from ls_dr11.wise where ls_id_dr11=48422702079293716'; p=K+'ls_wise.csv'
if not os.path.exists(p): open(p,'w').write(requests.get('https://datalab.noirlab.edu/tap/sync',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q),timeout=60).text)
w=pd.read_csv(p).iloc[0]; r=[]
for i in range(1,26):
    if w.get(f'lc_mjd_w1_{i}',0)>0: r.append(dict(mjd=w[f'lc_mjd_w1_{i}'],year=float(yr(w[f'lc_mjd_w1_{i}'])),w1_flux=w[f'lc_flux_w1_{i}'],w1_err=w[f'lc_flux_ivar_w1_{i}']**-.5,w2_flux=w[f'lc_flux_w2_{i}'],w2_err=w[f'lc_flux_ivar_w2_{i}']**-.5))
L=pd.DataFrame(r); L['w1_share_of_2010']=L.w1_flux/L.w1_flux[:2].mean(); L['w2_share_of_2010']=L.w2_flux/L.w2_flux[:2].mean(); L.round(4).to_csv(T+'infrared_second_measurement.csv',index=False)
# 3. Gaia DR4 visits and the control: every light in the same Gaia file with the same starting brightness
g=pd.read_pickle(K+'g4_267.pkl').sort_values('g_obs_time'); g=g.assign(mjd=g.g_obs_time+55197,year=yr(g.g_obs_time+55197)); g[['mjd','year','g_flux','g_flux_error','g_mag','bp_flux','bp_flux_error','rp_flux','rp_flux_error','g_n_obs']].round(4).to_csv(T+'gaia_visits.csv',index=False)
t=pd.read_pickle(K+'g4_group.pkl'); t=t[np.isfinite(t.g_flux)&(t.g_flux>0)&(t.g_obs_time<2600)]; a=t[t.g_obs_time<1950].groupby('source_id').g_flux.agg(['median','size']); b=t[t.g_obs_time>2090].groupby('source_id').g_flux.agg(['median','size'])
c=a.join(b,lsuffix='_first',rsuffix='_last').dropna(); c=c[(c.size_first>=3)&(c.size_last>=3)&c.median_first.between(120,450)]; c['last_over_first']=c.median_last/c.median_first; c.reset_index().rename(columns={'source_id':'gaia_dr4'}).round(4).to_csv(T+'gaia_control.csv',index=False)
print('Gaia control',len(c)-1,'others; lowest',c.last_over_first.nsmallest(3).round(3).tolist())
# 4. WISE neighbours within 14 arcminutes, by year
D=pd.read_pickle(K+'nbw.pkl'); X=np.c_[(D.ra-RA)*np.cos(np.radians(DE))*3600,(D.dec-DE)*3600]; from scipy.spatial import cKDTree
s=D.year.to_numpy()==1; s&=D.w1mpro.between(10,14.3).to_numpy(); P=X[s]; Q=cKDTree(P); used=np.zeros(len(P),bool); S=[]
for i in range(len(P)):
    if used[i]: continue
    k=Q.query_ball_point(P[i],3); used[k]=True
    if len(k)>=8: S.append(np.median(P[k],0))
S=np.array(S); near=cKDTree(X[D.w1mpro.lt(15.2).to_numpy()]); A=cKDTree(X); y=D.year.to_numpy(); m1=D.w1mpro.to_numpy(float); m2=D.w2mpro.to_numpy(float); r=[]
for v in S:
    if len(near.query_ball_point(v,14))>len(near.query_ball_point(v,3))*1.15: continue   # another light within 14 arcsec
    k=A.query_ball_point(v,3); z=pd.DataFrame(dict(y=y[k],m1=m1[k],m2=m2[k])).groupby('y').median()
    if len(z)==11: r.append(dict(arcmin_east=v[0]/60,arcmin_north=v[1]/60,is_galaxy=bool(np.hypot(*v)<3),**{f'w1_{2013+j}':z.m1[j] for j in range(1,12)},**{f'w2_{2013+j}':z.m2[j] for j in range(1,12)}))
N=pd.DataFrame(r); N.round(4).to_csv(T+'infrared_neighbours.csv',index=False); n=N[~N.is_galaxy]; print('neighbours',len(n),'galaxy in table',N.is_galaxy.sum());
for u,v in ((2014,2023),(2023,2024)): d=n[f'w1_{v}']-n[f'w1_{u}']; print(u,v,'median',round(d.median(),3),'biggest',round(d.abs().max(),3))
# 5. Other active galaxies: colour W1-W2 above 0.8 and W1 brighter than 13 in 2014
f=glob.glob(K+'agnhi_*.pkl'); G=pd.concat([pd.read_pickle(x) for x in f]); G=G[G.n24>=5]; G['w1_change']=G.n1-G.w1; G['w2_change']=G.n2-G.w2; G=G.rename(columns=dict(w1='w1_2014',w2='w2_2014',n1='w1_2023',n2='w2_2023')); G[['ra','dec','patch','w1_2014','w2_2014','w1_2023','w2_2023','w1_change','w2_change']].round(4).to_csv(T+'other_active_galaxies.csv',index=False); print('active galaxies',len(G),'faded 1 mag:',(G.w1_change>1).sum(),'2 mag:',(G.w1_change>2).sum(),'biggest',G.w1_change.nlargest(4).round(2).tolist(),'patches',G.patch.nunique())
# 6. SPHEREx
s=pd.read_csv(K+'spx_g267.csv'); s['place']=s.k.map({0:'galaxy',1:'empty spot 1',2:'empty spot 2',3:'empty spot 3'}); s['year']=yr(s.mjd); s[['place','mjd','year','lam','f','e']].rename(columns=dict(lam='wavelength_um',f='light_mJy',e='err_mJy')).round(5).to_csv(T+'spherex_by_image.csv',index=False)
g=s[s.k==0]; em=s[s.k>0]; print(np.unique((g.mjd//60).astype(int),return_counts=True)); g=g.assign(ep=np.digitize(g.mjd,[61000,61200]));
for lo,hi in ((3.2,3.6),(4.3,4.8)):
    for e,h in g[g.lam.between(lo,hi)].groupby('ep'): z=em[em.lam.between(lo,hi)]; print(lo,hi,e,round(h.year.median(),2),len(h),'median mJy',round(h.f.median()-z.f.median(),3),'+-',round(1.25*1.4826*np.median(abs(h.f-h.f.median()))/np.sqrt(len(h)),3))
print(V.round(3).to_string()); print(L.round(3).to_string())
