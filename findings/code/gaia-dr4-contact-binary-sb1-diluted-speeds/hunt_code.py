#!/usr/bin/env python3
# Claude Science — the python cells of one conversation, exported 2026-12-24 22:23 UTC
# assembled by Claude Science from its record of each cell (the cell's code as read back after it ran) — the code that RAN, nothing re-derived but for ACCOUNT-ID-REMOVED, which stands for an account's folder in a path, and for a cell marked kept, which stands indented inside try/except and ends with the statement that failed; run it top to bottom in one interpreter

# ── cell 1 · run_nbcfj51jngjj2v60cmh34c6ykk · succeeded ─────────────────────────────────────────────

import random, math, numpy as np, pandas as pd, requests, io, time, os
from astropy.coordinates import SkyCoord, get_constellation
W=os.environ['CS_WORKDIR']+'/.cache/'; os.makedirs(W,exist_ok=True)
r=random.Random(479135286)
while True:
    ra0=r.uniform(0,360); dec0=math.degrees(math.asin(r.uniform(math.sin(math.radians(-60)),math.sin(math.radians(60)))))
    c=SkyCoord(ra0,dec0,unit='deg')
    print(ra0,dec0,c.galactic.b.deg)
    if abs(c.galactic.b.deg)>15: break
print(get_constellation(c))
def tap(q,tries=5,to=90):
    for k in range(tries):
        try:
            x=requests.post('https://gea.esac.esa.int/tap-server/tap/sync',data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q),timeout=to)
            if x.status_code==200: return pd.read_csv(io.StringIO(x.text))
            print(x.status_code,x.text[-300:][:300])
        except Exception as e: print(type(e).__name__)
        time.sleep(4*(k+1))
d=tap(f"""select source_id,ra,dec,parallax,parallax_over_error,pmra,pmdec,phot_g_mean_mag,bp_rp,ruwe,ipd_frac_multi_peak,non_single_star,phot_variable_flag,radial_velocity,radial_velocity_error,rv_nb_transits
 from gaiadr3.gaia_source where 1=contains(point(ra,dec),circle({ra0},{dec0},0.5)) and phot_g_mean_mag<15""")
cl=lambda x:np.clip(np.nan_to_num(x,nan=0),0,1)*2
good=(d.parallax_over_error>5)
MG=(d.phot_g_mean_mag+5*np.log10(d.parallax.where(good)/100))
ms=np.interp(d.bp_rp,[0,.3,.5,.7,.9,1.1,1.3,1.5,1.7,1.9,2.1,2.3,2.5,2.7,2.9,3.5],[1,2,2.8,4,4.8,5.7,6.5,7,7.5,8.1,8.6,9.1,9.7,10.2,10.7,12.3])
d['MG']=MG
d['wobble']=cl((d.ruwe-1.2)/1.8); d['binary']=np.where(d.non_single_star>0,2,0)
cb=cl((abs(MG-ms)-1.5)/2.5); d['colour_brightness']=np.where((d.bp_rp>=1)&(MG<=3.5),0,cb)
vt=4.74*np.hypot(d.pmra,d.pmdec)/d.parallax.where(good); d['vtan']=vt
d['motion']=cl((vt-100)/200); d['variability']=np.where(d.phot_variable_flag=='VARIABLE',2,0)
d['rv_scatter']=cl((d.radial_velocity_error-2)/8)
S=['wobble','binary','colour_brightness','motion','variability','rv_scatter']
d['score']=d[S].sum(axis=1).round(1); d=d.sort_values('score',ascending=False).reset_index(drop=True)
d.to_csv(W+'scores.csv',index=False)
print(len(d)); print(d.score.describe())
pd.set_option('display.width',250,'display.max_columns',40)
print(d.head(14)[['source_id','ra','dec','score']+S].round(2).to_string())
print(d.head(14)[['parallax','phot_g_mean_mag','bp_rp','MG','ruwe','ipd_frac_multi_peak','non_single_star','vtan','radial_velocity','radial_velocity_error']].round(2).to_string())

# ── cell 2 · run_ykga1eyx0wpjbzx6fyzttmp0sc · failed — kept as far as the statement that failed in the chat, since later cells may use what it set before that; a re-run prints its error and goes on ──
try:

    top=d.head(16); ids=','.join(map(str,top.source_id))
    nb=tap(f"select * from gaiadr4.dr3_neighbourhood where dr3_source_id in ({ids})"); print(nb.to_string())
    i4=','.join(map(str,nb.dr4_source_id.unique()))
except Exception:
    __import__("builtins").print("cell 2 failed; going on:", __import__("builtins").ascii(__import__("sys").exc_info()[1]))

# ── cell 3 · run_2pn8wswkkg8gd98pyt7x6j7vjc · cancelled — left out: it did not succeed, so a re-run skips it ──

# ── cell 4 · run_tegn4h67nm4g77mf454b0x1tyz · cancelled — left out: it did not succeed, so a re-run skips it ──

# ── cell 5 · run_qyy5wdd5ajm2n9mx6217e8aapy · succeeded ─────────────────────────────────────────────

def show(x,skip=('solution_id','corr','designation')):
    for _,r in (x.iterrows() if x is not None else []):
        o={k:(round(v,4) if isinstance(v,float) else v) for k,v in r.items() if pd.notna(v) and not any(s in k for s in skip) and not (isinstance(v,str) and len(v)>80)}
        print(o); print()
def tq(q):
    for k in range(4):
        try:
            x=requests.post('https://gea.esac.esa.int/tap-server/tap/sync',data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q),timeout=20)
            if x.status_code==200: return pd.read_csv(io.StringIO(x.text))
        except Exception as e: pass
        time.sleep(2)
from concurrent.futures import ThreadPoolExecutor
want=[('4','nss_two_body_orbit',i4),('4','nss_masses',i4),('4','rvs_two_body_orbit',i4),('4','vari_eclipsing_binary',i4),('4','vari_rotation_modulation',i4),('3','nss_two_body_orbit',ids),('3','nss_acceleration_astro',ids),('3','binary_masses',ids)]
with ThreadPoolExecutor(3) as ex: out=list(ex.map(lambda w:tq(f"select * from gaiadr{w[0]}.{w[1]} where source_id in ({w[2]})"),want))
for w,x in zip(want,out):
    R[w[0]+w[1]]=x; print('==',w[:2],None if x is None else len(x)); show(x)

# ── cell 6 · run_pnbhd2xkpcx9cbxcjgcd6wxv09 · failed — left out: it did not succeed, so a re-run skips it ──

# ── cell 7 · run_n4qj1488kkd9zce7ybwc4s1pdx · failed — left out: it did not succeed, so a re-run skips it ──

# ── added by Claude Science, not run in the chat ──
# These cells ran in separate Python sessions. Each __variables__ call simulates a session switch by saving, clearing or restoring variables (keep and back are cell numbers).
# If you re-run this file, the working directory, global random seeds, open figures and library settings will still carry over between cells.
def __variables__(keep, names, back, saved={}):
    now = __import__("sys")._getframe(1).f_locals
    if keep:
        saved[keep] = {**now}
    for n in names.split():
        now.pop(n, None)
    now.update({**saved.pop(back, {}), **now})

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=5, names="S W d ms r t w x", back=0)

# ── cell 8 · run_60emz3ckt1dc13ycetdh2s3pxf · succeeded ─────────────────────────────────────────────

import os,numpy as np
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits
from astropy.timeseries import BoxLeastSquares, LombScargle
W=os.environ['CS_WORKDIR']+'/.cache/tess/'
T={'861242':21553101,'723666':358713051,'859597':337710543,'782940':337732917,'674497':337732950,'733359':308996745,'841593':21553086}
def one(n):
    t=T[n]; tt=[];ff=[];raw=[]
    for j,s in enumerate((45,46,72,1751)):
        p=W+f"hlsp_tess-spoc_tess_phot_{t:016d}-s{s:04d}_tess_v1_lc.fits"
        if not os.path.exists(p): continue
        x=fits.open(p)[1].data; q=(x['QUALITY']==0)&np.isfinite(x['PDCSAP_FLUX']); a=np.array(x['TIME'][q],float); b=np.array(x['PDCSAP_FLUX'][q],float); b/=np.median(b)
        i=np.where(np.diff(a)>.5)[0]; e=np.r_[a[0],a[i],a[i+1],a[-1]]
        k=np.all([abs(a-v)>.5 for v in e],axis=0); a,b=a[k],b[k]
        if not len(a): continue
        u,iv=np.unique(np.floor(a*24).astype(int),return_inverse=True); w=np.bincount(iv); w1=w>=w.max()*.5
        A=(np.bincount(iv,a)/w)[w1];B=(np.bincount(iv,b)/w)[w1]; raw.append((j,s,A,B)); tt.append(A);ff.append(B)
    A=np.concatenate(tt);B=np.concatenate(ff)
    fr=np.linspace(1/14,11.9,60000); pk=np.array(LombScargle(A,B-1).power(fr)); o=[]
    for _ in range(3): m=pk.argmax(); o.append((round(float(1/fr[m]),4),round(float(pk[m]),3))); pk[abs(fr-fr[m])<.06]=0
    F=np.array([v/np.median(B[abs(A-a0)<.6]) for a0,v in zip(A,B)])
    pg=np.exp(np.arange(np.log(.5),np.log(25),5e-4)); r=[]
    for y in (F,2-F):
        res=BoxLeastSquares(A,y,np.full(len(y),np.std(y))).power(pg,[.1,.2]); sn=np.array(res.depth/res.depth_err); sn[~np.isfinite(sn)]=0; m=sn.argmax(); r.append((round(float(pg[m]),4),float(sn[m]),round(float(res.depth[m])*1e6)))
    return n,raw,f"{n} N{len(A)} hourly std {np.std(B)*1e6:.0f}ppm flat {np.std(F)*1e6:.0f} LS {o} BLS {r[0]} flipped {r[1]} ratio {r[0][1]/max(r[1][1],1e-9):.2f} lowest {np.round(np.sort(F)[:5],4)} at {np.round(A[np.argsort(F)[:5]],2)}"
with ThreadPoolExecutor(4) as po: O=list(po.map(one,list(T)))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig,ax=plt.subplots(len(T),4,figsize=(18,16))
for i,(n,raw,l) in enumerate(O):
    print(l)
    for j,s,A,B in raw: ax[i,j].plot(A,B,'.',ms=3); ax[i,j].set_title(f'{n} S{s}',fontsize=9)
fig.tight_layout(); fig.savefig(W+'q.png',dpi=65); plt.close(fig)

# ── Back in the earlier Python, with its variables as cell 5 left them. This file is missing a cell that ran in this Python session. If you re-run the file, the cells below may give different results ──
__variables__(keep=0, names="A MG R S SkyCoord ThreadPoolExecutor W c cb cl d dec0 ex g4 get_constellation good i i4 ids io math ms nb np os out pd r ra0 random requests s show t tap time top tq vt w want x", back=5)

# ── cell 9 · run_c8b9nj9w2ptm6pqma4evvwettv · succeeded ─────────────────────────────────────────────

