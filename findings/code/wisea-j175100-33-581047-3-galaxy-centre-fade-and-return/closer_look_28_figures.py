"""Pictures for the galaxy WISEA J175100.33-581047.3, from the tables made by closer_look_28_tables.py."""
import os,numpy as np,pandas as pd,pickle,warnings; warnings.filterwarnings('ignore')
exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
import matplotlib.pyplot as plt; from PIL import Image
W=os.environ['CS_WORKDIR']; K=W+'/.cache/'; O=W+'/out28/'; T=O+'tables/'; BL,RD,DK,GY,OR='#1f77b4','#d1495b','#333333','#8a8a8a','#b07d00'; apply_figure_style(sizes=(11,10,9))
V=pd.read_csv(T+'infrared_by_visit.csv'); L=pd.read_csv(T+'infrared_second_measurement.csv'); GA=pd.read_csv(T+'gaia_visits.csv'); C=pd.read_csv(T+'gaia_control.csv',dtype={'gaia_dr4':str}); N=pd.read_csv(T+'infrared_neighbours.csv'); AG=pd.read_csv(T+'other_active_galaxies.csv'); SP=pd.read_csv(T+'spherex_by_image.csv')
mj1=lambda m:1e3*309.5*10**(-.4*m); mj2=lambda m:1e3*171.8*10**(-.4*m)
S=pickle.load(open(K+'look/wst.pkl','rb')); st=lambda b,e:np.nanmedian([s['d'] for s in S if s.get('b')==b and s['ep']==e],0)
def pic(a,d,t):
    d=d-np.nanmedian(d); a.imshow(np.arcsinh(d/150),origin='lower',cmap='gray',vmin=-.3,vmax=np.arcsinh(9000/150),extent=[60,-60,-60,60]); a.add_patch(plt.Circle((0,0),9,fill=False,color='#f2a900',lw=1.8)); a.set_title(t); a.set_xticks([]); a.set_yticks([]); a.spines[:].set_visible(False)
E_=((1,'2014'),(6,'2019'),(10,'2023'),(11,'March 2024'))
# Shows: 1_then_and_now.png: Two rows of four infrared photos of one spot, 3.4 micron light above, 4.6 below, for 2014, 2019, 2023 and March 2024. The ringed galaxy fades until 2023 and is brighter again in 2024; the stars around it do not change.
# Methods: 1_then_and_now.png
# 1. Public NEOWISE single pictures, ten for each year and colour, picked at random.
# 2. Each panel is the median of its ten pictures, with the empty sky level taken off.
# 3. All panels share one grey scale. The ring is 9 arcseconds in radius; each panel is 2 arcminutes wide.
fig,ax=plt.subplots(2,4,figsize=(8,4.4),layout='constrained')
for i,b in enumerate((1,2)):
    for j,(e,t) in enumerate(E_): pic(ax[i,j],st(b,e),t if i==0 else '')
ax[0,0].set_ylabel('3.4 µm'); ax[1,0].set_ylabel('4.6 µm'); fig.savefig(O+'1_then_and_now.png',dpi=200); check_figure(fig,O+'1_then_and_now.png',final_width_in=8,min_pt=8,pictures=False); plt.close(fig)
ep=[(2025.4,2025.9),(2026.0,2026.4),(2026.4,2026.9)]
def sx(lo,hi):
    r=[]; em=SP[(SP.place!='galaxy')&SP.wavelength_um.between(lo,hi)].light_mJy.median()
    for a,b in ep: q=SP[(SP.place=='galaxy')&SP.year.between(a,b)&SP.wavelength_um.between(lo,hi)]; r.append((q.year.median(),q.light_mJy.median()-em,1.25*1.4826*(q.light_mJy-q.light_mJy.median()).abs().median()/len(q)**.5,len(q)))
    return pd.DataFrame(r,columns=['year','light_mJy','err_mJy','images'])
