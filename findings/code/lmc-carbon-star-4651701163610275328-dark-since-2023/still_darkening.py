#!/usr/bin/env python3
# Claude Science — the python cells of one conversation, exported 2026-12-24 16:59 UTC
# assembled by Claude Science from its record of each cell (the cell's code as read back after it ran) — the code that RAN, nothing re-derived but for ACCOUNT-ID-REMOVED, which stands for an account's folder in a path, and for a cell marked kept, which stands indented inside try/except and ends with the statement that failed; run it top to bottom in one interpreter

# ── cell 1 · run_1qj5gex23fxsm2cjgcamvr522s · succeeded ─────────────────────────────────────────────

import numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS; from scipy.optimize import least_squares
g=pd.read_csv('./gdec.csv'); T=4651701163610275328
def phot(f,fwhm,H=60):
    h=[x for x in fits.open(f) if getattr(x.data,'ndim',0)==2][0]; w=WCS(h.header); x0,y0=[float(v) for v in w.all_world2pix(82.489581,-71.7195,0)]; x0,y0=int(x0),int(y0); im=h.data[y0-H:y0+H+1,x0-H:x0+H+1].astype(float); x,y=w.all_world2pix(g.ra,g.dec,0); x=x-x0+H; y=y-y0+H; n=2*H+1; ok=(x>-4)&(x<n+4)&(y>-4)&(y<n+4); G=g[ok].reset_index(drop=True); x=x[ok]; y=y[ok]; yy,xx=np.mgrid[:n,:n]
    def des(p):
        dx,dy,fw,b=p; al=fw/2/np.sqrt(2**(1/b)-1); return np.array([(b-1)/np.pi/al**2*(1+((xx-u-dx)**2+(yy-v-dy)**2)/al**2)**-b for u,v in zip(x,y)]+[np.ones_like(im)/100,(xx-H)/1e4,(yy-H)/1e4]).reshape(len(x)+3,-1)
    bg=np.percentile(im,30); s0=1.4826*np.median(abs(im[im<np.median(im)]-bg)); gn=h.header.get('GAINA',4.) or 4.; s=np.sqrt(s0**2+np.maximum(im-bg,0)/gn+(.04*np.maximum(im-bg,0))**2).ravel(); d=im.ravel()/s
    def sol(p): A=des(p); M=A/s; C=np.linalg.inv(M@M.T+1e-10*np.eye(len(M))); return A,M,C,C@(M@d)
    def res(p): A,M,C,c=sol(p); return np.clip(d-c@M,-8,8)
    r=least_squares(res,[0,0,fwhm,3.],bounds=([-2,-2,1.5,1.6],[2,2,9,8]),diff_step=.02,max_nfev=6); A,M,C,c=sol(r.x); chi=(np.clip(d-c@M,-8,8)**2).mean(); G['f']=c[:len(G)]; G['e']=np.sqrt(np.diag(C)[:len(G)]*max(chi,1)); G['px']=x; G['py']=y; return h,im,G,r.x,chi,(c@A).reshape(im.shape)
P={}
for f,fw in (('c4d_231107_073158_ooi_N501_v1',5.4),('c4d_190105_070229_ooi_N662_v1',4.15),('tu1859821',3.3)):
    h,im,G,p,chi,mod=phot(f'./dec/{f}.fits',fw); P[f]=(h,im,G,p,chi,mod); t=G[G.source_id==T].iloc[0]; print(f,len(G),'shape',p.round(2),'chi2',round(chi,2),'star',round(t.f,1),'+-',round(t.e,1),'G BP RP',t.g,t.bp,t.rp)
    near=G[np.hypot(G.px-t.px,G.py-t.py)<22]; print(near[['g','bp','rp','f','e']].round(1).to_string())

# ── cell 2 · run_4mjmhzmtqae81kqpze0dkbpmms · succeeded ─────────────────────────────────────────────

