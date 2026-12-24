#!/usr/bin/env python3
# Claude Science — the python cells of one conversation, exported 2026-12-24 22:24 UTC
# assembled by Claude Science from its record of each cell (the cell's code as read back after it ran) — the code that RAN, nothing re-derived but for ACCOUNT-ID-REMOVED, which stands for an account's folder in a path, and for a cell marked kept, which stands indented inside try/except and ends with the statement that failed; run it top to bottom in one interpreter

# ── cell 1 · run_vbamvkqvzf11bvh1ynb3x804jr · succeeded ─────────────────────────────────────────────

import os,numpy as np,pandas as pd,pickle,json
C=os.environ['CS_WORKDIR']+'/.cache/'
z=pd.read_csv('/tmp/z304.csv'); print(z.head(3).to_string(),len(z)); z['yr']=2000+(z.mjd-51544.5)/365.25
def st(y): return np.where(y<2021.75,'before',np.where((y>2022.25)&(y<2024.22),'dark',np.where(y>2024.6,'after','change')))
z['s']=st(z.yr)
print(z.groupby(['f','s']).mag.describe().round(3).to_string())
S=pickle.load(open(C+'look/wst.pkl','rb')); print(type(S), (list(S)[:3] if hasattr(S,'__iter__') else ''))
A=pd.concat([pickle.load(open(C+f'look/w_304.6493_{i}.pkl','rb')).assign(k=i) for i in range(1,12)]) ; print(A.columns.tolist(),len(A))

# ── cell 2 · run_bxd19a9af83r8qb3ynr370a3qx · succeeded ─────────────────────────────────────────────

import requests
from concurrent.futures import ThreadPoolExecutor
print([k for k in ('A','ST','T','stk','WF') if k in globals()])
# WISE neighbours: match every reading within 400" to reference stars, W1 10.5-13.5
RA,DE=304.649267,40.918871; cd=np.cos(np.radians(DE))
A['yr']=2000+(A.mjd-51544.5)/365.25
from scipy.spatial import cKDTree
B=A.copy(); B['x']=(B.ra-RA)*cd*3600; B['y']=(B.dec-DE)*3600
r0=B[(B.yr<2021.75)]; 
# reference: AllWISE-independent; cluster by visiting the 2014 epoch
seed=r0[(r0.k==1)&r0.w1mpro.between(10.8,13.3)]; pts=[]; t=cKDTree(seed[['x','y']].values); used=np.zeros(len(seed),bool)
for i in range(len(seed)):
    if used[i]: continue
    n=t.query_ball_point(seed[['x','y']].values[i],1.8); used[n]=True
    if len(n)>=8: pts.append(np.median(seed[['x','y']].values[n],0))
pts=np.array(pts); T0=cKDTree(B[['x','y']].values); rows=[]
for p in pts:
    q=B.iloc[T0.query_ball_point(p,2.5)]
    a=q[q.yr<2021.75]; b=q[(q.yr>2022.25)&(q.yr<2024.0)]
    if len(a)<60: continue
    rows.append(dict(x=p[0],y=p[1],r=np.hypot(*p),w1=a.w1mpro.median(),w2=a.w2mpro.median(),n=len(a),nd=len(b),d1=b.w1mpro.median()-a.w1mpro.median() if len(b)>5 else np.nan,d2=b.w2mpro.median()-a.w2mpro.median() if len(b)>5 else np.nan))
NW=pd.DataFrame(rows); print(len(NW)); print(NW[['nd','d1','d2']].describe().round(3).to_string()); print(NW[NW.r<5]); print(NW.sort_values('d1').tail(6).round(2).to_string()); print('fewer than 10% of expected readings while dark:',(NW.nd<0.1*NW.n*16/64).sum())
NW.to_csv(C+'nw25.csv',index=False)
# ZTF neighbours
try:
    j=requests.get('https://db.ztf.snad.space/api/v3/data/latest/circle/full/json',params=dict(ra=RA,dec=DE,radius_arcsec=59.9),timeout=70).json()
    R=[]
    for o,v in j.items():
        m=v['meta']; c=m['coord'] if 'coord' in m else m['coord_string']; l=pd.DataFrame(v['lc']); 
        if m['filter'] not in('zg','zr') or len(l)<60: continue
        l=l[l.catflags==0] if 'catflags' in l else l
        s=st(2000+(l.mjd-51544.5)/365.25); a=l.mag[s=='before']; b=l.mag[s=='dark']; e=l.mag[s=='after']
        if len(a)>30 and len(b)>10: R.append(dict(oid=o,f=m['filter'],ra=c['ra'],dec=c['dec'],n=len(l),before=a.median(),dark=b.median(),after=e.median(),sd=a.std()))
    ZN=pd.DataFrame(R); ZN['r']=np.hypot((ZN.ra-RA)*cd,ZN.dec-DE)*3600; ZN['d']=ZN.dark-ZN.before; ZN.to_csv(C+'zn25.csv',index=False)
    print(ZN.sort_values('r').round(3).head(6).to_string()); o=ZN[ZN.r>2]; print(len(o),o.d.describe().round(3).to_string())
except Exception as ex: print('ztf',repr(ex)[:200])
q=pd.read_csv('/mnt/project-files/erupt-hunt-17/tables/control_histories.csv'); print(q.shape); print(q.head(4).to_string())

# ── cell 3 · run_zac1bddt3f616gz09pxr5aw1xr · succeeded ─────────────────────────────────────────────

print(type(WF)); print(WF.to_string() if hasattr(WF,'to_string') else str(WF)[:1500]); print(type(stk),str(ST)[:200])
s=B[np.hypot(B.x,B.y)<2.5].copy(); s['v']=(s.yr*2).round()/2
W=s.groupby('v').agg(yr=('yr','median'),w1=('w1mpro','median'),s1=('w1mpro','std'),w2=('w2mpro','median'),s2=('w2mpro','std'),n=('w1mpro','size')); print(W.round(3).to_string())
# comparison stars
out=[]
for i,g in q.groupby('ID'):
    g=g.sort_values('mjd').reset_index(drop=True)
    best=0
    for band in ('w2',):
        for a in range(4,len(g)-3):
            ref=g[band][:a].median(); run=g[band][a:a+4]
            if len(run)==4 and (g.mjd[a+3]-g.mjd[a])>450: best=max(best,run.min()-ref)
    out.append((i,len(g),best))