x1,x2=sx(3.2,3.6),sx(4.3,4.8); pd.concat([x1.assign(band='3.2 to 3.6 um'),x2.assign(band='4.3 to 4.8 um')]).round(4).to_csv(T+'spherex_by_season.csv',index=False)
def ir(a):
    k1=np.median(mj1(V.w1[:8])/L.w1_flux[2:10].values); k2=np.median(mj2(V.w2[:8])/L.w2_flux[2:10].values)
    a.plot([L.year[0],L.year[1]],L.w1_flux[:2]*k1,'o',mfc='w',c=BL,ms=6); a.plot(L.year[:2],L.w2_flux[:2]*k2,'s',mfc='w',c=OR,ms=6)
    a.plot(V.year,mj2(V.w2),'s-',c=OR,ms=5,lw=1.1,label='4.6 µm'); a.plot(V.year,mj1(V.w1),'o-',c=BL,ms=5,lw=1.1,label='3.4 µm')
    a.errorbar(x2.year,x2.light_mJy,x2.err_mJy,fmt='D',c=OR,ms=5); a.errorbar(x1.year,x1.light_mJy,x1.err_mJy,fmt='D',c=BL,ms=5); a.set_yscale('log'); a.set_yticks([.3,.5,1,2,5],['0.3','0.5','1','2','5']); a.minorticks_off(); a.set_ylim(.27,10); a.set_xlim(2009,2027.6); a.set_xticks([2010,2015,2020,2025]); a.set_ylabel('Light received (mJy)'); a.set_title('Infrared: glow of warm dust'); a.legend(loc='lower left')
    a.annotate('open: 2010\nfilled: NEOWISE\ndiamonds: SPHEREx',(2020.2,6.9),va='center',fontsize=9)
def vis(a): a.errorbar(GA.year,GA.g_flux,GA.g_flux_error,fmt='o-',c=RD,ms=5,lw=1.1); a.set_ylim(0,300); a.set_ylabel('Gaia light\n(electrons a second)'); a.set_title('Visible light of the very centre, Gaia')
# Shows: 2_brightness_over_years.png: Two line plots against year. Gaia light of the centre drops from 255 to 46 between September 2014 and October 2016. Infrared light falls smoothly from 2014 to about 2022, then rises about threefold by March 2024.
# Methods: 2_brightness_over_years.png
# 1. Above: each Gaia DR4 visit of the galaxy's centre; bars are Gaia's own errors.
# 2. Below: NEOWISE, median of 9 to 16 readings a visit, magnitudes turned into millijanskys; the axis is logarithmic.
# 3. The two 2010 points come from the Legacy Surveys measurement of the same telescope's pictures, scaled to match NEOWISE in 2014 to 2017.
# 4. Diamonds: SPHEREx medians near the same colours, minus the median of three empty spots; bars are errors of the median.
fig,ax=plt.subplots(2,1,figsize=(8,6.6),sharex=True,height_ratios=[1,1.7],layout='constrained'); vis(ax[0]); ir(ax[1]); ax[1].set_xlabel('Year'); fig.savefig(O+'2_brightness_over_years.png',dpi=200); check_figure(fig,O+'2_brightness_over_years.png',final_width_in=8,min_pt=8,pictures=False); plt.close(fig)
# Shows: 3_two_measurements.png: Share of the 2010 light left, by year, from two separate measurements at 3.4 and 4.6 microns. Both fall to about 6 percent by 2022 and climb to about 20 percent in March 2024.
# Methods: 3_two_measurements.png
# 1. Legacy Surveys DR11: light at the galaxy's place in co-added WISE pictures, divided by its 2010 mean.
# 2. NEOWISE list: visit medians, scaled once to the first measurement over 2014 to 2017.
fig,ax=plt.subplots(1,2,figsize=(8.2,3.9),sharey=True,layout='constrained')
for a,b,c,t,f in ((ax[0],1,BL,'3.4 µm',mj1),(ax[1],2,OR,'4.6 µm',mj2)):
    y=100*L[f'w{b}_share_of_2010']; m=f(V[f'w{b}']); a.plot(L.year,y,'-o',c=c,ms=5,lw=1,label='Legacy Surveys'); a.plot(V.year,m*np.median(y[2:10].values/m[:8].values),'x',c=DK,ms=7,label='NEOWISE list'); a.set_yscale('log'); a.set_yticks([5,10,20,50,100],['5','10','20','50','100']); a.minorticks_off(); a.set_title(t); a.set_xlabel('Year'); a.legend(loc='lower left')
