#!/usr/bin/env python3
# Claude Science — the python cells of one conversation, exported 2026-12-23 00:04 UTC
# assembled by Claude Science from its record of each cell (the cell's code as read back after it ran) — the code that RAN, nothing re-derived but for ACCOUNT-ID-REMOVED, which stands for an account's folder in a path, and for a cell marked kept, which stands indented inside try/except and ends with the statement that failed; run it top to bottom in one interpreter

# ── cell 1 · run_7ns5hkg3dt4dy7yzy4b3nhr12b · succeeded ─────────────────────────────────────────────

import io,re,json,time,os,csv,zipfile,requests,glob,pandas as pd,numpy as np
from concurrent.futures import ThreadPoolExecutor
from scipy.optimize import minimize,least_squares
C=os.environ['CS_WORKDIR']+'/.cache/f3';T=3058138794907540480;RA,DE=110.53038,-6.069539;Cc=299792.458;Pf,Tf=50.093118,61029.077384
ex=ThreadPoolExecutor(10)
def tryr(f):
    try:return f.result()
    except Exception as e:return repr(e)[:100]
TM={}
def ldt(k_):
    d=pd.read_csv(f'{C}/tm_{k_}.csv'); w=d.wavelength.values*10;f=d.flux.values;g=np.isfinite(f);TM[k_]=(w[g],f[g])
for f_ in glob.glob(C+'/tm_*.csv'): ldt(f_.split('tm_')[-1][:-4])
print(list(TM))
ep=pd.read_csv(f'{C}/ep_{T}.csv'); tp={int(i):t_+55197 for i,t_ in zip(ep.transit_id,ep.g_obs_time) if np.isfinite(t_)}; gm=dict(zip(ep.transit_id.astype('int64'),ep.g_mag)); g0=np.nanmedian(ep.g_mag)
z=zipfile.ZipFile(f'{C}/EPOCH_SPECTRUM_RVS_4.bin'); E=[]
for q in z.namelist():
    d=pd.read_csv(io.BytesIO(z.read(q))); tid=int(d.transit_id.iloc[0]); t_=tp[tid]; w,f,e=d.wavelength.values*10,d.flux.values,d.flux_error.values
    k_=np.isfinite(f)&np.isfinite(e)&(e>0)&(w>8475)&(w<8690); md=np.median(f[k_]); hot=np.clip(1-(1-10**(-.4*(gm.get(tid,g0)-g0)))/.6327,0,1); hot=1. if hot>.93 else (0. if hot<.05 else hot)
    E.append(dict(t=t_,s=np.sin(2*np.pi*(t_-Tf)/Pf),c=np.cos(2*np.pi*(t_-Tf)/Pf),hot=hot,w=w[k_],f=f[k_]/md,e=e[k_]/md))
E.sort(key=lambda q:q['t']); E0=E; print(len(E),sum(q['hot']==0 for q in E))
def shift(tm_,v,w): return np.interp(w/(1+v/Cc),*tm_)
def chi5(p,tg,th,W=None,EE=None,cosv=0.,full=False):
    ga,K1,K2,fg,dg=p; EE=EE or E0; o=np.zeros(len(EE)); pen=(dg/10)**2+1e4*(max(0,fg-.95)+max(0,.1-fg))
    for i,q in enumerate(EE):
        if W is not None and W[i]==0: continue
        a_=fg*shift(TM[tg],ga+K1*q['s']+cosv*q['c'],q['w']); b_=(1-fg)*q['hot']*shift(TM[th],ga+dg-K2*q['s'],q['w']); M=(a_+b_)/(fg+(1-fg)*q['hot']); x=(q['w']-8580)/100
        A=np.c_[M,M*x]/q['e'][:,None]; y=q['f']/q['e']; c=np.linalg.solve(A.T@A,A.T@y); o[i]=y@y-c@(A.T@y)
    return o if full else (o if W is None else o*W).sum()+pen