s=pd.read_csv('./spherex_star_and_blanks.csv'); BL=[f'blank{i}' for i in range(5)]; s['bl']=s[BL].mean(axis=1); ed=[2025.2,2025.6,2026.0,2026.4,2026.95]
rng=np.random.default_rng(1); s=s[s.star.notna()]; print(s.year.min(),s.year.max())
def med(v): v=np.asarray(v); return np.median(v),1.858*np.median(abs(v-np.median(v)))/max(len(v),1)**.5
for a,b in ((1.6,2.0),(2.0,2.4),(2.4,2.8),(3.03,3.15),(3.4,3.8),(3.8,4.2),(4.45,4.7),(4.7,5.02)):
    q=s[s.lam.between(a,b)]; print(f'{a}-{b}',' '.join(f"{med(q.star[q.year.between(u,v)])[0]:.3f}+-{med(q.star[q.year.between(u,v)])[1]:.3f}(n{q.year.between(u,v).sum()}, empty {med(q.bl[q.year.between(u,v)])[0]:+.3f})" for u,v in zip(ed[:-1],ed[1:])))
# old levels, mJy: W1 11.31 and synthetic SPHEREx through the W1 band
F0=309.54e3*10**(-.4*11.31); F2=171.79e3*10**(-.4*11.38); print('old W1, W2 mJy',round(F0,2),round(F2,2))
def syn(q,a,b): 
    e=np.linspace(a,b,9); m=[med(q.star[q.lam.between(u,v)])[0] for u,v in zip(e[:-1],e[1:])]; return np.nanmean(m)
for u,v in ((2025.2,2026.),(2026.,2026.95)):
    q=s[s.year.between(u,v)]; w1,w2=syn(q,2.8,3.8),syn(q,4.1,5.02); print(u,'3.4 band',round(w1,3),f'{100*w1/F0:.1f}%','4.6 band',round(w2,3),f'{100*w2/F2:.1f}%')
print('April 2024 W1, W2 mJy',round(309.54e3*10**(-.4*14.26),2),round(171.79e3*10**(-.4*13.28),2))

# ── cell 3 · run_0zqs763pra7q658kzn4kmtjfy2 · succeeded ─────────────────────────────────────────────

nb=pd.read_csv('./spherex_nb.csv'); print(nb.columns.tolist(),len(nb)); nb['year']=2000+(nb.mjd-51544.5)/365.25; K=['star']+[k for k in nb if k.startswith('n') and k[1:].isdigit()]
for a,b in ((2.4,2.8),(3.4,3.8),(3.8,4.2),(2.4,4.2)):
    o=[]
    for k in K:
        q=nb[nb.lam.between(a,b)&~nb.lam.between(2.9,3.4)]; u=q[k][q.year.between(2025.5,2026.0)]; v=q[k][q.year.between(2026.55,2026.95)]; (m1,e1),(m2,e2)=med(u.dropna()),med(v.dropna()); o.append(f'{k} {m1:.2f}>{m2:.2f} ({m2-m1:+.3f}+-{np.hypot(e1,e2):.3f})')
    print(a,b,'; '.join(o))