ax[0].set_ylabel('Light left (% of 2010)'); fig.savefig(O+'3_two_measurements.png',dpi=200); check_figure(fig,O+'3_two_measurements.png',final_width_in=8.2,min_pt=8,pictures=False); plt.close(fig)
# Shows: 4_compared_with_others.png: Three plots of change against starting brightness: lights in the same Gaia file, WISE neighbours, and other active galaxies. The galaxy, a star symbol, lies far below every other point in each.
# Methods: 4_compared_with_others.png
# 1. Left: Gaia DR4 lights in the same data file with a similar first brightness and three visits before spring 2015 and after autumn 2015.
# 2. Middle: neighbours within 14 arcminutes with no other light within 14 arcseconds, NEOWISE 2023 minus 2014.
# 3. Right: sources with the infrared colour of an active galaxy (W1 minus W2 above 0.8) in randomly picked patches of sky.
fig,ax=plt.subplots(1,3,figsize=(9,3.9),layout='constrained'); g=C[C.gaia_dr4!='5918199436194572544']; me=C[C.gaia_dr4=='5918199436194572544'].iloc[0]; n=N[~N.is_galaxy]; w14,w23=V.w1[:2].mean(),V.w1[18:20].mean()
ax[0].scatter(g.median_first,-2.5*np.log10(g.last_over_first),s=3,c=GY,lw=0,alpha=.5,rasterized=True); ax[0].scatter([me.median_first],[-2.5*np.log10(me.last_over_first)],s=110,marker='*',c=RD); ax[0].set_xlabel('First Gaia light (electrons a second)'); ax[0].set_title(f'{len(g):,} Gaia lights')
ax[1].scatter(n.w1_2014,n.w1_2023-n.w1_2014,s=8,c=GY,lw=0,alpha=.7); ax[1].scatter([w14],[w23-w14],s=110,marker='*',c=RD); ax[1].set_xlabel('3.4 µm magnitude in 2014'); ax[1].set_title(f'{len(n)} neighbours')
ax[2].scatter(AG.w1_2014,AG.w1_change,s=8,c=GY,lw=0,alpha=.8); ax[2].scatter([w14],[w23-w14],s=110,marker='*',c=RD); ax[2].set_xlabel('3.4 µm magnitude in 2014'); ax[2].set_title(f'{len(AG)} active galaxies')
for a in ax: a.axhline(0,c=DK,lw=.6); a.set_ylim(3.1,-1.3)
ax[0].set_ylabel('Change (magnitudes)\nfainter is lower'); fig.savefig(O+'4_compared_with_others.png',dpi=200); check_figure(fig,O+'4_compared_with_others.png',final_width_in=9,min_pt=8,pictures=False); plt.close(fig)
print('galaxy W1 change 2014 to 2023',round(w23-w14,2),'Gaia change',round(-2.5*np.log10(me.last_over_first),2))
# Shows: 5_light_by_colour.png: Light against wavelength from 0.75 to 5 microns, both axes logarithmic: SPHEREx 2025 to 2026 as a line, WISE levels of 2010, 2023 and 2024 as symbols. SPHEREx lies between the 2010 and 2023 levels in the infrared.
# Methods: 5_light_by_colour.png
# 1. SPHEREx: medians in 40 wavelength steps of 353 readings, minus the median of three empty spots; bars are errors of the median.
# 2. WISE and NEOWISE: magnitudes of 2010 (AllWISE), late 2023 and March 2024 turned into millijanskys.
fig,a=plt.subplots(figsize=(7.4,4.5),layout='constrained'); B=np.geomspace(.74,5,41); gx=SP[SP.place=='galaxy']; em=SP[SP.place!='galaxy']; r=[]
for lo,hi in zip(B,B[1:]):
    q=gx[gx.wavelength_um.between(lo,hi)].light_mJy; e=em[em.wavelength_um.between(lo,hi)].light_mJy
    if len(q)>3: r.append((np.sqrt(lo*hi),q.median()-e.median(),1.25*1.4826*(q-q.median()).abs().median()/len(q)**.5,len(q)))