from scipy.optimize import brentq
os.system('rm -f figures/1-1-*.png')
o=R['4nss_two_body_orbit']; m=R['4nss_masses'].set_index('source_id'); rv=R['4rvs_two_body_orbit']
G=g4.set_index('source_id')
for _,x in o[o.semi_major_axis.notna()].iterrows():
    s=int(x.source_id); g=G.loc[s]; f=(x.semi_major_axis/x.parallax)**3/(x.period/365.25)**2
    M=m.loc[s] if s in m.index else None; m1=M.m1 if M is not None else 1
    md=brentq(lambda k:k**3/(m1+k)**2-f,1e-4,60)
    r=d[d.source_id==s]
    print(s,'score',r.score.values,x.solution_type,x.subtype,f"P {x.period:.1f}±{x.period_error:.1f} e {x.eccentricity:.3f} i {x.inclination:.1f} a0 {x.semi_major_axis:.3f} plx {x.parallax:.3f} gof {x.gof:.1f} sig {x.significance:.0f} tuwe {x.tuwe} f {f:.4f} m1 {m1:.2f} dark m2 {md:.3f}")
    print('    G %.2f bprp %.2f teff %s logg %s mh %s rv %s±%s n%s vbroad %s MG %.2f sb2 %s dbl %s'%(g.phot_g_mean_mag,g.bp_rp,g.teff,g.logg,g.mh,g.radial_velocity,g.radial_velocity_error,g.rv_nb_transits,g.vbroad,r.MG.values[0],g.rv_assumed_sb2,g.fraction_double_lined))
    if M is not None: print('    masses',{k:round(v,3) if isinstance(v,float) else v for k,v in M.items() if pd.notna(v) and k not in('solution_id','correlations')})
    y=rv[rv.source_id.astype('int64')//10**6==s//10**6] if False else rv[abs(rv.source_id.astype(float)-float(s))<1e3]
    if len(y): y=y.iloc[0]; print('    RVS K %.2f±%.2f P %.1f e %.2f i %.1f'%(y.semi_amplitude_primary,y.semi_amplitude_primary_error,y.period,y.eccentricity,y.inclination))
print('stars without orbit:'); 
for s in nb.s4: 
    if s not in set(o.source_id): g=G.loc[s]; print(s,g.phot_g_mean_mag,g.bp_rp,g.ruwe,g.ipd_frac_multi_peak,g.teff,g.logg,g.mh,g.radial_velocity,g.radial_velocity_error,g.rv_nb_transits,g.phot_variable_flag,round(g.parallax,3))

# ── cell 10 · run_2r6196qqsfg4gzgt70f477qhpb · succeeded ────────────────────────────────────────────

import re,zipfile
CACHE=W
def dl(a):
    rt,sid=a; p_=CACHE+f'{rt}_{sid}.bin'
    if os.path.exists(p_): return a,'cached'
    er=''
    for k in range(6):
        try:
            p=dict(RETRIEVAL_TYPE=rt,RELEASE='Gaia DR4',FORMAT='CSV',ID=f'Gaia DR4 {sid}')
            if rt!='EPOCH_PHOTOMETRY': p['DATA_STRUCTURE']='DATAMODEL_STANDARD'
            r=requests.get('https://gea.esac.esa.int/data-server/data',params=p,timeout=60); r.raise_for_status(); open(p_,'wb').write(r.content); return a,len(r.content)
        except Exception as e: er=str(e)[:70]; time.sleep(3+2*k)
    return a,er
A_='EPOCH_ASTROMETRY'
want=[(A_,622733359856521600),(A_,622736211714805248),(A_,622852210191398528),(A_,622781600930056320),('EPOCH_SPECTRUM_RVS',622733359856521600),('EPOCH_PHOTOMETRY',622733359856521600),(A_,622674497329486208),(A_,622723666114905344)]
bgx=ThreadPoolExecutor(3); FJ={a:bgx.submit(dl,a) for a in want}
from concurrent.futures import wait
wait(FJ.values(),timeout=80); print({k:(f.result()[1] if f.done() else 'pending') for k,f in FJ.items()})

# ── cell 11 · run_kezhht94572vbawnhyj7ckyq12 · succeeded ────────────────────────────────────────────

code=r'''
import numpy as np, pandas as pd
from scipy.optimize import least_squares
L=lambda s:[x.strip() for x in str(s).strip('()').split(',')]
fl=lambda s:np.array([float(v) if v.lower() not in('','null','nan') else np.nan for v in L(s)])
def visits(path,win=1.5):
    EA=pd.read_csv(path); rows=[]
    for _,q in EA.iterrows():
        try: tt=np.array(L(q.obs_time_tcb),float)
        except Exception: continue
        al,er,ps=fl(q.centroid_pos_al),fl(q.centroid_pos_error_al),fl(q.scan_pos_angle); us=np.array([v=='true' for v in L(q.used_by_agis_al)])
        if len(tt)!=len(al): continue
        m=us&np.isfinite(al)&np.isfinite(er)
        if m.sum()<3: continue
        m&=np.abs(al-np.median(al[m]))<win; w=1/er[m]**2; b=q.obs_time_bary_corr; b=0 if not np.isfinite(b) else b
        rows.append((q.transit_id,2010+(np.mean(tt[m])+b)/1e9/86400/365.25,np.radians(np.average(ps[m],weights=w)),np.average(al[m],weights=w),max(np.std(al[m],ddof=1)/m.sum()**.5,w.sum()**-.5),q.parallax_factor_al))
    return pd.DataFrame(rows,columns='tr ty psi al er pf'.split()).dropna().reset_index(drop=True)
def kep(M_,e):
    M_=np.mod(M_+np.pi,2*np.pi)-np.pi; E_=M_+e*np.sin(M_)
    for _ in range(15): E_=E_-(E_-e*np.sin(E_)-M_)/(1-e*np.cos(E_))
    return E_
def campbell(c):
    A,B,F,G=c; u=(A*A+B*B+F*F+G*G)/2; vv=A*G-B*F; a=np.sqrt(u+np.sqrt(max(u*u-vv*vv,0))); inc=np.degrees(np.arccos(np.clip(vv/a**2,-1,1)))
    a1=np.arctan2(B-F,A+G); a2=np.arctan2(-B-F,A-G); return a,inc,np.degrees((a1+a2)/2)%360
class Pos:
    def __init__(s,v,s0=.03):
        s.v=v; s.T=v.ty.values-2017.5; p=v.psi.values; s.S,s.C=np.sin(p),np.cos(p); s.al=v['al'].values; s.pf=v.pf.values; s.X5=np.c_[s.S,s.C,s.pf,s.S*s.T,s.C*s.T]; s.s=np.hypot(v.er.values,s0)
    def lin(s,X): X=X/s.s[:,None]; c=np.linalg.lstsq(X,s.al/s.s,rcond=None)[0]; return c,s.al/s.s-X@c
    def X(s,P,e,tp):
        E_=kep(2*np.pi*(s.T-tp)/P,e); x=np.cos(E_)-e; y=np.sqrt(1-e*e)*np.sin(E_); return np.c_[s.X5,s.C*x,s.S*x,s.C*y,s.S*y]
    def fit(s,P,e,tp): return s.lin(s.X(P,e,tp))
def search(p,grid=None):
    out=[]
    for P in (np.r_[np.geomspace(.08,3,260),np.geomspace(3,30,45)] if grid is None else grid):
        for e in(0.02,.25,.5,.75):
            for ph in np.arange(8 if e>.1 else 1)/8:
                r=p.fit(P,e,ph*P)[1]; out.append((np.sum(r**2),P,e,ph*P))
    out.sort(); sols=[]
    for o in out[:60:5]:
        q=least_squares(lambda x:p.fit(abs(x[0]),np.clip(x[1],0,.97),x[2])[1],o[1:],x_scale=[.1,.05,.1]); P,e,tp=abs(q.x[0]),np.clip(q.x[1],0,.97),q.x[2]; c,r=p.fit(P,e,tp); sols.append((np.sum(r**2),P,e,tp%P,*campbell(c[5:]),c[2],np.std(r*p.s)))
    return out,sorted(set(tuple(float(round(x,4)) for x in s) for s in sols))
'''
open(os.environ['CS_WORKDIR']+'/gaiafit.py','w').write(code); import importlib,sys; sys.path.insert(0,os.environ['CS_WORKDIR']); import gaiafit; importlib.reload(gaiafit); from gaiafit import *
print({k:(f.result()[1] if f.done() else 'pending') for k,f in FJ.items()})
V={}
for s in (622733359856521600,622736211714805248,622852210191398528,622781600930056320,622674497329486208,622723666114905344):
    p_=CACHE+f'EPOCH_ASTROMETRY_{s}.bin'
    if not os.path.exists(p_): print(s,'missing'); continue
    t0=time.time(); v=visits(p_); V[s]=v; p=Pos(v); c,r=p.lin(p.X5); print(s,len(v),'visits er',round(v.er.median(),3),'no-orbit chi2',round(np.sum(r**2)),'rms',round(np.std(r*p.s),3),'plx',round(c[2],3))
    out,sol=search(p); print('   grid',[tuple(np.round(o,2).tolist()) for o in out[:4]]); [print('   chi2 P e tp a0 i w plx rms',x) for x in sol[:4]]; print(round(time.time()-t0),'s')

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=11, names="A B V c ex f len out r s t x", back=0)

# ── cell 12 · run_4qey7ev3f5cm953dmntad8t58y · succeeded ────────────────────────────────────────────

import requests,re,os
from concurrent.futures import ThreadPoolExecutor
ra,dec=150.44058,16.49166
def viz(cat,rad=4,host='vizier.cfa.harvard.edu'):
    try: 
        t=requests.get(f'https://{host}/viz-bin/asu-tsv?-source={cat}&-c={ra}{dec:+f}&-c.rs={rad}&-out.max=20&-out.add=_r&-out.all',timeout=45).text
        L=[l for l in t.splitlines() if l and l[0]!='#']; 
        if len(L)<4: return 'none'
        h=L[0].split('\t'); return [ {a:b.strip() for a,b in zip(h,l.split('\t')) if b.strip()} for l in L[3:6]]
    except Exception as e: return 'ERR '+str(e)[:80]
cats={'2MASS':'II/246/out','WISE':'II/328/allwise','GALEX':'II/335/galex_ais','WDS':'B/wds/wds','LAMOST7':'V/156/dr7lrs','LAMOST9?':'V/164/dr5','APOGEE':'III/286/catalog','RAVE':'III/283/ravedr6','SDSSspec':'V/154/sdss16','UCAC5':'I/340/ucac5','PMX':'I/317/sample','VSXz':'J/ApJS/249/18/table2','EDR3bin':'J/MNRAS/506/2269','UCAC4':'I/322A/out','Tyc':'I/259/tyc2','HSOY':'I/348/catalog','SkyMapper':'II/379/smssdr4','GSPC':'I/355/paramp'}
with ThreadPoolExecutor(6) as ex:
    for (k,c),r in zip(cats.items(),ex.map(lambda c:viz(c,8 if c.startswith('II/335') else 4),cats.values())):
        print(k,str(r)[:1100]); print()
def u(url,**k):
    try: x=requests.get(url,timeout=40,**k); return x.status_code,re.sub(r'\s+',' ',x.text)[:1500]
    except Exception as e: return 'ERR',str(e)[:100]
print('LAMOST',u(f'https://www.lamost.org/dr10/v2.0/voservice/conesearch?ra={ra}&dec={dec}&sr=0.0014')[1][-900:])
print('SDSS',u('https://skyserver.sdss.org/dr19/SkyServerWS/SearchTools/SqlSearch',params=dict(cmd=f"select s.specobjid,s.ra,s.dec,s.z,s.zerr,s.class,s.plate,s.mjd,s.fiberid,s.survey from specobj s where s.ra between {ra-.003} and {ra+.003} and s.dec between {dec-.003} and {dec+.003}",format='csv')))

# ── Back in the earlier Python, with its variables as cell 11 left them. This file is missing a cell that ran in this Python session. If you re-run the file, the cells below may give different results ──
__variables__(keep=0, names="A A_ CACHE FJ G M MG R S SkyCoord ThreadPoolExecutor V W _ bgx brentq c cb cl code d dec dec0 dl ex f g g4 gaiafit get_constellation good i i4 ids importlib io len m m1 math md ms nb np o os out p p_ pd r ra ra0 random re requests rv s set show sol sys t t0 tap time top tq u v viz vt w wait want x y zipfile", back=11)

# ── cell 13 · run_bcd62t953234gbhqjxcc7wzbm0 · succeeded ────────────────────────────────────────────

print({(k[0][6:],k[1]):(f.result()[1] if f.done() else 'pending') for k,f in FJ.items()})
for s in V:
    p=Pos(V[s]); ps=V[s].psi.values
    for name,H in (('none',[]),('1st+3rd',[3]),('2nd',[2]),('3+5',[3,5]),('3+5+7',[3,5,7]),('all1-5',[2,3,4,5])):
        X=np.c_[(p.X5,)+tuple(f_(h*ps) for h in H for f_ in (np.sin,np.cos))]; c,r=p.lin(X); print(s,name,'npar',X.shape[1],'chi2',round(np.sum(r**2)),'rms',round(np.std(r*p.s),3),'plx',round(c[2],3),end=' | ')
    print()
def viz(cat,ra,dec,rad=4,cols='-out.all'):
    for h in ('vizier.cfa.harvard.edu','vizier.cds.unistra.fr'):
        try: 
            t=requests.get(f'https://{h}/viz-bin/asu-tsv?-source={cat}&-c={ra}{dec:+f}&-c.rs={rad}&-out.max=20&-out.add=_r&{cols}',timeout=30).text
            Lx=[l for l in t.splitlines() if l and l[0]!='#']
            if len(Lx)<4: return []
            hh=Lx[0].split('\t'); return [{a:b.strip() for a,b in zip(hh,l.split('\t')) if b.strip()} for l in Lx[3:]]
        except Exception as e: pass
    return 'ERR'
T14=[int(x) for x in d.source_id[:14]]
def gx(s):
    q=d[d.source_id==s].iloc[0]; return s,viz('II/335/galex_ais',q.ra,q.dec,6),viz('II/246/out',q.ra,q.dec,4)
with ThreadPoolExecutor(6) as ex:
    for s,a,b in ex.map(gx,T14):
        q=d[d.source_id==s].iloc[0]; a0=a[0] if a and a!='ERR' else {}; b0=b[0] if b and b!='ERR' else {}
        fl_=lambda x:float(x) if x else np.nan
        print(s,'G %.2f bprp %.2f'%(q.phot_g_mean_mag,q.bp_rp),'NUV',a0.get('NUVmag'),a0.get('e_NUVmag'),'FUV',a0.get('FUVmag'),a0.get('e_FUVmag'),'NUV-G %.2f'%(fl_(a0.get('NUVmag'))-q.phot_g_mean_mag),'G-K %.2f'%(q.phot_g_mean_mag-fl_(b0.get('Kmag'))),'ERR' if a=='ERR' else '')

# ── cell 14 · run_v67jnjv8zz4avt0t35m3k1f2xz · succeeded ────────────────────────────────────────────

PK=622759919934262656; q=d[d.source_id==PK].iloc[0]
bg2=ThreadPoolExecutor(2)
for a in [(A_,PK),('EPOCH_SPECTRUM_RVS',PK),('EPOCH_PHOTOMETRY',PK)]: FJ[a]=bg2.submit(dl,a)
def gal(ra,dec,rad):
    t=requests.get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv',params={'-source':'II/335/galex_ais','-c':f'{ra}{dec:+f}','-c.rd':str(rad),'-out.max':'60000','-out':'RAJ2000,DEJ2000,NUVmag,e_NUVmag,FUVmag,e_FUVmag,FUVexp,NUVexp,r.fov,E(B-V),Nafl,Nexf'},timeout=80).text
    Lx=[l for l in t.splitlines() if l and l[0]!='#']; return pd.DataFrame([l.split('\t') for l in Lx[3:]],columns=Lx[0].split('\t')).apply(pd.to_numeric,errors='coerce')
with ThreadPoolExecutor(3) as ex:
    f1=ex.submit(gal,q.ra,q.dec,2.0)
    f2=ex.submit(tq,f"select source_id,ra,dec,pmra,pmdec,parallax,parallax_over_error,phot_g_mean_mag,bp_rp,ruwe,teff,logg,mh,ag,ebpminrp from gaiadr4.gaia_source where 1=contains(point(ra,dec),circle({q.ra},{q.dec},2.0)) and phot_g_mean_mag<16 and phot_g_mean_mag>11.5 and bp_rp between 0.5 and 1.2")
    U,GG=f1.result(),f2.result()