O=pd.DataFrame(out,columns=['ID','n','drop4']); print(len(O),(O.drop4>=1.3).sum(),(O.drop4>=1.6).sum(), O.sort_values('drop4').tail(8).to_string())
t=requests.get('https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt',timeout=60).text; L=t.split('\n'); h=[l for l in L if l.startswith('#SpT')][0].split(); print(h)
for l in L:
    if l.split()[:1] and l.split()[0] in('K3V','K4V','K5V','K6V','K7V','K8V','K9V','M0V','M1V','M2V','M3V'): print(l)

# ── cell 4 · run_78prqhyqpmq7n650zpess394yz · succeeded ─────────────────────────────────────────────

import glob
from astropy.io import fits; from astropy.wcs import WCS
# i-band photometry on public ZTF cut-outs, calibrated on neighbour stars from Pan-STARRS mean magnitudes
u='https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=II/349/ps1&-c=304.649267%2B40.918871&-c.rs=200&-out=RAJ2000,DEJ2000,gmag,rmag,imag,zmag,e_imag&-out.max=5000'
l=[x.split('\t') for x in requests.get(u,timeout=60).text.split('\n') if x and x[0]!='#']; P=pd.DataFrame(l[3:],columns=['ra','dec','g','r','i','z','ei']).apply(pd.to_numeric,errors='coerce').dropna(subset=['i'])
P.to_csv(C+'ps1_nb.csv',index=False)
def ap(d,x,y,rr=3.):
    X,Y=np.meshgrid(np.arange(d.shape[1]),np.arange(d.shape[0])); R=np.hypot(X-x,Y-y); a=R<=rr; b=(R>9)&(R<15); bg=np.nanmedian(d[b]); sd=1.48*np.nanmedian(abs(d[b]-bg)); return np.nansum(d[a]-bg),sd*np.sqrt(a.sum())
def phot(f,col):
    h=[k for k in fits.open(f) if k.data is not None][0]; d=h.data.astype(float); w=WCS(h.header); sel=P[P[col].between(14.5,17.8)]
    x,y=w.all_world2pix(sel.ra,sel.dec,0); ok=(x>16)&(y>16)&(x<d.shape[1]-16)&(y<d.shape[0]-16); zps=[]
    for a,b,m in zip(x[ok],y[ok],sel[col][ok]):
        fl,_=ap(d,a,b); 
        if fl>0: zps.append(m+2.5*np.log10(fl))
    zp=np.median(zps); s=1.48*np.median(abs(np.array(zps)-zp)); a,b=w.all_world2pix(RA,DE,0); fl,e=ap(d,a,b); return h.header.get('OBSMJD'),-2.5*np.log10(fl)+zp,1.086*e/fl,s/np.sqrt(len(zps)),len(zps)
IM=[]
for f in sorted(glob.glob(C+'look/zc/*_z?_*.fits')):
    b=f.split('_')[-5]; 
    try: r=phot(f,b[1]); IM.append((os.path.basename(f)[4:12],b)+r)
    except Exception as e: print(os.path.basename(f)[:20],repr(e)[:80])
IM=pd.DataFrame(IM,columns=['date','f','mjd','mag','err','zperr','n']); print(IM.round(3).to_string()); IM.to_csv(C+'zimg_phot.csv',index=False)

# ── cell 5 · run_7r5za8rkgqp164khqaa8fgwnqs · succeeded ─────────────────────────────────────────────

# magnitudes by state. optical AB, infrared Vega
nm=lambda f,s: z[(z.f==f)&(z.s==s)].groupby(z.mjd.round()).mag.median()
rows=[]
for b,f in (('g','zg'),('r','zr')):
    r={'band':b}
    for s in ('before','dark','after'):
        v=nm(f,s); r[s]=v.median(); r['sd_'+s]=v.std(); r['n_'+s]=len(v)
        r['err_'+s]=z[(z.f==f)&(z.s==s)].err.median()
    rows.append(r)
i_d=IM[(IM.f=='zi')&(IM.mjd<60300)].mag; v=nm('zi','before')
rows.append(dict(band='i',before=v.median(),dark=i_d.median(),after=np.nan,sd_before=v.std(),sd_dark=i_d.std(),n_before=len(v),n_dark=len(i_d)))
for b,c in (('W1','w1'),('W2','w2')):
    w=W[W.index<2021.75][c]; f=WF[(WF.b==int(b[1]))&(WF.when=='2022-23')].iloc[0]; rows.append(dict(band=b,before=w.median(),dark=f.mag,sd_before=w.std(),n_before=len(w),n_dark=4,err_dark=f.magerr))
M=pd.DataFrame(rows).set_index('band'); M['fade']=M.dark-M.before; M.to_csv(C+'states.csv'); print(M.round(3).T.to_string())
lam=np.array([.477,.62,.76,3.35,4.6]); zp=np.array([3631,3631,3631,309.5,171.8]); AX=dict(zip('griJHK',[1.17,.87,.68,.28,.18,.115])); AX.update(W1=.06,W2=.05)
B0=['g','r','i','W1','W2']; ex=10**(.4*2.37*np.array([AX[b] for b in B0]))
F=lambda c:1e3*zp*10**(-.4*M.loc[B0,c].values.astype(float))*ex
Fb,Fd=F('before'),F('dark'); L=Fb-Fd; print('dereddened mJy before',Fb.round(3),'dark',Fd.round(3),'lost',L.round(3)); print('nuFnu lost rel',(L/lam/(L/lam)[1]).round(2),'share of light lost',(L/Fb).round(3))
# lost light temperature between g,r,i / dust colour W1-W2
from scipy.optimize import brentq
bb=lambda l,T:l**-3/(np.exp(14387.77/(l*T))-1)
try: print('W1/W2 colour temperature of the lost light',brentq(lambda T:bb(3.35,T)/bb(4.6,T)-L[3]/L[4],300,6000))
except Exception as e: print(e)
for a,b in ((0,1),(0,2),(1,2)):
    try: print('optical lost T',a,b,round(brentq(lambda T:bb(lam[a],T)/bb(lam[b],T)-L[a]/L[b],1500,60000)))
    except Exception as e: print(a,b,e, L[a]/L[b])
