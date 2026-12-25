"""Pictures for SPICY 112937, from the tables made by closer_look_26_tables.py."""
import os,numpy as np,pandas as pd,pickle,glob,io
exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
import matplotlib.pyplot as plt; from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import map_coordinates,gaussian_filter; import warnings; warnings.filterwarnings('ignore')
O='out26/'; T=O+'tables/'; C='.cache/'; RA,DE=308.526373,41.62531
BL,RD,DK,GY,PU,GN='#1f77b4','#d1495b','#333333','#8a8a8a','#7b2d8b','#2a9d8f'
H=pd.read_csv(T+'star_history.csv'); F=pd.read_csv(T+'fade_by_colour.csv').set_index('band'); SP=pd.read_csv(T+'star_spherex_limits.csv').set_index('band'); Z=pd.read_csv(T+'star_ztf_by_year.csv')
def grd(b,r0,d0,fov,n):
    h=[x for x in fits.open(b) if x.data is not None][0]; w=WCS(h.header); s=(np.arange(n)+.5)/n*fov-fov/2; X,Y=np.meshgrid(-s,s); x,y=w.all_world2pix(r0+X/3600/np.cos(np.radians(d0)),d0+Y/3600,0); d=h.data.astype(float); return map_coordinates(np.where(np.isfinite(d),d,np.nanmedian(d)),[y,x],order=1,cval=np.nan),h.header
def zstack(f):
    z=pd.read_csv(T+'star_ztf_by_photo.csv'); z=z[(z.filt==f)&(z.seeing<1.75)]; L=pd.read_csv(C+'zc26/list.csv',dtype={'filefracday':str}); L=L[L.filtercode==f]; L=L.assign(k=(L.obsjd*1e3).round()); L=L.merge(z.assign(k=(z.jd*1e3).round())[['k','field','ccd']].drop_duplicates(),left_on=['k','field','ccdid'],right_on=['k','field','ccd']); S=[]
    for r in L.itertuples():
        p=C+f'zc26/{r.filefracday}_{int(r.field)}_{int(r.ccdid)}.fits'
        if os.path.exists(p): d,h=grd(p,RA,DE,40,160); S.append((d-np.nanmedian(d))*10**(-.4*(h['MAGZP']-25)))
    print(f,len(S)); return np.nanmedian(S,0)
bi='i' if (pd.read_csv(T+'star_ztf_by_photo.csv').filt=='zi').sum()>=12 else 'r'
ph=[grd(C+f's_sd_{bi}.fits',RA,DE,40,160)[0],grd(C+f's_ps_{bi}.fits',RA,DE,40,160)[0],zstack('z'+bi)]
def local(d):
    n=d.shape[0]; yy,xx=np.mgrid[:n,:n]; d=gaussian_filter(np.nan_to_num(d,nan=np.nanmedian(d)),1.6 if d is not ph[2] else .5); m=np.hypot(xx-n/2-(-1.2)/40*n,yy-n/2+7.2/40*n)<9; s=np.hypot(xx-n/2,yy-n/2)<34; d=d-np.percentile(d[s],25); return d/d[m].max()