def fit5(tg,th,W=None,EE=None,x0=(59,78,15,.5,0),cosv=0.):
    x0=np.array(x0,float); sx=[x0]+[x0+np.eye(5)[i]*[8,8,15,.08,8][i] for i in range(5)]
    return minimize(chi5,x0,args=(tg,th,W,EE,cosv),method='Nelder-Mead',options=dict(maxiter=350,initial_simplex=sx,xatol=.3,fatol=.05))
def inject(K1t,K2t,seed,tg='K48',th='Bv211'):
    r_=np.random.default_rng(seed); o=[]
    for q in E0:
        a_=.5*shift(TM[tg],59+K1t*q['s'],q['w']);b_=.5*q['hot']*shift(TM[th],59-K2t*q['s'],q['w']); M=(a_+b_)/(.5+.5*q['hot']); o.append({**q,'f':M+r_.normal(0,1,len(M))*q['e']*.82**.5})
    return o
t0=time.time();INJ=[]
for K1t,K2t in ((79,0),(79,16),(79,40),(79,79),(0,0)):
    v=np.array([fit5('Kp','Bv48',EE=inject(K1t,K2t,i*7+K2t),x0=(59,60 if K1t else 20,20,.5,0)).x[1:3] for i in range(14)])
    INJ.append((K1t,K2t,np.median(v[:,0]),v[:,0].std(),np.median(v[:,1]),v[:,1].std())); print('planted',K1t,K2t,'got K1 %.1f+-%.1f K2 %.1f+-%.1f'%INJ[-1][2:],round(time.time()-t0,1),flush=True)

# ── cell 2 · run_9n2jv5xx2k8hxnqs090xe3tmm6 · succeeded ─────────────────────────────────────────────

t0=time.time()
# A. K1 with every template pair; B. jackknife + outlier epochs; C. free phase lag; D. matched-template K2 test
for tg in ('Kp','K1','K48'):
    print(tg,[(th,*np.round(fit5(tg,th).x[:3],1)) for th in ('Bv48','Bv211','A104')])
o1=chi5(fit5('Kp','Bv48').x,'Kp','Bv48',full=True)-0; x_=fit5('Kp','Bv48').x
for i,q in enumerate(E0):
    ph=((q['t']-Tf)/Pf)%1
    if .45<ph<.6:
        g=np.arange(-150,250,3.); W=np.zeros(47);W[i]=1; c=[chi5((v,0,0,.5,59.4-16*q['s']-v),'Kp','Bv48',W)-((59.4-16*q['s']-v)/10)**2 for v in g]; print('epoch',round(q['t'],2),round(ph,3),'best v',g[int(np.argmin(c))],'expected',round(59.4+78.7*q['s'],1),'chi2 cost of expected',round(np.interp(59.4+78.7*q['s'],g,c)-min(c),1),'flatness',round(np.median(c)-min(c),1))
cs=[(cv,fit5('Kp','Bv48',cosv=cv).fun) for cv in (-10,0,5,10,15,20,30)]; print('cos term',[(a,round(b-cs[1][1],1)) for a,b in cs])
print(round(time.time()-t0,1))
for K2t in (16,60):
    v=[]
    for i in range(8):
        EE=inject(79,K2t,500+i,'Kp','Bv48'); v.append(min((fit5('Kp','Bv48',EE=EE,x0=(59,78,k0,.5,0)) for k0 in (0,50)),key=lambda r:r.fun).x[2])
    print('matched templates planted K2',K2t,np.round(v,0))
print(round(time.time()-t0,1))

# ── cell 3 · run_jd67zmctww9fvp0xnef79qz76g · succeeded ─────────────────────────────────────────────