# screen test: grey fraction cover + any reddening law must be monotonic
d=M.fade; print('screen: i fades',round(d['i'],2),'W2 fades',round(d['W2'],2),'difference',round(d['W2']-d['i'],2),'+-',round(np.sqrt(M.err_dark['W2']**2+(M.sd_before['W2']/4)**2+(M.sd_before['i']/np.sqrt(M.n_before['i']))**2+.03**2),2))
# bare star dark: dwarfs scaled to r
for sp,gr,ri,vk,kw,V_r in (('K7',1.26,.48,3.35,.110,.53),('M0',1.33,.60,3.65,.120,.56),('M1',1.40,.80,4.00,.130,.59)):
    r0=M.dark['r']-.87*2.37; K=r0-(vk-V_r); print(sp,'M_r',round(r0-10.006,2),'dark (g-r)0',round(M.dark['g']-M.dark['r']-.3*2.37,2),'(r-i)0',round(M.dark['r']-M.dark['i']-.19*2.37,2),'star W1',round(K-kw+.06*2.37,2),'W2',round(K-kw+.05*2.37,2),'K',round(K+.115*2.37,2))
    for b,w in (('W1',K-kw+.14),('W2',K-kw+.12)):
        f=lambda m:10**(-.4*m); print('   ',b,'dust glow dark/before',round((f(M.dark[b])-f(w))/(f(M.before[b])-f(w)),3), 'star share of dark',round(f(w)/f(M.dark[b]),2))

# ── cell 6 · run_6vy4p0fgtvhpaxtx26tvetp3w5 · succeeded ─────────────────────────────────────────────

IM=[]
for f in sorted(glob.glob(C+'look/zc/*_z?_*.fits')):
    b=f.split('_')[-5]
    try: IM.append((os.path.basename(f)[4:12],b)+phot(f,b[1]))
    except Exception as e: print(os.path.basename(f)[:20],repr(e)[:80])
IM=pd.DataFrame(IM,columns=['date','f','mjd','mag','err','zperr','n']); IM.to_csv(C+'zimg_phot.csv',index=False)
print(IM[(IM.f=='zi')|(IM.mjd>60300)].round(3).to_string()); print(sorted(IM[IM.mjd<60300].date.unique())[-1], len(IM))
i_a=IM[(IM.f=='zi')&(IM.mjd>60500)].mag
M.loc['i','after']=i_a.median() if len(i_a) else np.nan
sp=pd.read_csv(C+'spherex_star.csv'); sp['yr']=2000+(sp.mjd-51544.5)/365.25; print(len(sp),sp.yr.min(),sp.yr.max())
e=np.geomspace(.75,5.0,19); sp['bin']=np.digitize(sp.lam_um,e); 
SP=sp.groupby('bin').agg(lam=('lam_um','median'),f=('flux_mJy','median'),sd=('flux_mJy',lambda v:1.48*np.median(abs(v-v.median()))),n=('flux_mJy','size'),ctl=('control_mJy','median')); SP['err']=1.25*SP.sd/np.sqrt(SP.n); print(SP.round(3).to_string())
SP.to_csv(C+'spherex_binned.csv',index=False); M.to_csv(C+'states.csv')

# ── cell 7 · run_jmdxgvg039ftyzd29egx19bfz6 · succeeded ─────────────────────────────────────────────

import inspect
try: print(inspect.getsource(stk))
except Exception as e: print(repr(e))
print(list(ST)[:12],{k:len(v) for k,v in ST.items()}); print(type(T),str(T)[:200])
b=z[z.s=='before']
# is the dark flicker real? intrinsic scatter in r by state, nightly
for s in('before','dark','after'):
    for f in('zr','zg'):
        x=z[(z.f==f)&(z.s==s)].copy(); g=x.groupby(x.mjd.round()); m=g.mag.median(); er=np.sqrt((g.err.mean()**2)/g.size()).median(); sd=1.48*np.median(abs(m-m.median())); print(s,f,len(m),'robust sd',round(sd,3),'err',round(er,3),'own flicker',round(np.sqrt(max(sd**2-er**2,0)),3))
x=z[(z.f=='zr')&(z.s=='change')]; print(x.groupby(x.mjd.round()).mag.median().to_frame().assign(yr=lambda d:2000+(d.index-51544.5)/365.25).round(3).to_string())

# ── cell 8 · run_ajjb0cs50d0ckycvzrc10s9qcb · succeeded ─────────────────────────────────────────────

OUT=os.environ['CS_WORKDIR']+'/out25/'; TB=OUT+'tables/'; os.makedirs(TB,exist_ok=True)
nz=z.copy(); nz['night']=nz.mjd.round(); Q=nz.groupby(['f','night']).agg(mjd=('mjd','median'),year=('yr','median'),mag=('mag','median'),err=('err','median'),n=('mag','size'),state=('s','first')).reset_index().rename(columns={'f':'filter'}); Q['filter']=Q['filter'].str[1]
Q.drop(columns='night').round(4).to_csv(TB+'star_ztf_by_night.csv',index=False)
W2=W[W.n>5].reset_index()[['yr','w1','s1','w2','s2','n']].assign(source='NEOWISE single readings, median of the visit'); a=WF[WF.when.isin(['2022.4','2022.8','2023.4','2023.8'])].pivot(index='when',columns='b',values=['mag','magerr'])
W2=pd.concat([W2,pd.DataFrame(dict(yr=a.index.astype(float),w1=a['mag'][1].values,s1=a['magerr'][1].values,w2=a['mag'][2].values,s2=a['magerr'][2].values,n=0,source='fit on stacked NEOWISE pictures'))]).sort_values('yr'); W2.round(3).to_csv(TB+'star_wise_by_visit.csv',index=False)
M['share_of_light_lost']=1-10**(-.4*M.fade); M.round(3).to_csv(TB+'three_states.csv'); sp[['mjd','yr','lam_um','flux_mJy','err_mJy','control_mJy']].round(4).to_csv(TB+'star_spherex_by_image.csv',index=False)
NW.assign(sep=NW.r).drop(columns='r').round(3).to_csv(TB+'neighbour_stars_wise.csv',index=False); ZN.round(4).to_csv(TB+'neighbour_stars_ztf.csv',index=False); IM.round(4).to_csv(TB+'star_photometry_on_ztf_pictures.csv',index=False)
O.rename(columns={'drop4':'largest_4visit_drop_4.6um_mag'}).round(3).to_csv(TB+'other_variable_young_stars.csv',index=False)
old=pd.DataFrame([('2MASS 1998','J',14.748),('2MASS 1998','H',13.814),('2MASS 1998','K',12.885),('UKIDSS 2008','J',14.741),('UKIDSS 2008','H',13.780),('UKIDSS 2008','K',12.823),('UKIDSS second visit','K',13.326),('Spitzer','3.6',11.95),('Spitzer','4.5',11.36),('Spitzer','5.8',11.03),('Spitzer','8.0',10.20),('Pan-STARRS','g',19.10),('Pan-STARRS','r',18.11),('Pan-STARRS','i',17.25),('Pan-STARRS','z',16.49)],columns=['source','band','mag']); old.to_csv(TB+'older_brightness.csv',index=False)
exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
import matplotlib.pyplot as plt
BL,RD,DK,GY='#1f77b4','#d1495b','#333333','#8a8a8a'; G,Rr,I1='#2a9d8f','#d1495b','#7b2d8b'
apply_figure_style(sizes=(11,10,9))
# Shows: Brightness over the years: two stacked panels, year across, magnitude up, green and red light above, 3.4 and 4.6 micron light below. The star is dark and calm in both from early 2022 to early 2024.
# Methods:
# 1. ZTF public readings, one point per night (median).
# 2. NEOWISE readings, median per half-year visit; bars show the scatter within a visit.
# 3. For 2022 and 2023 the star was measured on stacked NEOWISE pictures, because the catalogue no longer lists it; bars show the fit error.
fig,ax=plt.subplots(2,1,figsize=(8,6.2),sharex=True,layout='constrained')
for f,c,l,mk in (('g',G,'green light (g)','^'),('r',Rr,'red light (r)','o')):
    q1=Q[Q['filter']==f]; ax[0].scatter(q1.year,q1.mag,s=9,c=c,marker=mk,alpha=.6,lw=0,label=l)