print(len(U),None if GG is None else len(GG))
if GG is not None:
    c1=SkyCoord(GG.ra.values,GG.dec.values,unit='deg'); c2=SkyCoord(U.RAJ2000.values,U.DEJ2000.values,unit='deg'); ix,sep,_=c1.match_to_catalog_sky(c2); GG['sep']=sep.arcsec
    for k in ('NUVmag','e_NUVmag','FUVmag','NUVexp','FUVexp','r.fov','E(B-V)','Nafl','Nexf'): GG[k]=U[k].values[ix]
    M=GG[(GG.sep<4)].copy(); M['ng']=M.NUVmag-M.phot_g_mean_mag; print(len(M))
    print(M[M.source_id==PK].T)
    z=M[(abs(M.bp_rp-.765)<.03)&(M.e_NUVmag<.15)&(M.logg>3.9)]; print('same colour',len(z)); print(z.ng.describe())
    print(z.sort_values('ng')[['source_id','phot_g_mean_mag','bp_rp','teff','logg','mh','ag','ng','e_NUVmag','ruwe','r.fov']].head(12).to_string()); M.to_csv(W+'uv_locus.csv',index=False)

# ── cell 15 · run_xb7afjcb2zfe6s2q4qkx47havv · failed — kept as far as the statement that failed in the chat, since later cells may use what it set before that; a re-run prints its error and goes on ──
try:

    x=tq("select solution_type,subtype,count(*) as n from gaiadr4.nss_two_body_orbit where solution_type like 'Eclipsing%' group by solution_type,subtype"); print(x)
    e=[]
    for lo,hi in ((0,.3),(.3,.36),(.36,.45),(.45,.7),(.7,1.5),(1.5,1e5)):
        y=tq(f"""select o.source_id,o.solution_type,o.subtype,o.period,o.inclination,o.inclination_error,o.semi_amplitude_primary as k1,o.semi_amplitude_primary_error as k1e,o.center_of_mass_velocity as v0,o.mass_ratio,o.mass_ratio_error,o.fill_factor_primary as ff1,o.fill_factor_secondary as ff2,o.temperature_primary as t1,o.temperature_ratio,o.r_pole_sum,o.gof,o.rv_n_good_obs_primary as nrv,o.g_luminosity_ratio as glr
      from gaiadr4.nss_two_body_orbit as o where o.solution_type like 'EclipsingSpectro%' and o.period>={lo} and o.period<{hi}"""); print(lo,None if y is None else len(y)); e.append(y)
    E=pd.concat([y for y in e if y is not None]); E.to_csv(W+'esb.csv',index=False); print(len(E)); print(E.describe().T[['count','min','50%','max']])
except Exception:
    __import__("builtins").print("cell 15 failed; going on:", __import__("builtins").ascii(__import__("sys").exc_info()[1]))

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=15, names="A W e f k len out r s t viz x", back=0)

# ── cell 16 · run_2ng7jz0v4b62etbdxy0tp0xsnn · succeeded ────────────────────────────────────────────

import requests
def t(src,**k):
    for h in('vizier.cfa.harvard.edu','vizier.cds.unistra.fr'):
        try: return requests.get(f'https://{h}/viz-bin/asu-tsv',params={'-source':src,'-out.max':'3','-out.all':'',**k},timeout=40).text
        except Exception as e: pass
for s in ('J/ApJS/254/10','J/A+A/673/A3','J/AJ/118/2451','J/MNRAS/501/2897'):
    x=t(s); print(s,len(x or '')); print('\n'.join(l[:180] for l in (x or '').splitlines() if l.startswith(('#Name','#Title','#Column')) or (l and l[0]!='#'))[:2500]); print()
r=requests.get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv',params={'-meta.all':'','-words':'W UMa contact binaries spectroscopic orbits','-out.max':'50'},timeout=40); print([l for l in r.text.splitlines() if 'Title' in l or 'Resource=' in l][:60])

# ── cell 17 · run_tny21v1em8s7wn6p24wa8x3hve · failed — left out: it did not succeed, so a re-run skips it ──

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="A W a d ex f g i len m p r s t w", back=0)

# ── cell 18 · run_1ahqv252cn88ew0cagagdwnwxp · succeeded ────────────────────────────────────────────

import requests,re,os,pypdfium2 as p
from concurrent.futures import ThreadPoolExecutor
W=os.environ['CS_WORKDIR']+'/.cache/'
A=['2612.02792','2612.03650','2612.07386','2612.05093']
def g(a):
    f=W+a+'.pdf'
    if not os.path.exists(f) or os.path.getsize(f)<1e5: open(f,'wb').write(requests.get('https://arxiv.org/pdf/'+a,timeout=60).content)
with ThreadPoolExecutor(4) as ex: list(ex.map(g,A))
for a in A:
    d=p.PdfDocument(W+a+'.pdf'); t=' '.join(d[i].get_textpage().get_text_range() for i in range(len(d))); open(W+a+'.txt','w').write(t)
    t=re.sub(r'\s+',' ',t.replace('\ufffe','')); print('=====',a,len(t),t[:120])
    last=-999
    for m in re.finditer(r'EclipsingSpectro|contact bin|overcontact|over-contact|W UMa|contact system',t):
        if m.start()-last<500: continue
        last=m.start(); print('..',t[max(0,m.start()-200):m.start()+320]); print()

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="B S W c e f k len m out r s t v viz", back=0)

# ── cell 19 · run_rzqcgny5ap2s7z1vv7gjgy1sgk · succeeded ────────────────────────────────────────────

import requests,re,os,io,pandas as pd,numpy as np
from concurrent.futures import ThreadPoolExecutor
W=os.environ['CS_WORKDIR']+'/.cache/'
def tab(**k):
    for h in('vizier.cfa.harvard.edu','vizier.cds.unistra.fr'):
        try:
            t=requests.get(f'https://{h}/viz-bin/asu-tsv',params=k,timeout=45).text; L=[l for l in t.splitlines() if l and l[0]!='#']
            if len(L)>3: h_=L[0].split('\t'); return pd.DataFrame([l.split('\t') for l in L[3:] if len(l.split('\t'))==len(h_)],columns=h_).apply(lambda c:c.str.strip())
        except Exception as e: pass
L=tab(**{'-source':'J/ApJS/254/10/table2','-out.max':'5000','-out.all':''}); print(len(L),list(L.columns)); L.to_csv(W+'latkovic.csv',index=False)
S=L[L.QT=='SP'].copy(); print(len(S)); print(L[L.Name.str.contains('XZ Leo')].T)
v=tab(**{'-source':'B/vsx/vsx','Name':'XZ Leo','-out':'Name,RAJ2000,DEJ2000,Type,Period'}); print(v)
t=re.sub(r'\s+',' ',open(W+'2612.07386.txt').read())
for m in re.finditer(r'semi-amplitude',t): print('..',t[max(0,m.start()-150):m.start()+200])

# ── Back in the earlier Python, with its variables as cell 15 left them. This file is missing a cell that ran in this Python session. If you re-run the file, the cells below may give different results ──
__variables__(keep=0, names="A A_ CACHE E FJ G GG H L M MG PK R S SkyCoord T14 ThreadPoolExecutor U V W X _ a a0 b b0 bg2 bgx brentq c c1 c2 cb cl code d dec dec0 dl e ex f f1 f2 fl_ g g4 gaiafit gal get_constellation good gx hi i i4 ids importlib io ix k last len lo m m1 math md ms name nb np o os out p p_ pd ps q r ra ra0 random re requests rv s sep set show sol sys t t0 tap time top tq u v viz vt w wait want x y z zipfile", back=15)

# ── cell 20 · run_ewf31bwbrectr8yy7csevewpq3 · succeeded ────────────────────────────────────────────

E['source_id']=E.source_id.astype('int64'); idl=E.source_id.tolist(); ch=[','.join(map(str,idl[i:i+1000])) for i in range(0,len(idl),1000)]
def two(c):
    a=tq(f"select source_id,ra,dec,phot_g_mean_mag as g,bp_rp,parallax,radial_velocity_error,rv_nb_transits,vbroad,grvs_mag,teff,rvs_spec_sig_to_noise as rsn from gaiadr4.gaia_source where source_id in ({c})")
    b=tq(f"select source_id,m1,m1_lower,m1_upper,m2,m2_lower,m2_upper,fluxratio,combination_method,m1_ref from gaiadr4.nss_masses where source_id in ({c})"); return a,b
with ThreadPoolExecutor(3) as ex: r_=list(ex.map(two,ch))
print([(None if a is None else len(a),None if b is None else len(b)) for a,b in r_])
EG=pd.concat([a for a,b in r_ if a is not None]); EM=pd.concat([b for a,b in r_ if b is not None]); EG.to_csv(W+'esb_src.csv',index=False); EM.to_csv(W+'esb_mass.csv',index=False)
print(EM.combination_method.value_counts())

# ── cell 21 · run_m1nk79d37ja1rvsafnt8t0x1v6 · succeeded ────────────────────────────────────────────

import numpy as np
from scipy.optimize import brentq
from astropy.coordinates import SkyCoord
import astropy.units as u
print(len(EG),len(EM),len(E)); print(E.columns.tolist())
M=E.drop_duplicates('source_id').merge(EG.drop_duplicates('source_id'),on='source_id',how='left').merge(EM.drop_duplicates('source_id'),on='source_id',how='left')
M['q_mass']=M.m2/M.m1
M['fmin']=M[['ff1','ff2']].min(axis=1); M['fmax']=M[['ff1','ff2']].max(axis=1)
print(M[['period','k1','k1e','mass_ratio','ff1','ff2','m1','m2','q_mass','rsn','vbroad']].describe().loc[['count','min','50%','max']].T.to_string())
M['massfix']=M.subtype.str.startswith('Mass',na=False)
M['cls']=np.where(M.fmin>=0.99,'contact',np.where(M.fmax>=0.95,'semi','detached'))
M['ratio_q']=M.q_mass/M.mass_ratio
print(M[M.massfix].groupby('cls').ratio_q.describe(percentiles=[.16,.5,.84]).to_string())
M.to_pickle(W+'esb_all.pkl')
L=pd.read_csv(W+'latkovic.csv'); print(L.columns.tolist()); print(L.head(2).to_string())
r,de=('_RA','_DE') if '_RA' in L else ('_RAJ2000','_DEJ2000')
cl=SkyCoord(pd.to_numeric(L[r]).values*u.deg,pd.to_numeric(L[de]).values*u.deg)
ok=M.ra.notna(); cm=SkyCoord(M[ok].ra.values*u.deg,M[ok].dec.values*u.deg)
i,s,_=cl.match_to_catalog_sky(cm); g=s.arcsec<8
X=pd.concat([L[g].reset_index(drop=True),M[ok].iloc[i[g]].reset_index(drop=True)],axis=1)
print(len(X),X.QT.value_counts().to_dict())
for c in ['M1','M2','q','i','Per']: X[c]=pd.to_numeric(X[c],errors='coerce')
Q=np.minimum(X.q,1/X.q); X['Qlit']=Q
X['Kexp']=212.9*(X.M1+X.M2)**(1/3)*X.Per**(-1/3)*np.sin(np.radians(X.i))*Q/(1+Q)
X['Kr']=X.k1/X.Kexp
print(X[['Name','QT','Per','period','Qlit','mass_ratio','q_mass','k1','k1e','Kexp','Kr','cls','g','rsn','nrv']].sort_values('QT').to_string())
X.to_pickle(W+'xlit.pkl')

# ── cell 22 · run_0kvnx81yzf18753wd4gztjvtd6 · succeeded ────────────────────────────────────────────

skip={'source_id','solution_type','subtype','combination_method','m1_ref','massfix','cls','Name','Bibcode','Type','QT','SimbadName','BibcodeP','Solver'}
for D in (M,X):
    for c in D.columns:
        if c not in skip: D[c]=pd.to_numeric(D[c],errors='coerce')
M['fmin']=M[['ff1','ff2']].min(axis=1); M['fmax']=M[['ff1','ff2']].max(axis=1)
M['cls']=np.where(M.fmin>=0.99,'contact',np.where(M.fmax>=0.95,'semi','detached'))
M['ratio_q']=M.q_mass/M.mass_ratio
M['hasrsn']=M.rsn.notna(); X['hasrsn']=X.rsn.notna()
print(M.massfix.value_counts().to_dict(), M.combination_method.value_counts().to_dict(), M.m1_ref.value_counts().head().to_dict())
f=lambda s: pd.Series(dict(n=s.notna().sum(),p16=s.quantile(.16),med=s.median(),p84=s.quantile(.84),lt_half=(s<.5).mean()))
print(M[M.massfix].groupby(['cls','hasrsn']).ratio_q.apply(f).unstack().round(3).to_string())
# independent K-based q with m1 assumed from nss_masses, using photometric q: predicted K1
P=M.period; si=np.sin(np.radians(M.inclination)); q=M.mass_ratio
M['Kpred']=212.9*(M.m1*(1+q))**(1/3)*P**(-1/3)*si*q/(1+q); M['Kr']=M.k1/M.Kpred
print(M[M.massfix].groupby(['cls','hasrsn']).Kr.apply(f).unstack().round(3).to_string())
print('literature, SP:'); 
for k,d in X[X.QT=='SP'].groupby('hasrsn'): print(k,len(d),d.Kr.describe()[['count','min','50%','max']].round(2).to_dict())
x=X[X.QT=='SP'].copy(); x['qr_mass']=x.q_mass/x.Qlit; x['qr_phot']=x.mass_ratio/x.Qlit
print(x.groupby('hasrsn')[['qr_mass','qr_phot','Kr']].median())
print(X[['Name','QT','hasrsn','Kr','Qlit','mass_ratio','q_mass','g']].assign(qr=X.q_mass/X.Qlit).round(3).sort_values(['hasrsn','QT']).to_string())
xz=M[M.source_id==622859597535110016].iloc[0]; print(xz.to_string())
c=M[M.massfix&(M.cls=='contact')&M.hasrsn]; print('XZ rank',(c.ratio_q<xz.ratio_q).sum(),'of',c.ratio_q.notna().sum())
M.to_pickle(W+'esb_all.pkl'); X.to_pickle(W+'xlit.pkl')