t0=time.time()
bad=[i for i,q in enumerate(E0) if abs(q['t']-58802.73)<.02 and abs(q['t']-58802.65)>.02]; print(len(bad),[E0[i]['t'] for i in bad])
EG=[q for i,q in enumerate(E0) if i not in bad]
r=fit5('Kp','Bv48',EE=EG); print('without bad visit',np.round(r.x,2),round(r.fun,1))
print('cos term',[(cv,round(fit5('Kp','Bv48',EE=EG,cosv=cv).fun-r.fun,1)) for cv in (5,10,15,20)])
tot=np.array([q['hot']==0 for q in EG]); x=r.x
for nm,sel in (('totality only',tot),('outside only',~tot)):
    W=sel*1.; o=[(cv,round(fit5('Kp','Bv48',W,EG,cosv=cv).fun-fit5('Kp','Bv48',W,EG).fun,1)) for cv in (-10,10,15)]; print(nm,sel.sum(),o)
def prof(j,vals,EE):
    o=[]
    for v in vals:
        f=lambda p:chi5(np.insert(p,j,v),'Kp','Bv48',None,EE); p0=np.delete(r.x,j); sx=[p0]+[p0+np.eye(4)[i]*[8,8,.08,8][i] for i in range(4)]
        o.append(round(minimize(f,p0,method='Nelder-Mead',options=dict(maxiter=300,initial_simplex=sx,xatol=.3,fatol=.05)).fun-r.fun,1))
    return o
print('K1 prof',prof(1,(68,72,74,76,82,84,88),EG)); print('K2 prof',prof(2,(-20,0,40,60,80,100),EG))
# half-splits by season/epoch
rs=np.random.default_rng(1); v=[]
for i in range(30):
    W=rs.multinomial(len(EG),np.ones(len(EG))/len(EG)).astype(float); v.append(fit5('Kp','Bv48',W,EG).x[1:3])
v=np.array(v); print('visit bootstrap K1 %.1f+-%.1f K2 %.1f+-%.1f'%(np.median(v[:,0]),v[:,0].std(),np.median(v[:,1]),v[:,1].std()),round(time.time()-t0,1))

# ── cell 4 · run_bvv3bak74bm8t8j7e95fv37rms · succeeded ─────────────────────────────────────────────

t0=time.time(); ck=C+'/ck'
Tgrid=[4000,4250,4500,4750,5000,5250,5500,9000,9500,10000,10500,11000,11500,12000,12500,13000,14000,15000,16000]
def rd(mh,T_):
    h=open(f'{ck}/ck{mh}_{T_}.fits','rb').read(); hdr=0
    # first header: count blocks to END twice
    pos=0
    for _ in range(2):
        while True:
            blk=h[pos:pos+2880]; pos+=2880
            if b'END     ' in [blk[i:i+8] for i in range(0,2880,80)]: break
    return np.frombuffer(h[pos:pos+48*1221],'>f4').reshape(1221,12).astype(float)
bands={'NUV':'GALEX.NUV','g':'ZTF.g','r':'ZTF.r','G':'GAIA3.G','BP':'GAIA3.Gbp','RP':'GAIA3.Grp','T':'TESS.Red','J':'2MASS.J','H':'2MASS.H','K':'2MASS.Ks','W1':'WISE.W1','W2':'WISE.W2'}
ZP={'G':2.50386e-9,'BP':4.07852e-9,'RP':1.26902e-9,'J':3.129e-10,'H':1.133e-10,'K':4.283e-11,'W1':8.1787e-12,'W2':2.4150e-12}
def ccm(w):  # A/AV, w in Angstrom, CCM89+O'Donnell, Rv 3.1
    x=1e4/np.asarray(w,float); a=np.zeros_like(x);b=np.zeros_like(x)
    i=x<1.1; a[i]=.574*x[i]**1.61;b[i]=-.527*x[i]**1.61
    o=(x>=1.1)&(x<3.3); y=x[o]-1.82
    a[o]=np.polyval([-.505,1.647,-.827,-1.718,1.137,.701,-.609,.104,1.],y); b[o]=np.polyval([3.347,-10.805,5.491,11.102,-7.985,-3.989,2.908,1.952,0.],y)
    u=(x>=3.3)&(x<=8); y=x[u]; Fa=np.where(y>5.9,-.04473*(y-5.9)**2-.009779*(y-5.9)**3,0);Fb=np.where(y>5.9,.2130*(y-5.9)**2+.1207*(y-5.9)**3,0)
    a[u]=1.752-.316*y-.104/((y-4.67)**2+.341)+Fa; b[u]=-3.090+1.825*y+1.206/((y-4.62)**2+.263)+Fb
    return a+b/3.1