st0=W2[W2.n>0]; st1=W2[W2.n==0]
for b,sg,c,l,mk in (('w1','s1',BL,'3.4 µm','o'),('w2','s2',I1,'4.6 µm','s')):
    ax[1].errorbar(st0.yr,st0[b],st0[sg],fmt=mk,c=c,ms=5,lw=1,label=l); ax[1].errorbar(st1.yr,st1[b],st1[sg],fmt=mk,c=c,mfc='white',ms=6,lw=1,label=l+', from stacked pictures')
for a_ in ax: a_.axvspan(2022.25,2024.22,color='#e8e8e8',zorder=0,lw=0); a_.invert_yaxis(); a_.set_ylabel('Brightness (magnitudes)')
ax[0].set_title('The young star went dark and calm for two years, then came back'); ax[1].set_title('Its warm dust glow dropped at the same time'); ax[1].set_xlabel('Year'); ax[1].set_ylim(14.5,10.9)
ax[0].legend(loc='lower left',markerscale=2); ax[1].legend(loc='lower left',ncols=1)
fig.savefig(OUT+'2_brightness_over_years.png',dpi=200); check_figure(fig,OUT+'2_brightness_over_years.png',final_width_in=8,min_pt=8); plt.close(fig)

# ── cell 9 · run_1xt2fh1s41yh7vm7ss8fzndmgm · succeeded ─────────────────────────────────────────────

W2=W2[~((W2.yr>2024)&(W2.n>0))]; f4=WF[WF.when=='2024.4'].set_index('b'); W2=pd.concat([W2,pd.DataFrame([dict(yr=2024.37,w1=f4.mag[1],s1=f4.magerr[1],w2=f4.mag[2],s2=f4.magerr[2],n=0,source='fit on stacked NEOWISE pictures')])]).sort_values('yr'); W2.round(3).to_csv(TB+'star_wise_by_visit.csv',index=False)
sp['half']=(sp.yr*2).round()/2; sx=[]
for b,a1,a2,zz in (('w1',3.1,3.7,309.5),('w2',4.3,4.95,171.8)):
    for h,g in sp[sp.lam_um.between(a1,a2)].groupby('half'):
        if len(g)>=4: md=g.flux_mJy.median(); sx.append((b,g.yr.median(),-2.5*np.log10(md/1e3/zz),1.086*1.25*1.48*np.median(abs(g.flux_mJy-md))/np.sqrt(len(g))/md,len(g)))
SX=pd.DataFrame(sx,columns=['band','yr','mag','err','n']); print(SX.round(3)); SX.round(3).to_csv(TB+'star_spherex_by_season.csv',index=False)
apply_figure_style(sizes=(11,10,9))
from matplotlib.lines import Line2D
# Shows: 2_brightness_over_years.png: Brightness over the years: two panels, year across, magnitude up; green and red light above, 3.4 and 4.6 micron light below. The star is dark and calm in both from early 2022 to early 2024.
# Changed: added SPHEREx 2025-26 points; the 2024 infrared point now comes from the stacked pictures.
# Methods: 2_brightness_over_years.png
# 1. ZTF public readings, one point per night (median).
# 2. NEOWISE readings to 2021, median per half-year visit; bars show the scatter within a visit.
# 3. From 2022 the star was measured on stacked NEOWISE pictures, because the catalogue no longer lists it properly; bars show the fit error.
# 4. SPHEREx 2025-26: median of images taken near each wavelength; bars show the error of the median.
fig,ax=plt.subplots(2,1,figsize=(8,6.4),sharex=True,layout='constrained')
for f,c,l,mk in (('g',G,'green light (g)','^'),('r',Rr,'red light (r)','o')):
    q1=Q[Q['filter']==f]; ax[0].scatter(q1.year,q1.mag,s=9,c=c,marker=mk,alpha=.6,lw=0,label=l)
st0=W2[W2.n>0]; st1=W2[W2.n==0]
for b,sg,c,mk in (('w1','s1',BL,'o'),('w2','s2',I1,'s')):
    ax[1].errorbar(st0.yr,st0[b],st0[sg],fmt=mk,c=c,ms=5,lw=1); ax[1].errorbar(st1.yr,st1[b],st1[sg],fmt=mk,c=c,mfc='white',ms=6,lw=1); k=SX[SX.band==b]; ax[1].errorbar(k.yr,k.mag,k.err,fmt='D' if b=='w1' else 'v',c=c,mfc='#f2c14e',ms=6,lw=1)
