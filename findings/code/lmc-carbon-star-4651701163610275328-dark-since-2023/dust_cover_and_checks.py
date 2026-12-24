#!/usr/bin/env python3
# Claude Science — the python cells of one conversation, exported 2026-12-24 20:26 UTC
# assembled by Claude Science from its record of each cell (the cell's code as read back after it ran) — the code that RAN, nothing re-derived but for ACCOUNT-ID-REMOVED, which stands for an account's folder in a path, and for a cell marked kept, which stands indented inside try/except and ends with the statement that failed; run it top to bottom in one interpreter

# ── cell 1 · succeeded ─────────────────────────────────────────────

import numpy as np,miepython; from scipy.optimize import least_squares
C=np.array([l.split() for l in open('./lnk/c.lnk') if l.strip() and l[0]!='#'][1:],float)
def kq(a_,l): return np.mean([float(miepython.efficiencies(np.interp(x,C[:,0],C[:,1])-1j*np.interp(x,C[:,0],C[:,2]),2*a_,x)[0]) for x in l*np.array([.96,1,1.04])])
lam=dict(G=.70,RP=.78,a=.70,b=.80,c=.90,W1=3.35,W2=4.6)
yy=np.linspace(-1,1,161); X,Y=np.meshgrid(yy,yy); on=(X**2+Y**2)<=1; xs=X[on]; mu=np.sqrt(1-(X**2+Y**2)[on]); 
def model(k,h,x0,leak,uni):   # dimming in mag; k relative to red light; column grows exponentially across the star; uni = uniform slab only
    A=np.full(xs.shape,x0) if uni else np.exp(np.clip((xs-x0)/h,-60,8)); return -2.5*np.log10((1-leak)*np.mean(10**(-.4*np.clip(A*k,0,200)))+leak)
# epochs: Sept 2022 (G,W1), 2023 colours at A_RP about 2, Oct 2023 (G,W1,W2), Apr 2024 (W1,W2)
def resid(p,K,uni,full=False):
    h,leak=np.exp(p[0]),np.exp(p[1]); x=p[2:]; m=lambda b,i:model(K[b],h,x[i],leak,uni); s=.1
    r=[(m('G',0)-1.2)/s,(m('W1',0)-.47)/s,(m('G',2)-4.07)/.15,(m('W1',2)-2.14)/s,(m('W2',2)-1.46)/s,(m('W1',3)-2.96)/s,(m('W2',3)-1.90)/s]; R=m('RP',1); r+=[(R-2.)/s,(m('a',1)/R-1.108)/.044,(m('b',1)/R-1.037)/.03,(m('c',1)/R-.949)/.025]
    return [round(float(v),2) for v in (m('G',0),m('W1',0),m('G',2),m('W1',2),m('W2',2),m('W1',3),m('W2',3),m('a',1)/R,m('b',1)/R,m('c',1)/R)] if full else r
print('data      ',[1.2,.47,4.07,2.14,1.46,2.96,1.9,1.11,1.04,.95],'11 data, 6 parameters (uniform: 5)')
for a_ in (.05,.1,.15,.2,.3):
    K={n:kq(a_,l)/kq(a_,.78) for n,l in lam.items()}
    for uni in (True,False):
        best=None
        for h0 in ((1,) if uni else (.1,.3,.8)):
            for l0 in (.003,.025):
                st=[np.log(h0),np.log(l0)]+([1.2,2,8,40] if uni else [.3,-.3,-1.-2*h0,-1-4*h0])
                try: r=least_squares(resid,st,args=(K,uni),diff_step=.01,max_nfev=80)
                except Exception: continue
                if best is None or r.cost<best.cost: best=r
        print(a_,'uniform screen' if uni else 'soft edge     ','chi2',round(2*best.cost,1),'h/R',None if uni else round(float(np.exp(best.x[0])),2),'leak',round(float(np.exp(best.x[1])),3),resid(best.x,K,uni,True))

# ── cell 2 · succeeded ─────────────────────────────────────────────