ph=[local(d) for d in ph]
W=pickle.load(open(C+'look/wst.pkl','rb')); 
def stk(b,E): return np.nanmedian([s['d'] for s in W if s.get('b')==b and s['ep'] in E],0)
wb=[stk(2,[7,8]),stk(2,[15,16,17,18,19]),stk(2,[23,24,25,26,27])]
apply_figure_style(sizes=(11,10,9))
tv=['2003 (SDSS)','2010 to 2014 (Pan-STARRS)','2020 (ZTF)' if bi=='i' else '2019 to 2025 (ZTF)']; ti=['2014','2018 to 2020','2022 to 2024']
def vis(a,d): a.imshow(np.arcsinh(d/.05),origin='lower',cmap='gray',vmin=-.3,vmax=np.arcsinh(12),extent=[20,-20,-20,20]); a.add_patch(plt.Circle((0,0),2.8,fill=False,color='#f2a900',lw=1.8))
def inf(a,d): d=d-np.nanmedian(d); a.imshow(np.arcsinh(d/150),origin='lower',cmap='gray',vmin=-.3,vmax=np.arcsinh(5000/150),extent=[60,-60,-60,60]); a.add_patch(plt.Circle((0,0),9,fill=False,color='#f2a900',lw=1.8))
# Shows: 1_then_and_now.png: Two rows of three photos of the same spot, near-red light above and 4.6 micron light below, oldest to newest. The ringed young star fades from column to column while its neighbours stay.
# Methods: 1_then_and_now.png
# 1. Near-red light: public SDSS and Pan-STARRS pictures and the median of the ZTF pictures.
# 2. Each near-red picture is scaled so that the steady star 7 arcseconds south has the same peak.
# 3. 4.6 microns: medians of single NEOWISE pictures for each period, on one shared grey scale.
fig,ax=plt.subplots(2,3,figsize=(8,5.8),layout='constrained')
for a,d,t in zip(ax[0],ph,tv): vis(a,d); a.set_title(t)
for a,d,t in zip(ax[1],wb,ti): inf(a,d); a.set_title(t)
for a in ax.flat: a.set_xticks([]); a.set_yticks([]); a.spines[:].set_visible(False)
ax[0][0].set_ylabel('Near-red light (i)' if bi=='i' else 'Red light (r)'); ax[1][0].set_ylabel('Warm dust, 4.6 µm')
fig.savefig(O+'1_then_and_now.png',dpi=200); check_figure(fig,O+'1_then_and_now.png',final_width_in=8,min_pt=8,pictures=False); plt.close(fig)
# Shows: 2_brightness_over_years.png: Brightness by year, 1998 to 2026, two panels, magnitude up. Visible light fell before 2010; 3.4 and 4.6 micron light was still high in May 2010, then fell in steps to 2024.
# Methods: 2_brightness_over_years.png
# 1. Visible: catalogue readings from SDSS, IPHAS, Pan-STARRS and Subaru, and fits to ZTF photos grouped by year.
# 2. Infrared: 2MASS, UKIRT and UKIDSS at 2.2 microns; Spitzer; WISE 2010.
# 3. NEOWISE 2014 to 2024: fits on stacked pictures. Bars show the fit error.
# 4. Arrows: SPHEREx 2025 to 2026, the faintest level that its pictures rule out.
def lcv(a):
    for b,c,mk,l in (('r',RD,'o','red (r)'),('i',PU,'s','near-red (i)'),('z',DK,'^','near-red (z)')): q=H[H.band==b].sort_values('year'); a.errorbar(q.year,q.mag,q.err,fmt=mk+'-',c=c,ms=5,lw=1,label=l)
    a.invert_yaxis(); a.legend(loc='lower left'); a.set_ylabel('Magnitudes'); a.set_title('Visible light'); a.set_xticks([2005,2010,2015,2020,2025]); a.set_xlim(2002,2027)
def lci(a,leg=True):
    q=H[H.band=='K']; a.errorbar(q.year,q.mag,q.err,fmt='^-',c=GN,ms=6,lw=1,label='2.2 µm')
    for b,s,c,mk,l in (('W1','3.6',BL,'o','3.4 to 3.6 µm'),('W2','4.5','#b07d00','s','4.5 to 4.6 µm')): q=H[H.band.isin([b,s])].sort_values('year'); a.errorbar(q.year,q.mag,q.err,fmt=mk+'-',c=c,ms=5,lw=1,label=l)
    for b,c in (('K',GN),('W1',BL),('W2','#b07d00')): m=SP.brighter_than_this_excluded_mag[b]; a.annotate('',(2026.1,m+.75),(2026.1,m),arrowprops=dict(arrowstyle='-|>',color=c,lw=1.4)); a.plot([2025.6,2026.6],[m,m],c=c,lw=1.6)
    a.set_ylim(16.4,9.9); a.set_ylabel('Magnitudes'); a.set_title('Infrared light (arrows: must be fainter than this)'); 
    if leg: a.legend(loc='lower left')