for a_ in ax: a_.axvspan(2022.25,2024.22,color='#e8e8e8',zorder=0,lw=0); a_.invert_yaxis(); a_.set_ylabel('Brightness (magnitudes)')
ax[0].set_title('The young star went dark and calm for two years, then came back'); ax[1].set_title('Its warm dust glow dropped at the same time'); ax[1].set_xlabel('Year'); ax[1].set_ylim(14.4,10.9)
ax[0].legend(loc='lower left',markerscale=2)
h=[Line2D([],[],marker='o',c=BL,ls='',label='3.4 µm'),Line2D([],[],marker='s',c=I1,ls='',label='4.6 µm'),Line2D([],[],marker='o',c=DK,mfc='white',ls='',label='from stacked pictures'),Line2D([],[],marker='D',c=DK,mfc='#f2c14e',ls='',label='SPHEREx telescope')]; ax[1].legend(handles=h,loc='lower left')
fig.savefig(OUT+'2_brightness_over_years.png',dpi=200); check_figure(fig,OUT+'2_brightness_over_years.png',final_width_in=8,min_pt=8,pictures=False); plt.close(fig)
# bare star model: M0 dwarf colours, dust A_V 2.37, scaled to dark r
bnd=['g','r','i','J','H','K','W1','W2']; lm=np.array([.477,.62,.76,1.235,1.65,2.16,3.35,4.6]); Z=np.array([3631]*3+[1594,1024,666.8,309.5,171.8]); AXA=np.array([AX[b] for b in bnd])*2.37
r0=M.dark['r']-.87*2.37; VK=3.65; Vr=.56; K0=r0-(VK-Vr); m0=np.array([r0+1.33,r0,r0-.60,K0+.19+.627,K0+.19,K0,K0-.12,K0-.12]); ms=m0+AXA; mj=lambda m,z_:1e3*z_*10**(-.4*np.asarray(m,float))
st_=pd.DataFrame(dict(band=bnd,wavelength_um=lm,bare_star_mJy=mj(ms,Z)));
st_['before_mJy']=[mj(M.before['g'],3631),mj(M.before['r'],3631),mj(M.before['i'],3631),mj(14.745,1594),mj(13.797,1024),mj(12.885,666.8),mj(M.before['W1'],309.5),mj(M.before['W2'],171.8)]
st_['dark_mJy']=[mj(M.dark['g'],3631),mj(M.dark['r'],3631),mj(M.dark['i'],3631),np.nan,np.nan,np.nan,mj(M.dark['W1'],309.5),mj(M.dark['W2'],171.8)]; print(st_.round(3).to_string()); st_.round(4).to_csv(TB+'light_by_colour.csv',index=False)
SPg=SP[SP.n>=3]; SPg.round(4).to_csv(TB+'star_spherex_binned.csv',index=False)
# Shows: 3_light_by_colour.png: Light by colour in three states: wavelength across, light received up, both logarithmic. In the dark state the light sits near a bare small star at every colour measured.
# Methods: 3_light_by_colour.png
# 1. Before: ZTF and NEOWISE medians up to 2021, plus 2MASS 1998 readings for 1.2 to 2.2 microns.
# 2. Dark: ZTF medians (3 pictures for the i band) and the fit on stacked 2022-23 NEOWISE pictures.
# 3. Recovered: SPHEREx 2025-26 images, median in each colour bin, bars show the error of the median.
# 4. Bare star: published colours of an M0 star, dimmed by the cluster's listed dust (A_V 2.37) and scaled to the dark-state red light only.
fig,a_=plt.subplots(figsize=(7.4,4.9),layout='constrained')
a_.plot(lm,st_.bare_star_mJy,c=GY,lw=2,ls='--',label='bare small star (M0), dimmed by the cluster\'s dust')
a_.plot(lm,st_.before_mJy,'o-',c=BL,ms=6,lw=1,label='before (up to 2021; 1.2 to 2.2 µm from 1998)')
a_.errorbar(SPg.lam,SPg.f,SPg.err,fmt='D',c='#b07d00',mfc='#f2c14e',ms=5,lw=1,label='recovered (SPHEREx, 2025 to 2026)')
k=st_.dark_mJy.notna(); er=np.array([.03,.02,.04,.163,.185])*.92*st_.dark_mJy[k]; a_.errorbar(lm[k],st_.dark_mJy[k],er,fmt='s',c=RD,ms=7,lw=1,label='dark (2022 to 2024)')
a_.set_xscale('log'); a_.set_yscale('log'); a_.set_xticks([.5,.7,1,2,3,5],['0.5','0.7','1','2','3','5']); a_.minorticks_off(); a_.set_yticks([.02,.05,.1,.2,.5,1,2,5],['0.02','0.05','0.1','0.2','0.5','1','2','5']); a_.set_xlabel('Wavelength (µm): visible light on the left, warm-dust glow on the right'); a_.set_ylabel('Light received (mJy)'); a_.set_ylim(.012,9); a_.set_title('While dark, little more than a bare star was left'); a_.legend(loc='lower right')
fig.savefig(OUT+'3_light_by_colour.png',dpi=200); check_figure(fig,OUT+'3_light_by_colour.png',final_width_in=7.4,min_pt=8,pictures=False); plt.close(fig)
# Shows: 4_dust_screen_test.png: How much each colour faded: wavelength across, fade in magnitudes up. The fade is smallest at 0.76 microns and rises to 1.89 at 4.6 microns, which no dust screen does.
# Methods: 4_dust_screen_test.png
# 1. Fade is the dark-state brightness minus the median brightness before 2021.75.
# 2. Bars combine the dark-state error with the error of the earlier median.
# 3. Curves show ordinary interstellar dust and a fully grey cover, both scaled to the red-light fade.
fig,a_=plt.subplots(figsize=(7,4.4),layout='constrained'); x=lam; y=M.loc[B0,'fade']; e_=[.03,.02,.045,np.hypot(.163,.058),np.hypot(.185,.066)]
xx=np.array([.477,.62,.76,1.235,1.65,2.16,3.35,4.6]); av=np.array([AX[b] for b in bnd]); a_.plot(xx,av/AX['r']*M.fade['r'],c=BL,ls='--',lw=1.6,label='ordinary dust in front'); a_.axhline(M.fade['r'],c=GY,ls=':',lw=1.8,label='large grains, same in all colours'); a_.errorbar(x,y,e_,fmt='o',c=RD,ms=8,lw=1.4,label='the star')
a_.set_xscale('log'); a_.set_xticks([.5,.7,1,2,3,5],['0.5','0.7','1','2','3','5']); a_.minorticks_off(); a_.set_ylim(0,2.5); a_.set_xlabel('Wavelength (µm)'); a_.set_ylabel('Fade (magnitudes)'); a_.set_title('Blue light and dust glow faded most, starlight least'); a_.legend(loc='lower left')
fig.savefig(OUT+'4_dust_screen_test.png',dpi=200); check_figure(fig,OUT+'4_dust_screen_test.png',final_width_in=7,min_pt=8,pictures=False); plt.close(fig)
# Shows: 5_neighbour_stars.png: Change of neighbour stars: two dot plots, usual brightness across, change while dark up. All neighbours stay near zero; the young star falls 1.7 magnitudes in both.
# Methods: 5_neighbour_stars.png
# 1. Left: ZTF r and g light curves within 60 arcseconds, median 2022.25 to 2024.22 minus median before 2021.75.
# 2. Right: NEOWISE stars within 400 arcseconds, same comparison at 3.4 microns up to 2024.0.
# 3. The star itself comes from the same ZTF curves and, at 3.4 microns, from the stacked pictures.
fig,ax=plt.subplots(1,2,figsize=(8.4,3.9),layout='constrained'); o=ZN[ZN.r>2]; ax[0].scatter(o.before,o.d,s=16,c=GY); s_=ZN[ZN.r<2]; ax[0].scatter(s_.before,s_.d,s=80,c=RD,marker='*'); n_=NW[NW.r>5]; ax[1].scatter(n_.w1,n_.d1,s=9,c=GY,alpha=.7,lw=0); ax[1].scatter([M.before['W1']],[M.fade['W1']],s=90,c=RD,marker='*')
for a_,t_ in zip(ax,(f'Visible light: {len(o)} neighbour curves',f'3.4 µm: {len(n_)} neighbours')): a_.axhline(0,c=DK,lw=.6); a_.set_ylim(2.4,-.5); a_.set_title(t_); a_.set_xlabel('Usual brightness (magnitudes)'); 
ax[0].set_ylabel('Change while dark (magnitudes)\nfainter is lower'); ax[0].annotate('the young star\n(red, green light)',(18.3,1.75),ha='center',va='center',xytext=(16.6,1.8)); ax[1].annotate('the young star',(M.before['W1'],M.fade['W1']),xytext=(-12,0),textcoords='offset points',ha='right',va='center')
fig.savefig(OUT+'5_neighbour_stars.png',dpi=200); check_figure(fig,OUT+'5_neighbour_stars.png',final_width_in=8.4,min_pt=8,pictures=False); plt.close(fig)