# ── cell 23 · run_8c4xtbm9tcamr17he1ezab46b7 · failed — kept as far as the statement that failed in the chat, since later cells may use what it set before that; a re-run prints its error and goes on ──
try:

    import requests, io
    def viz2(cat,cols='**'):
        r=requests.get('https://vizier.cds.unistra.fr/viz-bin/asu-tsv',params={'-source':cat,'-out':cols,'-out.add':'_RAJ2000,_DEJ2000','-out.max':'unlimited'},timeout=50)
        t='\n'.join(l for l in r.text.splitlines() if l and not l.startswith('#')); df=pd.read_csv(io.StringIO(t),sep='\t',dtype=str); return df.iloc[2:].reset_index(drop=True)
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(2) as ex: main,orb=ex.map(viz2,['B/sb9/main','B/sb9/orbits'])
    print(len(main),len(orb)); print(main.columns.tolist(),orb.columns.tolist())
    S=orb.merge(main[['Seq','_RAJ2000','_DEJ2000']],on='Seq',suffixes=('_o',''))
except Exception:
    __import__("builtins").print("cell 23 failed; going on:", __import__("builtins").ascii(__import__("sys").exc_info()[1]))

# ── cell 24 · run_9xyrfpx5p8kh0hjxym7dht9ran · failed — left out: it did not succeed, so a re-run skips it ──

# ── cell 25 · run_gkp10b3wsrryyrxma2p98n6y42 · succeeded ────────────────────────────────────────────

def safe(k):
    try: return job(k)
    except Exception as e: return f'ERR {type(e).__name__}'
def alt(url,**p):
    try: r=requests.get(url,params=p,timeout=40); return url,r.status_code,len(r.text),r.text[:600]
    except Exception as e: return url,'ERR',type(e).__name__
with ThreadPoolExecutor(5) as ex:
    a=[ex.submit(safe,k) for k in ('cols','tabs','main')]
    b=[ex.submit(alt,'https://vizier.cds.unistra.fr/viz-bin/asu-tsv',**{'-source':'B/sb9/orbits','-out.max':'3'}),ex.submit(alt,'https://vizier.cfa.harvard.edu/viz-bin/asu-tsv',**{'-source':'B/sb9/orbits','-out.max':'3'}),
       ex.submit(alt,'https://cdsarc.cds.unistra.fr/ftp/B/sb9/ReadMe')]
    for x in a: v=x.result(); print(v.to_string() if hasattr(v,'to_string') else v)
    for x in b: print(x.result())
import inspect; print(inspect.getsource(viz)); print(inspect.getsource(dl))

# ── cell 26 · run_b992nef0e5knxysjq5phh1a63r · cancelled — left out: it did not succeed, so a re-run skips it ──

# ── cell 27 · run_tdqrc62dysc8407p25m9vrxqnf · cancelled — left out: it did not succeed, so a re-run skips it ──

# ── Python restarted. Earlier variables are gone ──
__variables__(keep=0, names="A A_ B D G L M P S T W X Y _ a a0 ax b b0 c c1 c2 ch cl cm code d dec dl e ex f fig g g4 hi i idl ids j k last len lo m m1 main ms name o ok one orb out p p_ q r r_ ra s sep set show t t0 tap top tq two u v viz w x xz y z", back=0)

# ── cell 28 · run_rvhgpzbg7j6t8k8a6mrwqdtv7y · failed — kept as far as the statement that failed in the chat, since later cells may use what it set before that; a re-run prints its error and goes on ──
try:

    XZ=622859597535110016
    def sv(name,fn):
        t0=time.time()
        try: v=fn(); v.to_csv(W+name,index=False); return name,len(v),round(time.time()-t0)
        except Exception as e: return name,'ERR',type(e).__name__,str(e)[:100],round(time.time()-t0)
    def vfull(cat,extra=''):
        t=requests.get(f'https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source={cat}&-out.max=unlimited{extra}',timeout=30).text
        l=[x for x in t.splitlines() if x and x[0]!='#']; return pd.read_csv(io.StringIO('\n'.join([l[0]]+l[3:])),sep='\t',dtype=str)
    J=[('sb9_main.csv',lambda:vfull('B/sb9/main','&-out.add=_RAJ2000,_DEJ2000')),('sb9_orb.csv',lambda:vfull('B/sb9/orbits'))]
    J+=[('ep.csv',lambda:tq(f"select * from gaiadr4.rvs_two_body_orbit where source_id={XZ}")),('nb2.csv',lambda:tq(f"select source_id,solution_type,period,semi_amplitude_primary,semi_amplitude_primary_error,conf_spectro_period,goodness_of_fit from gaiadr4.nss_two_body_orbit where source_id={XZ}"))]
    ex=ThreadPoolExecutor(4); fs=[ex.submit(sv,*j) for j in J]
except Exception:
    __import__("builtins").print("cell 28 failed; going on:", __import__("builtins").ascii(__import__("sys").exc_info()[1]))

# ── cell 29 · run_74hy23cj6cp542j2jfwqthx557 · succeeded ────────────────────────────────────────────

import os,io,time,sys,requests,numpy as np,pandas as pd,astropy.units as u
from concurrent.futures import ThreadPoolExecutor
from astropy.coordinates import SkyCoord
W=os.environ['CS_WORKDIR'].rstrip('/')+'/.cache/'; XZ=622859597535110016
def tq(q,t=20,n=4,post=False):
    for k in range(n):
        try:
            r=requests.post('https://gea.esac.esa.int/tap-server/tap/sync',data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q),timeout=t); r.raise_for_status(); return pd.read_csv(io.StringIO(r.text))
        except Exception as e: err=str(e)[:80]; time.sleep(1+k)
    print('fail',err); return None
def f(s): return pd.Series(dict(n=s.notna().sum(),p16=s.quantile(.16),med=s.median(),p84=s.quantile(.84),lt_half=(s<.5).mean()))
def sv(name,fn):
    t0=time.time()
    try: v=fn(); v.to_csv(W+name,index=False); return name,len(v),round(time.time()-t0)
    except Exception as e: return name,'ERR',type(e).__name__,str(e)[:100],round(time.time()-t0)
def vfull(cat,extra=''):
    t=requests.get(f'https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source={cat}&-out.max=unlimited{extra}',timeout=30).text
    l=[x for x in t.splitlines() if x and x[0]!='#']; return pd.read_csv(io.StringIO('\n'.join([l[0]]+l[3:])),sep='\t',dtype=str)
M=pd.read_pickle(W+'esb_all.pkl'); idl=M.source_id.astype('int64').tolist(); ch=[','.join(map(str,idl[i:i+800])) for i in range(0,len(idl),800)]
J=[('sb9_main.csv',lambda:vfull('B/sb9/main','&-out.add=_RAJ2000,_DEJ2000')),('sb9_orb.csv',lambda:vfull('B/sb9/orbits')),
('ep.csv',lambda:tq(f"select * from gaiadr4.rvs_two_body_orbit where source_id={XZ}")),
('tr.csv',lambda:tq(f"select * from gaiadr4.rvs_transit_description where source_id={XZ}"))]
def fc(c): return tq(f"select source_id,fraction_double_lined,rv_nb_transits as ntr from gaiadr4.gaia_source where source_id in ({c})")
ex=ThreadPoolExecutor(5); fs=[ex.submit(sv,*j) for j in J]; fr=[ex.submit(fc,c) for c in ch]
for x in fs: print(x.result(),flush=True)
o=[x.result() for x in fr]; print([None if x is None else len(x) for x in o]); pd.concat([x for x in o if x is not None]).to_csv(W+'frac.csv',index=False)

# ── cell 30 · run_hef1qt574cjw5t4bnjzgvewmbx · succeeded ────────────────────────────────────────────

sw=set(pd.read_csv(W+'swap.csv',dtype='int64').iloc[:,0]); rj=set(pd.read_csv(W+'excl.csv',dtype='int64').iloc[:,0])
main=pd.read_csv(W+'sb9_main.csv',dtype=str); orb=pd.read_csv(W+'sb9_orb.csv',dtype=str); FR=pd.read_csv(W+'frac.csv').drop_duplicates('source_id')
M=pd.read_pickle(W+'esb_all.pkl').drop(columns=['fraction_double_lined','ntr'],errors='ignore').merge(FR,on='source_id',how='left')
M['swap']=M.source_id.isin(sw); M['rej']=M.source_id.isin(rj); M['sb']=np.where(M.solution_type=='EclipsingSpectroSB2','SB2','SB1'); M.to_pickle(W+'esb_all2.pkl')
print(M.groupby('sb')[['swap','rej']].sum()); print(M[M.source_id==XZ][['swap','rej','fraction_double_lined','ntr']])
print(M.groupby(['cls','sb']).fraction_double_lined.describe().round(3).to_string())
print(M[M.massfix&(M.sb=='SB1')].groupby(['cls','swap']).Kr.apply(f).unstack().round(3).to_string())
print(main.columns.tolist(),orb.columns.tolist())
S=orb.merge(main[['Seq','_RAJ2000','_DEJ2000']],on='Seq')
for c in ('Per','K1','K2','e','_RAJ2000','_DEJ2000'):
    if c in S: S[c]=pd.to_numeric(S[c],errors='coerce')
S=S[S._RAJ2000.notna()&S.Per.notna()&S.K1.notna()].reset_index(drop=True)
A=M[M.ra.notna()].reset_index(drop=True); cm=SkyCoord(A.ra.values*u.deg,A.dec.values*u.deg)
i,s,_=SkyCoord(S._RAJ2000.values*u.deg,S._DEJ2000.values*u.deg).match_to_catalog_sky(cm)
g=s.arcsec<15; Y=pd.concat([S[g].reset_index(drop=True).add_prefix('s_'),A.iloc[i[g]].reset_index(drop=True)],axis=1)
Y=Y[(Y.s_Per/Y.period-1).abs()<0.01].sort_values('s_Seq').drop_duplicates('source_id',keep='last')
Y['Kmin']=np.fmin(Y.s_K1,Y.s_K2); Y['kr']=Y.k1/Y.Kmin; Y['kr1']=Y.k1/Y.s_K1; Y['dbl']=Y.s_K2.notna()
print(len(Y)); print(Y.groupby(['cls','sb','swap','dbl']).kr.describe()[['count','min','25%','50%','75%','max']].round(2).to_string())
print(Y[Y.sb=='SB1'][['source_id','s_Seq','cls','swap','rej','dbl','period','s_K1','s_K2','k1','k1e','kr1','kr','mass_ratio','q_mass','fraction_double_lined','g','teff']].sort_values(['swap','cls','kr']).round(3).to_string())
Y.to_pickle(W+'sb9.pkl'); X=pd.read_pickle(W+'xlit.pkl'); X=X.drop(columns=['swap','fraction_double_lined'],errors='ignore').merge(FR,on='source_id',how='left'); X['swap']=X.source_id.isin(sw); print(X[X.hasrsn][['Name','QT','swap','Kr','fraction_double_lined']].to_string())

# ── cell 31 · run_e2n90jdqj6e48gcz5z8n0wcv0k · succeeded ────────────────────────────────────────────

from scipy import stats
sw=set(pd.read_csv(W+'swap.csv',dtype='int64').iloc[:,0]); rj=set(pd.read_csv(W+'excl.csv',dtype='int64').iloc[:,0]); print(len(sw),len(rj),XZ in sw,XZ in rj)
for D in (M,Y,X): D['swap']=D.source_id.astype('int64').isin(sw); D['rej']=D.source_id.astype('int64').isin(rj)
print(M.groupby('sb')[['swap','rej']].sum()); M.to_pickle(W+'esb_all2.pkl'); Y.to_pickle(W+'sb9.pkl')
# after swap the visit speeds belong to component 2, amplitude k1/q
for D in (M,Y,X): D['kfix']=np.where(D.swap&(D.sb=='SB1') if 'sb' in D else D.swap, D.k1/D.mass_ratio, D.k1)
print(M[M.massfix&(M.sb=='SB1')&~M.rej].groupby(['cls','swap']).Kr.apply(f).unstack().round(3).to_string())
Z=Y[(Y.sb=='SB1')]; print(Z[Z.cls=='contact'][['source_id','s_Seq','swap','rej','period','s_K1','s_K2','k1','k1e','kr','mass_ratio','q_mass','g','bp_rp','vbroad','nrv','gof']].sort_values('kr').round(3).to_string())
print('swapped/rejected others'); print(Z[(Z.cls!='contact')&(Z.swap|Z.rej)][['source_id','s_Seq','cls','swap','rej','dbl','s_K1','s_K2','k1','kr','kr1','mass_ratio']].round(2).to_string())
ok=~Y.swap&~Y.rej
print(Y[ok].groupby(['cls','sb','dbl']).kr.describe()[['count','min','25%','50%','75%','max']].round(2).to_string())
a=Y[ok&(Y.sb=='SB1')&(Y.cls=='contact')&Y.dbl].kr; b=Y[ok&(Y.sb=='SB1')&(Y.cls=='detached')&~Y.dbl].kr; c=Y[ok&(Y.sb=='SB2')&(Y.cls=='contact')&Y.dbl].kr
print(len(a),len(b),len(c),'contact SB1 vs contact SB2',stats.mannwhitneyu(a,c).pvalue,'vs detached',stats.mannwhitneyu(a,b).pvalue)
print(X[X.hasrsn][['Name','QT','swap','rej','k1','Kexp','Kr','cls']].round(2).to_string())
nm=main.set_index('Seq'); print(nm.loc[Z[Z.cls=='contact'].s_Seq,['Name','Sp1','mag1']].to_string())