Es=np.arange(0,.61,.1); FL={}  # FL[mh][star][band] table (T,E) log flux
W0=rd('p00',4500)[:,0]
fil={b_:np.loadtxt(f'{ck}/f_{f_}.txt') for b_,f_ in bands.items()}
def bandflux(sp,b_,E_):
    f_=fil[b_]; w=np.linspace(f_[0,0],f_[-1,0],3000); t_=np.interp(w,f_[:,0],f_[:,1]); s=np.interp(w,W0,sp)*10**(-.4*3.1*E_*ccm(w)); return np.trapezoid(s*t_*w,w)/np.trapezoid(t_*w,w)
PIV={b_:np.sqrt(np.trapezoid(f_[:,1]*f_[:,0],f_[:,0])/np.trapezoid(f_[:,1]/f_[:,0],f_[:,0])) for b_,f_ in fil.items()}
def zp(b_): return ZP.get(b_) or 3.631e-20*2.99792458e18/PIV[b_]**2
Tc=[t_ for t_ in Tgrid if t_<6000];Th_=[t_ for t_ in Tgrid if t_>6000]
for mh in ('p00','m05'):
    FL[mh]={}
    for st,TT,col in (('g',Tc,6),('h',Th_,9)):   # giant log g 2.5, hot log g 4.0
        sps=[rd(mh,t_)[:,col] for t_ in TT]
        FL[mh][st]={b_:np.array([[-2.5*np.log10(bandflux(s,b_,e_)/zp(b_)) for e_ in Es] for s in sps]) for b_ in bands}
from scipy.interpolate import RegularGridInterpolator as RGI
IN={mh:{st:{b_:RGI((np.array(TT,float),Es),FL[mh][st][b_],bounds_error=False,fill_value=None) for b_ in bands} for st,TT in (('g',Tc),('h',Th_))} for mh in FL}
print('Vega-like check BP-RP of 9500K',FL['p00']['h']['BP'][1,0]-FL['p00']['h']['RP'][1,0],'tables',round(time.time()-t0,1))
tot_m=dict(NUV=(15.519,.15),g=(13.7827,.025),r=(13.5903,.025),G=(13.539,.02),BP=(13.776,.02),RP=(13.120,.02),J=(12.351,.03),H=(11.828,.03),K=(11.668,.03),W1=(11.603,.03),W2=(11.662,.03))
share=dict(g=(.1814,.006),r=(.4086,.012),G=(.3673,.01),T=(.5422,.015),BP=(10**(-.4*(15.342-13.776)),.01),RP=(10**(-.4*(13.815-13.120)),.015))
def pred(p,mh):
    Th,Tg,E_,lth,k=p; o={}
    for b_ in bands:
        mg=IN[mh]['g'][b_]((Tg,E_))-5*lth; mh_=IN[mh]['h'][b_]((Th,E_))-5*(lth+np.log10(k)); fg=10**(-.4*mg);fh=10**(-.4*mh_); o[b_]=(-2.5*np.log10(fg+fh),fg/(fg+fh))
    return o
def rs_(p,mh='p00',use=None):
    o=pred(p,mh); return np.array([(o[b_][0]-m)/s for b_,(m,s) in tot_m.items() if not use or b_ in use]+[(o[b_][1]-m)/s for b_,(m,s) in share.items()]+[(p[4]-.224)/.009])