# ── cell 10 · run_7ab9a83tw2ybv08y4vpc9mbnpn · succeeded ────────────────────────────────────────────

from scipy.ndimage import map_coordinates
def cut(f,fov=50.,n=150):
    h=[k for k in fits.open(f) if k.data is not None][0]; w=WCS(h.header); d=h.data.astype(float); s_=(np.arange(n)+.5)/n*fov-fov/2; X_,Y_=np.meshgrid(-s_,s_); x,y=w.all_world2pix(RA+X_/3600/cd,DE+Y_/3600,0); return map_coordinates(np.where(np.isfinite(d),d,np.nanmedian(d)),[y,x],order=1)
IM['file']=[f for f in sorted(glob.glob(C+'look/zc/*_z?_*.fits'))][:len(IM)]
def norm(d,f,b):
    # scale pictures to one zero point using neighbour stars
    h=[k for k in fits.open(f) if k.data is not None][0]; w=WCS(h.header); D=h.data.astype(float); s=P[P[b].between(14.5,17.8)]; x,y=w.all_world2pix(s.ra,s.dec,0); ok=(x>16)&(y>16)&(x<D.shape[1]-16)&(y<D.shape[0]-16); q=[m+2.5*np.log10(max(ap(D,a,c)[0],1)) for a,c,m in zip(x[ok],y[ok],s[b][ok])]; zp=np.median(q); return (d-np.median(d))*10**(-.4*(zp-26))
dk=[norm(cut(f),f,'r') for f in IM[(IM.f=='zr')&(IM.mjd<60300)].file]; af=[norm(cut(f),f,'r') for f in IM[(IM.f=='zr')&(IM.mjd>60900)].file]
print(len(dk),len(af)); dk_,af_=np.median(dk,0),np.median(af,0)
idk=np.median([norm(cut(f),f,'i') for f in IM[(IM.f=='zi')].file],0)
for i_,j in ((dk_,'dark'),(af_,'after')): yy,xx=np.mgrid[0:150,0:150]; m_=np.hypot(xx-74.5,yy-74.5)<9; print(j,round(-2.5*np.log10(i_[m_].sum())+26+2.5*np.log10(9),2))
print(stk(1,[8.0,12.0])[0].shape)
np.savez_compressed(C+'photos.npz',dark=dk_,after=af_)

# ── cell 11 · run_ydnjab36xtpzy11qhsj1bxvegm · succeeded ────────────────────────────────────────────

rr=pd.read_csv(glob.glob(C+'vanish25/ref_304.64927*.csv')[0]).sort_values('nframes').iloc[-1]; f_=f'{int(rr.field):06d}'; u=f'https://irsa.ipac.caltech.edu/ibe/data/ztf/products/ref/{f_[:3]}/field{f_}/{rr.filtercode}/ccd{int(rr.ccdid):02d}/q{int(rr.qid)}/ztf_{f_}_{rr.filtercode}_c{int(rr.ccdid):02d}_q{int(rr.qid)}_refimg.fits?center={RA},{DE}&size=400arcsec&gzip=false'
rf=C+'look/ref304.fits'
if not os.path.exists(rf):
    for k in range(5):
        try:
            b_=requests.get(u,timeout=14).content
            if b_[:6]==b'SIMPLE': open(rf,'wb').write(b_); break
        except Exception as e: print(repr(e)[:60])
print(rr.to_dict())
be_=norm(cut(rf),rf,'r'); apply_figure_style(sizes=(11,10,9))
wb=[stk(2,[8.0,12.0,16.0,17.0,18.0,19.0])[0],stk(2,[24.0,25.0,26.0,27.0])[0],stk(2,[28.0])[0]]
print([k for k in ST if k[0]==2],[2000+(np.median([q['mjd'] for q in ST[k]])-51544.5)/365.25 for k in ST if k[0]==2])
# Shows: 1_then_and_now.png: Same patch of sky in three states: two rows of three photos, red light above and 4.6 micron light below, before, dark and after. The circled young star dims in the middle column while its neighbours stay the same.
# Methods: 1_then_and_now.png
# 1. Red light: ZTF reference picture, then medians of public ZTF pictures from 2022 to 2023 and from October 2025.
# 2. Each red picture is scaled with neighbour stars of known brightness; one shared grey scale.
# 3. 4.6 microns: medians of single NEOWISE pictures for each period, one shared grey scale.
def panels(axs,rows=2):
    for a_,d,t_ in zip(axs[0],(be_,dk_,af_),('Before','Dark, 2022 to 2023','After')): a_.imshow(np.arcsinh((d+3)/12),origin='lower',cmap='gray',vmin=0,vmax=np.arcsinh(180/12),extent=[25,-25,-25,25]); a_.set_title(t_)
    for a_,d in zip(axs[1],wb): d=d-np.nanmedian(d); a_.imshow(np.arcsinh(d/150),origin='lower',cmap='gray',vmin=-.3,vmax=np.arcsinh(5000/150),extent=[60,-60,-60,60])
    for r_ in axs:
        for a_ in r_: a_.set_xticks([]); a_.set_yticks([]); a_.spines[:].set_visible(False)
    for a_ in axs[0]: a_.add_patch(plt.Circle((0,0),4,fill=False,color='#f2a900',lw=1.8))
    for a_ in axs[1]: a_.add_patch(plt.Circle((0,0),9,fill=False,color='#f2a900',lw=1.8))
    axs[0][0].set_ylabel('Red light (ZTF)'); axs[1][0].set_ylabel('4.6 µm (NEOWISE)')