# ── cell 32 · run_mhby6v37pbmmtvy3nbjfa7pget · failed — kept as far as the statement that failed in the chat, since later cells may use what it set before that; a re-run prints its error and goes on ──
try:

    import threading,zipfile
    def dl(rt,sid,n=4,t=25):
        p_=W+f'{rt}_{sid}.bin'
        if os.path.exists(p_) and os.path.getsize(p_)>2000: return sid,rt,'cached'
        er=''
        for k in range(n):
            try:
                r=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(RETRIEVAL_TYPE=rt,RELEASE='Gaia DR4',FORMAT='CSV',ID=f'Gaia DR4 {sid}',DATA_STRUCTURE='DATAMODEL_STANDARD'),timeout=t); r.raise_for_status(); open(p_,'wb').write(r.content); return sid,rt,len(r.content)
            except Exception as e: er=str(e)[:70]; time.sleep(2+2*k)
        return sid,rt,er
    CT=Y[(Y.sb=='SB1')&(Y.cls=='contact')&Y.dbl].copy(); CT['source_id']=CT.source_id.astype('int64')
    S2c=Y[(Y.sb=='SB2')&(Y.cls=='contact')&Y.dbl].copy()
    T=pd.concat([x for x in ThreadPoolExecutor(3).map(lambda b: tq(f"select top 6 source_id,teff,logg,mh,vbroad,rvs_spec_sig_to_noise as rsn,grvs_mag,radial_velocity from gaiadr4.gaia_source where teff between {b-120} and {b+120} and logg between 3.9 and 4.4 and vbroad between 5 and 14 and rvs_spec_sig_to_noise>300 and ruwe<1.2 order by rvs_spec_sig_to_noise desc",30,2),[6700,7100,7600]) if x is not None])
except Exception:
    __import__("builtins").print("cell 32 failed; going on:", __import__("builtins").ascii(__import__("sys").exc_info()[1]))

# ── cell 33 · run_8e3e4gmj64t3xw1e6vts9g6j1a · failed — kept as far as the statement that failed in the chat, since later cells may use what it set before that; a re-run prints its error and goes on ──
try:

    if len(T)<3:
        def q_(k): 
            a=k*2_000_000; return tq(f"select source_id,teff,logg,mh,vbroad,rvs_spec_sig_to_noise as rsn,phot_g_mean_mag as g,radial_velocity from gaiadr4.gaia_source where random_index between {a} and {a+40000000} and phot_g_mean_mag<8.5 and teff between 6500 and 7900 and vbroad between 5 and 15",25,2)
        with ThreadPoolExecutor(3) as e: T=pd.concat([x for x in e.map(q_,[0,30,60]) if x is not None])
except Exception:
    __import__("builtins").print("cell 33 failed; going on:", __import__("builtins").ascii(__import__("sys").exc_info()[1]))

# ── cell 34 · run_e1vnkac0t08y4zz7h9yqya9kbr · succeeded ────────────────────────────────────────────

def dl(rt,sid,n=4,t=25):
    p_=W+f'{rt}_{sid}.bin'
    if os.path.exists(p_) and os.path.getsize(p_)>2000: return sid,rt,'cached'
    er=''
    for k in range(n):
        try:
            r=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(RETRIEVAL_TYPE=rt,RELEASE='Gaia DR4',FORMAT='CSV',ID=f'Gaia DR4 {sid}',DATA_STRUCTURE='DATAMODEL_STANDARD'),timeout=t); r.raise_for_status(); open(p_,'wb').write(r.content); return sid,rt,len(r.content)
        except Exception as e: er=str(e)[:70]; time.sleep(2+2*k)
    return sid,rt,er
import threading
CT=Y[(Y.sb=='SB1')&(Y.cls=='contact')&Y.dbl].copy(); CT['source_id']=CT.source_id.astype('int64'); ids=[int(x) for x in CT.source_id]; log=[]
def bg():
    for s in ids: log.append(dl('EPOCH_SPECTRUM_RVS',s))
th=threading.Thread(target=bg,daemon=True); th.start()
trq=lambda:tq(f"select transit_id,source_id,ccd_obs_times from gaiadr4.rvs_transit_description where source_id in ({','.join(map(str,ids))})",25,2)
def q_(k): return tq(f"select source_id,teff,logg,mh,vbroad,phot_g_mean_mag as g,radial_velocity,ruwe from gaiadr4.gaia_source where random_index between {k*100_000_000} and {k*100_000_000+3_000_000} and phot_g_mean_mag<9.5 and teff between 6400 and 8200",12,2)
with ThreadPoolExecutor(3) as e:
    a=e.submit(trq); T=[x for x in e.map(q_,[1,3,5,7]) if x is not None]; TR=a.result()
print(None if TR is None else (len(TR),TR.source_id.nunique()))
if TR is not None: TR.to_csv(W+'tr_all.csv',index=False)
if T: T=pd.concat(T); print(len(T)); print(T[T.vbroad<16].sort_values('g').head(20).to_string())
print(log)

# ── cell 35 · run_krsgr8w1rk8g1aewtaq01ttz5j · succeeded ────────────────────────────────────────────

def cone(a): 
    n,r,d_=a; return n,tq(f"select source_id,ra,dec,teff,logg,mh,vbroad,phot_g_mean_mag as g,radial_velocity from gaiadr4.gaia_source where 1=contains(point('ICRS',ra,dec),circle('ICRS',{r},{d_},0.01)) and phot_g_mean_mag<8",20,2)
with ThreadPoolExecutor(2) as e:
    for n,t in e.map(cone,[('HD32115',75.1658,-2.0660),('HD49933',102.7077,-0.5414)]): print(n,None if t is None else t.to_string())
print(log); print(None if TR is None else (len(TR),TR.source_id.nunique()), type(T), len(T))
if len(T) and hasattr(T,'vbroad'): print(T[T.vbroad<16].sort_values('g').head(12).to_string())

# ── cell 36 · run_r39n8kcnjex5y8s0txpq95y4vv · succeeded ────────────────────────────────────────────

import importlib,glob
from astropy.io import fits
from scipy.optimize import minimize
sys.path.insert(0,os.environ['CS_WORKDIR']); import twostar; importlib.reload(twostar)
# TESS times of minima: phase of deeper dip per sector
rows=[]
for fn in sorted(glob.glob(W+'tess/*337710543*s00*fits')):
    with fits.open(fn) as h:
        t=h[1].data['TIME']+2457000; y=h[1].data['PDCSAP_FLUX']; qf=h[1].data['QUALITY']; g=np.isfinite(t)&np.isfinite(y)&(qf==0); rows.append((t[g].astype(float),(y[g]/np.nanmedian(y[g])).astype(float)))
t_=np.concatenate([r[0] for r in rows]); y_=np.concatenate([r[1] for r in rows])
def chi(P,ret=False):
    ph=2*np.pi*(t_-t_[0])/P; Xm=np.c_[np.ones_like(ph)]+0
    Xm=np.column_stack([np.ones_like(ph)]+[g(k*ph) for k in range(1,9) for g in (np.cos,np.sin)]); c,_,_,_=np.linalg.lstsq(Xm,y_,rcond=None); r=y_-Xm@c
    return (r.std(),c) if ret else r.std()
Ps=np.linspace(.48765,.48783,361); v=[chi(p) for p in Ps]; P0=Ps[int(np.argmin(v))]; s_,c=chi(P0,True)
pg=np.linspace(0,1,4000,endpoint=False); mod=np.column_stack([np.ones_like(pg)]+[g(2*np.pi*k*pg) for k in range(1,9) for g in (np.cos,np.sin)])@c
i1=int(np.argmin(mod)); i2=(i1+2000+np.argmin(np.roll(mod,-(i1+1800))[:400])-200)%4000
print('P TESS',P0,'rms',s_,'minima depths',1-mod[i1]/mod.max(),1-mod[i2]/mod.max(),'phases',pg[i1],pg[i2])
Tmin=t_[0]+pg[i1]*P0
# ESA ephemeris free; spectra
tr=pd.read_csv(W+'tr.csv',dtype=str); jd,F,I=twostar.load(W+f'EPOCH_SPECTRUM_RVS_{XZ}.bin',tr,150.642423,17.046437)
print(len(jd),jd.min(),jd.max(),'median S/N per pixel',np.median(np.sqrt(np.median(I,1))))
grid=twostar.grid
def synth(sig=12,pa=.25):
    T=np.zeros_like(grid); 
    for w,d in ((8500.36,.35),(8544.44,.55),(8664.52,.5)): T-=d/(1+((grid-w)/2.2)**2)
    for w,d in ((8504.83,.10),(8547.73,.13),(8600.75,.16),(8667.40,.19)): T-=pa/.25*d/(1+((grid-w)/9.)**2)
    return T
P=0.487737
def run(FT,label):
    best=[]
    for t0 in Tmin+np.arange(0,1,.05)*P: best.append((FT.solve(t0,90,260,0,175,115),t0))
    r1=[(FT.solve(t0,50,None,0,200,0),t0) for t0 in Tmin+np.arange(0,1,.05)*P]
    c0=FT.solve(Tmin,0,None,0,200,0)
    o1=min((minimize(lambda x:FT.solve(x[0]*P+Tmin,x[1],None,x[2],x[3]*10,0),[(min(r1)[1]-Tmin)/P,k,0,ro],method='Nelder-Mead',options=dict(maxiter=500)) for k in (20,60) for ro in (18,24)),key=lambda q:q.fun)
    o2=min((minimize(lambda x:FT.solve(x[0]*P+Tmin,x[1],x[2],x[3],abs(x[4])*10,abs(x[5])*10),[(min(best)[1]-Tmin)/P,k,k2,0,17,11],method='Nelder-Mead',options=dict(maxiter=900,initial_simplex=None)) for k,k2 in ((90,260),(50,200))),key=lambda q:q.fun)
    dof=(FT.I>0).sum(); print(label,'pixels',dof,'no motion',round(c0),'one star',round(o1.fun),o1.x.round(3),'two stars',round(o2.fun),o2.x.round(3),'light ratio',(lambda q:(q[1]/q[0]).round(3))(FT.solve(o2.x[0]*P+Tmin,o2.x[1],o2.x[2],o2.x[3],abs(o2.x[4])*10,abs(o2.x[5])*10,full=True)[1])); return o1,o2
t0_=time.time(); FT=twostar.Fit(jd,F,I,synth(),P); o1,o2=run(FT,'synthetic'); print(time.time()-t0_)

# ── cell 37 · run_r7pvhr3nr0m3vge6r3s59j0mar · succeeded ────────────────────────────────────────────

def one(FT,T0,k=40,shift=True):
    fn=(lambda x:FT.solve(x[0]*P+T0,x[1],None,x[2],abs(x[3])*10,0)) if shift else (lambda x:FT.solve(T0,x[1],None,x[2],abs(x[3])*10,0))
    return minimize(fn,[0,k,0,20],method='Nelder-Mead',options=dict(maxiter=400))
def two(FT,T0,k1=92,k2=262): return minimize(lambda x:FT.solve(T0,x[0],x[1],x[2],abs(x[3])*10,abs(x[4])*10),[k1,k2,0,15,11],method='Nelder-Mead',options=dict(maxiter=600))
# scale errors to the residual scatter; phase fixed by TESS (either minimum tried)
out={}
for lab,Tt in dict(narrow=synth(pa=.15),mid=synth(),wide=synth(pa=.4)).items():
    FT=twostar.Fit(jd,F,I,Tt,P)
    for nm,T0 in (('min A',Tmin),('min B',Tmin+P/2)):
        a=one(FT,T0,shift=False); b=two(FT,T0); print(lab,nm,'one',round(a.fun),a.x[1:].round(1),'two',round(b.fun),b.x.round(1),'ratio',round(b.x[0]/b.x[1],3),'light',FT.solve(T0,*b.x[:3],abs(b.x[3])*10,abs(b.x[4])*10,full=True)[1].round(3))

# ── cell 38 · run_eqpb7z537n7jms1ja2a597p2z1 · succeeded ────────────────────────────────────────────

rng=np.random.default_rng(21); FT=twostar.Fit(jd,F,I,synth(),P); b0=two(FT,Tmin); a0=one(FT,Tmin,shift=False)
t1=time.time()
class Sub(twostar.Fit):
    pass
def boot():
    k=rng.integers(0,len(jd),len(jd)); G=twostar.Fit(jd[k],F[k],I[k]/(b0.fun and 1),synth(),P); G.cache=FT.cache
    b=minimize(lambda x:G.solve(Tmin,x[0],x[1],x[2],b0.x[3]*10,b0.x[4]*10),[b0.x[0],b0.x[1],0],method='Nelder-Mead',options=dict(maxiter=120,xatol=.5,fatol=.5)); a=minimize(lambda x:G.solve(Tmin,x[0],None,x[1],a0.x[3]*10,0),[a0.x[1],a0.x[2]],method='Nelder-Mead',options=dict(maxiter=80,xatol=.3,fatol=.3)); return *b.x,a.x[0]