ang=np.log10(10.8*6.957e10/(4780*3.0857e18))
for mh in ('p00','m05'):
    best=min((least_squares(rs_,[a_,4600,.15,ang,.224],args=(mh,),x_scale=[1000,200,.05,.02,.01],bounds=([9000,4000,0,-12,.15],[16000,5500,.6,-9,.3])) for a_ in (10500,13000)),key=lambda r:r.cost)
    J=np.linalg.inv(best.jac.T@best.jac)**.5 if 0 else np.sqrt(np.diag(np.linalg.inv(best.jac.T@best.jac)))
    print(mh,'chi2',round(2*best.cost,1),'N',len(best.fun),'Th %.0f+-%.0f Tg %.0f+-%.0f E %.3f+-%.3f logtheta %.4f+-%.4f k %.4f+-%.4f'%tuple(np.ravel(list(zip(best.x,J)))))
    print(dict(zip(['m_'+b_ for b_ in tot_m]+['s_'+b_ for b_ in share]+['k'],np.round(best.fun,1))))
print(round(time.time()-t0,1))

# ── cell 5 · run_jjqc87ppk4gmvjtxd752cwe0z1 · succeeded ─────────────────────────────────────────────

bt=np.load(C+'/boot.npy'); rg=bt[:,2]/(1+bt[:,3]); rh=rg*bt[:,3]; si=np.sqrt(1-bt[:,4]**2); print('Rg/a %.4f+-%.4f Rh/a %.4f+-%.4f'%(rg.mean(),rg.std(),rh.mean(),rh.std()))
rs=np.random.default_rng(3); N=6_000_000
Mh=rs.uniform(1,9,N);Mg=rs.uniform(.1,5,N); ga_=rs.normal(.112,.0022,N); rh_a=rs.normal(.0251,.0012,N)
a=(( (Mh+Mg)*(Pf/365.25)**2)**(1/3))*215.032
K1p=2*np.pi*a*Mh/(Mh+Mg)*695700*.999/(Pf*86400); Rg=ga_*a
th=10**rs.normal(-10.2738,.0085,N); dkpc=Rg/(th*4.43525e10)
lk=-.5*((K1p-79.7)/4.0)**2
plx=1/dkpc; X=Mh/Mg*(ga_/.112)**3
# ellipsoidal: measured amplitude/theory per unit ratio; 20% common theory error, band-to-band scatter term
am={'g':(1.21,.90,2.65),'r':(3.78,.87,4.15),'G':(4.23,.99,5.17),'BP':(4.84,1.60,8.4),'RP':(8.49,1.43,7.65)}
thy=rs.normal(1,.2,N).clip(.3); 
def ell(keys,jit):
    o=np.zeros(N)
    for k_ in keys: A,s,R=am[k_]; o+=-.5*((A-A/R*X*thy)**2/(s*s+jit*jit))
    return o
eA=ell(am,1.5); eB=ell(('g','r'),0)
def lp(z,s): return -.5*((plx-z)/s)**2
raw=lp(.1927,.0177); cor=lp(.2559,.0225)
def show(nm,L,pr=0):
    w=np.exp(L-L.max()); 
    if pr: w=w/(Mh*Mg)
    i=rs.choice(N,20000,p=w/w.sum()); q=lambda v:'%.2f/%.2f/%.2f'%tuple(np.percentile(v[i],[16,50,84]))
    print(f'{nm:42s} Mhot {q(Mh)} Mgiant {q(Mg)} (95%<{np.percentile(Mg[i],95):.2f}) Rg {q(Rg)} Rh {q(rh_a*a)} d {q(dkpc)} P(Mg>Mh) {np.mean(Mg[i]>Mh[i]):.4f}'); return i
R={}
R['speed + corrected distance']=show('speed + corrected distance',lk+cor)
show('same, log prior',lk+cor,1)
show('speed + uncorrected distance',lk+raw)
show('speed + wave (all bands)',lk+eA); show('speed + wave (ZTF only)',lk+eB)
R['all']=show('all three, corrected',lk+cor+eA); show('all three, corrected, log prior',lk+cor+eA,1); show('all three, uncorrected',lk+raw+eA)
i=R['all']; print('implied parallax from speed+wave alone, 16/50/84:',np.percentile(plx[show('x',lk+eA)],[2.5,16,50,84,97.5]).round(3),'measured raw .193 corrected .256')
Th0=rs.normal(13350,1000,20000); print('log L hot',np.percentile(np.log10((rh_a*a)[i]**2*(Th0/5772)**4),[16,50,84]).round(2),'log L giant',np.percentile(np.log10(Rg[i]**2*(rs.normal(4510,80,20000)/5772)**4),[16,50,84]).round(2),'logg g',np.percentile(4.438+np.log10(Mg[i]/Rg[i]**2),[16,50,84]).round(2),'logg h',np.percentile(4.438+np.log10(Mh[i]/(rh_a*a)[i]**2),[16,50,84]).round(2))