q=s[(s.lam.between(2.4,2.9)|s.lam.between(3.4,4.2))]
# common factor for the star's own light between late 2025 and late 2026, same season; permutation test inside wavelength bins
q=q.assign(bin=pd.cut(q.lam,np.r_[np.arange(2.4,2.91,.1),np.arange(3.4,4.21,.1)]),late=q.year>2026.3); q=q[q.year.between(2025.5,2026.0)|q.year.between(2026.3,2026.95)].dropna(subset=['bin'])
def dif(d,l,c='star'): return np.nanmean([d[c][(d.bin==b)&~l].median()-d[c][(d.bin==b)&l].median() for b in d.bin.unique()])
d0=dif(q,q.late); pm=[]
for _ in range(2000): l=q.groupby('bin',observed=True).late.transform(lambda x: rng.permutation(x.values)).astype(bool); pm.append(dif(q,l))
print('drop mJy',round(d0,3),'shuffled sd',round(np.std(pm),3),'p',(np.array(pm)>=d0).mean(),'n',len(q),'empty spots',[round(dif(q,q.late,b),3) for b in BL])
# energy a disc or shell may catch, from the light before the fade
D=49590*3.0857e18; L=2850*3.828e33; B=lambda l,T:2*6.626e-27*(2.998e10/(l*1e-4))**3/2.998e10**2/(np.exp(14388/l/T)-1)
F8=64.13e3*10**(-.4*10.751); F12=31.674e3*10**(-.4*10.722); f_=lambda l,T:np.pi*B(l,T)*L/(4*np.pi*5.67e-5*T**4)/D**2/1e-26
x8=F8*(1-10**(-.4*(.97-.62)/2*2)); print('8 um',round(F8,2),'12 um',round(F12,2),'mJy; excess allowed (84% of twins minus star + spread)')
for T_ in (200,300,400,600,900): print(T_,'K at AU',round(278.3**2*2850**.5/T_**2,1),'share of light a black dust structure may catch: 8um',round(100*.35*F8/f_(8,T_),1),'% 12um',round(100*.45*F12/f_(11.6,T_),1),'%')
# DECam
G=P['c4d_231107_073158_ooi_N501_v1'][2]; c=G[(G.bp-G.rp<1.0)&(G.f/G.e>12)]; zp=(c.bp+2.5*np.log10(c.f)); print('N501 zero point',zp.median().round(2),zp.std().round(2),len(c)); z=zp.median(); print('star N501 mag',round(z-2.5*np.log10(62.6),2),'3 sigma limit',round(z-2.5*np.log10(62.6+3*26.8),2),'-> abs mag at 18.48 modulus',round(z-2.5*np.log10(62.6+3*26.8)-18.48,1)); print('G 20.74 abs',20.74-18.48)

# ── cell 4 · run_hj32hyf68zg3rdch70x70c2q04 · succeeded ─────────────────────────────────────────────

try:
    exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
except (KeyError, OSError, NameError):
    import os; exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
import matplotlib.pyplot as plt; R_='results/'; os.makedirs(R_,exist_ok=True); apply_figure_style(sizes=(12,11,10))
W2=[(2.4,2.6),(2.6,2.8),(3.4,3.6),(3.6,3.8),(3.8,4.0),(4.0,4.2)]; A1,A2=(2025.5,2026.0),(2026.3,2026.95); rows=[]
for k in K:
    r1=[];r2=[];e1=[];e2=[]
    for a,b in W2:
        q=nb[nb.lam.between(a,b)]; u=q[k][q.year.between(*A1)].dropna(); v=q[k][q.year.between(*A2)].dropna()
        if len(u)>2 and len(v)>2: (m1,x1),(m2,x2)=med(u),med(v); r1.append(m1);r2.append(m2);e1.append(x1);e2.append(x2)
    S1,S2=sum(r1),sum(r2); rows.append([k,len(r1),S2/S1,S2/S1*np.hypot(np.hypot.reduce(e1)/S1,np.hypot.reduce(e2)/S2)])
LT=pd.DataFrame(rows,columns=['object','wavelength_steps','late2026_over_late2025','error']); LT['object']=['This star']+[f'Neighbour {i}' for i in range(1,len(K))]; print(LT.round(3).to_string())
sp=[]
for (a,b) in [(round(x,1),round(x+.2,1)) for x in np.arange(2.4,5,.2)]:
    for nm,(y1,y2) in (('late 2025',A1),('2026',A2)):
        q=s[s.lam.between(a,b)&s.year.between(y1,y2)]; sp.append([nm,(a+b)/2,len(q),*(med(q.star) if len(q)>1 else (np.nan,np.nan)),q.year.min(),q.year.max()])
SP=pd.DataFrame(sp,columns=['when','lam_um','n','mJy','err_mJy','first','last']); print(SP.round(3).to_string())

# ── cell 5 · run_mns6dvpbqa4pbc7nc02066bz6e · succeeded ─────────────────────────────────────────────