for a_ in (.25,.35,.4,.5,.6,.7):
    K={n:kq(a_,l)/kq(a_,.78) for n,l in lam.items()}
    for uni in (True,False):
        best=None
        for h0 in ((1,) if uni else (.1,.3,.8)):
            for l0 in (.003,.025):
                st=[np.log(h0),np.log(l0)]+([1.2,2,8,40] if uni else [.3,-.3,-1.-2*h0,-1-4*h0])
                try: r=least_squares(resid,st,args=(K,uni),diff_step=.01,max_nfev=80)
                except Exception: continue
                if best is None or r.cost<best.cost: best=r
        print(a_,'uniform' if uni else 'soft edge','chi2',round(2*best.cost,1),'W1/RP opacity',round(float(K['W1']),2),resid(best.x,K,uni,True))
import pandas as pd
s=pd.read_csv('./spectrum.csv'); print(s.shape)
w=((s.lam>2.4)&(s.lam<2.8))|((s.lam>3.4)&(s.lam<4.2)); q=s[w]
f=lambda f,e:(np.sum(f/e**2)/np.sum(1/e**2),np.sum(1/e**2)**-.5)
g=q.dropna(); a,ea=f(g.f25,g.e25); b,eb=f(g.f26,g.e26); print('blind fit same bands',a,b,b/a,b/a*np.hypot(ea/a,eb/b),len(g))

# ── cell 3 · succeeded ─────────────────────────────────────────────

rows=[]
for sc in (1,1.5,2):
    def rs(p,K,uni): return [v/sc for v in resid(p,K,uni)]
    for a_ in (.05,.1,.15,.2,.25,.3,.35):
        K={n:kq(a_,l)/kq(a_,.78) for n,l in lam.items()}; best=None
        for h0 in (.1,.3,.8):
            for l0 in (.003,.025):
                try: r=least_squares(rs,[np.log(h0),np.log(l0),.3,-.3,-1.-2*h0,-1-4*h0],args=(K,False),diff_step=.01,max_nfev=80)
                except Exception: continue
                if best is None or r.cost<best.cost: best=r
        rows.append((sc,a_,round(2*best.cost,1)))
print(rows,'N',len(resid(best.x,K,False)))
o=[round(f(g.f26[g.index!=i],g.e26[g.index!=i])[0]/f(g.f25[g.index!=i],g.e25[g.index!=i])[0],3) for i in g.index]; print('leave one wavelength bin out',min(o),max(o))
print(g[['lam','f25','e25','f26','e26']].round(3).to_string())
print(open('./joint.py').read()[:200], s.columns.tolist())

# ── cell 4 · succeeded ─────────────────────────────────────────────

import os
exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py","rb").read())
import matplotlib.pyplot as plt
O='./'; R_='./'
print(open(O+'still_darkening_controls.csv').read())
names=['G Sep 2022','W1 Sep 2022','G Oct 2023','W1 Oct 2023','W2 Oct 2023','W1 Apr 2024','W2 Apr 2024','0.7/RP','0.8/RP','0.9/RP']
D=pd.DataFrame([(sc,a_,c) for sc,a_,c in rows],columns=['error_scale','grain_radius_um','chi2_soft_edge_cover']); D['data_points']=11; D['fitted_numbers']=6; D.to_csv(R_+'dust_cover_test.csv',index=False)
B=s[(s.lam>.74)].rename(columns=dict(lam='wavelength_um',f25='mJy_2025',e25='err_2025',n25='images_2025',f26='mJy_2026',e26='err_2026',n26='images_2026',blank_mean='empty_spots_mean_mJy',blank_sd='empty_spots_scatter_mJy',nb='neighbour_4p5arcsec_mJy')).round(4); B.to_csv(R_+'fresh_check_spectrum.csv',index=False); print(B.iloc[[40,45]].to_string())

# ── cell 5 · succeeded ─────────────────────────────────────────────