# ── cell 6 · run_xjfyb1920mkvbygm0zt3z5khrw · succeeded ─────────────────────────────────────────────

# corrected-parallax error in brightness of the hot star: fourth, independent leg (main-sequence mass-luminosity, Eker+2018 2.4-7 Msun: logL=3.967logM+0.093, scatter ~0.17 dex)
Rhot=rh_a*a; Tm=rs.normal(13350,1050,N); LL=np.log10(Rhot**2*(Tm/5772)**4); ms=-.5*((LL-(3.967*np.log10(Mh)+.093))/.17)**2
i4=show('speed + hot star normal for its weight',lk+ms); iF=show('all four',lk+cor+eA+ms); iA=show('all three (final)',lk+cor+eA)
for s_ in (.015,.03,.05): show(f'three, zero-point error {s_}',lk+eA+lp(.2559,np.hypot(.0177,s_)))
# evolution checks
Mgf,Mhf=Mg[iA],Mh[iA]; Rf=Rg[iA]; Lg=Rf**2*(rs.normal(4510,80,20000)/5772)**4
q_=Mgf/Mhf; RL=.49*q_**(2/3)/(.6*q_**(2/3)+np.log(1+q_**(1/3)))*a[iA]; P3=lambda v,n=2:np.percentile(v,[16,50,84]).round(n)
print('Roche fill',P3(Rf/RL),'RL',P3(RL),'Lg',P3(Lg,0))
Mwd=(Pf/1.1e5)**(1/4.75)+.115; print('period-core relation (Tauris&Savonije99 pop I) core',round(Mwd,3),'shell-burning giant L at that core 2.3e5 M^6 =',round(2.3e5*Mwd**6,0),'core for observed L',P3((Lg/2.3e5)**(1/6),3))
print('if it had shrunk from its lobe at fixed L it would now be K:',P3(4510*(RL/Rf)**.5,0))
Mt=Mgf+Mhf; 
for m1 in (2.3,2.6,3.0):
    m2=Mt-m1; P0=Pf*(Mgf*Mhf/(m1*m2))**3; print('donor',m1,'partner',P3(m2),'start period d',P3(P0,1))
json.dump(dict(speed_K1=79.7,speed_err=4.0,parallax_corrected=.2559,parallax_raw=.1927,parallax_bias=-.0632,Mhot=P3(Mhf).tolist(),Mgiant=P3(Mgf).tolist(),Mgiant_95pct_upper=round(float(np.percentile(Mgf,95)),2),Rgiant=P3(Rf).tolist(),Rhot=P3(Rhot[iA]).tolist(),distance_kpc=P3(dkpc[iA]).tolist(),Thot=[13350,1050],Tgiant=[4510,80],EBV=[.20,.03],Lgiant=P3(Lg,0).tolist(),roche_fill=P3(Rf/RL).tolist()),open('fade3/masses_2.json','w'),indent=1)
H={k_:np.histogram2d(Mh,Mg,bins=[np.linspace(1,8,71),np.linspace(.1,4.6,46)],weights=np.exp(L-L.max()))[0] for k_,L in dict(sp=lk,di=lk*0+cor,wa=eA,ms=ms,jt=lk+cor+eA).items()}

# ── cell 7 · run_01bb33eecembx6dcej12dtb0wg · succeeded ─────────────────────────────────────────────