fig,ax=plt.subplots(2,1,figsize=(8,6.8),sharex=True,layout='constrained'); lcv(ax[0]); lci(ax[1]); ax[1].set_xlabel('Year'); ax[1].set_xlim(1997,2027.5)
for a in ax: a.axvline(2010.4,c=GY,lw=.8,ls=':',zorder=0)
ax[0].annotate('May 2010',(2010.4,17.3),xytext=(4,0),textcoords='offset points',color='#555555')
fig.savefig(O+'2_brightness_over_years.png',dpi=200); check_figure(fig,O+'2_brightness_over_years.png',final_width_in=8,min_pt=8,pictures=False); plt.close(fig)
# Shows: 3_light_by_colour.png: Light received at each wavelength, both axes logarithmic, at four times. In 2010 visible light had already dropped while 3.4 and 4.6 micron light had not; by 2017 all were down.
# Methods: 3_light_by_colour.png
# 1. Catalogue magnitudes turned into millijanskys; several readings in one period are averaged.
# 2. 1998 to 2008: SDSS, IPHAS, 2MASS, UKIRT, UKIDSS and Spitzer. 2010: Pan-STARRS and WISE.
# 3. 2017: Subaru and NEOWISE. 2023 to 2024: NEOWISE.
zp=dict(g=3631,r=3631,i=3631,z=3631,y=3631,J=1594,H=1024,K=666.8,W1=309.5,W2=171.8,W3=31.67); zp.update({'3.6':280.9,'4.5':179.7,'5.8':115,'8.0':64.1}); lm=F.wavelength_um.to_dict(); lm.update({'3.6':3.55,'4.5':4.49,'5.8':5.73,'8.0':7.87,'W3':11.6})
mj=lambda b,m:1e3*zp[b]*10**(-.4*m); hm=lambda b,a,c:H[(H.band==b)&H.year.between(a,c)&~H.source.str.contains('ZTF')].mag.mean()
per=[('1998 to 2008',1998,2009,['g','r','i','z','J','H','K','3.6','4.5','5.8','8.0'],BL,'o','-'),('2010',2010,2010.99,['r','i','z','y','W1','W2','W3'],GN,'s','-'),('late 2017',2017.6,2017.9,['r','i','z','y','W1','W2'],'#b07d00','^','-'),('2023 to 2024',2023.7,2024.5,['W1','W2'],RD,'D','--')]; LB=[]
for t,a,c,B,*_ in per:
    for b in B: LB.append((t,b,lm[b],hm(b,a,c),mj(b,hm(b,a,c))))
LB=pd.DataFrame(LB,columns=['period','band','wavelength_um','mag','light_mJy']); LB.round(4).to_csv(T+'light_by_colour.csv',index=False)
def sed(a):
    for t,_,_,_,c,mk,ls in per: q=LB[LB.period==t]; a.plot(q.wavelength_um,q.light_mJy,mk,ls=ls,c=c,ms=6,lw=1.2,label=t)
    a.set_xscale('log'); a.set_yscale('log'); a.set_xticks([.5,.7,1,2,3,5,10],['0.5','0.7','1','2','3','5','10']); a.minorticks_off(); a.set_yticks([.001,.01,.1,1,10],['0.001','0.01','0.1','1','10']); a.set_ylabel('Light received (mJy)'); a.legend(loc='lower right')