print(-2.5*np.log10(be_[m_].sum())+26+2.5*np.log10(9),be_.max(),dk_.max())
fig,axs=plt.subplots(2,3,figsize=(8,5.7),layout='constrained'); panels(axs)
fig.savefig(OUT+'1_then_and_now.png',dpi=200); check_figure(fig,OUT+'1_then_and_now.png',final_width_in=8,min_pt=8,pictures=False); plt.close(fig)
# Shows: 6_flicker_stopped.png: Flicker by state: three histograms of nightly red-light changes around the median, for before, dark and after. The star's own scatter falls from 0.286 to 0.065 magnitudes and returns to 0.205.
# Methods: 6_flicker_stopped.png
# 1. Nightly ZTF red-light medians minus the median of each period.
# 2. Own flicker is the robust scatter with the typical measuring error taken off in squares.
fig,ax=plt.subplots(3,1,figsize=(6.4,4.8),sharex=True,layout='constrained')
for a_,s_,l,c,k in zip(ax,('before','dark','after'),('Before (2018 to 2021)','Dark (2022 to early 2024)','After (late 2024 to 2025)'),(BL,RD,'#b07d00'),(.286,.065,.205)):
    q1=Q[(Q['filter']=='r')&(Q.state==s_)].mag; a_.hist(q1-q1.median(),bins=np.arange(-1.05,1.06,.05),color=c); a_.set_ylabel('Nights'); a_.set_title(f'{l}: own flicker {k:.2f} mag, {len(q1)} nights')
ax[2].set_xlabel('Red light, difference from the usual level (magnitudes)'); fig.savefig(OUT+'6_flicker_stopped.png',dpi=200); check_figure(fig,OUT+'6_flicker_stopped.png',final_width_in=6.4,min_pt=8,pictures=False); plt.close(fig)

# ── cell 12 · run_4dzhf6sarexqjwtatyht5f4w5z · succeeded ────────────────────────────────────────────

from PIL import Image
# Shows: 3_light_by_colour.png: Light by colour in three states: wavelength across, light received up, both logarithmic. In the dark state the light sits near a bare small star at every colour measured.
# Changed: lower limit widened.
# Methods: 3_light_by_colour.png
# 1. Before: ZTF and NEOWISE medians up to 2021, plus 2MASS 1998 readings for 1.2 to 2.2 microns.
# 2. Dark: ZTF medians (3 pictures for the i band) and the fit on stacked 2022-23 NEOWISE pictures.
# 3. Recovered: SPHEREx 2025-26 images, median in each colour bin, bars show the error of the median.
# 4. Bare star: published colours of an M0 star, dimmed by the cluster's listed dust (A_V 2.37) and scaled to the dark-state red light only.
def sed(a_,leg=True):
    a_.plot(lm,st_.bare_star_mJy,c=GY,lw=2,ls='--',label="bare small star (M0), dimmed by the cluster's dust"); a_.plot(lm,st_.before_mJy,'o-',c=BL,ms=6,lw=1,label='before (up to 2021; 1.2 to 2.2 µm from 1998)')
    a_.errorbar(SPg.lam,SPg.f,SPg.err,fmt='D',c='#b07d00',mfc='#f2c14e',ms=5,lw=1,label='recovered (SPHEREx, 2025 to 2026)')
    k=st_.dark_mJy.notna(); er=np.array([.03,.02,.04,.163,.185])*.92*st_.dark_mJy[k]; a_.errorbar(lm[k],st_.dark_mJy[k],er,fmt='s',c=RD,ms=7,lw=1,label='dark (2022 to 2024)')
    a_.set_xscale('log'); a_.set_yscale('log'); a_.set_xticks([.5,.7,1,2,3,5],['0.5','0.7','1','2','3','5']); a_.minorticks_off(); a_.set_yticks([.01,.03,.1,.3,1,3],['0.01','0.03','0.1','0.3','1','3']); a_.set_ylabel('Light received (mJy)'); a_.set_ylim(.0085,9)
    if leg: a_.legend(loc='lower right')
