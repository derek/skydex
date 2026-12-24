#!/usr/bin/env python3
# Claude Science — the python cells of one conversation, exported 2026-12-24 16:40 UTC
# assembled by Claude Science from its record of each cell (the cell's code as read back after it ran) — the code that RAN, nothing re-derived but for ACCOUNT-ID-REMOVED, which stands for an account's folder in a path, and for a cell marked kept, which stands indented inside try/except and ends with the statement that failed; run it top to bottom in one interpreter

# ── cell 1 · run_cr8vdaesb1vyb93ccw0v38tj4x · cancelled — left out: it did not succeed, so a re-run skips it ──

# ── cell 2 · run_ab3qs3pqr9wvdjz4y6d16y8g2q · succeeded ─────────────────────────────────────────────
import sys,os;print(sys.executable,sys.prefix)
import healpy,pyarrow,astropy,scipy;print(healpy.__file__)

# ── A separate Python from here: the variables above aren't in it ──

# ── cell 3 · run_9nfb4h98r1b4hq5jsrr9dcajgh · succeeded ─────────────────────────────────────────────

import os,sys,io,time,json,pickle,requests,numpy as np,pandas as pd,warnings,re
warnings.filterwarnings('ignore')
from concurrent.futures import ThreadPoolExecutor
W=os.environ.get('CS_WORKDIR','.'); K=W+'/.cache/e14/'; os.makedirs(K,exist_ok=True)
RA,DE=270.80404,-23.46820
Y=lambda m:2000+(np.asarray(m)-51544.5)/365.25
def viz(cat,ra,de,rs=5,mx=30):
    er=''
    for b in ('https://vizier.cfa.harvard.edu','https://vizier.cds.unistra.fr')*2:
        try:
            x=requests.get(b+'/viz-bin/asu-tsv',params={'-source':cat,'-c':f'{ra:.6f}{de:+.6f}','-c.rs':rs,'-out.max':mx,'-out.add':'_r','-sort':'_r'},timeout=18)
            if x.ok and '#' in x.text:
                L=[l for l in x.text.splitlines() if l and l[0]!='#']; return [dict(zip(L[0].split('\t'),[v.strip() for v in l.split('\t')])) for l in L[3:]] if L else []
        except Exception as e: er=type(e).__name__
    return 'failed '+er