fig,a=plt.subplots(figsize=(7.4,4.9),layout='constrained'); sed(a); a.set_xlabel('Wavelength (µm): visible on the left, warm dust on the right'); a.set_title('Visible light went first, the dust glow followed')
fig.savefig(O+'3_light_by_colour.png',dpi=200); check_figure(fig,O+'3_light_by_colour.png',final_width_in=7.4,min_pt=8,pictures=False); plt.close(fig)
# Shows: 4_dust_test.png: Fade in magnitudes against wavelength, at two dates. By 2010 only visible light had faded; by 2017 every colour had lost 2.5 to 3.4 magnitudes, far more than ordinary dust allows in the infrared.
# Methods: 4_dust_test.png
# 1. Fade is the later magnitude minus the mean of the readings before 2009 (for 3.4 and 4.6 microns, minus WISE 2010).
# 2. The 2010 infrared points compare WISE with Spitzer 2007, which used slightly different filters.
# 3. The curve is ordinary interstellar dust scaled to the 2017 red-light fade.
fig,a=plt.subplots(figsize=(7.2,4.5),layout='constrained'); B=['r','i','z']; f10=[F.fade_first_to_2010[b] for b in B]+[11.59-11.374,10.71-10.747]; x=[lm[b] for b in B+['W1','W2']]; a.plot(x,f10,'s-',c=GN,ms=7,lw=1,label='lost by 2010'); f17=[F.fade_first_to_2017[b] for b in B+['W1','W2']]; a.plot(x,f17,'o-',c=RD,ms=7,lw=1,label='lost by late 2017'); q=F.sort_values('wavelength_um'); q=q[q.wavelength_um>=.6]; a.plot(q.wavelength_um,q.ordinary_dust_fade_scaled_to_r,'--',c=GY,lw=1.6,label='ordinary dust, scaled to red light')
a.set_xscale('log'); a.set_xticks([.6,.8,1,2,3,5],['0.6','0.8','1','2','3','5']); a.minorticks_off(); a.set_ylim(-.3,4.6); a.set_xlabel('Wavelength (µm)'); a.set_ylabel('Fade (magnitudes)'); a.set_title('Thin dust cannot dim the infrared this much'); a.legend(loc='upper center',ncols=3)
fig.savefig(O+'4_dust_test.png',dpi=200); check_figure(fig,O+'4_dust_test.png',final_width_in=7.2,min_pt=8,pictures=False); plt.close(fig)
# Shows: 5_neighbour_stars.png: Change of neighbour stars, two dot plots, brightness across, change up. Nearly all neighbours stay near zero; the young star lost about 3 magnitudes in red light and 2 at 3.4 microns.
# Methods: 5_neighbour_stars.png
# 1. Left: stars within 5 arcminutes, Subaru 2017 minus SDSS 2003 in red light. One star with a bad SDSS reading is left out.
# 2. Right: NEOWISE stars within 400 arcseconds, 2021 to 2024 minus 2014. The young star comes from the stacked pictures.
nv=pd.read_csv(T+'neighbour_stars_visible.csv'); nw=pd.read_csv(T+'neighbour_stars_wise.csv'); fig,ax=plt.subplots(1,2,figsize=(8.4,3.9),layout='constrained'); g=nv[(nv.sep>1)&(nv.dr<4)]; ax[0].scatter(g.rmag,g.dr,s=9,c=GY,alpha=.7,lw=0); s=nv[nv.sep<1]; ax[0].scatter(s.rmag,s.dr,s=100,c=RD,marker='*'); ax[1].scatter(nw.w1,nw.d1,s=9,c=GY,alpha=.7,lw=0); ys=F.y2023['W1']-F.y2014['W1']; ax[1].scatter([F.y2014['W1']],[ys],s=100,c=RD,marker='*')
for a,t in zip(ax,(f'Red light, 2003 to 2017: {len(g)} neighbours',f'3.4 µm, 2014 to 2024: {len(nw)} neighbours')): a.axhline(0,c=DK,lw=.6); a.set_ylim(3.6,-1.5); a.set_title(t); a.set_xlabel('Brightness at the start (magnitudes)')
ax[0].set_ylabel('Change (magnitudes)\nfainter is lower'); ax[0].annotate('the young star',(s.rmag.iloc[0],s.dr.iloc[0]),xytext=(10,0),textcoords='offset points',va='center'); ax[1].annotate('the young star',(F.y2014['W1'],ys),xytext=(-10,0),textcoords='offset points',va='center',ha='right')
fig.savefig(O+'5_neighbour_stars.png',dpi=200); check_figure(fig,O+'5_neighbour_stars.png',final_width_in=8.4,min_pt=8,pictures=False); plt.close(fig)
# Shows: 0_summary.png: Photos of the young star at three dates, its visible and infrared brightness by year, and its light by colour. It fades in every colour, visible light first.
# Methods: 0_summary.png
# 1. Photos: public SDSS, Pan-STARRS and ZTF pictures, scaled on a steady neighbour star.
# 2. Curves: catalogue readings and fits as in the single pictures.
fig=plt.figure(figsize=(10,9),layout='constrained'); gs=fig.add_gridspec(3,6,height_ratios=[1.1,1,1.1])
for j,(d,t) in enumerate(zip(ph,tv)): a=fig.add_subplot(gs[0,2*j:2*j+2]); vis(a,d); a.axis('off'); a.set_title(t)
A1,A2,A3=fig.add_subplot(gs[1,:3]),fig.add_subplot(gs[1,3:]),fig.add_subplot(gs[2,:]); lcv(A1); lci(A2); A2.set_title('Infrared light'); sed(A3); A3.set_xlabel('Wavelength (µm)'); A3.set_title('Light by colour: visible light went first, the dust glow followed')
fig.savefig(O+'0_summary.png',dpi=180); check_figure(fig,O+'0_summary.png',final_width_in=10,min_pt=8,pictures=False); plt.close(fig)
np.savez_compressed(C+'ph26.npz',ph=np.array(ph),wb=np.array(wb))
# Shows: share-card.png: Share card: three photos of the star at three dates and its infrared brightness by year, falling.
# Methods: share-card.png
# 1. Photos: public SDSS, Pan-STARRS and ZTF pictures scaled on a steady neighbour star.
# 2. Curve: Spitzer, WISE and NEOWISE at 4.5 to 4.6 microns.
with plt.rc_context({'savefig.bbox':'standard','text.color':'white','axes.labelcolor':'white','xtick.color':'white','ytick.color':'white','axes.edgecolor':'#8899aa'}):
    fig=plt.figure(figsize=(12,6.3),facecolor='#0b1220'); fig.text(.045,.9,'A young star is vanishing from view',fontsize=34,weight='bold'); fig.text(.045,.835,'First its visible light sank, then the glow of the warm dust around it',fontsize=18,color='#cfd8e3')
    for j,(d,t) in enumerate(zip(ph,('2003','2010 to 2014',tv[2].split(' (')[0]))): a=fig.add_axes([.045+.165*j,.36,.155,.155*12/6.3]); vis(a,d); a.axis('off'); a.set_title(t,fontsize=18,color='white')
    a=fig.add_axes([.62,.2,.345,.52],facecolor='#0b1220'); q=H[H.band.isin(['4.5','W2'])].sort_values('year'); a.plot(q.year,q.mag,'o-',c='#ffb454',lw=1.5,ms=7); a.invert_yaxis(); a.set_yticks([]); a.set_xticks([2008,2012,2016,2020,2024]); a.tick_params(labelsize=17); a.set_ylabel('brighter  →',fontsize=17); a.set_title('Warm dust glow by year',fontsize=18,color='white')
    fig.text(.045,.2,'Unconfirmed candidate SPICY 112937, in Cygnus',fontsize=17); fig.text(.045,.13,'Public data: SDSS, Pan-STARRS, ZTF, Spitzer, WISE',fontsize=16,color='#cfd8e3')
    fig.savefig(O+'share-card.png',dpi=100,facecolor=fig.get_facecolor(),bbox_inches=None); plt.close(fig)