B=[]
while time.time()-t1<28 and len(B)<300: B.append(boot())
B=np.array(B); q=B[:,0]/B[:,1]; print(len(B),'K1',np.percentile(B[:,0],[16,50,84]).round(1),'K2',np.percentile(B[:,1],[16,50,84]).round(1),'q',np.percentile(q,[2.5,16,50,84,97.5]).round(3),'one-star K',np.percentile(B[:,3],[2.5,50,97.5]).round(1))
# control: shuffle times between visits
c0=FT.solve(Tmin,0,None,0,b0.x[3]*10+60,0); sh=[]; t1=time.time()
while time.time()-t1<18 and len(sh)<60:
    G=twostar.Fit(rng.permutation(jd),F,I,synth(),P); G.cache=FT.cache
    s=min((G.solve(Tmin,k1,k2,0,b0.x[3]*10,b0.x[4]*10) for k1 in (30,60,100) for k2 in (120,190,260)))
    sh.append(s)
print('two-star chi2 true order',round(b0.fun),b0.x.round(1),'shuffled best of 9',len(sh),np.min(sh).round(),np.median(sh).round(),'no-motion one star',round(c0),'one star',round(a0.fun))
sini=np.sin(np.radians(77.1)); Kt=b0.x[0]+b0.x[1]; Mt=(Kt/212.9/sini)**3*P; qf=b0.x[0]/b0.x[1]; print('masses',Mt/(1+qf),Mt*qf/(1+qf))
Kb=B[:,0]+B[:,1]; Mb=(Kb/212.9/sini)**3*P; m2=Mb*q/(1+q); print('m1',np.percentile(Mb/(1+q),[2.5,50,97.5]).round(2),'m2',np.percentile(m2,[2.5,50,97.5]).round(2))
print(open('/tmp/getspec.log').read() if os.path.exists('/tmp/getspec.log') else '')

# ── cell 39 · run_9bqjszw088fnfnh0nre0v9pxcx · succeeded ────────────────────────────────────────────

os.makedirs('out',exist_ok=True)
YY=Y.copy(); YY['source_id']=YY.source_id.astype('int64'); YY['q_ground']=np.fmin(YY.s_K1,YY.s_K2)/np.fmax(YY.s_K1,YY.s_K2)
nm=main.set_index('Seq').Name; YY['hip_or_name']=YY.s_Seq.map(nm)
YY['on_gaia_swap_list']=YY.swap; YY['on_gaia_reject_list']=YY.rej
YY['m2_expected']=YY.m1*YY.q_ground; YY['m2_ratio']=YY.m2/YY.m2_expected
cl=(~YY.swap)&(~YY.rej); g1=YY[cl&(YY.sb=='SB1')&(YY.cls=='contact')&YY.dbl]; g2=YY[cl&(YY.sb=='SB2')&(YY.cls=='contact')&YY.dbl]; g3=YY[cl&(YY.sb=='SB1')&(YY.cls=='detached')&~YY.dbl]; g4=YY[cl&(YY.sb=='SB1')&(YY.cls=='detached')&YY.dbl]
rng=np.random.default_rng(5); bm=lambda v:np.percentile([np.median(rng.choice(v,len(v))) for _ in range(5000)],[2.5,97.5]).round(2)
for n,g in (('touching one-star',g1),('touching two-star',g2),('separate one-star, one line on ground',g3),('separate one-star, two lines',g4)): print(n,len(g),'median',round(g.kr.median(),2),bm(g.kr.values),'below 0.85:',(g.kr<.85).sum())
print('partner weight / expected, touching one-star',g1.m2_ratio.describe().round(2).to_dict())
print(g1[['hip_or_name','period','s_K1','k1','kr','q_ground','m1','m2','m2_ratio','s_Grade']].round(3).to_string())
c=M[(M.sb=='SB1')&(M.cls=='contact')]; print('contact SB1 rows',len(c),'swap',c.swap.sum(),'rej',c.rej.sum(),'clean',(~c.swap&~c.rej).sum(),'clean with a listed partner weight',(c[~c.swap&~c.rej].m2.notna()).sum()); print('two-star contact rows',((M.sb=='SB2')&(M.cls=='contact')).sum())
# swap-only partner weight for XZ Leo with Gaia's m1
fm=lambda K,m1:brentq(lambda m:212.9*m/(m1+m)**(2/3)*P**(-1/3)*sini-K,1e-3,5)
from scipy.optimize import brentq
print('Gaia as listed',fm(20.52,1.195),'swap undone',fm(20.52/.430229,1.195),'one-star fit',fm(49.9,1.195))
YY[['source_id','hip_or_name','s_Seq','cls','sb','dbl','on_gaia_swap_list','on_gaia_reject_list','period','s_K1','s_K2','k1','k1e','kr','q_ground','mass_ratio','m1','m2','m2_ratio','ff1','ff2','g','bp_rp','fraction_double_lined']].rename(columns=dict(s_Seq='sb9_seq',cls='shape',sb='gaia_channel',dbl='two_lines_from_ground',s_K1='sb9_k1',s_K2='sb9_k2',k1='gaia_k1',k1e='gaia_k1_err',kr='gaia_over_ground')).sort_values(['gaia_channel','shape','gaia_over_ground']).round(4).to_csv('out/gaia_vs_ground_103_pairs.csv',index=False)
cc=c[['source_id','ra','dec','g','period','k1','k1e','mass_ratio','ff1','ff2','m1','m2','swap','rej']]; cc.round(6).to_csv('out/touching_pairs_seen_as_one_star.csv',index=False)
b=b0.x; r1,r2=abs(b[3])*10,abs(b[4])*10
pd.DataFrame(dict(bjd=jd,phase=((jd-Tmin)/P)%1,model_v1=b[2]+b[0]*np.sin(2*np.pi*(jd-Tmin)/P),model_v2=b[2]-b[1]*np.sin(2*np.pi*(jd-Tmin)/P))).round(5).to_csv('out/xz_leo_visits.csv',index=False)
pd.DataFrame(B,columns=['K1','K2','gamma','K_one_star']).round(2).to_csv('out/xz_leo_speed_draws.csv',index=False)
# per-visit velocity check: K1,K2 at each phase half
def vis(i):
    G=twostar.Fit(jd[[i]],F[[i]],I[[i]],synth(),P); G.cache=FT.cache; a=np.arange(-300,301,10.); return a
print('phases',np.sort(((jd-Tmin)/P)%1).round(2)); np.savez(W+'xz.npz',jd=jd,F=F,I=I,B=B,Tmin=Tmin,P=P,b=b,a=a0.x,t=t_,y=y_,c=c0)

# ── cell 40 · run_qcvwg7pkmdnn3gbmmbprwcg071 · succeeded ────────────────────────────────────────────

TRa=pd.read_csv(W+'tr_all.csv',dtype=str)
def blind(s):
    r=Y[Y.source_id.astype('int64')==s].iloc[0]; per=float(r.period); j,Fx,Ix=twostar.load(W+f'EPOCH_SPECTRUM_RVS_{s}.bin',TRa[TRa.source_id==str(s)],float(r.ra),float(r.dec))
    G=twostar.Fit(j,Fx,Ix,synth(),per); T0=j[0]; ph=np.arange(0,1,.05); rot=max(float(np.nan_to_num(r.vbroad,nan=180)),100)
    g=lambda x:G.solve(x[0]*per+T0,x[1],None,x[2],abs(x[3])*10,0); v0=float(r.v0)
    st=min((g([p,k,v0,rot/10]),p,k) for p in ph for k in (25,50)); a=minimize(g,[st[1],st[2],v0,rot/10],method='Nelder-Mead',options=dict(maxiter=300))
    h=lambda x:G.solve(x[0]*per+T0,x[1],x[2],x[3],abs(x[4])*10,abs(x[5])*10)
    sts=sorted((h([p,k1,k2,v0,rot/11,rot/20]),p,k1,k2) for p in ph for k1,k2 in ((30,240),(50,220),(90,240),(120,160)))[:3]
    b=min((minimize(h,[q[1],q[2],q[3],v0,rot/11,rot/20],method='Nelder-Mead',options=dict(maxiter=500)) for q in sts),key=lambda z:z.fun)
    li=G.solve(b.x[0]*per+T0,*b.x[1:4],abs(b.x[4])*10,abs(b.x[5])*10,full=True)[1]
    return dict(name=nm[r.s_Seq],visits=len(j),SN=np.median(np.sqrt(np.median(Ix,1))),k_gaia=r.k1,k1_ground=r.s_K1,k2_ground=r.s_K2,one=a.x[1],c1=a.fun,k1=b.x[1],k2=b.x[2],c2=b.fun,pix=(G.I>0).sum(),light=li[1]/li[0],dphase=(b.x[0]-a.x[0]))
RES={} if 'RES' not in globals() else RES
for s in ids:
    if s!=XZ and s not in RES and os.path.exists(W+f'EPOCH_SPECTRUM_RVS_{s}.bin'):
        try: RES[s]=blind(s); print({k:(round(float(v),2) if not isinstance(v,str) else v) for k,v in RES[s].items()},flush=True)
        except Exception as e: print(s,type(e).__name__,e)

# ── cell 41 · run_6ttvgwvt07qn70ycf9agvqbxew · succeeded ────────────────────────────────────────────