fig,a_=plt.subplots(figsize=(7.4,4.9),layout='constrained'); sed(a_); a_.set_xlabel('Wavelength (µm): visible light on the left, warm-dust glow on the right'); a_.set_title('While dark, little more than a bare star was left')
fig.savefig(OUT+'3_light_by_colour.png',dpi=200); check_figure(fig,OUT+'3_light_by_colour.png',final_width_in=7.4,min_pt=8,pictures=False); plt.close(fig)
# Shows: 5_neighbour_stars.png: Change of neighbour stars: two dot plots, usual brightness across, change while dark up. All neighbours stay near zero; the young star falls 1.7 magnitudes or more in both.
# Changed: labels moved off the points.
# Methods: 5_neighbour_stars.png
# 1. Left: ZTF r and g light curves within 60 arcseconds, median 2022.25 to 2024.22 minus median before 2021.75.
# 2. Right: NEOWISE stars within 400 arcseconds, same comparison at 3.4 microns up to 2024.0.
# 3. The star itself comes from the same ZTF curves and, at 3.4 microns, from the stacked pictures.
fig,ax=plt.subplots(1,2,figsize=(8.4,3.9),layout='constrained'); ax[0].scatter(o.before,o.d,s=16,c=GY); ax[0].scatter(s_.before if hasattr(s_,'before') else ZN[ZN.r<2].before,ZN[ZN.r<2].d,s=80,c=RD,marker='*'); ax[1].scatter(n_.w1,n_.d1,s=9,c=GY,alpha=.7,lw=0); ax[1].scatter([M.before['W1']],[M.fade['W1']],s=90,c=RD,marker='*')
for a_,t_ in zip(ax,(f'Visible light: {len(o)} neighbour curves',f'3.4 µm: {len(n_)} neighbours')): a_.axhline(0,c=DK,lw=.6); a_.set_ylim(2.4,-.5); a_.set_title(t_); a_.set_xlabel('Usual brightness (magnitudes)')
ax[0].set_ylabel('Change while dark (magnitudes)\nfainter is lower'); q_=ZN[ZN.r<2].set_index('f')
for f_n,l in (('zr','young star, red'),('zg','young star, green')): ax[0].annotate(l,(q_.before[f_n],q_.d[f_n]),xytext=(-9,0),textcoords='offset points',ha='right',va='center')
ax[1].annotate('young star',(M.before['W1'],M.fade['W1']),xytext=(-12,0),textcoords='offset points',ha='right',va='center')
fig.savefig(OUT+'5_neighbour_stars.png',dpi=200); check_figure(fig,OUT+'5_neighbour_stars.png',final_width_in=8.4,min_pt=8,pictures=False); plt.close(fig)
# Shows: 0_summary.png: Summary of the young star: red-light photos before, dark and after; brightness by year in red light and at 3.4 microns; light by colour. It went dark and calm from 2022 to early 2024.
# Methods: 0_summary.png
# 1. Photos: medians of public ZTF pictures on one scale set by neighbour stars.
# 2. Light curves: nightly ZTF medians and NEOWISE visits; open symbols come from stacked pictures, gold from SPHEREx.
# 3. Light by colour: ZTF, NEOWISE, 2MASS 1998 and SPHEREx, with an M0 star scaled to the dark red light.
def lc(a_,b_):
    q1=Q[Q['filter']=='r']; a_.scatter(q1.year,q1.mag,s=8,c=Rr,alpha=.6,lw=0); a_.set_title('Red light by year (magnitudes)'); a_.invert_yaxis()
    b_.errorbar(st0.yr,st0.w1,st0.s1,fmt='o',c=BL,ms=4,lw=1); x1=W2[W2.n==0]; b_.errorbar(x1.yr,x1.w1,x1.s1,fmt='o',c=BL,mfc='white',ms=5,lw=1); k=SX[SX.band=='w1']; b_.errorbar(k.yr,k.mag,k.err,fmt='D',c=BL,mfc='#f2c14e',ms=5,lw=1); b_.set_title('Warm dust glow, 3.4 µm (magnitudes)'); b_.set_ylim(14.4,11.5)
    for c_ in (a_,b_): c_.axvspan(2022.25,2024.22,color='#e8e8e8',zorder=0,lw=0); c_.set_xlim(2014,2027.2)
fig=plt.figure(figsize=(10,8.2),layout='constrained'); gs=fig.add_gridspec(3,6,height_ratios=[1.15,.9,1.1])
for j,(d,t_) in enumerate(zip((be_,dk_,af_),('Before (2018 to 2019)','Dark (2022 to 2023)','After (October 2025)'))):
    a_=fig.add_subplot(gs[0,2*j:2*j+2]); a_.imshow(np.arcsinh((d+3)/12),origin='lower',cmap='gray',vmin=0,vmax=np.arcsinh(180/12),extent=[25,-25,-25,25]); a_.add_patch(plt.Circle((0,0),4,fill=False,color='#f2a900',lw=1.8)); a_.axis('off'); a_.set_title(t_)
A1,A2,A3=fig.add_subplot(gs[1,:3]),fig.add_subplot(gs[1,3:]),fig.add_subplot(gs[2,:]); lc(A1,A2); sed(A3); A3.set_xlabel('Wavelength (µm)'); A3.set_title('Light by colour: while dark, little more than a bare star was left')
fig.savefig(OUT+'0_summary.png',dpi=180); check_figure(fig,OUT+'0_summary.png',final_width_in=10,min_pt=8,pictures=False); plt.close(fig)
# sky photo
im=Image.open('/tmp/ps.jpg'); print(im.size)
# Shows: share-card.png: Share card: three photos of the star before, dark and after, with its red-light curve below, magnitude up and year across. It went dark and calm for two years.
# Methods: share-card.png
# 1. Photos: medians of public ZTF pictures on one scale set by neighbour stars.
# 2. Curve: nightly ZTF red-light medians.
with plt.rc_context({'savefig.bbox':'standard','text.color':'white','axes.labelcolor':'white','xtick.color':'white','ytick.color':'white','axes.edgecolor':'#8899aa'}):
    fig=plt.figure(figsize=(12,6.3),facecolor='#0b1220'); fig.text(.045,.9,'A young star switched off for two years',fontsize=32,weight='bold'); fig.text(.045,.835,'Gas stopped falling onto it, its dust cooled, and then it all came back',fontsize=18,color='#cfd8e3')
    for j,(d,t_) in enumerate(zip((be_,dk_,af_),('2018 to 2019','2022 to 2023','2025'))):
        a_=fig.add_axes([.045+.165*j,.36,.155,.155*12/6.3]); a_.imshow(np.arcsinh((d+3)/12),origin='lower',cmap='gray',vmin=0,vmax=np.arcsinh(15),extent=[25,-25,-25,25]); a_.add_patch(plt.Circle((0,0),4,fill=False,color='#f2a900',lw=2.4)); a_.axis('off'); a_.set_title(t_,fontsize=18,color='white')
    a_=fig.add_axes([.62,.2,.345,.52],facecolor='#0b1220'); q1=Q[Q['filter']=='r']; a_.axvspan(2022.25,2024.22,color='#26344d',lw=0); a_.scatter(q1.year,q1.mag,s=11,c='#ff8a7a',lw=0); a_.invert_yaxis(); a_.set_yticks([]); a_.set_xticks([2018,2020,2022,2024,2026]); a_.tick_params(labelsize=17); a_.set_ylabel('brighter  →',fontsize=17); a_.set_title('Red light by year',fontsize=18,color='white')
    fig.text(.045,.2,'Unconfirmed candidate, star cluster Collinder 419 in Cygnus',fontsize=17); fig.text(.045,.13,'Public data: ZTF, NEOWISE, SPHEREx',fontsize=16,color='#cfd8e3')
    fig.savefig(OUT+'share-card.png',dpi=100,facecolor=fig.get_facecolor(),bbox_inches=None); plt.close(fig)
print(Image.open(OUT+'share-card.png').size)