SP.round(4).to_csv(R_+'still_darkening_spectrum.csv',index=False); LT.round(3).to_csv(R_+'still_darkening_controls.csv',index=False)
# Shows: 11_still_darkening.png: Left, the leftover light by wavelength in late 2025 and in 2026. Right, how much each star kept. Between 2.4 and 4.2 micron this star kept 0.50 of its light; seven neighbours kept 0.97 to 1.03.
# Methods: 11_still_darkening.png
# 1. Measured the star and seven neighbours in the same SPHEREx images, fitted together with all listed stars around them
# 2. Took medians in steps of 0.2 micron for August to December 2025 and for April to November 2026; bars are errors of the median
# 3. Right: summed six steps between 2.4 and 4.2 micron, leaving out the gas glow at 2.8 to 3.4 micron, and divided 2026 by 2025
apply_figure_style(sizes=(12,11,10)); fig,(a,b)=plt.subplots(1,2,figsize=(11,5),gridspec_kw=dict(width_ratios=[1.35,1]))
for nm,c_,m_ in (('late 2025','#0072B2','o-'),('2026','#D55E00','s--')): q=SP[(SP.when==nm)&SP.mJy.notna()]; a.errorbar(q.lam_um,q.mJy,q.err_mJy,fmt=m_,color=c_,ms=6,lw=1.8,label=nm.capitalize())
a.set_ylim(0,1.05); a.set_xlabel('Wavelength (micron)'); a.set_ylabel('Light (mJy)'); a.legend(loc='upper center'); a.grid(axis='y',alpha=.25); a.set_title('The starlight halved, the gas glow barely changed')
o=LT.iloc[::-1].reset_index(drop=True); cc=['#D55E00' if 'This' in n else '#6B6B6B' for n in o.object]; b.axvline(1,color='#999999',lw=1); b.errorbar(o.late2026_over_late2025,range(len(o)),xerr=o.error,fmt='none',ecolor=cc,lw=2); b.scatter(o.late2026_over_late2025,range(len(o)),c=cc,s=50,zorder=3); b.set_yticks(range(len(o)),o.object); b.set_xlim(.4,1.15); b.set_xlabel('Light in 2026 (late 2025 = 1)'); b.grid(axis='x',alpha=.25); b.set_title('Neighbours stayed level')
fig.tight_layout(); fig.savefig(R_+'11_still_darkening.png',dpi=170); check_figure(fig,R_+'11_still_darkening.png',final_width_in=11,min_pt=8,pictures=False); plt.close(fig)
# Shows: 12_decam_2023.png: Dark Energy Camera photo through a green 501 nm filter on 7 November 2023, 32 arcseconds wide. The star's place is empty, while neighbours down to G 20.7 show.
# Methods: 12_decam_2023.png
# 1. Took the public calibrated photo, 135 seconds long, from NOIRLab's Data Lab
# 2. Marked the star's place from Gaia and the nearest listed neighbours
# 3. Measured the star by fitting it together with the 40 other Gaia stars in the frame
h,im,G,p,chi,mod=P['c4d_231107_073158_ooi_N501_v1']; t=G[G.source_id==T].iloc[0]; fig,a=plt.subplots(figsize=(6,6.2)); a.imshow(im,origin='lower',cmap='gray_r',vmin=np.percentile(im,5),vmax=np.percentile(im,97)); 
from matplotlib.patches import Circle
a.add_patch(Circle((t.px,t.py),7,fill=False,ec='#D55E00',lw=2.2)); a.annotate('The star is\nnot seen here',(t.px+5,t.py+5),(t.px+20,t.py+30),color='#A33F00',arrowprops=dict(arrowstyle='-',color='#A33F00'),bbox=dict(fc='white',ec='none',alpha=.85))
a.set_xticks([]); a.set_yticks([]); a.plot([6,6+10/.263],[5,5],color='k',lw=3); a.text(6,8,'10 arcsec',bbox=dict(fc='white',ec='none',alpha=.85,pad=1)); a.set_title('Green-light photo, 7 November 2023')
fig.tight_layout(); fig.savefig(R_+'12_decam_2023.png',dpi=170); check_figure(fig,R_+'12_decam_2023.png',final_width_in=6,min_pt=8,pictures=False); plt.close(fig)