r=pd.DataFrame(r,columns=['wavelength_um','light_mJy','err_mJy','images']); r.round(4).to_csv(T+'spherex_spectrum.csv',index=False); print(r.round(3).to_string())
a.errorbar(r.wavelength_um,r.light_mJy,r.err_mJy,fmt='o-',c=DK,ms=4,lw=1,label='SPHEREx, 2025 to 2026')
for t,m,c,mk in (('2010',(11.927,10.968),BL,'s'),('March 2024',(V.w1.iloc[-1],V.w2.iloc[-1]),OR,'^'),('late 2023',(V.w1.iloc[-2],V.w2.iloc[-2]),RD,'v')): a.plot([3.35,4.6],[mj1(m[0]),mj2(m[1])],mk,c=c,ms=8,label='WISE, '+t)
a.set_xscale('log'); a.set_yscale('log'); a.set_xticks([.8,1,1.5,2,3,4,5],['0.8','1','1.5','2','3','4','5']); a.set_yticks([.2,.5,1,2,5],['0.2','0.5','1','2','5']); a.minorticks_off(); a.set_ylim(.15,9); a.set_xlabel('Wavelength (µm)'); a.set_ylabel('Light received (mJy)'); a.set_title('Light by colour, then and now'); a.legend(loc='upper left'); fig.savefig(O+'5_light_by_colour.png',dpi=200); check_figure(fig,O+'5_light_by_colour.png',final_width_in=7.4,min_pt=8,pictures=False); plt.close(fig)
# Shows: 6_dust_test.png: Fade in magnitudes at visible, 3.4 and 4.6 micron light, seen against what a dust cloud in front would do. Dust would barely touch the infrared; the galaxy lost 2.7 to 3.1 magnitudes there.
# Methods: 6_dust_test.png
# 1. Visible fade: Gaia, September 2014 to October 2016. Infrared fade: 2014 to 2016 and 2014 to 2023, NEOWISE.
# 2. Dust line: standard interstellar dust scaled to the visible fade, with 6 percent of it at 3.4 and 5 percent at 4.6 microns.
gf=-2.5*np.log10(GA.g_flux.iloc[-1]/GA.g_flux[:2].mean()); f16=[V.w1[5]-V.w1[1],V.w2[5]-V.w2[1]]; f23=[V.w1[18:20].mean()-V.w1[:2].mean(),V.w2[18:20].mean()-V.w2[:2].mean()]; print('fades',round(gf,2),np.round(f16,2),np.round(f23,2)); fig,a=plt.subplots(figsize=(7.2,4.2),layout='constrained'); x=[0,1,2]
a.plot(x[1:],f23,'s',c=RD,ms=10,label='seen by 2023'); a.plot(x,[gf]+f16,'o',c=BL,ms=10,label='seen by late 2016'); a.plot(x,[gf,gf*.06,gf*.05],'_',c=DK,ms=34,mew=2.5,label='dust cloud in front'); a.set_xticks(x,['Visible\n(Gaia)','3.4 µm','4.6 µm']); a.set_xlim(-.5,2.5); a.set_ylim(-.15,4.2); a.set_ylabel('Fade (magnitudes)'); a.set_title('A dust cloud in front would hardly dim the infrared'); a.legend(loc='upper left',ncols=3); fig.savefig(O+'6_dust_test.png',dpi=200); check_figure(fig,O+'6_dust_test.png',final_width_in=7.2,min_pt=8,pictures=False); plt.close(fig)
pd.DataFrame(dict(band=['Gaia G','3.4 um','4.6 um'],fade_by_late_2016=[gf]+f16,fade_by_2023=[np.nan]+f23,ordinary_dust=[gf,gf*.06,gf*.05])).round(3).to_csv(T+'fade_by_colour.csv',index=False)
# Shows: 9_sky_photo.png: Colour photo of the sky around the galaxy, 72 arcseconds wide, with the small pinkish galaxy ringed among stars.
# Methods: 9_sky_photo.png
# 1. Public DESI Legacy Surveys DR11 colour picture (Dark Energy Camera), served by CDS.
im=Image.open(K+'ls_zoom.jpg').convert('RGB'); fig,a=plt.subplots(figsize=(6.6,6.9),layout='constrained'); a.imshow(im,extent=[36,-36,-36,36]); a.add_patch(plt.Circle((0,0),4,fill=False,ec='#ffd34d',lw=1.8)); a.annotate('the galaxy',(0,5),color='#ffd34d',ha='center',va='bottom'); a.axis('off'); a.set_title('The galaxy among nearby stars, 72 arcseconds wide'); fig.savefig(O+'9_sky_photo.png',dpi=140); check_figure(fig,O+'9_sky_photo.png',final_width_in=6.6,min_pt=8,pictures=False); plt.close(fig)
# Shows: 0_summary.png: Four infrared photos of the galaxy above its infrared and visible brightness by year. It fades from 2014 to 2023 and is brighter again in March 2024.
# Methods: 0_summary.png, share-card.png
# 1. Photos: medians of ten NEOWISE pictures at 4.6 microns for each year, one grey scale.
# 2. Below: Gaia DR4 visits; NEOWISE visit medians and SPHEREx medians in millijanskys on a logarithmic axis; 2010 points as in picture 2.
fig=plt.figure(figsize=(9,7.2),layout='constrained'); gs=fig.add_gridspec(2,1,height_ratios=[1,1.5]); u=gs[0].subgridspec(1,4); v=gs[1].subgridspec(1,2,width_ratios=[1,1.9])
for j,(e,t) in enumerate(E_): pic(fig.add_subplot(u[j]),st(2,e),t)
a=fig.add_subplot(v[0]); vis(a); a.set_title('Visible, Gaia'); a.set_xlabel('Year'); a.set_xticks([2015,2016]); b=fig.add_subplot(v[1]); ir(b); b.set_xlabel('Year'); fig.savefig(O+'0_summary.png',dpi=200); check_figure(fig,O+'0_summary.png',final_width_in=9,min_pt=8,pictures=False); plt.close(fig)
# Shows: share-card.png: Wide card with three infrared photos of the galaxy, 2014, 2023 and March 2024, and the words "This galaxy's heart went out, then came back on".
with plt.rc_context({'savefig.bbox':'standard'}):
    fig=plt.figure(figsize=(12,6.3),facecolor='#10131a'); fig.text(.05,.87,'This galaxy\'s heart nearly went out, then lit up again',color='w',fontsize=29,va='center')
    for j,(e,t) in enumerate(((1,'2014'),(10,'2023'),(11,'March 2024'))): a=fig.add_axes([.05+.305*j,.17,.29,.55]); pic(a,st(2,e),''); a.set_title(t,color='w',fontsize=22)
    fig.text(.05,.075,'Infrared light, NEOWISE. An unconfirmed signal from Star Hunter vanish hunt 28.',color='#c9ced8',fontsize=17); fig.savefig(O+'share-card.png',dpi=100,facecolor=fig.get_facecolor()); plt.close(fig)