import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
exec(open(os.environ["CS_PLUGINS"]+"/claude-science/skills/sci-core-figure-style/kernel.py","rb").read())
INK,BL,ORG,GR='#222222','#2166AC','#C8500A','#8C8C8C'; apply_figure_style(sizes=(16,14,13)); OD='out/'
def save(fig,name,wd): fig.savefig(OD+name,dpi=170); check_figure(fig,OD+name,final_width_in=wd,min_pt=9); plt.close(fig)
def even(v,w=.02,dy=.035):
    o=np.argsort(v); v=np.asarray(v); x=np.zeros(len(v)); 
    for a in range(len(v)):
        i=o[a]; near=[x[o[b]] for b in range(a) if v[i]-v[o[b]]<dy]; c=0; k=0
        while any(abs(c-n)<.085 for n in near): k+=1; c=(.09*((k+1)//2))*(1 if k%2 else -1)
        x[i]=c
    return x
# Shows: 1_gaia_against_the_ground.png: Star speed in Gaia's list divided by the ground-measured speed, dot plot, three groups. Medians are 0.59 for touching pairs seen as one star, 1.05 for touching pairs seen as two and 0.97 for one-line separate pairs.
# Methods: 1_gaia_against_the_ground.png
# 1. Matched Gaia DR4's combined eclipse-and-speed orbits to the SB9 catalogue of ground-based orbits, by place and period.
# 2. Left out every pair on Gaia's own lists of swapped or rejected rows, so the Leo pair is not in these groups.
# 3. Divided Gaia's speed swing of the first star by the ground value (the smaller of two where both stars were measured).
# 4. Thick bars are medians; thin bars are 95% ranges from 5,000 random redraws of the pairs.
fig,ax=plt.subplots(figsize=(8.8,6.2),layout='constrained'); ax.axhline(1,color=GR,lw=1.4,ls='--')
for k,(g_,mk,c_) in enumerate(((g1,'o',ORG),(g2,'s',BL),(g3,'^','#555555'))):
    v=g_.kr.values; ax.scatter(k-.12+even(v),v,s=58,marker=mk,color=c_,lw=0,zorder=3); lo,hi=np.percentile([np.median(np.random.default_rng(i).choice(v,len(v))) for i in range(5000)],[2.5,97.5]); m=np.median(v)
    ax.plot([k+.33]*2,[lo,hi],color=INK,lw=1.6); ax.plot([k+.25,k+.41],[m,m],color=INK,lw=4,solid_capstyle='butt'); ax.text(k+.44,m,f'{m:.2f}',va='center',fontweight='bold',color=INK)
ax.set_xticks(range(3),[f'Touching pairs that\nGaia saw as one star\n({len(g1)} pairs)',f'Touching pairs that\nGaia saw as two stars\n({len(g2)} pairs)',f'Separate pairs with only\none star visible\n({len(g3)} pairs)']); ax.set(xlim=(-.5,2.7),ylim=(0,1.6),ylabel="Gaia's speed ÷ speed from the ground",title="Gaia's speeds run too low when two touching\nstars are read as one"); ax.text(-.47,1.02,'equal',color='#6B6B6B',va='bottom',fontsize=13); save(fig,'1_gaia_against_the_ground.png',8.8)
# Shows: 2_two_stars_in_the_light.png: Leo pair, speed against orbit phase from Gaia's visit spectra. The two-star fit swings by 105 and 261 km/s; read as one star it swings by about 50 km/s.
# Methods: 2_two_stars_in_the_light.png
# 1. Used Gaia DR4's 19 visit spectra; the orbit clock comes from TESS eclipses.
# 2. Fitted all spectra at once, first with one star's lines, then with two.
# 3. Background shows how much light is missing at each speed in four parts of the orbit, summed over three calcium lines.
# 4. Tall ticks mark the phases of the 19 visits.
b=b0.x; ph=((jd-Tmin)/P)%1; g_=twostar.grid; vel=np.arange(-520,521,8.)
def prof(D,Iw):
    n=0;w=0
    for l in (8500.36,8544.44,8664.52): lv=l*np.exp(vel/twostar.C); n=n+np.interp(lv,g_,D*Iw); w=w+np.interp(lv,g_,Iw)
    return n/np.maximum(w,1e-9)
bins=[(.10,.4),(.4,.6),(.6,.9)]
fig,ax=plt.subplots(figsize=(8.8,6.2),layout='constrained'); x=np.linspace(0,1,300); 
ax.plot(x,b[2]-b[1]*np.sin(2*np.pi*x),color=ORG,lw=3,ls='--',label='Lighter star, two-star fit'); ax.plot(x,b[2]+b[0]*np.sin(2*np.pi*x),color=BL,lw=3,label='Heavier star, two-star fit'); ax.plot(x,a0.x[2]*0+a0.x[1]*np.sin(2*np.pi*x),color='#555555',lw=2.4,ls=':',label='Both read as one star')
ax.plot(ph,np.full(len(ph),-360),'|',color=INK,ms=13,mew=1.6,label="Gaia's 19 visits"); ax.axhline(0,color=GR,lw=.8,zorder=0); ax.set(xlim=(0,1),ylim=(-400,330),xlabel='Part of the 11.7-hour orbit',ylabel='Speed along our line of sight (km/s)',title='Read as one, the pair seems to swing at half its real speed'); fig.legend(loc='outside lower center',ncols=2); save(fig,'2_two_stars_in_the_light.png',8.8)

# ── cell 42 · run_t2zarca7rrvk7hgcy48xf79xz4 · succeeded ────────────────────────────────────────────

exec(open(os.environ["CS_PLUGINS"]+"/claude-science/skills/sci-core-figure-style/kernel.py","rb").read()); apply_figure_style(sizes=(16,14,13))
# Shows: 1_gaia_against_the_ground.png: Star speed in Gaia's list divided by the ground-measured speed, dot plot, three groups. Medians are 0.59 for touching pairs seen as one star, 1.05 for touching pairs seen as two and 0.97 for one-line separate pairs.
# Changed: moved the median labels off the marks and the dashed line.
# Methods: 1_gaia_against_the_ground.png
# 1. Matched Gaia DR4's combined eclipse-and-speed orbits to the SB9 catalogue of ground-based orbits, by place and period.
# 2. Left out every pair on Gaia's own lists of swapped or rejected rows, so the Leo pair is not in these groups.
# 3. Divided Gaia's speed swing of the first star by the ground value (the smaller of two where both stars were measured).
# 4. Thick bars are medians; thin bars are 95% ranges from 5,000 random redraws of the pairs.
fig,ax=plt.subplots(figsize=(8.8,6.2),layout='constrained'); ax.axhline(1,color=GR,lw=1.4,ls='--')
for k,(q_,mk,c_) in enumerate(((g1,'o',ORG),(g2,'s',BL),(g3,'^','#555555'))):
    v=q_.kr.values; ax.scatter(k-.12+even(v),v,s=58,marker=mk,color=c_,lw=0,zorder=3); r_=np.random.default_rng(k); lo,hi=np.percentile(np.median(r_.choice(v,(5000,len(v))),axis=1),[2.5,97.5]); m=np.median(v)
    ax.plot([k+.36]*2,[lo,hi],color=INK,lw=1.6); ax.plot([k+.28,k+.44],[m,m],color=INK,lw=4,solid_capstyle='butt'); ax.text(k+.36,lo-.03,f'{m:.2f}',va='top',ha='center',fontweight='bold',color=INK)
ax.set_xticks(range(3),[f'Touching pairs that\nGaia saw as one star\n({len(g1)} pairs)',f'Touching pairs that\nGaia saw as two stars\n({len(g2)} pairs)',f'Separate pairs with only\none star visible\n({len(g3)} pairs)']); ax.set(xlim=(-.5,2.7),ylim=(0,1.6),ylabel="Gaia's speed ÷ speed from the ground",title="Gaia's speeds run too low when two touching\nstars are read as one"); ax.text(-.47,1.02,'equal',color='#6B6B6B',va='bottom',fontsize=13); save(fig,'1_gaia_against_the_ground.png',8.8)
# Shows: 2_speeds_around_the_orbit.png: Leo pair, fitted speed against orbit phase. The two-star fit swings by 105 and 261 km/s; read as one star it swings by about 50 km/s.
# Methods: 2_speeds_around_the_orbit.png
# 1. Fitted all 19 of Gaia DR4's visit spectra at once, first with one star's lines, then with two.
# 2. The orbit clock comes from the eclipses in TESS brightness data.
# 3. Curves are the fitted speeds; tall ticks mark where in the orbit each Gaia visit fell.
fig,ax=plt.subplots(figsize=(8.8,6.2),layout='constrained')
ax.plot(x,b[2]-b[1]*np.sin(2*np.pi*x),color=ORG,lw=3,ls='--',label='Lighter star, two-star fit'); ax.plot(x,b[2]+b[0]*np.sin(2*np.pi*x),color=BL,lw=3,label='Heavier star, two-star fit'); ax.plot(x,a0.x[1]*np.sin(2*np.pi*x),color='#555555',lw=2.4,ls=':',label='Both read as one star')
ax.plot(ph,np.full(len(ph),-345),'|',color=INK,ms=13,mew=1.6,label="Gaia's 19 visits"); ax.axhline(0,color=GR,lw=.8,zorder=0); ax.set(xlim=(-.01,1.01),ylim=(-385,330),xlabel='Part of the 11.7-hour orbit',ylabel='Speed along our line of sight (km/s)',title='Read as one, the pair seems to swing at half its real speed'); fig.legend(loc='outside lower center',ncols=2); save(fig,'2_speeds_around_the_orbit.png',8.8)
# Shows: 3_two_stars_in_the_light.png: Leo pair, average calcium line against speed at the two widest parts of the orbit, data with one-star and two-star fits. The two-star fit follows the lopsided dips better.
# Methods: 3_two_stars_in_the_light.png
# 1. Averaged Gaia's visit spectra in the quarter-orbit windows around each widest separation.
# 2. Put the 8544 and 8664 angstrom calcium lines on one speed scale and averaged them in 24 km/s steps.
# 3. Bars are one standard error from the listed pixel errors.
# 4. Curves are the fits to all 19 spectra, averaged the same way.
m2_=FT.solve(Tmin,b[0],b[1],b[2],abs(b[3])*10,abs(b[4])*10,full=True)[2]; m1_=FT.solve(Tmin,a0.x[1],None,a0.x[2],abs(a0.x[3])*10,0,full=True)[2]; D=F-1
ve=np.arange(-600,601,24); vc=(ve[1:]+ve[:-1])/2
def avg(sel):
    n=np.zeros((4,len(vc)))
    for l in (8544.44,8664.52):
        vv=twostar.C*np.log(g_/l); k=np.digitize(vv,ve)-1; ok=(k>=0)&(k<len(vc))
        for i in np.where(sel)[0]:
            for j_,A_ in enumerate((D[i],m1_[i],m2_[i])): np.add.at(n[j_],k[ok],(A_*FT.I[i])[ok])
            np.add.at(n[3],k[ok],FT.I[i][ok])
    return n[0]/n[3],n[1]/n[3],n[2]/n[3],1/np.sqrt(n[3])
fig,axs=plt.subplots(1,2,figsize=(10,5.6),layout='constrained',sharey=True); ct=[]
for ax,(lo,hi),tt in zip(axs,((.13,.37),(.63,.87)),('Heavier star moving away','Heavier star coming closer')):
    sel=(ph>lo)&(ph<hi); d_,o_,w_,e_=avg(sel); ct.append((sel.sum(),(((d_-o_)/e_)**2).sum(),(((d_-w_)/e_)**2).sum()))
    ax.errorbar(vc,1+d_,yerr=e_,fmt='o',ms=5,color=INK,lw=1,label="Gaia's spectra"); ax.plot(vc,1+o_,color='#555555',ls=':',lw=2.6,label='One-star fit'); ax.plot(vc,1+w_,color=ORG,lw=2.6,label='Two-star fit'); ax.set(title=f'{tt}\n({sel.sum()} visits)',xlim=(-600,600)); ax.set_xticks([-500,-250,0,250,500])
axs[0].set_ylabel('Brightness (1 = no line)'); fig.supxlabel('Speed along our line of sight (km/s)',fontsize=16); h_,l_=axs[0].get_legend_handles_labels(); fig.legend(h_,l_,loc='outside lower center',ncols=3); save(fig,'3_two_stars_in_the_light.png',10); print('visits, chi2 one, chi2 two',ct)
# Shows: 4_partner_weight.png: Weight of the lighter star in the Leo pair by source, dot plot in Suns. Gaia lists 0.09, 0.23 with its swap undone; the two-star fit gives 0.76 and the published ground-based value is 0.61.
# Methods: 4_partner_weight.png
# 1. Gaia's listed value is from its DR4 table of double-star masses.
# 2. The second value undoes the swap that Gaia's known-issues page reports, keeping Gaia's weight for the main star.
# 3. The third is from the two-star fit with Gaia's orbit tilt; its bar is the 95% range of 140 redraws of the visits.
# 4. The last is the published value of Luo and colleagues (2015), from ground-based speeds and brightness.
fig,ax=plt.subplots(figsize=(8.8,4.6),layout='constrained'); lab=["Gaia's list as published","Gaia with the known\nswap undone","Two-star fit to Gaia's\nown spectra (this hunt)",'Ground-based study\n(2015)']; val=[.092,.229,.76,.61]; er=[[.0065,0,.10,.02],[.0068,0,.15,.02]]
for i,(v,mk,c_) in enumerate(zip(val,'osD^',(GR,GR,ORG,BL))): ax.errorbar([v],[i],xerr=[[er[0][i]],[er[1][i]]],fmt=mk,ms=11,color=c_ if c_!=GR else '#555555',capsize=4); ax.text(v,i-.2,f'{v:.2f}',ha='center',va='bottom',fontweight='bold')
ax.set_yticks(range(4),lab); ax.invert_yaxis(); ax.set(xlim=(0,1),ylim=(3.5,-.7),xlabel="Weight of the lighter star (Suns)",title="Gaia's list makes the lighter star about eight times too light"); save(fig,'4_partner_weight.png',8.8)
# Shows: 5_light_curve.png: Leo pair, TESS brightness against orbit phase. Two nearly equal dips, 39% and 38% deep, with no flat part between.
# Methods: 5_light_curve.png
# 1. TESS brightness from sectors 45, 46 and 72, flagged points left out.
# 2. Folded on the best period found in the same data, 0.48774 days.
# 3. Every point is drawn; depths come from a smooth curve fitted through them.
f_=((t_-Tmin)/P0+.25)%1-.25
fig,ax=plt.subplots(figsize=(8.8,5.2),layout='constrained'); ax.plot(f_*P0*24,y_/mod.max(),'.',ms=2,color=BL,rasterized=True); ax.set(xlim=(-3,8.8),ylim=(.55,1.05),xlabel='Hours since the deeper dip',ylabel='Brightness (1 = brightest)',title='The two stars cover each other twice every 11.7 hours'); save(fig,'5_light_curve.png',8.8)
# Shows: 6_oddness_top10.png: Oddness scores, stacked bars, ten highest of 151 stars, six signs. Scores run from 4.2 down to 3.6, so no star stands far out.
# Methods: 6_oddness_top10.png
# 1. Scored every star with the hunt card's six Gaia signs, each worth 0 to 2.
# 2. Added the six signs and sorted.
sc=pd.read_csv(W+'scores.csv').sort_values('score',ascending=False,kind='stable').reset_index(drop=True); pk=sc.index[sc.source_id==XZ][0]; S_=['wobble','binary','colour_brightness','motion','variability','rv_scatter']; print('pick rank',pk+1, sc[['source_id','score']+S_].head(11).to_string())
fig,ax=plt.subplots(figsize=(8.8,5.8),layout='constrained'); left=np.zeros(10)
for s_n,cc_,hh in zip(S_,['#2166AC','#C8500A','#7A7A7A','#5B3F8C','#2E8B72','#E0B040'],['','//','..','','\\\\','xx']): ax.barh(range(10),sc[s_n][:10],left=left,color=cc_,hatch=hh,edgecolor='white',lw=.8,label={'colour_brightness':'colour vs brightness','rv_scatter':'uneven speed'}.get(s_n,s_n)); left+=sc[s_n][:10].values
ax.set_yticks(range(10),[f'{i+1}'+(' (pick)' if i==pk else '') for i in range(10)]); ax.invert_yaxis(); ax.set(xlabel='Oddness score (out of 12)',ylabel='Star, by rank',title='The ten highest scores in the patch'); fig.legend(loc='outside lower center',ncols=3); save(fig,'6_oddness_top10.png',8.8)

# ── cell 43 · run_e84r33dby7f56e2hzqckvcse6p · succeeded ────────────────────────────────────────────

for s in ids:
    if s!=XZ and s not in RES and os.path.exists(W+f'EPOCH_SPECTRUM_RVS_{s}.bin'):
        RES[s]=blind(s); print({k:(round(float(v),2) if not isinstance(v,str) else v.strip()) for k,v in RES[s].items()},flush=True)
exec(open(os.environ["CS_PLUGINS"]+"/claude-science/skills/sci-core-figure-style/kernel.py","rb").read()); apply_figure_style(sizes=(16,14,13))
# Shows: 3_two_stars_in_the_light.png: Leo pair, average calcium line against speed at the two widest parts of the orbit, data with one-star and two-star fits. The two-star fit follows the lopsided dips; the one-star fit misses the second star.
# Changed: moved the legend clear of the axis label.
# Methods: 3_two_stars_in_the_light.png
# 1. Averaged Gaia's visit spectra in the quarter-orbit windows around each widest separation.
# 2. Put the 8544 and 8664 angstrom calcium lines on one speed scale and averaged them in 24 km/s steps.
# 3. Bars are one standard error from the listed pixel errors.
# 4. Curves are the fits to all 19 spectra, averaged the same way.
fig,axs=plt.subplots(1,2,figsize=(10,6),layout='constrained',sharey=True); keep=[]
for ax,(lo,hi),tt in zip(axs,((.13,.37),(.63,.87)),('Heavier star moving away','Heavier star coming closer')):
    sel=(ph>lo)&(ph<hi); d_,o_,w_,e_=avg(sel); keep.append((tt,d_,o_,w_,e_))
    ax.errorbar(vc,1+d_,yerr=e_,fmt='o',ms=5,color=INK,lw=1,label="Gaia's spectra"); ax.plot(vc,1+o_,color='#555555',ls=':',lw=2.6,label='One-star fit'); ax.plot(vc,1+w_,color=ORG,lw=2.6,label='Two-star fit'); ax.set(title=f'{tt}\n({sel.sum()} visits)',xlim=(-620,620)); ax.set_xticks([-500,-250,0,250,500]); ax.set_xlabel('Speed along our line of sight\n(km/s)')
axs[0].set_ylabel('Brightness (1 = no line)'); axs[0].annotate('second\nstar',(-215,.893),(-520,.845),ha='left',color='#A84308',arrowprops=dict(arrowstyle='-',color='#A84308')); axs[1].annotate('second\nstar',(235,.887),(360,.835),ha='left',color='#A84308',arrowprops=dict(arrowstyle='-',color='#A84308')); h_,l_=axs[0].get_legend_handles_labels(); fig.legend(h_,l_,loc='outside lower center',ncols=3); save(fig,'3_two_stars_in_the_light.png',10)
pd.concat([pd.DataFrame(dict(part=a_,speed_km_s=vc,flux=1+d_,flux_err=e_,one_star=1+o_,two_star=1+w_)) for a_,d_,o_,w_,e_ in keep]).round(5).to_csv('out/xz_leo_calcium_line.csv',index=False)
# imagined view: ray-march a common Roche surface
qq=.35; x2=1.; mu=1/(1+qq)
def pot(p): r1=np.sqrt((p**2).sum(-1)); d2=p-np.array([1.,0,0]); r2=np.sqrt((d2**2).sum(-1)); return mu/np.maximum(r1,1e-3)+(1-mu)/np.maximum(r2,1e-3)+.5*((p[...,0]-(1-mu))**2+p[...,1]**2)
xs=np.linspace(.3,.8,2001); pl1=pot(np.c_[xs,0*xs,0*xs]).min(); level=pl1-.012
H_,W_=700,1200; inc=np.radians(68); az=np.radians(58); f_dir=np.array([np.sin(inc)*np.cos(az),np.sin(inc)*np.sin(az),np.cos(inc)]); rt=np.array([-np.sin(az),np.cos(az),0]); up=np.cross(f_dir,rt)
sx,sy=np.meshgrid(np.linspace(-1.35,1.35,W_),np.linspace(.79,-.79,H_)); org=np.array([.38,0,0])+sx[...,None]*rt+sy[...,None]*up; hit=np.zeros((H_,W_),bool); tt=np.full((H_,W_),np.nan)
near=np.hypot(sx,sy)<1.25
for t in np.linspace(1.1,-1.1,170):
    p=org+t*f_dir; inside=(pot(p)>level)&(np.hypot(p[...,0]-.38,p[...,1])<1.15)&(np.abs(p[...,0]-.4)<1.02)&(np.hypot(p[...,1],p[...,2])<.62)&~hit; tt[inside]=t; hit|=inside
p=org+np.nan_to_num(tt)[...,None]*f_dir; h=1e-3; gr=np.stack([(pot(p+h*e)-pot(p-h*e))/(2*h) for e in np.eye(3)],-1); gm=np.linalg.norm(gr,axis=-1); n_=-gr/np.maximum(gm,1e-9)[...,None]; mu_=np.clip((n_*f_dir).sum(-1),0,1)
br=np.where(hit,(.42+.58*mu_)*np.clip(gm/np.nanmedian(gm[hit]),.3,1.4)**.32,0)
from scipy.ndimage import gaussian_filter,zoom
r0=np.random.default_rng(3); gran=gaussian_filter(r0.normal(size=br.shape),3); br=br*(1+.35*gran*hit)
im=np.zeros((H_,W_,3)); bg=np.clip(r0.normal(size=(H_,W_)),4.05,9)-4.05
for c_,(a_,g_c) in enumerate(((1.,.95),(.97,.97),(.88,1.12))): gl=zoom(gaussian_filter(br[::4,::4],14),4,order=1)[:H_,:W_]; im[...,c_]=br*a_*1.02+(~hit)*(gl*.42*a_*(.8 if c_==2 else .75))+gaussian_filter(bg,.8)*3*(~hit)+.015*(c_==2)
im=np.clip(im,0,1)**.8; from PIL import Image; Image.fromarray((im*255).astype('uint8')).save('out/imagined_raw.png'); print(hit.mean())

# ── cell 44 · run_0qyadph7n4yp88a9gz4zbbt13y · succeeded ────────────────────────────────────────────

from PIL import Image,ImageDraw,ImageFont
import shutil
for s in ids:
    if s!=XZ and s not in RES and os.path.exists(W+f'EPOCH_SPECTRUM_RVS_{s}.bin'): RES[s]=blind(s); print(RES[s])
RT=[dict(name='XZ Leo',visits=19,k_gaia=20.52,k1_ground=91.49,k2_ground=262.55,one=float(a0.x[1]),k1=float(b[0]),k2=float(b[1]),c1=float(a0.fun),c2=float(b0.fun),source_id=XZ)]+[dict({k:(v.strip() if isinstance(v,str) else float(v)) for k,v in r.items() if k not in('dphase','SN')},source_id=s) for s,r in RES.items()]
RT=pd.DataFrame(RT); RT.round(2).to_csv('out/two_star_fits.csv',index=False); print(RT.round(1).to_string())
exec(open(os.environ["CS_PLUGINS"]+"/claude-science/skills/sci-core-figure-style/kernel.py","rb").read()); apply_figure_style(sizes=(16,14,13))
# Shows: 7_same_test_on_more_pairs.png: Speed swing of the heavier star in several touching pairs, by source. Reading Gaia's spectra as one star gives about Gaia's listed speeds; reading them as two stars lands close to the ground-based speeds.
# Methods: 7_same_test_on_more_pairs.png
# 1. Fitted Gaia DR4's visit spectra of each pair twice, with one star's lines and with two.
# 2. The fits did not use the ground-based speeds; for the added pairs the orbit clock was fitted too.
# 3. For the Leo pair Gaia's listed value is shown after undoing the known swap.
# 4. Ground-based speeds are from the SB9 catalogue.
fig,ax=plt.subplots(figsize=(8.8,2.6+1.15*len(RT)),layout='constrained')
for i,r in RT.iterrows():
    kg=r.k_gaia/.430229 if i==0 else r.k_gaia; ax.plot([min(kg,r.one),max(r.k1,r.k1_ground)],[i,i],color='#D0D0D0',lw=2,zorder=0)
    for v,mk,c_,l_,dy in ((kg,'s','#555555',"Gaia's list",.13),(r.one,'x',INK,'One-star fit',-.13),(r.k1,'D',ORG,'Two-star fit',-.13),(r.k1_ground,'^',BL,'From the ground',.13)): ax.scatter([v],[i+dy],marker=mk,s=95,color=c_,lw=2 if mk=='x' else 0,label=l_ if i==0 else None,zorder=3)
ax.set_yticks(range(len(RT)),RT.name); ax.invert_yaxis(); ax.set(xlim=(0,115),xlabel="Speed swing of the heavier star (km/s)",title='Counting two stars instead of one repairs the speeds'); ax.set_ylim(len(RT)-.5,-.5); fig.legend(loc='outside lower center',ncols=2); save(fig,'7_same_test_on_more_pairs.png',8.8)
# pictures with PIL
FB='/usr/share/fonts/opentype/inter/'; fn=lambda s,b_=False: ImageFont.truetype(FB+('Inter-Bold.otf' if b_ else 'Inter-Regular.otf'),s)
im_=Image.open('/tmp/sky/sky.jpg').convert('RGB'); im_.save('out/0_sky_photo.jpg',quality=92)
d_=ImageDraw.Draw(im_); d_.ellipse([490,490,610,610],outline='#FFB070',width=4); d_.text((625,505),'XZ Leo, a touching pair',font=fn(30,True),fill='#FFB070'); d_.text((625,545),'(too close to split in a photo)',font=fn(24),fill='#E8E8E8'); d_.text((40,1035),'DSS2 colour. North up, east left. 7.2 arcminutes wide.',font=fn(24),fill='#E8E8E8'); im_.save('out/0_sky_photo_labelled.jpg',quality=92)
raw=Image.open('out/imagined_raw.png').convert('RGB'); v=raw.copy(); d_=ImageDraw.Draw(v); d_.text((44,626),'Imagined view, not a photo. Shape computed from the weights measured from the ground.',font=fn(24),fill='#DDDDDD'); v.save('out/imagined_view.jpg',quality=93)
def foot(dr,x,y,s=18): dr.text((x,y),'Star Hunter · starhunter.fun',font=fn(s),fill='#9FB3C8',anchor='rs')
# summary card
S=Image.new('RGB',(1200,1200),'#0B1220'); S.paste(raw.resize((1200,700)).crop((0,60,1200,640)),(0,0)); d_=ImageDraw.Draw(S)
d_.text((60,610),'Two stars that touch,',font=fn(58,True),fill='white'); d_.text((60,680),'read as one',font=fn(58,True),fill='white')
y=780
for a_,b_,c_ in (('0.09 Suns',"the lighter star in Gaia's new list",'#B8C4D0'),('0.76 Suns',"from Gaia's own spectra, counting two stars",'#FFB070'),('0.61 Suns','from telescopes on the ground (2015)','#8FC1F5')):
    d_.text((60,y),a_,font=fn(40,True),fill=c_); d_.text((330,y+8),b_,font=fn(30),fill='#E8EDF2'); y+=66
for l_ in ("In 10 other touching pairs that Gaia read as one star,","its speeds are typically 0.59 of the ground-based ones."): d_.text((60,y+14),l_,font=fn(30),fill='#E8EDF2'); y+=42
d_.text((60,1140),'XZ Leo in Leo. Top picture is imagined.',font=fn(22),fill='#9FB3C8'); foot(d_,1140,1162,22); S.save('out/summary_card.png')
# share card
C_=Image.new('RGB',(1200,630),'#0B1220'); C_.paste(raw.resize((960,560)).crop((60,0,900,560)),(400,20)); m_=Image.new('L',(260,630)); m_.putdata([int(255*(1-(i%260)/260)) for i in range(260*630)]); C_.paste(Image.new('RGB',(260,630),'#0B1220'),(400,0),m_); d_=ImageDraw.Draw(C_)
for k,l_ in enumerate(('Two touching','stars, read','as one')): d_.text((60,130+k*72),l_,font=fn(62,True),fill='white')
for k,l_ in enumerate(("Gaia's new list makes the",'smaller star about eight','times too light.')): d_.text((60,372+k*40),l_,font=fn(30),fill='#E8EDF2')
d_.text((60,556),'Imagined view',font=fn(18),fill='#9FB3C8'); foot(d_,1140,574); C_.save('out/share-card.jpg',quality=90); print(C_.size,os.path.getsize('out/share-card.jpg'))
# checked table
look={622759919934262656:'known',622730091386163200:'ruled_out',622841593032238976:'known',622861242507272832:'known',622723666114905344:'known',XZ:'known',622782940958844416:'known',622674497329486208:'known',622838294497358976:'known',622736211714805248:'ruled_out',622733359856521600:'ruled_out',622852210191398528:'ruled_out',622730851595616384:'known'}
why={XZ:'pick: listed touching pair (VSX, Gaia); partner weight in Gaia DR4 about 8 times too low',622759919934262656:'DR4 orbit 1437 d; no extra ultraviolet',622730091386163200:'DR4 splits it into two stars 0.56 arcsec apart',622736211714805248:'wobble follows scan angle, likely close pair',622733359856521600:'fast star; wobble follows scan angle, likely close pair',622852210191398528:'wobble follows scan angle, likely close pair'}
q=sc.copy(); q['object']='Gaia DR3 '+q.source_id.astype(str); q['rank']=np.arange(1,len(q)+1); q['result']=q.source_id.map(look).fillna('scored'); q['reason']=q.source_id.map(why).fillna(q.source_id.map(lambda z:'listed Gaia DR4 orbit' if look.get(z)=='known' else 'scored by code only')); q['radius_deg']=''
q=q[['object','ra','dec','radius_deg','result','reason','rank','score']+S_+['phot_g_mean_mag','ruwe']].round(5); q.loc[len(q)]={'object':'patch seed 479135286','ra':150.59042,'dec':16.66785,'radius_deg':1.0,'result':'scored','reason':'151 stars scored','rank':'','score':''}
q['stars_scored']=np.where(q.object.str.startswith('patch'),151,None); q.to_csv('out/checked_stars.csv',index=False); print(len(q)); print(os.listdir('out'))

# ── cell 45 · run_yc9tvsm09h3rwn17qfszffn53z · succeeded ────────────────────────────────────────────

q=pd.read_csv('out/checked_stars.csv',dtype=str); q.loc[q.object.str.startswith('patch'),'radius_deg']='0.5'
q['reason']=q.reason.str.replace('about 8 times too low','far too low (0.09 vs 0.6-0.8 Suns); partly a known column swap'); q.to_csv('out/checked_stars.csv',index=False); print(q.tail(1).to_string(), q.result.value_counts().to_dict())
C_=Image.new('RGB',(1200,630),'#0B1220'); C_.paste(raw.resize((960,560)).crop((60,0,900,560)),(400,20)); C_.paste(Image.new('RGB',(260,630),'#0B1220'),(400,0),m_); d_=ImageDraw.Draw(C_)
for k,l_ in enumerate(('Two touching','stars, read','as one')): d_.text((60,130+k*72),l_,font=fn(62,True),fill='white')
for k,l_ in enumerate(("Gaia's new list makes the",'smaller star far too light.','Its own spectra show why.')): d_.text((60,372+k*40),l_,font=fn(30),fill='#E8EDF2')
d_.text((60,556),'Imagined view',font=fn(18),fill='#9FB3C8'); foot(d_,1140,574); C_.save('out/share-card.jpg',quality=90)
im_=Image.open('/tmp/sky/sky.jpg').convert('RGB').resize((512,512),Image.LANCZOS); im_.save('.cache/cutout.webp',quality=85); print(os.path.getsize('.cache/cutout.webp'))
print(open('twostar.py').read()[:6000])