SP=pd.read_csv(O+'still_darkening_spectrum.csv'); LT=pd.read_csv(O+'still_darkening_controls.csv')
# Shows: 11_still_darkening.png: Left, leftover light by wavelength in late 2025 and 2026. Right, light kept between 2.4 and 4.2 micron: this star 0.50 in our fit and 0.61 in the fresh check, seven neighbours 0.97 to 1.03.
# Methods: 11_still_darkening.png
# 1. Measured the star and seven neighbours in the same SPHEREx images, fitted together with all listed stars around them
# 2. Took medians in steps of 0.2 micron for August to December 2025 and April to November 2026; bars are errors of the median
# 3. Right: 2026 divided by 2025 for 2.4 to 4.2 micron, leaving out the gas glow at 2.8 to 3.4 micron
# 4. The fresh check is a separate fit with its own code and its own zero level, over the same wavelengths
apply_figure_style(sizes=(12,11,10)); fig,(a,b)=plt.subplots(1,2,figsize=(11,5),gridspec_kw=dict(width_ratios=[1.35,1]))
for nm,c_,m_ in (('late 2025','#0072B2','o-'),('2026','#D55E00','s--')):
    q=SP[(SP.when==nm)&SP.mJy.notna()]; a.errorbar(q.lam_um,q.mJy,q.err_mJy,fmt=m_,color=c_,ms=6,lw=1.8,label=nm.capitalize())
a.set_ylim(0,1.05); a.set_xlabel('Wavelength (micron)'); a.set_ylabel('Light (mJy)'); a.legend(loc='upper center'); a.grid(axis='y',alpha=.25); a.set_title('The starlight kept fading, the gas glow barely changed')
o=LT[['object','late2026_over_late2025','error']].copy(); o.columns=['n','v','e']; o.loc[0,'n']='This star, our fit'; o=pd.concat([o.iloc[:1],pd.DataFrame([dict(n='This star, fresh check',v=.610,e=.018)]),o.iloc[1:]]).iloc[::-1].reset_index(drop=True)
cc=['#D55E00' if 'This' in n else '#6B6B6B' for n in o.n]; b.axvline(1,color='#999999',lw=1); b.errorbar(o.v,range(len(o)),xerr=o.e,fmt='none',ecolor=cc,lw=2)
for i,r_ in o.iterrows(): b.scatter(r_.v,i,c=cc[i],s=55,marker='D' if 'fresh' in r_.n else 'o',zorder=3)
b.set_yticks(range(len(o)),o.n); b.set_xlim(.4,1.15); b.set_xlabel('Light in 2026 (late 2025 = 1)'); b.grid(axis='x',alpha=.25); b.set_title('Neighbours stayed level')
fig.tight_layout(); fig.savefig(R_+'11_still_darkening.png',dpi=170); check_figure(fig,R_+'11_still_darkening.png',final_width_in=11,min_pt=8,pictures=False); plt.close(fig)
ev={.05:106,.1:83.2,.15:31.4,.2:33.2,.25:43.2,.3:53.9,.35:73.7}; so={x:c for sc,x,c in rows if sc==1}
# Shows: 9_dust_grain_size.png: Misfit against soot grain radius, for an even screen and for a cover with a soft edge. With a soft edge the best fit is at 0.25 to 0.3 micron; an even screen fits worse at every size.
# Methods: 9_dust_grain_size.png
# 1. Used seven dimmings of the star in Gaia and WISE bands from 2022 to 2024 and three Gaia colours, plus the red-band dimming
# 2. Computed how much spherical carbon grains of each radius dim each band
# 3. Fitted an even screen (5 free numbers) and a cover that thickens across the star's face (6 free numbers), both with a little leaked light
# 4. Allowed 0.1 to 0.15 mag of error per dimming; doubling the errors makes fine soot acceptable too
fig,a=plt.subplots(figsize=(7.4,4.6)); a.plot(list(ev),list(ev.values()),'s--',color='#6B6B6B',lw=1.8,ms=7,label='Even screen'); a.plot(list(so),list(so.values()),'o-',color='#D55E00',lw=2.2,ms=8,label='Cover with a soft edge')
a.set_ylim(0,115); a.set_xlabel('Grain radius (micron)'); a.set_ylabel('Misfit (chi-square, lower is better)'); a.grid(axis='y',alpha=.25); a.legend(loc='upper center'); a.set_title('Grains of 0.2 to 0.3 micron fit best if the cover has a soft edge')
fig.tight_layout(); fig.savefig(R_+'9_dust_grain_size.png',dpi=170); check_figure(fig,R_+'9_dust_grain_size.png',final_width_in=7.4,min_pt=8,pictures=False); plt.close(fig)