Cs=['II/293/glimpse','II/246/out','II/387/virac2','II/348/vvv2','II/376/vvv4','II/316/gps6','II/349/ps1','I/355/gaiadr3','II/386/vphasplus32','II/371/des_dr2','J/A+A/680/A92/table3','VIII/113/glostar2','J/A+A/689/A196/table6','VIII/107','J/A+A/619/A124/catalog','B/vsx/vsx','II/363/unwise','II/365/catwise','J/ApJS/267/8/table1','IX/69/xmmsl3','IX/45/csc11','IX/58/2sxps','J/A+A/682/A34/erass1-m']
def one(c): return c,viz(c,RA,DE,12 if c in('II/293/glimpse','II/387/virac2','II/376/vvv4') else 8)
def eso():
    q=f"SELECT dp_id,t_min,em_min,s_fov,t_exptime,abmaglim,obs_collection,instrument_name,dataproduct_subtype,filter FROM ivoa.ObsCore WHERE CONTAINS(POINT('ICRS',{RA},{DE}),s_region)=1 AND dataproduct_type='image'"
    r=requests.get('https://archive.eso.org/tap_obs/sync',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',MAXREC=3000,QUERY=q),timeout=70); return pd.read_csv(io.StringIO(r.text))
def ztf():
    r=requests.get('https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves',params=dict(POS=f'CIRCLE {RA} {DE} 0.0008',FORMAT='csv',BAD_CATFLAGS_MASK=32768),timeout=60); return r.text[:1500]
def fink():
    r=requests.post('https://api.ztf.fink-portal.org/api/v1/conesearch',json=dict(ra=RA,dec=DE,radius=8),timeout=60); return r.text[:600]
def cadc():
    q=f"SELECT p.productID,a.uri,p.time_bounds_lower FROM caom2.Observation o JOIN caom2.Plane p ON o.obsID=p.obsID JOIN caom2.Artifact a ON a.planeID=p.planeID WHERE o.collection='VLASS' AND INTERSECTS(CIRCLE('ICRS',{RA},{DE},0.0005),p.position_bounds)=1"
    r=requests.get('https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/argus/sync',params=dict(LANG='ADQL',FORMAT='csv',QUERY=q),timeout=70); return r.text[:3000]
def g(f):
    try: return f()
    except Exception as e: return 'failed '+repr(e)[:150]
ex=ThreadPoolExecutor(14); F=[ex.submit(one,c) for c in Cs]; G={n:ex.submit(g,f) for n,f in dict(eso=eso,ztf=ztf,fink=fink,cadc=cadc).items()}
V={}
for f in F:
    c,v=f.result(); V[c]=v
    print(c, v if isinstance(v,str) else (len(v),[{k:z[k] for k in z if z[k] and not k.startswith(('e_','q_')) and (k in('_r','2MASS','Name','GLIMPSE','Source','Class','Sp','S') or 'mag' in k.lower())} for z in v[:3]]))
E=G['eso'].result(); 
if isinstance(E,str): print(E)
else:
    E['yr']=Y(E.t_min); E.to_pickle(K+'eso.pkl'); print(E.groupby(['obs_collection','instrument_name','filter'],dropna=False).yr.agg(['size','min','max']).round(2).to_string())
for n in ('ztf','fink','cadc'): print('==',n,G[n].result())

# ── cell 4 · run_kfvmsre7avanzh8c1g4wdvqzk6 · succeeded ─────────────────────────────────────────────

S='/root/e14/'
print(os.path.exists(S), W)
o=pd.read_pickle(S+'sx/sp_sgr.pkl'); o['yr']=Y(o.t+.0)
g=o[(o.nan==0)&(o.F>300)]; ra0,de0=g.cra.median(),g.cde.median(); c=np.cos(np.radians(DE))
print('position',len(g),ra0,de0,'scatter arcsec',(g.cra.std()*c*3600).round(2),(g.cde.std()*3600).round(2),'err of mean',round(g.cra.std()*c*3600/len(g)**.5,3))
for v,a,b in (('Mar',61100,61140),('Sep',61270,61310)):
    h=g[(g.t>a)&(g.t<b)]; print(v,len(h),h.cra.mean(),h.cde.mean())
v=V['II/387/virac2']; print([(k,v[0][k]) for k in v[0] if v[0][k]][:14])
rk=[k for k in v[0] if k.startswith('RA')][0]; dk=[k for k in v[0] if k.startswith('DE')][0]
from astropy.coordinates import SkyCoord; import astropy.units as u
def dg(s,h=False): return float(s) if ' ' not in s and ':' not in s else (SkyCoord('0h',s,unit=('hourangle','deg')).dec.deg)
L=[(round(np.hypot((float(z[rk])-ra0)*c,float(z[dk])-de0)*3600,2),z.get('Jmag'),z.get('Hmag'),z.get('Ksmag')) for z in v]; print(sorted(L)[:8])
# rate of change, same wavelength pairs in March
m=o[(o.t>61100)&(o.t<61140)&(o.nan==0)]
b=np.array([1.0,1.2,1.4,1.7,2.0,2.4,2.8,3.4,3.9,4.4,5.1])
from itertools import combinations
R=[]
for (i,p),(j,q) in combinations(m.iterrows(),2):
    if abs(p.lam-q.lam)<.045 and abs(p.t-q.t)>1.5 and p.F>3 and q.F>3:
        s=np.sign(q.t-p.t); R.append((p.lam,q.lam,p.t,q.t,p.F,q.F,s*(np.log(q.F/p.F)-1.0*0)/abs(q.t-p.t)))
print(pd.DataFrame(R,columns='l1 l2 t1 t2 F1 F2 rate_per_day'.split()).sort_values('l1').round(3).to_string())
q=o[(o.t>61124.1)&(o.t<61124.3)]; print(q.T.to_string())
y=pd.read_pickle(S+'sx/sp_yb.pkl'); y=y[(y.nan==0)]
for a,b_ in ((61100,61140),(61270,61310)):
    h=y[(y.t>a)&(y.t<b_)&(((y.lam>1.7)&(y.lam<2.1))|((y.lam>3.15)&(y.lam<3.45))|((y.lam>3.9)&(y.lam<4.2)))].sort_values('lam'); print(' '.join(f"{r.lam:.3f}:{r.F:.0f}" for r in h.itertuples()))

# ── cell 5 · run_chqvkh1m6mn5cc2j7t918aqgs9 · succeeded ─────────────────────────────────────────────

from astropy.io import fits; from astropy.wcs import WCS
def vl(x):
    pid,ep,mj=x; f=f'{pid}.pbcor.tt0.subim.fits'
    for u_ in (f'https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/caom2ops/cutout?ID=nrao:VLASS/{f}&CIRCLE={RA}+{DE}+0.01',f'https://archive-new.nrao.edu/vlass/quicklook/{ep}/T05t28/{pid.replace(".image","")}/{f}'):
        try:
            r=requests.get(u_,timeout=80); r.raise_for_status(); h=fits.open(io.BytesIO(r.content)); w=WCS(h[0].header).celestial; d=np.squeeze(h[0].data); a,b=[float(z) for z in w.all_world2pix(RA,DE,0)]; yy,xx=np.indices(d.shape); s=abs(w.wcs.cdelt[1])*3600; rr=np.hypot(xx-a,yy-b)*s
            return ep,round(float(Y(mj)),2),'peak within 2.5 arcsec (uJy)',round(float(np.nanmax(d[rr<2.5])*1e6)),'noise',round(float(1.48*np.nanmedian(abs(d[(rr>6)&(rr<35)]-np.nanmedian(d[(rr>6)&(rr<35)])))*1e6))
        except Exception as e: er=repr(e)[:140]
    return ep,er
with ThreadPoolExecutor(3) as ex2:
    for z in ex2.map(vl,[(f'VLASS{a}.ql.T05t28.J180210-233000.10.2048.v1.I.iter1.image',f'VLASS{a}',m_) for a,m_ in (('1.2',58663.3),('2.2',59625.7),('3.2',60577.1))]): print(z)
E=pd.read_pickle(K+'eso.pkl'); print(E[(E.obs_collection!='MW-BULGE-PSFPHOT')&(E['filter'].isin(['J','H','Ks','Z','Y','i_SDSS']))].sort_values('yr')[['dp_id','yr','filter','s_fov','t_exptime','abmaglim','obs_collection']].iloc[::12].round(3).to_string())

# ── cell 6 · run_0tq95mhjfk40589vhfk4ksy4ah · succeeded ─────────────────────────────────────────────

sys.path.insert(0,S); os.chdir(S); t0=time.time()
import importlib; conf=importlib.import_module('conf'); os.chdir(W+'/results' if os.path.isdir(W+'/results') else W)
Q=[('aw',lambda:viz('II/328/allwise',RA,DE,600,400)),]
def cbat():
    x=requests.get('http://www.cbat.eps.harvard.edu/unconf/tocp.html',timeout=30).text; return len(x),[l for l in re.sub('<[^>]+>','',x).splitlines() if re.search(r'18\s?0[23]',l) and '-23' in l][:5]
def lsst():
    r=requests.post('https://api.lsst.fink-portal.org/api/v1/conesearch',json=dict(ra=RA,dec=DE,radius=5),timeout=40); return r.status_code,r.text[:300]
def atel():
    x=requests.get('https://www.astronomerstelegram.org/?rss',timeout=40).text; return len(x),[i for i in re.findall(r'<title>(.*?)</title>',x) if re.search('ova|IR|infrared',i)][:25]
def vlb(x):
    b=f'VLASS{x}.ql.T05t28.J180210-233000.10.2048.v1'; er=''
    for e in (f'VLASS{x}',f'VLASS{x}v2'):
        try:
            r=requests.get(f'https://archive-new.nrao.edu/vlass/quicklook/{e}/T05t28/{b}/{b}.I.iter1.image.pbcor.tt0.subim.fits',timeout=100); r.raise_for_status(); h=fits.open(io.BytesIO(r.content)); w=WCS(h[0].header).celestial; d=np.squeeze(h[0].data).astype(float); a,c_=[float(z) for z in w.all_world2pix(ra0,de0,0)]; ix,iy=int(a),int(c_); d=d[iy-60:iy+61,ix-60:ix+61]; yy,xx=np.indices(d.shape); rr=np.hypot(xx-60-(a-ix),yy-60-(c_-iy))*abs(w.wcs.cdelt[1])*3600
            return x,round(float(np.nanmax(d[rr<2])*1e6)),round(float(1.48*np.nanmedian(abs(d-np.nanmedian(d)))*1e6))
        except Exception as ex_: er=repr(ex_)[:90]
    return x,er
ex=ThreadPoolExecutor(12); fs={k:ex.submit(g_,) for k,g_ in dict(cbat=cbat,lsst=lsst,atel=atel,aw=Q[0][1],v1=lambda:vlb('1.2'),v2=lambda:vlb('2.2'),v3=lambda:vlb('3.2')).items()}
def gg(k):
    try: return fs[k].result(timeout=100)
    except Exception as e: return 'failed '+repr(e)[:120]
AW=gg('aw'); print('allwise',type(AW),len(AW))
for k in ('cbat','lsst','atel','v1','v2','v3'): print(k,gg(k))
A=pd.DataFrame(AW); 
for k in ('RAJ2000','DEJ2000','W1mag','W2mag','_r'): A[k]=pd.to_numeric(A[k],errors='coerce')
A.to_pickle(K+'aw.pkl'); B=A[(A.W2mag.between(5.5,9))&(A.W1mag-A.W2mag<.4)&(A._r>40)].sort_values('W2mag')
xy=np.c_[(A.RAJ2000)*c*3600,A.DEJ2000*3600]; 
def iso(r): 
    d=np.hypot((A.RAJ2000-r.RAJ2000)*c,A.DEJ2000-r.DEJ2000)*3600; return ((d<25)&(d>1)&(A.W2mag<r.W2mag+2)).sum()==0
B=B[[iso(r) for r in B.itertuples()]].head(14); print(B[['AllWISE','W1mag','W2mag','_r']].to_string())
U=o[(o.band=='SPHEREx-D5')&(o.nan==0)]; print(len(U))
J=[(u_,r.RAJ2000,r.DEJ2000,r.AllWISE,t_) for u_,t_ in zip(U.u,U.t) for r in B.itertuples()]
R=list(ThreadPoolExecutor(24).map(conf.look,J)); N=pd.DataFrame([dict(name=j[3],t=j[4],f=r['f'],nan=r['nan']) for j,r in zip(J,R) if r and 'err' not in r]); N.to_pickle(K+'nb.pkl')
N=N[N.nan==0]; N['v']=np.where(N.t<61000,'2025 Aug-Sep',np.where(N.t<61200,'2026 Mar-Apr','2026 Aug-Sep')); P=N.pivot_table(index='name',columns='v',values='f',aggfunc='median'); P['mar/2025']=P.iloc[:,1]/P.iloc[:,0]; P['sep/2025']=P.iloc[:,2]/P.iloc[:,0]; print(P.round(2).to_string()); print(time.time()-t0)

# ── cell 7 · run_hezfzebzbdmdcna6hazqjz6pay · succeeded ─────────────────────────────────────────────

a=[(j[3],(r['cra']-j[1])*c*3600,(r['cde']-j[2])*3600) for j,r in zip(J,R) if r and 'err' not in r and r['nan']==0]; a=pd.DataFrame(a,columns=['n','dx','dy']); print(a.groupby('n').median().round(2).to_string()); sx,sy=a.groupby('n').median().median(); print('picture shift',sx,sy)
raf,def_=ra0-sx/3600/c,de0-sy/3600; print('corrected',raf,def_,SkyCoord(raf,def_,unit='deg').to_string('hmsdms',precision=2)); print('nearest VIRAC',sorted((round(float(np.hypot((float(z[rk])-raf)*c,float(z[dk])-def_)*3600),2),z['Hmag'],z['Ksmag'],z.get('pmRA','')[:6]) for z in v)[:4])
# lines: neighbours in wavelength taken within the same pointing
from scipy.optimize import curve_fit
import scipy.constants as C
o=o[~o.u.str.contains('2026W13_1A_0426_1/D5')]  # one half-lit reading at the picture's bottom edge
def ln(lam,a,b,dl=.28,tw=None):
    h=o[(o.t>a)&(o.t<b)&(o.nan==0)]; p=h.iloc[(h.lam-lam).abs().argmin()]; q=h[(abs(h.lam-lam)<dl*lam/2)&(abs(h.lam-lam)>.028*lam)&(h.F>0)]
    lo=q[q.lam<lam].tail(0) if False else q; k=np.polyfit(np.log(lo.lam),np.log(lo.F),1); m=np.exp(np.polyval(k,np.log(p.lam))); s=np.std(np.log(lo.F)-np.polyval(k,np.log(lo.lam))); return round(p.lam,3),round(p.t,2),round(p.F,1),round(m,1),round(p.F/m,2),'scatter',round(s,3),len(q)
for n,l in dict(OI=1.1287,PaB=1.2818,PaA=1.8751,BrG=2.166,PfG=3.741,BrB=2.626,BrA=4.052,PfB=4.654).items(): print(n,'March',ln(l,61100,61140),'Sept',ln(l,61270,61295))
E0=lambda l,AK:10**(-.4*AK*np.where(l<4,(l/2.15)**-2.0,0) ) if False else 10**(-.4*AK*np.where(l<3.0,(l/2.15)**-2.05,.507*(l/3.0)**-.75))
Bb=lambda l,T:l**-3/(np.exp(14387.8/l/T)-1)
def mod(X,lA,lB,T,AK,r):
    l,t=X; return np.log((10**lA*(l/2.2)**-0.6+10**lB*Bb(l,T)/Bb(4.0,T)*np.exp(r*(t-61125)))*E0(l,AK))
def fit(a,b,t0,p0,fixr=False):
    h=o[(o.t>a)&(o.t<b)&(o.nan==0)&(o.lam>1.2)&(o.F>3)]
    for x in (1.2818,1.8751,4.052): h=h[abs(h.lam-x)>.03*x]
    f=(lambda X,A,B,T,K_:mod(X,A,B,T,K_,0)) if fixr else mod; p,cv=curve_fit(f,(h.lam.values,h.t.values),np.log(h.F.values),p0=p0,maxfev=20000,loss='soft_l1',f_scale=.1,bounds=([-1,-1,300,0]+([] if fixr else [-1]),[6,6,2500,8]+([] if fixr else [1]))); e=np.sqrt(np.diag(cv)); print(len(h),'free-free log mJy, dust log, T, A_K, rate/day',p.round(3),e.round(3),'rms',np.std(np.log(h.F)-f((h.lam.values,h.t.values),*p)).round(3)); return p
pM=fit(61100,61140,0,[3,3,1000,2,.05]); pS=fit(61270,61300,0,[2,2.5,900,2],True)
pd.to_pickle(dict(pM=pM,pS=pS),K+'fit.pkl')
os.chdir(S); h3=importlib.import_module('hunt3'); os.chdir(W+'/results' if os.path.isdir(W+'/results') else W)
def wi(k):
    try: return h3.picture(raf,def_,k)
    except Exception as e: return repr(e)[:200]
print(h3.SETS)
D=U.sort_values('t'); pk=[D[D.t<61000].iloc[(D[D.t<61000].lam-4.2).abs().argmin()],D[(D.t>61127)&(D.t<61140)].iloc[0],D[(D.t>61270)].iloc[(D[D.t>61270].lam-4.2).abs().argmin()]]
with ThreadPoolExecutor(6) as e2:
    ws={k:e2.submit(wi,k) for k in list(h3.SETS)[:3]}; ss=[e2.submit(conf.look,(p.u,raf,def_),16) for p in pk]
    PIC={k:f.result() for k,f in ws.items()}; ST=[f.result() for f in ss]
print({k:(x.shape if hasattr(x,'shape') else (x if isinstance(x,str) else type(x))) for k,x in PIC.items()}); print([(p.t,p.lam,p.F,s.get('err'),None if 'img' not in s else s['img'].shape) for p,s in zip(pk,ST)])
pd.to_pickle((PIC,ST,[(p.t,p.lam,p.F,p.u) for p in pk]),K+'pics.pkl')

# ── cell 8 · run_0f008jjjswxncnp8wfdrmr6d7h · succeeded ─────────────────────────────────────────────

from astropy.time import Time
OUT='/mnt/project-files/erupt-hunt-14/'; LO=W+'/results/' if os.path.isdir(W+'/results') else W+'/'; [os.makedirs(LO+d,exist_ok=True) for d in ('out','tab')]
_g=h3.gator; h3.gator=lambda cat,ra,dec,cols,rad=2.5:_g(cat,ra,dec,cols,rad=70)
exw=ThreadPoolExecutor(2); fw={k:exw.submit(wi,k) for k in ('2014','2024')}
TS=pd.concat([pd.read_pickle(S+f) for f in ('ts0.pkl','ts_90.pkl','ts_370.pkl','ts_650.pkl')]); TS=TS[TS.nan==0]; q_=pd.read_pickle(S+'ok.pkl'); RR=pd.read_pickle(S+'R.pkl')
sp=[]
for i,g in TS.groupby('i'):
    g=g.sort_values('tm'); 
    if len(g)<4: continue
    m=g.f.idxmax(); k=g.f.values.argmax(); near=g[(abs(g.tm-g.tm.iloc[k])<16)&(np.arange(len(g))!=k)].f; rest=np.delete(g.f.values,k)
    if g.f.iloc[k]>2.5*max(np.max(rest),3): sp.append((i,k))
print(len(sp),'spots with one bright picture')
def shift(a):
    i,k=a; g=TS[TS.i==i].sort_values('tm'); r=q_.loc[i]; j=k-1 if k>0 else k+1
    A_,B_=[conf.look((g.u.iloc[z],r.cra if np.isfinite(r.cra) else r.ra,r.cde if np.isfinite(r.cde) else r.dec),12) for z in (k,j)]
    if 'img' not in A_ or 'img' not in B_: return i,None
    a_,b_=[np.log(np.clip(np.nan_to_num(z['img']),1,None)) for z in (A_,B_)]
    if a_.shape!=b_.shape: return i,None
    best=max(((np.corrcoef(a_[6:-6,6:-6].ravel(),np.roll(b_,(dy,dx),(0,1))[6:-6,6:-6].ravel())[0,1],dx,dy) for dx in range(-6,7) for dy in range(-6,7))); z0=np.corrcoef(a_[6:-6,6:-6].ravel(),b_[6:-6,6:-6].ravel())[0,1]; return i,round(best[0],2),best[1],best[2],round(z0,2),round(g.f.iloc[k]),round(np.median(np.delete(g.f.values,k)))
with ThreadPoolExecutor(12) as e3: SH=list(e3.map(shift,sp))
for z in SH: print(z)
for k in fw: PIC[k]=fw[k].result(); print(k,getattr(PIC[k],'shape',PIC[k]))
pd.to_pickle((PIC,ST,[(p.t,p.lam,p.F,p.u) for p in pk]),K+'pics.pkl'); pd.to_pickle(SH,K+'spikes.pkl')

# ── cell 9 · run_an2p0fpg042jtra1ftz4np9dk4 · succeeded ─────────────────────────────────────────────

for z in SH: print(z)
NM='SPHEREx J180312.96-232805.4'
hz=pd.read_pickle(S+'sx/sp_sgr.pkl'); hz=hz[hz.nan==0].sort_values('t').copy(); hz['date']=[Time(t_,format='mjd').iso[:16] for t_ in hz.t]; hz['picture']=hz.u.str.split('?').str[1]
hz['note']=np.where((abs(hz.t-61124.2106)<.001)&(hz.band=='SPHEREx-D5'),'not used: this picture\'s coordinates are off by about 3 pixels','')
hz['off_arcsec']=np.hypot((hz.cra-ra0)*c,hz.cde-de0)*3600
T1=hz[['date','t','picture','band','lam','F','off_arcsec','note']].rename(columns=dict(t='mjd',lam='wavelength_um',F='brightness_mJy')).round(dict(mjd=5,wavelength_um=4,brightness_mJy=2,off_arcsec=2)); T1.to_csv(LO+'tab/sagittarius_light_all_readings.csv',index=False); print(len(T1),T1.date.min(),T1.date.max())
N2=pd.read_pickle(K+'nb.pkl'); N2=N2[N2.nan==0]; N2['date']=[Time(t_,format='mjd').iso[:10] for t_ in N2.t]; N2.rename(columns=dict(name='allwise_star',t='mjd',f='aperture_mJy')).drop(columns='nan').round(3).to_csv(LO+'tab/neighbour_control.csv',index=False)
ch=pd.read_pickle(S+'chosen.pkl'); ch['date']=[Time(t_,format='mjd').iso[:10] for t_ in ch.t_min]; ch['picture']=ch.access_url.str.split('?').str[1]; ch[['picture','date','s_ra','s_dec','l','b']].round(4).to_csv(LO+'tab/spherex_pictures.csv',index=False); print(len(ch),ch.date.min(),ch.date.max())
KN2={5:('known','Nova Sct 2026 No. 2 (AT 2026stb)'),10:('known','DDE 175, a symbiotic star'),44:('known','TCP J19145161+0800063, already reported as a possible nova'),12:('kept','THE PICK: hidden light, probably a nova'),605:('kept','lead: steady 2017 to 2024, then about ten times brighter by March 2026'),550:('kept','lead: young star SPICY 95072, brightest on record in September 2026'),534:('kept','lead: young star SPICY 21017, climbed 2018 to 2024, faded since 2025'),281:('kept','lead: young star SPICY 103300, brighter since 2022'),507:('kept','lead: red variable, brightest on record in October 2026'),0:('ruled_out','old red variable star'),1:('ruled_out','old red variable star'),60:('ruled_out','variable since 2014'),910:('ruled_out','repeating red variable'),725:('ruled_out','repeating red variable'),735:('ruled_out','variable since 2014'),415:('ruled_out','variable since 2014'),419:('scored','steady to 2024, up three times in 2026, not examined further')}
single={z[0] for z in SH}
rows=[]
for i,r in q_.iterrows():
    x=RR.loc[i] if i in RR.index else None
    if i in KN2: res,why=KN2[i]
    elif i in single: res,why='ruled_out','bright in one picture only'
    elif x is not None and x.rat>1.8: res,why='scored','changed by more than 1.8 times in 2025-26, not examined further'
    elif x is not None: res,why='scored','steady in 2025-26, so probably an ordinary star that the older lists miss'
    else: res,why='scored','too few pictures to follow it'
    a_,b_=(r.cra,r.cde) if np.isfinite(r.cra) else (r.ra,r.dec)
    nm='SPHEREx J'+(NM[9:] if i==12 else SkyCoord(a_,b_,unit='deg').to_string('hmsdms',sep='',precision=1).replace(' ',''))
    rows.append((nm,round(a_,5),round(b_,5),res,why,'',round(r.old,2),round(r.fmed,1),x.s if x is not None else ''))
CK=pd.DataFrame(rows,columns='object ra dec result reason radius_deg predicted_mJy measured_mJy history_mJy'.split()); print(CK.result.value_counts().to_dict()); print(CK.reason.value_counts().to_string())
CK.to_csv(LO+'tab/candidates_920.csv',index=False)
card=pd.read_pickle(S+'card.pkl') if os.path.exists(S+'card.pkl') else None; print(type(card),getattr(card,'columns',None))
import glob
cp={}; 
for f in glob.glob(S+'pk/card_*.pkl'):
    x=pickle.load(open(f,'rb')); cp[x[0][4] if len(x[0])>4 else f]=(x[0],x[1][0] if not hasattr(x[1][0],'shape') else len(x[1][0]))
print(cp)

# ── cell 10 · run_h0vwzzs8q2gpen8nf80v0dmwcy · succeeded ────────────────────────────────────────────

exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py","rb").read()); apply_figure_style(sizes=(12,11,10))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.lines import Line2D; from PIL import Image,ImageDraw,ImageFont; from scipy.ndimage import map_coordinates,gaussian_filter
os.chdir(LO); fdir=os.path.join(matplotlib.get_data_path(),'fonts/ttf/'); FN=lambda s,b=False:ImageFont.truetype(fdir+('DejaVuSans-Bold.ttf' if b else 'DejaVuSans.ttf'),s)
PIC,ST,MT=pd.read_pickle(K+'pics.pkl')
off=(np.arange(91)-45)*2/3600; DD=def_+off[:,None]*np.ones(91); RRg=raf-off[None,:]*np.ones((91,1))/np.cos(np.radians(DD))
def rep(st,m):
    k=scan_key(m[3]); hd,w,_=conf.HD[k]; x,y=w.all_world2pix(RRg,DD,0); x0=max(0,int(round(st['x']))-16); y0=max(0,int(round(st['y']))-16); return map_coordinates(np.nan_to_num(st['img']),[y-y0,x-x0],order=1,cval=np.nan)
scan_key=lambda u_:u_
SP=[rep(s,m) for s,m in zip(ST,MT)]
Z4=171.79e3*10**(-.4*20.5)  # not used for scaling between telescopes
WZ=[PIC[k]*171.79e3*10**(-.4*20.5)*(4/1.375**2 if False else 1) for k in ('2010','2014','2024')]
fig,axs=plt.subplots(2,3,figsize=(9,6.9),layout='constrained')
def sh(a,z,t,vm):
    z=z-np.nanmedian(z); a.imshow(np.arcsinh(z/vm*30)/np.arcsinh(30),origin='lower',cmap='gray',vmin=-.05,vmax=1); a.add_patch(plt.Circle((45,45),7,fill=False,ec='#5CE1FF',lw=2)); a.set_title(t); a.set_xticks([]);a.set_yticks([]); [s.set_visible(False) for s in a.spines.values()]; a.set_xlim(15,75); a.set_ylim(15,75)
vw=np.nanpercentile(WZ[0],99.7); vs=np.nanmax(SP[1])
for a,z,t in zip(axs[0],WZ,('WISE, 2010','WISE, 2014','WISE, 2024')): sh(a,z,t,np.nanpercentile(z-np.nanmedian(z),99.7))
dl=[Time(m[0],format='mjd').datetime.strftime('%-d %B %Y') for m in MT]
for a,z,t in zip(axs[1],SP,dl): sh(a,z,'SPHEREx, '+t,vs)
axs[0,0].plot([20,35],[19,19],color='white',lw=2.5); axs[0,0].text(27.5,21,'30 arcseconds',color='white',ha='center',va='bottom',fontsize=10,bbox=dict(fc='black',ec='none',alpha=.5,pad=1))
axs[0,0].set_ylabel('4.6 µm'); axs[1,0].set_ylabel('About 4.2 µm')
# Shows: then-and-now.png: The pick's place in six infrared photos, 2 arcminutes wide. The circled spot is empty in WISE photos from 2010, 2014 and 2024 and in SPHEREx in August 2025, brightest in March 2026, and still bright in August 2026.
# Methods: then-and-now.png
# 1. Top: medians of up to three public WISE pictures at 4.6 micrometres. Each has its own brightness scale.
# 2. Bottom: public SPHEREx pictures at 4.1 to 4.2 micrometres, turned so that north is up and east is left. All three share one scale.
fig.savefig('out/then-and-now.png',dpi=200); check_figure(fig,'out/then-and-now.png',final_width_in=9,min_pt=8,pictures=False); plt.close(fig)
C1,C2,C3,C4='#6D3FA0','#C2410C','#0B6FA4','#1B6E53'
hh=hz[hz.note=='']; yr=lambda t_:2000+(np.asarray(t_)-51544.5)/365.25
fig,(a1,a2)=plt.subplots(1,2,figsize=(10.5,4.6),width_ratios=[1.15,1],layout='constrained')
g=hh[hh.lam.between(4.0,5.05)]
for (lo,hi),n_ in (((61100,61140),'Mar'),((61270,61290),'Sep'),((61300,61310),'Late Sep')): 
    k_=g[(g.t>lo)&(g.t<hi)]; a1.plot(yr(k_.t),k_.F,'o',ms=4,color=C2,alpha=.55,mec='none')
k_=g[g.t<61000]; a1.plot(yr(k_.t),k_.F,'o',ms=4,mfc='white',mec='#5B6673',alpha=.8)
a1.plot([2010.25,2010.74],[3.8,3.8],color='#5B6673',lw=2); 
a1.annotate('',(2024.55,3.8),(2014.1,3.8),arrowprops=dict(arrowstyle='-',color='#5B6673',lw=2)); a1.plot(np.arange(2014.2,2024.6,.5),np.full(21,3.8),'v',color='#5B6673',ms=6); a1.plot([2010.5],[3.8],'v',color='#5B6673',ms=6)
a1.text(2017.3,5.6,'WISE: nothing at the spot in 2010\nor from 2014 to 2024',ha='center',va='bottom',color='#3D4752'); a1.text(2024.9,17,'August 2025:\nonly faint neighbours',ha='right',va='bottom',color='#3D4752'); a1.text(2025.6,1900,'March 2026',ha='right',va='center',color='#A83209'); a1.text(2025.9,560,'September 2026',ha='right',va='center',color='#A83209')
a1.set_yscale('log'); a1.set_ylim(2,6000); a1.set_xlim(2009.3,2027.6); a1.set_yticks([10,100,1000],['10','100','1000']); a1.set_xticks([2010,2014,2018,2022,2026]); a1.set_xlabel('Year'); a1.set_ylabel('Brightness (millijansky)'); a1.set_title('Seventeen years at 4 to 5 µm')
m_=hh[(hh.t>61115)&(hh.t<61135)]; d0=61119
for (lo,hi),cl,mk,lb in (((4.3,4.5),C2,'o','4.4 µm'),((3.4,3.85),C1,'s','3.6 µm'),((2.35,2.6),C3,'D','2.5 µm'),((1.6,1.7),C4,'^','1.65 µm')):
    k_=m_[m_.lam.between(lo,hi)].sort_values('t'); a2.plot(k_.t-d0,k_.F,mk,color=cl,ms=7,ls='none'); u_=k_.groupby(k_.t.round(0)).agg(t=('t','mean'),F=('F','median')); a2.plot(u_.t-d0,u_.F,'-',color=cl,lw=1); a2.text(u_.t.iloc[-1]-d0+.6,u_.F.iloc[-1],lb,color=cl,va='center')
a2.set_yscale('log'); a2.set_ylim(30,6000); a2.set_yticks([50,100,500,1000,5000],['50','100','500','1000','5000']); a2.minorticks_off(); a2.set_xlim(-.7,16.5); a2.set_xticks([0,3,6,9,12],['20 Mar','23 Mar','26 Mar','29 Mar','1 Apr']); a2.set_xlabel('2026'); a2.set_title('Two weeks in spring: the glow grew')
for a in (a1,a2): a.grid(axis='y',color='#E3E6EA',lw=.7); a.set_axisbelow(True)
# Shows: brightness-history.png: Two brightness plots on log scales, time across. Left, 2010 to 2026 at 4 to 5 micrometres: limits near 4 millijansky, then a jump past 1,000 in March 2026 and a fade. Right, late March 2026: longer wavelengths brighten, 1.65 micrometres does not.
# Methods: brightness-history.png
# 1. SPHEREx points are light inside 3 by 3 pixels, corrected for light that falls outside. Each point is one picture.
# 2. Grey triangles are the brightness of the nearest WISE star, 8.5 arcseconds away: nothing brighter sat on the spot.
# 3. Open grey points from 2025 hold the light of faint neighbour stars.
# 4. Right: narrow colour ranges; lines join daily medians. One picture with shifted coordinates is left out.
fig.savefig('out/brightness-history.png',dpi=200); check_figure(fig,'out/brightness-history.png',final_width_in=10.5,min_pt=8,pictures=False); plt.close(fig)
fig,a=plt.subplots(figsize=(9.5,5),layout='constrained')
for (lo,hi),cl,mk,t_ in (((61115,61135),C2,'o','20 March to 1 April 2026'),((61270,61290),C3,'s','25 August to 5 September 2026')):
    k_=hh[(hh.t>lo)&(hh.t<hi)&(hh.lam>1.0)&(hh.F>.8)].sort_values('lam'); a.plot(k_.lam,k_.F,mk,color=cl,ms=5,mec='white',mew=.4,label=t_)
for l_,n_,yy_ in ((1.282,'Hydrogen',90),(1.875,'Hydrogen',900),(4.052,'Hydrogen',5200)): a.plot([l_,l_],[yy_*.42,yy_*.8],color='#5B6673',lw=1.2); a.text(l_,yy_,n_,ha='center',va='bottom',color='#3D4752')
a.set_yscale('log'); a.set_ylim(.6,12000); a.set_xlim(.95,5.15); a.set_yticks([1,10,100,1000,10000],['1','10','100','1000','10,000']); a.set_xticks([1,2,3,4,5]); a.set_xlabel('Wavelength (µm)'); a.set_ylabel('Brightness (millijansky)'); a.legend(loc='lower right'); a.grid(axis='y',color='#E3E6EA',lw=.7); a.set_axisbelow(True); a.set_title('Deep red, with extra light where hot hydrogen glows')
# Shows: spectrum.png: Rough colour spectrum of the pick: wavelength 1 to 5 micrometres across, brightness up on a log scale, spring and late summer 2026. Both rise steeply to the red. The point at the 1.88 micrometre hydrogen line stands 3.2 times above its neighbours in spring.
# Methods: spectrum.png
# 1. Each point is one SPHEREx picture; every picture sees one narrow colour, so a spectrum takes about two weeks to fill.
# 2. The light changed during the spring visit, so neighbouring points can differ for that reason too.
# 3. Points below 0.8 millijansky, close to the noise, are not drawn.
fig.savefig('out/spectrum.png',dpi=200); check_figure(fig,'out/spectrum.png',final_width_in=9.5,min_pt=8,pictures=False); plt.close(fig)
cv=Image.new('RGB',(1500,1050),'white')
for i,f in enumerate(['then-and-now.png','brightness-history.png','spectrum.png']): z_=Image.open('out/'+f).convert('RGB'); z_.thumbnail((745,520)); cv.paste(z_,((i%2)*750,(i//2)*525))
cv.save(W+'/.cache/sheet.png')

# ── cell 11 · run_0nq5d6nx03tkkrgmbf5gp6jag6 · succeeded ────────────────────────────────────────────

os.chdir(LO)
for f,cn in (('tab/spherex_pictures.csv',ch.access_url),('tab/sagittarius_light_all_readings.csv',hz.u)): 
    z=pd.read_csv(f); z['picture']=[u_.split('?')[-1] for u_ in cn]; z.to_csv(f,index=False)
print(z.head(2).to_string())
lw_=(ch.l.values+180)%360-180
fig,axs=plt.subplots(3,1,figsize=(10,5.6),layout='constrained')
for a,(hi,lo) in zip(axs,((182,60),(60,-60),(-60,-182))):
    a.scatter(lw_,ch.b,marker='s',s=26,fc='#B9C6D3',ec='#6B7B8C',lw=.5); a.set_xlim(hi,lo); a.set_ylim(-6,6); a.set_yticks([-4,0,4],['−4°','0°','+4°']); t_=np.arange(lo+(2 if lo==-182 else 0),hi+1,20); a.set_xticks(t_,[f'{int(x)%360}°' for x in t_])
axs[1].plot(6.71,-.63,'*',ms=18,color=C2,mec='white'); axs[1].text(6.71,4.9,'the pick',color='#A83209',ha='center',va='center',bbox=dict(fc='white',ec='none',alpha=.85,pad=1))
for i,n_,y_ in ((5,'nova of 2026',4.9),(10,'DDE 175',4.9),(44,'J1914+08',-4.9)): axs[1].plot(q_.l[i],q_.b[i],'D',ms=8,color=C3,mec='white'); axs[1].text(q_.l[i]+(3 if i==10 else 0),y_,n_,color='#0B4F75',ha='center',va='center',bbox=dict(fc='white',ec='none',alpha=.85,pad=1))
axs[1].set_ylabel('Galactic latitude'); axs[2].set_xlabel('Galactic longitude'); axs[0].set_title('538 SPHEREx pictures compared with the last WISE survey')
fig.legend(handles=[Line2D([],[],marker='s',ls='none',mfc='#B9C6D3',mec='#6B7B8C',ms=6,label='picture centre (each 3.5° wide)'),Line2D([],[],marker='*',ls='none',mfc=C2,mec='white',ms=13,label='the pick'),Line2D([],[],marker='D',ls='none',mfc=C3,mec='white',ms=8,label='known outbursts found again')],loc='outside lower center',ncols=3)
# Shows: search-map.png: Map of the search along the Milky Way in three strips, galactic longitude across, latitude up: centres of 538 SPHEREx pictures within a few degrees of the plane. A star marks the pick near the Galaxy's centre; three diamonds mark known outbursts found again.
# Methods: search-map.png
# 1. For each part of the band the newest public SPHEREx picture at 3.8 to 4.4 micrometres was used, taken from May to November 2026.
# 2. Marks show picture centres; they are not drawn to scale.
fig.savefig('out/search-map.png',dpi=200); check_figure(fig,'out/search-map.png',final_width_in=10,min_pt=8,pictures=False); plt.close(fig)
y0_=pd.read_pickle(S+'sx/sp_yb.pkl')
def ser(i):
    g=TS[TS.i==i].copy(); g['v']=(g.tm/60).round(); h=g.groupby('v').agg(t=('tm','median'),f=('f','median'),n=('f','size')); return h[h.n>=2]
def neo(i):
    r=q_.loc[i]; src=None
    d=h3.gator.__wrapped__ if False else None
    return None
OL={605:'2017.2:9.9 2017.7:9.7 2018.2:10.0 2018.7:9.6 2019.2:9.6 2019.7:9.7 2020.2:9.7 2020.7:9.6 2021.2:9.7 2021.7:9.5 2022.2:9.8 2022.7:9.6 2023.2:9.6 2023.7:9.6 2024.2:9.6',534:'2014.1:11.4 2014.6:11.4 2015.1:11.4 2015.6:11.3 2016.1:11.4 2016.6:11.4 2017.1:11.2 2017.6:11.2 2018.1:11.2 2018.6:11.2 2019.1:11.0 2019.6:10.9 2020.1:10.8 2020.6:10.8 2021.1:10.6 2021.6:10.5 2022.1:10.3 2022.6:10.2 2023.1:10.0 2023.6:9.8 2024.1:9.6 2024.6:9.4',550:'2014.8:9.6 2015.3:9.2 2015.7:9.9 2016.3:9.9 2016.7:9.5 2017.3:9.0 2017.7:9.0 2018.3:9.3 2018.7:9.7 2019.3:9.9 2019.7:9.5 2020.3:9.7 2020.7:8.4 2021.3:8.8 2021.7:9.1 2022.3:9.1 2022.7:9.0 2023.3:8.7 2023.7:8.0 2024.3:8.6',281:'2014.8:11.5 2015.3:11.3 2015.8:11.2 2016.3:10.5 2016.8:10.8 2017.3:10.7 2017.8:10.9 2018.3:10.6 2018.7:11.0 2019.3:10.3 2019.7:10.9 2020.3:11.3 2020.7:11.3 2021.3:11.0 2021.7:11.2 2022.3:10.7 2022.7:8.8 2023.3:9.6 2023.7:9.0 2024.3:9.6'}
PN=[(5,'Nova Sct 2026 No. 2 (known)'),(10,'DDE 175, a symbiotic star (known)'),(605,'J174209.9−310957.7 (lead)'),(534,'J140952.4−612859.5 (lead)'),(550,'J185632.1+021008.9 (lead)'),(281,'J192853.2+171455.9 (lead)')]
fig,axs=plt.subplots(2,3,figsize=(11,6.2),sharex=True,layout='constrained'); RH=[]
for a,(i,t_) in zip(axs.ravel(),PN):
    h=ser(i); x=yr(h.t); a.plot(x,np.clip(h.f,.8,None),'o-',color=C2,ms=6,lw=1.2)
    for u_,v_,w_ in zip(x,h.f,h.n): RH.append((t_.split(' (')[0],round(float(u_),2),'SPHEREx 3.8-4.4 um, 3x3 pixels',round(float(v_),1),int(w_)))
    if i in OL:
        P_=[(float(z.split(':')[0]),171.79e3*10**(-.4*float(z.split(':')[1]))) for z in OL[i].split()]; a.plot(*zip(*P_),'s-',color=C1,ms=4,lw=1); RH+=[(t_.split(' (')[0],u_,'NEOWISE 4.6 um',round(v_,1),'') for u_,v_ in P_]
    else: a.text(2019,30 if i==5 else 6,'not in the WISE lists' if i==5 else 'faint in WISE,\nwith small flares',ha='center',color='#3D4752')
    a.set_yscale('log'); a.set_title(t_,fontsize=11); a.grid(axis='y',color='#E3E6EA',lw=.7); a.set_axisbelow(True); a.set_xlim(2013.6,2027.4); a.set_xticks([2014,2018,2022,2026]); lo,hi_=a.get_ylim(); a.set_ylim(min(lo,5) if i>44 else .5,max(hi_,400) if i>44 else 900); a.set_yticks([v for v in (1,10,100,1000) if a.get_ylim()[0]<v<a.get_ylim()[1]],[str(v) for v in (1,10,100,1000) if a.get_ylim()[0]<v<a.get_ylim()[1]])
axs[0,0].set_ylabel('Brightness (millijansky)'); axs[1,0].set_ylabel('Brightness (millijansky)')
fig.legend(handles=[Line2D([],[],marker='s',color=C1,ms=5,label='NEOWISE, 4.6 µm'),Line2D([],[],marker='o',color=C2,ms=6,label='SPHEREx, 3.8 to 4.4 µm')],loc='outside lower center',ncols=2)
# Shows: runners-up.png: Six other brightenings: small line plots, year across, brightness up on a log scale, NEOWISE and SPHEREx. Two are known outbursts found again; four are leads, which reach their brightest in 2025 or 2026.
# Methods: runners-up.png
# 1. NEOWISE points are medians of single readings in each half-year at 4.6 micrometres.
# 2. SPHEREx points are medians of at least two pictures per visit, light inside 3 by 3 pixels, with no correction for lost light.
# 3. The two telescopes see slightly different colours, so a small step between them means nothing.
fig.savefig('out/runners-up.png',dpi=180); check_figure(fig,'out/runners-up.png',final_width_in=11,min_pt=8,pictures=False); plt.close(fig)
pd.DataFrame(RH,columns='object year data brightness_mJy pictures'.split()).to_csv('tab/runners_up_histories.csv',index=False)
fig,ax=plt.subplots(1,3,figsize=(12,4.5),layout='constrained')
for a_,p_,t_,rr in ((ax[0],'gh/dss.jpg','Visible light, 24 arcminutes wide',30),(ax[1],'gh/wise.jpg','Infrared (WISE, 2010), same area',30),(ax[2],'gh/vvv.jpg','Close up (VISTA), 1.8 arcminutes wide',50)): a_.imshow(Image.open(S+p_)); a_.add_patch(plt.Circle((499.5,499.5),rr,fill=False,ec='#5CE1FF',lw=2)); a_.set_title(t_); a_.axis('off')
# Shows: sky-photo.jpg: Three real sky pictures around the pick's place, circled: visible light from old photographs, WISE infrared from 2010, and a near-infrared close-up from VISTA. The new light itself is not in them.
# Methods: sky-photo.jpg
# 1. The pictures are from the Digitized Sky Survey, WISE and the VISTA VVV survey, all through CDS sky maps.
fig.savefig('out/sky-photo.jpg',dpi=170); check_figure(fig,'out/sky-photo.jpg',final_width_in=12,min_pt=8,pictures=False); plt.close(fig)

# ── cell 12 · run_06s8dvwfxapehkgwp69ah0233n · succeeded ────────────────────────────────────────────

g=np.random.default_rng(1414); H_,W_=700,1100; yy_,xx_=np.mgrid[:H_,:W_]; dx=(xx_-470)/H_; dy=(yy_-350)/H_; r=np.hypot(dx,dy); th=np.arctan2(dy,dx)
def cloud(s): 
    o_=np.zeros((H_,W_)); a=1.
    for k in s: z=gaussian_filter(g.standard_normal((H_//4,W_//4)),k/4,mode='wrap'); o_+=a*np.asarray(Image.fromarray(((z-z.min())/np.ptp(z)*255).astype('u1')).resize((W_,H_),Image.BICUBIC))/255.; a*=.55
    return (o_-o_.min())/np.ptp(o_)
n1,n2=cloud((60,28,12)),cloud((110,50,20,8)); R0=.23*(1+.22*(n1-.5)+.07*np.cos(3*th+.6)); she=np.exp(-((r-R0)/.05)**2)*(.35+1.1*n1)+.5*np.exp(-((r-.55*R0)/.05)**2)*n2; cr=np.exp(-(r/.03)**2)*3+.09/(r+.03)*np.exp(-r*3)
I_=np.zeros((H_,W_,3))+np.array([1.,.30,.14])*she[...,None]*1.2+np.array([1.,.80,.55])*cr[...,None]*.6
st_=np.zeros((H_,W_)); st_[g.integers(0,H_,420),g.integers(0,W_,420)]=g.pareto(1.6,420)+.6; st_=gaussian_filter(st_,.9)*5+gaussian_filter(np.where(st_>5,st_,0),3)*8; I_+=np.clip(st_,0,1.4)[...,None]*np.array([1,.85,.7])
band=np.exp(-((dy*1.0-dx*.35+.10)/.20)**2); du=np.clip((n2-.38)*2.4+band*.7,0,1)*np.clip(1.1-.45*np.exp(-(r/.2)**2),0,1); I_=I_*(1-np.array([.60,.80,.93])*du[...,None])+np.array([.09,.04,.028])*du[...,None]+np.array([.012,.012,.028])
im=Image.fromarray((255*np.clip(1-np.exp(-1.5*I_),0,1)**.8).astype('u1')); d_=ImageDraw.Draw(im); d_.text((22,H_-40),'Imagined drawing, not a photo or data',font=FN(20),fill='#E6D8CC')
# Shows: imagined-nova.jpg: An imagined drawing: a small bright star in a ragged glowing shell of gas, seen through a band of dark dust. It holds no data.
# Methods: imagined-nova.jpg
# 1. Painted by code from simple shapes and random clouds; it is labelled as imagined.
im.save('out/imagined-nova.jpg',quality=90)
def ptile(z,px,vm):
    z=z-np.nanmedian(z); z=np.nan_to_num(np.arcsinh(z/vm*30)/np.arcsinh(30))[15:76,15:76]; q=Image.fromarray((np.clip(z,0,1)[::-1]*255).astype('u1')).resize((px,px),Image.BICUBIC).convert('RGB'); d=ImageDraw.Draw(q); rr=px*.12; d.ellipse((px/2-rr,px/2-rr,px/2+rr,px/2+rr),outline='#5CE1FF',width=max(3,px//90)); return q
sc=Image.new('RGB',(1200,630),'#0D1220'); d_=ImageDraw.Draw(sc)
for x_,k,im_ in ((56,'August 2025',SP[0]),(376,'March 2026',SP[1])): sc.paste(ptile(im_,300,vs),(x_,208)); d_.text((x_+12,216),k,font=FN(24,True),fill='white')
d_.text((56,52),'A hidden star flared up in 2026',font=FN(48,True),fill='white'); d_.text((56,124),'Only infrared light gets through the dust in front of it',font=FN(28),fill='#BFD4EA')
for y_,t_,z_,cl in ((212,'Probably a nova',30,'white'),(252,'behind thick dust',30,'white'),(316,'Not seen in 2010 to 2025',24,'#BFD4EA'),(352,'Over 200 times brighter',24,'#BFD4EA'),(388,'Fading, but still bright',24,'#BFD4EA'),(424,'In the constellation Sagittarius',24,'#BFD4EA'),(478,'Unconfirmed signal',26,'#FFC857')): d_.text((716,y_),t_,font=FN(z_,z_>25),fill=cl)
d_.text((56,524),'Real infrared photos, 2 arcminutes wide. Data: NASA SPHEREx',font=FN(19),fill='#8FA3BC'); d_.text((1150,570),'Star Hunter · starhunter.fun',font=FN(18),fill='#8FA3BC',anchor='ra')
# Shows: share-card.png: Share card: the empty spot in August 2025 beside the bright light in March 2026, circled, with the words that a hidden star flared up in 2026, probably a nova behind thick dust, unconfirmed.
# Methods: share-card.png
# 1. Two public SPHEREx pictures near 4.2 micrometres, shown on one brightness scale.
sc.save('out/share-card.png')
sm=Image.new('RGB',(1400,900),'#F6F4EF'); d_=ImageDraw.Draw(sm); d_.text((50,36),'Erupting star hunt: what came out',font=FN(42,True),fill='#1B2433'); d_.text((50,94),'Seed 708735904, plus a bonus search for stars that lit up after WISE was switched off',font=FN(21),fill='#4B5768')
for i_,(a_,c__) in enumerate([('493,671','stars compared in the 12 patches'),('24','of them brightened since 2014'),('538','SPHEREx pictures searched as a bonus'),('920','spots followed through 2025 and 2026'),('1 + 3','new light, and known outbursts found again')]):
    y_=140+i_*70; d_.rounded_rectangle((60,y_,60+165,y_+56),12,fill='#0B6E99' if i_<4 else '#B0431A'); d_.text((142,y_+28),a_,font=FN(24,True),fill='white',anchor='mm'); d_.text((245,y_+28),c__,font=FN(24),fill='#1B2433',anchor='lm')
for x_,k,im_ in ((830,'Aug 2025',SP[0]),(1100,'Mar 2026',SP[1])): sm.paste(ptile(im_,250,vs),(x_,165)); d_.text((x_+8,170),k,font=FN(22,True),fill='white')
d_.text((830,428),'The pick, seen by NASA\'s SPHEREx near 4.2 µm',font=FN(20),fill='#4B5768'); d_.text((50,520),'The pick: SPHEREx J180312.96-232805.4',font=FN(28,True),fill='#1B2433')
for i_,t_ in enumerate(['• Timing: nothing on 10 September 2025, very bright on 20 March 2026, three times fainter by September.','• Colour: almost only infrared light gets through. Warm dust was glowing and growing in March.','• Hot gas: extra light where hydrogen glows, in spring and again in late summer.','• Known? We found no report of it. Some lists could not be checked.','• Not proven: a sharp spectrum is needed. It is still bright, so one can be taken.']): d_.text((60,572+i_*44),t_,font=FN(23),fill='#1B2433')
d_.text((50,828),'Unconfirmed signal: probably a nova hidden by dust',font=FN(24,True),fill='#B0431A'); d_.text((1350,834),'Star Hunter · starhunter.fun',font=FN(18),fill='#4B5768',anchor='ra')
# Shows: summary-card.png: Summary card: 493,671 stars compared, 24 brightened, 538 SPHEREx pictures, 920 spots followed, one new light and three known outbursts. Two photos of the pick and five short facts. It is labelled an unconfirmed signal.
# Methods: summary-card.png
# 1. Counts come from the hunt's own tables.
sm.save('out/summary-card.png')
print(len(card)); cv=Image.new('RGB',(1500,1500),'white')
for i,f in enumerate(['search-map.png','runners-up.png','sky-photo.jpg','imagined-nova.jpg','share-card.png','summary-card.png']): z_=Image.open('out/'+f).convert('RGB'); z_.thumbnail((745,495)); cv.paste(z_,((i%2)*750,(i//2)*500))
cv.save(W+'/.cache/sheet.png')

# ── cell 13 · run_wvbsfxfq04xp49b8a3pnypf695 · succeeded ────────────────────────────────────────────

d_=ImageDraw.Draw(sc); d_.rectangle((716,384,1190,420),fill='#0D1220'); d_.text((716,388),'Three times fainter by September',font=FN(24),fill='#BFD4EA')
# Shows: share-card.png: Share card: the empty spot in August 2025 beside the bright light in March 2026, circled, with the words that a hidden star flared up in 2026, probably a nova behind thick dust, unconfirmed.
# Changed: the line about the fade now names September
# Methods: share-card.png
# 1. Two public SPHEREx pictures near 4.2 micrometres, shown on one brightness scale.
sc.save('out/share-card.png')
d_=ImageDraw.Draw(sm); d_.rectangle((50,744,1390,785),fill='#F6F4EF'); d_.text((60,748),'• Not proven: a sharp spectrum is needed. It was still bright when last seen on 22 September 2026.',font=FN(23),fill='#1B2433')
# Shows: summary-card.png: Summary card: 493,671 stars compared, 24 brightened, 538 SPHEREx pictures, 920 spots followed, one new light and three known outbursts. Two photos of the pick and five short facts. It is labelled an unconfirmed signal.
# Changed: the last fact now gives the date the light was last seen
# Methods: summary-card.png
# 1. Counts come from the hunt's own tables.
sm.save('out/summary-card.png')
cc_=pd.DataFrame([dict(patch=p,l=round(float(v_[0][0]),4),b=round(float(v_[0][1]),4),ra=round(float(v_[0][2]),4),dec=round(float(v_[0][3]),4),stars=int(v_[1])) for p,v_ in cp.items()]); cnt=card.groupby('patch').size(); cc_['brightened']=cc_.patch.map(cnt).fillna(0).astype(int); order=[3603,7606,7651,3606,3669,6090,3849,10424,7223,6091,764,763]; cc_=cc_.set_index('patch').loc[order].reset_index(); cc_.to_csv('tab/card_patches.csv',index=False); print(cc_.to_string(),cc_.stars.sum(),cc_.brightened.sum())
cs=card.drop(columns=['hist','spot','n']).copy(); cs.to_csv('tab/card_24_brightened_stars.csv',index=False); print(card.label.value_counts().to_dict())
r1=pd.DataFrame(dict(object=['patch %d'%p for p in cc_.patch],ra=cc_.ra,dec=cc_.dec,result='scored',reason='card patch, NEOWISE 2014 against 2024',radius_deg=.9,seed=708735904,stars_compared=cc_.stars))
r2=pd.DataFrame(dict(object=['SPHEREx picture '+u_.split('?')[-1] for u_ in ch.access_url],ra=ch.s_ra.round(4).values,dec=ch.s_dec.round(4).values,result='scored',reason='bonus: SPHEREx 2026 against the last WISE survey',radius_deg=1.75))
r3=pd.DataFrame(dict(object=['WISE J'+SkyCoord(a,b,unit='deg').to_string('hmsdms',sep='',precision=1).replace(' ','') for a,b in zip(card.ra,card.dec)],ra=card.ra,dec=card.dec,result='scored',reason=['brightened since 2014 by the card rule: '+l for l in card.label],rise_mag=card.rise))
AL=pd.concat([r1,r2,r3,CK],ignore_index=True); AL.to_csv('tab/checked.csv',index=False); print(len(AL),AL.result.value_counts().to_dict())
print(hh[(hh.t<61000)&hh.lam.between(4,5.05)].F.describe(), hh[(hh.t.between(61100,61140))&hh.lam.between(4,5.05)].F.describe(), hh[(hh.t.between(61270,61290))&hh.lam.between(4,5.05)].F.describe())
for f in ('out','tab'): os.makedirs(OUT+('' if f=='out' else 'tables'),exist_ok=True); [shutil.copy(f'{f}/{x}',OUT+('' if f=='out' else 'tables/')+x) for x in os.listdir(f)] if 'shutil' in globals() else None
import shutil
for x in os.listdir('out'): shutil.copy('out/'+x,OUT+x)
for x in os.listdir('tab'): shutil.copy('tab/'+x,OUT+'tables/'+x)