import os
exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
import matplotlib.pyplot as plt
apply_figure_style(sizes=(11,10,9))
xm=np.linspace(1,8,281); ym=np.linspace(.02,4.4,221); XX,YY=np.meshgrid(xm,ym)
A=((XX+YY)*(Pf/365.25)**2)**(1/3)*215.032; K_=2*np.pi*A*XX/(XX+YY)*695700*.999/(Pf*86400); D=.112*A/(10**-10.2738*4.43525e10)
fig,ax=plt.subplots(figsize=(7,5.2),layout='constrained')
# parallax band 1 sigma, speed band 1 sigma, wave range (all bands incl. 20% theory and band scatter)
ax.contourf(XX,YY,1/D,levels=[.2559-.0225,.2559+.0225],colors=['#9CC7E8'],alpha=.75)
ax.contourf(XX,YY,K_,levels=[75.7,83.7],colors=['#F2B872'],alpha=.75)
wv=np.exp(eA-eA.max()); u=rs.choice(N,40000,p=wv/wv.sum()); rat=np.percentile((Mh/Mg)[u],[16,50,84]); print('wave ratio',rat.round(2))
ax.fill_between(xm,xm/rat[2],xm/rat[0],color='#B9A6D3',alpha=.55,lw=0)
xx,yy=np.histogram(Mh[iA],1)[0],0
Hj,xe,ye=np.histogram2d(Mhf,Mgf,bins=[np.linspace(1.5,6.5,51),np.linspace(.1,2.1,41)])
from scipy.ndimage import gaussian_filter
Hj=gaussian_filter(Hj,1); s_=np.sort(Hj.ravel())[::-1]; cs_=np.cumsum(s_)/s_.sum(); lv=[s_[np.searchsorted(cs_,.95)],s_[np.searchsorted(cs_,.68)]]
ax.contour(.5*(xe[1:]+xe[:-1]),.5*(ye[1:]+ye[:-1]),Hj.T,levels=lv,colors='k',linewidths=[1,2])
ax.plot([0,8],[0,8],color='#555',lw=1,ls='--')
ax.plot(np.median(Mhf),np.median(Mgf),'k+',ms=9,mew=1.8)
ax.text(2.62,2.78,'equal weights',rotation=45,rotation_mode='anchor',transform_rotates_text=True,color='#444',fontsize=9)
ax.text(6.55,3.62,"giant's speed",color='#8A4B00',ha='right',fontsize=10); ax.text(1.12,1.75,"Gaia distance",color='#1B5A8A',fontsize=10); ax.text(7.05,1.02,'orbit-long\nripple in the\ngiant\'s light',color='#5B3F8C',fontsize=10,va='center')
ax.annotate('all three together\n(68% and 95%)',(4.15,.48),(4.75,.1),fontsize=10,arrowprops=dict(arrowstyle='-',lw=.8),va='bottom')
ax.set(xlim=(1,8.4),ylim=(0,4.2),xlabel='Weight of the hot star (Suns)',ylabel='Weight of the giant (Suns)',title='Three separate clues agree on a very light giant')
# Shows: 8_three_clues.png: Weighing chart: hot star's weight across, giant's weight up, with bands for the giant's speed, Gaia's distance and the light ripple. Together they give 3.5 Suns for the hot star and 0.62 for the giant.
# Methods: 8_three_clues.png
# 1. The giant's speed comes from 46 Gaia spectra fitted together on the eclipse clock; one bad visit was left out.
# 2. The distance band uses Gaia's parallax after its published bias correction, plus star sizes from colours and eclipses.
# 3. The ripple band comes from the twice-per-orbit brightness wave in five filters, with 20% theory error and extra scatter between filters.
# 4. Coloured bands show each clue's 68% range; the wave range covers both star weights equally before the data.
# 5. Black outlines hold 68% and 95% of the combined probability, with eclipse size errors included.
fig.savefig('fade3/8_three_clues.png'); check_figure(fig,'fade3/8_three_clues.png',final_width_in=7,min_pt=8); plt.close(fig)

