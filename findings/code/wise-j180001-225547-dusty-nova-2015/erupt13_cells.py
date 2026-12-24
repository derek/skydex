#!/usr/bin/env python3
# Star Hunter erupt hunt 13: every analysis cell in the order it ran, some of them retries.
# WORK stands for the working folder. Notes on how to repeat only the main steps are in the hunt notes.

# %% cell 1

import os,glob,shutil,random,sys,subprocess,time,pickle,warnings,numpy as np,pandas as pd,healpy as hp
warnings.filterwarnings('ignore')
from astropy.coordinates import SkyCoord
T0=time.time(); W=os.environ["CS_WORKDIR"]+"/.cache/e13"; os.makedirs(W+"/pk",exist_ok=True); os.makedirs(W+"/../spx",exist_ok=True)
for h in ('9','10','11','12'):
    for f in glob.glob(f"PROJECT/erupt-hunt-{h}/code/*.py"): shutil.copy(f,W)
os.chdir(W); sys.path.insert(0,W); import erupt
open('mid.py','w').write('''"""Star Hunter erupt hunt 13: outbursts that came AND went between 2014 and 2024.
Compares NEOWISE survey years 3,5,7,9 (late 2016 to 2022) with BOTH year 1 (2014) and year 11 (2024).
Kept: W1 < 12.5 in a middle year, at least 1.5 mag brighter at 3.4 um and 1.0 mag at 4.6 um than in both end years (or unseen there)."""
import sys,os,time,pickle,numpy as np,pandas as pd,healpy as hp,pyarrow.parquet as pq,pyarrow.compute as pc,warnings
warnings.filterwarnings("ignore"); sys.path.insert(0,os.getcwd()); import erupt; from erupt import sky,ARC,cKDTree
def load(pix,y,lim=None):
    for k in range(4):
        try:
            f=pq.ParquetFile(erupt.Web(erupt.S3+f"year{y}/neowiser-healpix_k5-year{y}.parquet/healpix_k0={pix>>10}/healpix_k5={pix}/part0.snappy.parquet"))
            t=f.read(columns=["ra","dec","mjd","w1mpro","w2mpro","cc_flags","qual_frame"],use_threads=False); break
        except Exception as e: er=e; t=None; time.sleep(2+2*k)
    if t is None: raise er
    t=t.filter(pc.greater(t["qual_frame"],0))
    if lim: t=t.filter(pc.less(t["w1mpro"],lim))
    t=t.filter(pc.invert(pc.match_substring_regex(pc.utf8_slice_codeunits(t["cc_flags"].cast("string"),0,2),"[DPHO]")))
    return t.select(["ra","dec","mjd","w1mpro","w2mpro"]).to_pandas()
def scan(pix):
    G=[]
    for y in (3,5,7,9):
        d=load(pix,y,13.2); d["spot"]=hp.ang2pix(2**16,d.ra.values,d.dec.values,lonlat=True)
        g=d.groupby("spot").agg(n=("ra","size"),ra=("ra","median"),dec=("dec","median"),w1=("w1mpro","median"),w2=("w2mpro","median"),mjd=("mjd","median"))
        g=g[(g.n>=4)&(g.w1<12.5)&(g.w1>6)&g.w2.notna()]; g["year"]=y; G.append(g.reset_index())
    ns=max(len(g) for g in G); G=pd.concat(G,ignore_index=True)
    red=G[(G.year==5)&(G.w1-G.w2>.6)]
    E={}
    # coarse pass: drop stars that are about as bright in either end year; every middle star is tested by its brightest close reading
    for y in (1,11):
        d=load(pix,y); T=cKDTree(sky(d)); E[y]=(d.w1mpro.values,d.w2mpro.values,T)
        dd,ii=T.query(sky(G),k=3,distance_upper_bound=3*ARC); v=np.where(np.isfinite(dd),np.append(d.w1mpro.values,99.)[ii],99.); G=G[np.nanmin(v,axis=1)-G.w1>1.0]
        if not len(G): break
    out=[]
    for x in G.itertuples():
        r=[]
        for y in (1,11):
            a,b,T=E[y]; k=T.query_ball_point(erupt.hp.ang2vec(x.ra,x.dec,lonlat=True),3*ARC); r+= [len(k),np.median(a[k]) if len(k)>=3 else np.nan,np.nanmedian(b[k]) if len(k)>=3 else np.nan]
        r1=[(15.5 if r[i]<3 else r[i+1])-x.w1 for i in (0,3)]; r2=[(14.8 if r[i]<3 or not np.isfinite(r[i+2]) else r[i+2])-x.w2 for i in (0,3)]
        if min(r1)>=1.5 and min(r2)>=1.0: out.append((*x[1:],*r,min(r1),min(r2)))
    c=pd.DataFrame(out,columns=[*G.columns,"n14","w1_14","w2_14","n24","w1_24","w2_24","up1","up2"]).sort_values("up1",ascending=False); keep=[]
    for x in c.itertuples():
        if all(np.hypot((x.ra-k.ra)*np.cos(np.radians(x.dec)),x.dec-k.dec)*3600>6 for k in keep): keep.append(x)
    c=c.loc[[x.Index for x in keep]].copy()
    c["red_neighbours"]=[int((np.hypot((red.ra-x.ra)*np.cos(np.radians(x.dec)),red.dec-x.dec)<.15).sum())-int(x.year==5 and x.w1-x.w2>.6) for x in c.itertuples()]; c["exp_red"]=len(red)*.021; c["patch"]=pix
    return ns,len(red),c
if __name__=="__main__":
    t=time.time(); s=sys.argv[1]; fn=f"pk/{s}.pkl"
    r=scan(int(s)); pickle.dump(r,open(fn+".t","wb")); os.replace(fn+".t",fn); print(s,*r[:2],len(r[2]),round(time.time()-t),flush=True)
''')
open('allm.py','w').write(open('allq.py').read().replace('since2010.py','mid.py'))
SEED=175645185; rg=random.Random(SEED); rows=[];seen=set();n=0
while len(rows)<12:
    n+=1; l=rg.uniform(0,360); b=rg.uniform(-2.5,2.5); c=SkyCoord(l,b,unit="deg",frame="galactic").icrs; p=int(hp.ang2pix(32,c.ra.deg,c.dec.deg,nest=True,lonlat=True))
    if p in seen: continue
    seen.add(p); rows.append(dict(set="main",draw=n,l=l,b=b,ra=c.ra.deg,dec=c.dec.deg,patch=p))
ra,de=hp.pix2ang(32,np.arange(12*1024),nest=True,lonlat=True); g=SkyCoord(ra,de,unit="deg").galactic; L,B=g.l.deg,g.b.deg
ps=[int(p) for p in np.where(abs(B)<1.8)[0] if p not in seen]; random.Random(SEED).shuffle(ps)
for p in ps: rows.append(dict(set='bonus',draw=0,l=L[p],b=B[p],ra=ra[p],dec=de[p],patch=p))
K=pd.DataFrame(rows); K.to_pickle('K.pkl'); print(len(K)); print(K.head(12).round(4).to_string())
subprocess.Popen(f"setsid nohup {sys.executable} allm.py 5 > allm.log 2>&1 &",shell=True)
n,r,c=erupt.patch(301.2751,36.4871); x=c[(abs(c.ra-301.2751)<.002)&(abs(c.dec-36.4871)<.002)]; print(n,r,len(c)); print(x.round(3).to_string()); H18=erupt.histories(x); print(H18,round(time.time()-T0)); print(open('allm.log').read())


# %% cell 2

open('allr.py','w').write(open('allm.py').read().replace('list(ex.map(f,K.patch))','list(ex.map(f,K.patch[::-1]))').replace("if os.path.exists(f'pk/{p}.pkl')","if os.path.exists(f'pk/{p}.pkl') or os.path.exists(f'pk/{p}.run')"))
subprocess.Popen(f"setsid nohup {sys.executable} allr.py 4 > allr.log 2>&1 &",shell=True)
import io,requests
from concurrent.futures import ThreadPoolExecutor
def gather():
    P=[];S=[]
    for f in glob.glob('pk/*.pkl'):
        n,r,c=pickle.load(open(f,'rb')); p=int(os.path.basename(f)[:-4]); P.append((p,n,r,len(c))); S.append(c)
    S=pd.concat([s for s in S if len(s)],ignore_index=True); S['name']=[ 'WISE J'+SkyCoord(a,b,unit='deg').to_string('hmsdms',sep='',precision=2).replace(' ','') for a,b in zip(S.ra,S.dec)] if len(S)<3000 else ''
    return pd.DataFrame(P,columns=['patch','stars','red','n']),S
P,S=gather(); print(len(P),len(S)); 
pd.set_option('display.width',220); pd.set_option('display.max_columns',40)
print(S[['ra','dec','year','n','w1','w2','n14','w1_14','w2_14','n24','w1_24','w2_24','up1','up2','red_neighbours','exp_red']].round(3).head(45).to_string())
print('unseen both',((S.n14<3)&(S.n24<3)).sum(),'seen both',((S.n14>=3)&(S.n24>=3)).sum())


# %% cell 3

import collections
def cone(ra,de,cat="neowiser_p1bs_psd",cols="mjd,w1mpro,w2mpro,ra,dec,cc_flags,qual_frame,w1rchi2",rad=2.5):
    for i in range(6):
        try:
            t=requests.get("https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query",params=dict(catalog=cat,spatial="cone",radius=rad,radunits="arcsec",objstr=f"{ra:.6f} {de:.6f}",outfmt=1,selcols=cols),timeout=40).text; h=None;R=[]
            for l in t.splitlines():
                if l.startswith("|"): h=h or [c.strip() for c in l.strip("|").split("|")]
                elif l and l[0]!="\\": R.append(l.split())
            if h is None: raise RuntimeError(t[:80])
            d=pd.DataFrame([r[:len(h)] for r in R],columns=h)
            for c in d.columns:
                if c!='cc_flags': d[c]=pd.to_numeric(d[c],errors='coerce')
            return d
        except Exception as e: er=e; time.sleep(1+i)
    return None
NM=lambda a,b:'J'+SkyCoord(a,b,unit='deg').to_string('hmsdms',sep='',precision=2).replace(' ','')
def half(d):
    d=d[(d.qual_frame>0)] if 'qual_frame' in d else d; k=((d.mjd-56650)/182.6).round(); o=[]
    for _,g in d.groupby(k):
        if len(g)>=3: o.append((round(2000+(g.mjd.median()-51544)/365.25,2),round(g.w1mpro.median(),2),round(g.w2mpro.median(),2),len(g)))
    return o
HI={}
def go(S):
    q=[x for x in S.itertuples() if NM(x.ra,x.dec) not in HI]
    with ThreadPoolExecutor(8) as ex:
        for x,d in zip(q,ex.map(lambda x:cone(x.ra,x.dec),q)):
            if d is not None: HI[NM(x.ra,x.dec)]=d
def show(S):
    for x in S.itertuples():
        k=NM(x.ra,x.dec); h=half(HI[k]) if k in HI else []
        print(k,f'{x.ra:.5f} {x.dec:.5f} yr{x.year} n{x.n} red {x.red_neighbours}/{x.exp_red:.1f} up {x.up1:.1f} {x.up2:.1f}'); print('   ',' '.join(f"{a-2000:.1f}:{b}/{c}" for a,b,c,n in h))
P,S=gather(); q=S[S.n>=8]; print(len(P),len(S),len(q)); go(q); show(q)
print(open('allm.log').read()[-100:],open('allr.log').read())


# %% cell 4

src=r'''
import os,sys,glob,time,pickle,requests,numpy as np,pandas as pd,warnings
warnings.filterwarnings('ignore')
from concurrent.futures import ThreadPoolExecutor
SRC
os.makedirs('hi',exist_ok=True); ex=ThreadPoolExecutor(10); asked=set()
def job(k,a,b):
    d=cone(a,b)
    if d is None: asked.discard(k); return
    pickle.dump(d,open(f'hi/{k}.t','wb')); os.replace(f'hi/{k}.t',f'hi/{k}.pkl')
fs=[]
while not os.path.exists('STOPH'):
    for f in glob.glob('pk/*.pkl'):
        c=pickle.load(open(f,'rb'))[2]
        for x in c[c.n>=8].itertuples():
            k=f'{x.ra:.5f}_{x.dec:.5f}'
            if k in asked or os.path.exists(f'hi/{k}.pkl'): continue
            asked.add(k); fs.append(ex.submit(job,k,x.ra,x.dec))
    time.sleep(5)
'''
import inspect
cs=open('/dev/null').read()
code_cone='''def cone(ra,de,cat="neowiser_p1bs_psd",cols="mjd,w1mpro,w2mpro,ra,dec,cc_flags,qual_frame,w1rchi2",rad=2.5):
    for i in range(6):
        try:
            t=requests.get("https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query",params=dict(catalog=cat,spatial="cone",radius=rad,radunits="arcsec",objstr=f"{ra:.6f} {de:.6f}",outfmt=1,selcols=cols),timeout=40).text; h=None;R=[]
            for l in t.splitlines():
                if l.startswith("|"): h=h or [c.strip() for c in l.strip("|").split("|")]
                elif l and l[0]!="\\\\": R.append(l.split())
            if h is None: raise RuntimeError(t[:80])
            d=pd.DataFrame([r[:len(h)] for r in R],columns=h)
            for c in d.columns:
                if c!='cc_flags': d[c]=pd.to_numeric(d[c],errors='coerce')
            return d
        except Exception as e: er=e; time.sleep(1+i)
    return None
'''
open('hist.py','w').write(src.replace('SRC',code_cone))
subprocess.Popen(f"setsid nohup {sys.executable} hist.py > hist.log 2>&1 &",shell=True)
def sortall():
    P,S=gather(); S=S[S.n>=8].copy(); R=[]
    for x in S.itertuples():
        f=f'hi/{x.ra:.5f}_{x.dec:.5f}.pkl'
        if not os.path.exists(f): R.append(('wait',0,0,[])); continue
        h=half(pickle.load(open(f,'rb')))
        if len(h)<1: R.append(('drop',0,0,h)); continue
        t=np.array([a[0] for a in h]); w=np.array([a[1] for a in h]); w2=np.array([a[2] for a in h]); ix=np.round((t-2014.0)*2).astype(int)
        if t[0]<2015 and t[-1]>2023.4 and len(h)>=6:
            base=max(min(w[:2]),min(w[-2:])) ; base=min(np.median(w[:2]),np.median(w[-2:])); a=base-w.min(); R.append(('flare' if a>=1.2 else 'flat',round(a,2),int((base-w>=.6*a).sum()),h)); continue
        run=(np.diff(ix).max() if len(ix)>1 else 1)<=2
        amp=np.ptp(w)
        kind='appear' if run and t[0]>2015 and t[-1]<2023.4 else 'drop'
        R.append((kind,round(amp,2),len(h),h))
    for i,k in enumerate(('kind','amp','nhi','h')): S[k]=[r[i] for r in R]
    return P,S
time.sleep(25); P,S=sortall(); print(len(P),S.kind.value_counts().to_dict())
def pr(q):
    for x in q.itertuples(): print(NM(x.ra,x.dec),f'{x.ra:.5f} {x.dec:.5f} p{x.patch} {x.kind} amp {x.amp} n{x.n} red {x.red_neighbours}/{x.exp_red:.1f}\n   ',' '.join(f"{a-2000:.1f}:{b}/{c}({n})" for a,b,c,n in x.h))
pr(S[S.kind.isin(['flare','appear'])])


# %% cell 5

d=cone(244.94367,-49.45619); d=d[d.qual_frame>0].sort_values('mjd'); z=d[(d.mjd>57700)&(d.mjd<58900)]; k=((z.mjd-56650)/182.6).round()
for _,g in z.groupby(k): print(g[['mjd','w1mpro','w2mpro','cc_flags','w1rchi2']].round(2).to_string(header=False,index=False)); print()
from scipy.optimize import least_squares
B1=d[(d.mjd<57300)|(d.mjd>58900)].w1mpro.median(); B2=d[(d.mjd<57300)|(d.mjd>58900)].w2mpro.median(); s1=d[(d.mjd<57300)|(d.mjd>58900)].w1mpro.std(); print(B1,B2,s1)
def A(t,p): u=np.sqrt(p[1]**2+((t-p[0])/p[2])**2); return (u*u+2)/(u*np.sqrt(u*u+4))
best=None
for t0 in (58180,58195,58210):
    for te in (60,120,250):
        r=least_squares(lambda p:np.r_[(d.w1mpro-(B1-2.5*np.log10(A(d.mjd.values,p))))/.04,(d.w2mpro-(B2-2.5*np.log10(A(d.mjd.values,p))))/.04],[t0,.1,te],loss='soft_l1',x_scale=[1,.01,10]); 
        if best is None or r.cost<best.cost: best=r
print(best.x,best.cost,2*len(d))
P,S=sortall(); print(len(P),S.kind.value_counts().to_dict()); seenp=set(['J013414.03+645940.33','J085029.61-474528.50','J161708.96-490709.35'])
def new():
    q=S[S.kind.isin(['flare','appear'])]; q=q[[NM(a,b) not in seenp for a,b in zip(q.ra,q.dec)]]; pr(q); seenp.update(NM(a,b) for a,b in zip(q.ra,q.dec))
new()


# %% cell 6

P,S=sortall(); print(len(P),P.stars.sum(),S.kind.value_counts().to_dict()); new()


# %% cell 7

AL=pd.read_csv('/tmp/alerts.csv',skipinitialspace=True); AL.columns=[c.strip().lstrip('#').strip() for c in AL.columns]
def viz(src,ra,de,rs=5,out='**'):
    for b in ('https://vizier.cfa.harvard.edu','https://vizier.cds.unistra.fr'):
        for i in range(2):
            try:
                r=requests.get(f"{b}/viz-bin/asu-tsv?-source={src}&-c={ra:.6f}{'%2B' if de>=0 else '-'}{abs(de):.6f}&-c.rs={rs}&-out={out}",timeout=40); r.raise_for_status()
                L=[l.split('\t') for l in r.text.splitlines() if l and l[0]!='#']
                if len(L)<4: return []
                return [dict(zip([c.strip() for c in L[0]],[v.strip() for v in l])) for l in L[3:]]
            except Exception as e: pass
    return None
KN={}
def known(x):
    k=NM(x.ra,x.dec)
    if k in KN: return KN[k]
    v=viz('B/vsx/vsx',x.ra,x.dec,8,'Name,Type,Period'); a=AL[(abs(AL.DecDeg-x.dec)<6/3600)&(abs(AL.RaDeg-x.ra)*np.cos(np.radians(x.dec))<6/3600)]
    KN[k]=(None if v is None else [f"{r['Name']} {r['Type']} {r['Period']}" for r in v],[f"{r.Name} {r.Class} {r.Comment}" for r in a.itertuples()]); return KN[k]
q=S[S.kind.isin(['flare','appear'])]
with ThreadPoolExecutor(8) as ex: list(ex.map(known,q.itertuples()))
for x in q.itertuples(): print(NM(x.ra,x.dec),x.kind,x.amp,KN[NM(x.ra,x.dec)])
def tap4(q):
    r=requests.post('https://gea.esac.esa.int/tap-server/tap/sync',data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q),timeout=100); return r.text
p=int(hp.ang2pix(2**12,244.94374,-49.45618,nest=True,lonlat=True))
nb=[p,*hp.get_all_neighbours(2**12,p,nest=True)]
for pp in nb[:1]: print(tap4(f"select source_id,ra,dec,phot_g_mean_mag,phot_rp_mean_mag,phot_g_n_obs,phot_variable_flag,has_epoch_photometry from gaiadr4.gaia_source where source_id between {pp<<35} and {(pp<<35)+2**35-1}")[:3000])


# %% cell 8

ra0,de0=262.08928,-34.31302
d=cone(ra0,de0,cols="mjd,w1mpro,w2mpro,w1sigmpro,w2sigmpro,w1sat,w2sat,ra,dec,cc_flags,qual_frame,nb,w1rchi2,w2rchi2,scan_id",rad=8)
print(d.sort_values('mjd').drop(columns=['clon','clat','scan_id'],errors='ignore').round(4).to_string())
for cat in ('allwise_p3as_psd','glimpse_s07','allsky_4band_p1bs_psd'):
    z=cone(ra0,de0,cat=cat,cols="ra,dec" if cat=='glimpse_s07' else ("ra,dec,w1mpro,w2mpro,w3mpro,w4mpro"),rad=10); print(cat,None if z is None else z.round(4).head(12).to_string())
for s in ('II/246/out','II/293/glimpse','II/364/virac','II/348/vvv2','I/355/gaiadr3','J/ApJS/254/33','II/328/allwise'):
    v=viz(s,ra0,de0,6); print(s,None if v is None else [{k:r[k] for k in list(r)[:60] if r[k] and k in ('_r','2MASS','Jmag','Hmag','Kmag','Ksmag','3.6mag','4.5mag','5.8mag','8.0mag','Gmag','Source','Jmag3','Hmag3','Ksmag3','AllWISE','W1mag','W2mag','W3mag','W4mag','GLIMPSE','SPICY')} for r in v])
for pp in nb[:1]: print(tap4(f"select source_id,ra,dec,phot_g_mean_mag,phot_rp_mean_mag,phot_g_n_obs,phot_variable_flag from gaiadr4.gaia_source where source_id between {pp<<35} and {(pp<<35)+2**35-1} and ra between 244.9425 and 244.9450 and dec between -49.4572 and -49.4551")[:2000])


# %% cell 9

RA,DE=262.08926,-34.31300
def eso(q):
    r=requests.get('https://archive.eso.org/tap_obs/sync',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',MAXREC=3000,QUERY=q),timeout=60); return pd.read_csv(io.StringIO(r.text))
try:
    e=eso(f"select dp_id,t_min,em_min,em_max,t_exptime,obs_collection,instrument_name,dataproduct_subtype,s_fov,filter from ivoa.ObsCore where contains(point('',{RA},{DE}),s_region)=1 and dataproduct_type='image'")
    e['yr']=2000+(e.t_min-51544.5)/365.25; print(len(e)); print(e.groupby(['obs_collection','instrument_name','dataproduct_subtype','filter']).yr.agg(['size','min','max']).round(2).to_string())
    e.to_pickle('eso.pkl'); print(e[(e.yr>2015.5)&(e.yr<2020)][['dp_id','yr','filter','dataproduct_subtype','t_exptime']].sort_values('yr').round(3).to_string()[:7000])
except Exception as ex_: print(repr(ex_)[:400])
f=cone(RA,DE,cols="mjd,scan_id,frame_num,w1mpro",rad=25); print(None if f is None else len(f))


# %% cell 10

from astropy.io import fits; from astropy.wcs import WCS
e=pd.read_pickle('eso.pkl'); t=e[(e.dataproduct_subtype.isna())&e['filter'].isin(['J','H','Ks'])].copy(); t2=e[(e.dp_id.str.startswith('ADP.2024'))]
sel=pd.concat([t[(t['filter']=='Ks')&(t.yr>2015.5)],t[(t['filter']!='Ks')],t2]).drop_duplicates('dp_id'); print(len(sel))
CUT={}
def cut(i,rad=0.012):
    fn=f'eso_{i}.pkl'
    if os.path.exists(fn): return pickle.load(open(fn,'rb'))
    for k in range(3):
        try:
            r=requests.get('https://dataportal.eso.org/dataPortal/soda/sync',params=dict(ID=i,CIRCLE=f'{RA} {DE} {rad}'),timeout=60); r.raise_for_status()
            h=fits.open(io.BytesIO(r.content)); b=[x for x in h if x.data is not None and x.data.ndim==2][0]; p=h[0].header; q=b.header
            o=dict(img=b.data.astype('f4'),hdr=q.tostring(),zp=q.get('PHOTZP',p.get('PHOTZP')),mz=q.get('MAGZPT',p.get('MAGZPT')),exp=p.get('EXPTIME'),see=q.get('SEEING',p.get('PSF_FWHM'))); pickle.dump(o,open(fn,'wb')); return o
        except Exception as ex_: er=repr(ex_)[:150]
    return dict(err=er)
with ThreadPoolExecutor(8) as ex: R=list(ex.map(cut,sel.dp_id))
sel['o']=R
def ap(o,ra,de,r=2.2):
    w=WCS(fits.Header.fromstring(o['hdr'])); x,y=[float(v) for v in w.all_world2pix(ra,de,0)]; im=o['img']; yy,xx=np.indices(im.shape); s=.34; rr=np.hypot(xx-x,yy-y); return rr,im,x,y
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
q=sel[[('img' in o) for o in sel.o]].sort_values(['filter','yr']); print(len(q),[o.get('err') for o in sel.o if 'err' in o][:4]); 
fig,ax=plt.subplots(5,9,figsize=(22,12.5)); 
for a,x in zip(ax.ravel(),q.itertuples()):
    im=x.o['img']; w=WCS(fits.Header.fromstring(x.o['hdr'])); X,Y=[float(v) for v in w.all_world2pix(RA,DE,0)]; h=30
    md=np.nanmedian(im); a.imshow(np.arcsinh((im-md)/(3*1.48*np.nanmedian(abs(im-md)))),cmap='gray',origin='lower',vmin=-.3,vmax=5); a.set_xlim(X-h,X+h); a.set_ylim(Y-h,Y+h); a.plot([X-9,X-4],[Y,Y],c='r'); a.plot([X+4,X+9],[Y,Y],c='r'); a.set_title(f"{x.filter} {x.yr:.2f} zp{x.o['zp']}",fontsize=8); a.axis('off')
fig.tight_layout(); fig.savefig('v.png',dpi=55); plt.close(fig)


# %% cell 11

def pick(f,yrs):
    z=q[q['filter']==f]; return [z.iloc[int(np.argmin(abs(z.yr-y)))] for y in yrs]
L=pick('Ks',[2015.61,2016.547,2017.474,2017.494,2018.288,2018.395,2018.66,2019.62])+pick('J',[2015.706,2018.622,2018.649,2019.145,2019.184])+pick('H',[2010.4,2015.706,2018.622])
fig,ax=plt.subplots(2,8,figsize=(24,6.6))
for a,x in zip(ax.ravel(),L):
    im=x.o['img']; w=WCS(fits.Header.fromstring(x.o['hdr'])); X,Y=[float(v) for v in w.all_world2pix(RA,DE,0)]; h=30
    md=np.nanmedian(im); a.imshow(np.arcsinh((im-md)/(3*1.48*np.nanmedian(abs(im-md)))),cmap='gray',origin='lower',vmin=-.3,vmax=5); a.set_xlim(X-h,X+h); a.set_ylim(Y-h,Y+h); a.plot([X-9,X-4],[Y,Y],c='r'); a.plot([X+4,X+9],[Y,Y],c='r'); a.set_title(f"{x['filter']} {x.yr:.2f}"); a.axis('off')
fig.tight_layout(); fig.savefig('v.png',dpi=60); plt.close(fig)
P,S=sortall(); print(len(P),P.stars.sum(),S.kind.value_counts().to_dict()); new()


# %% cell 12

SC={}
def older(x):
    k=NM(x.ra,x.dec)
    if k in SC: return SC[k]
    o={}
    for s,c in (('II/246/out','Kmag'),('II/293/glimpse','3.6mag'),('II/328/allwise','W1mag'),('II/363/unwise','FW1')):
        v=viz(s,x.ra,x.dec,3.0,f'_r,{c}'); o[c]=None if v is None else [(float(r['_r']),float(r[c])) for r in v if r.get(c)]
    SC[k]=o; return o
P,S=sortall(); q=S[S.kind.isin(['appear','flare'])]
with ThreadPoolExecutor(10) as ex: list(ex.map(older,q.itertuples())); list(ex.map(known,q.itertuples()))
def real(x):
    o=SC[NM(x.ra,x.dec)]; w=x.w1
    b=[m for c in ('Kmag','3.6mag','W1mag') for r,m in (o[c] or []) if r<2.5]; return (min(b)-w if b else 99)
for x in q.itertuples():
    r=real(x)
    if x.kind=='flare' or r>1.0: print(NM(x.ra,x.dec),x.kind,'amp',x.amp,'n',x.n,'older-now',round(r,2),KN[NM(x.ra,x.dec)],[(a[0]-2000,a[1],a[2],a[3]) for a in x.h][:6] if x.kind=='appear' else '')
print(len(P),S.kind.value_counts().to_dict())


# %% cell 13

v=viz('II/387/virac2',RA,DE,35,'srcid,RAJ2000,DEJ2000,pmRA,pmDE,Jmag,Hmag,Ksmag'); VC=pd.DataFrame(v)
for c in VC.columns: VC[c]=pd.to_numeric(VC[c],errors='coerce')
VC=VC[VC.Ksmag.notna()&(VC.Ksmag<18.6)]; print(len(VC))
from scipy.optimize import minimize
def moff(rr2,f,b=2.8): a2=(f/2)**2/(2**(1/b)-1); return (1+rr2/a2)**-b
def scene(o,band,yr,extra,H=26):
    w=WCS(fits.Header.fromstring(o['hdr'])); im=o['img'].astype(float); dt=yr-2014
    V=VC[VC[band+'mag'].notna()|(band!='Ks')]; r_=V.RAJ2000+V.pmRA.fillna(0)*dt/3.6e6/np.cos(np.radians(DE)); d_=V.DEJ2000+V.pmDE.fillna(0)*dt/3.6e6
    x,y=w.all_world2pix(r_,d_,0); ex=[w.all_world2pix(a,b,0) for a,b in extra]; X0,Y0=[float(t) for t in w.all_world2pix(RA,DE,0)]
    k=(abs(x-X0)<H+8)&(abs(y-Y0)<H+8); x,y=x[k],y[k]; V=V[k]; yy,xx=np.indices(im.shape); m=(abs(xx-X0)<H)&(abs(yy-Y0)<H)&np.isfinite(im); yy,xx,D=yy[m],xx[m],im[m]
    sat=np.nanpercentile(im,99.9); 
    def sol(p):
        A=[moff((xx-a-p[1])**2+(yy-b-p[2])**2,p[0]) for a,b in zip(x,y)]+[moff((xx-a-p[1])**2+(yy-b-p[2])**2,p[0]) for a,b in ex]+[np.ones_like(D),(xx-X0)/H,(yy-Y0)/H]; A=np.array(A).T
        sg=np.sqrt(abs(D-np.median(D))*.03*1+ (1.48*np.median(abs(D-np.median(D))))**2+ (.03*(D-np.median(D)))**2)
        co,_,_,_=np.linalg.lstsq(A/sg[:,None],D/sg,rcond=None); res=(D-A@co)/sg; return co,(res**2).mean(),A/sg[:,None]
    r=minimize(lambda p:sol(p)[1],[2.6,0,0],method='Nelder-Mead',options=dict(xatol=.02,fatol=.002,maxiter=60)); co,c2,A=sol(r.x); er=np.sqrt(np.diag(np.linalg.pinv(A.T@A))*c2)
    n=len(x); mg=V[band+'mag'].values; fl=co[:n]; g=(fl>8*er[:n])&np.isfinite(mg)&(mg>12.2); zp=np.median(mg[g]+2.5*np.log10(fl[g])); sc=1.48*np.median(abs(mg[g]+2.5*np.log10(fl[g])-zp))
    return dict(p=r.x,c2=c2,zp=zp,sc=sc,ng=int(g.sum()),f=co[n:n+len(ex)]*10**(-.4*zp),e=er[n:n+len(ex)]*10**(-.4*zp))
# empty spots: at least 1.1 arcsec from any catalogued star, within 7 arcsec
rg_=np.random.default_rng(1); EM=[]
while len(EM)<8:
    a=RA+rg_.uniform(-8,8)/3600/np.cos(np.radians(DE)); b=DE+rg_.uniform(-8,8)/3600
    if (np.hypot((VC.RAJ2000-a)*np.cos(np.radians(DE)),VC.DEJ2000-b)*3600).min()>1.1 and np.hypot((RA-a)*np.cos(np.radians(DE)),DE-b)*3600>2: EM.append((a,b))
print('target nearest star',(np.hypot((VC.RAJ2000-RA)*np.cos(np.radians(DE)),VC.DEJ2000-DE)*3600).min())
OUT=[]
mags=lambda f,e:(f"{-2.5*np.log10(f):.2f}+-{1.086*e/f:.2f}" if f>3*e else f">{-2.5*np.log10(max(f,0)+3*e):.2f}")
tt=time.time()
for x in q_ if 'q_' in globals() else q.itertuples(): pass
QV=sel[[('img' in o) for o in sel.o]].sort_values('yr'); QV=QV[~QV['filter'].isna()]
def one(x):
    if 2017<x.yr<2018: return None
    try: r=scene(x.o,x.filter,x.yr,[(RA,DE)]+EM); return (x.filter,round(x.yr,3),mags(r['f'][0],r['e'][0]),r)
    except Exception as ex_: return (x.filter,x.yr,repr(ex_)[:80],None)
J_=[x for x in QV.itertuples() if x.yr>2016.4 or x.filter!='Ks']+[x for x in QV.itertuples() if x.filter=='Ks' and x.yr<=2016.4][:12]
from concurrent.futures import ThreadPoolExecutor as TP
with TP(3) as ex: OUT=[o for o in ex.map(one,J_) if o]
for o in OUT: print(o[0],o[1],o[2],None if o[3] is None else (o[3]['p'].round(2),round(o[3]['c2'],2),round(o[3]['zp'],2),round(o[3]['sc'],2),'empty', [round(float(f/o[3]['e'][0]),1) for f in o[3]['f']]))
print(time.time()-tt)


# %% cell 14

# wing matching in pawprints and tiles of June 2017
z=e[(e.yr>2017)&(e.yr<2018)&(e['filter']=='Ks')]; print(z[['dp_id','yr','dataproduct_subtype']].to_string())
def cut2(i,a,b,rad):
    r=requests.get('https://dataportal.eso.org/dataPortal/soda/sync',params=dict(ID=i,CIRCLE=f'{a} {b} {rad}'),timeout=60); r.raise_for_status(); h=fits.open(io.BytesIO(r.content)); x=[t for t in h if t.data is not None and t.data.ndim==2][0]; return x.data.astype(float),WCS(x.header)
B2=viz('II/246/out',RA,DE,300,'RAJ2000,DEJ2000,Jmag,Hmag,Kmag,Qflg'); B2=pd.DataFrame(B2); 
for c in ('RAJ2000','DEJ2000','Jmag','Hmag','Kmag'): B2[c]=pd.to_numeric(B2[c],errors='coerce')
br=B2[(B2.Kmag<9.3)].sort_values('Kmag'); print(br.head(20).to_string())
def ring(im,w,a,b,rs):
    X,Y=[float(t) for t in w.all_world2pix(a,b,0)]; yy,xx=np.indices(im.shape); r=np.hypot(xx-X,yy-Y)*.34 if abs(w.wcs.cd[0,0] if w.wcs.has_cd() else w.wcs.cdelt[0])*3600<.36 else np.hypot(xx-X,yy-Y)*abs(w.wcs.cdelt[0])*3600
    bg=np.nanmedian(im); return np.array([np.nanpercentile(im[(r>=p)&(r<q_)],35) if ((r>=p)&(r<q_)).sum()>8 else np.nan for p,q_ in rs])
rs=[(3,4),(4,5),(5,6),(6,7.5),(7.5,9),(9,11)]
RES={}
for i in z[z.dataproduct_subtype.isna()].dp_id:
    im,w=cut2(i,RA,DE,.085); bg=np.nanpercentile(im,20); T=ring(im,w,RA,DE,rs)-bg; o=[]
    for b in br.itertuples():
        C=ring(im,w,b.RAJ2000,b.DEJ2000,rs)-bg; o.append((round(b.Kmag,2),(b.Kmag-2.5*np.log10(T/C)).round(2)))
    RES[i]=o; print(i,T.round(0)); [print('  ',*p) for p in o[:14]]
fd=f if isinstance(f,pd.DataFrame) else cone(RA,DE,cols="mjd,scan_id,frame_num,w1mpro",rad=25)
u=fd.drop_duplicates(['scan_id','frame_num']); hh=2000+(u.mjd-51544)/365.25; print('exposures near spot per half-year',hh.round(1).value_counts().sort_index().to_dict())
p=int(hp.ang2pix(2**12,RA,DE,nest=True,lonlat=True))
for _ in range(3):
    t=tap4(f"select source_id,ra,dec,phot_g_mean_mag,phot_g_n_obs,phot_variable_flag from gaiadr4.gaia_source where source_id between {p<<35} and {(p<<35)+2**35-1} and ra between {RA-.0012} and {RA+.0012} and dec between {DE-.001} and {DE+.001}")
    if 'SERVICE ERROR' not in t and 'ERROR' not in t[:600]: break
    time.sleep(6)
print(t[:900])


# %% cell 15

P,S=sortall(); print(len(P),P.stars.sum(),S.kind.value_counts().to_dict())
import re
q=S[(S.kind=='flare')|((S.kind=='appear')&(S.amp>=.15))]; q=q[[NM(a,b) not in SC for a,b in zip(q.ra,q.dec)]]
with ThreadPoolExecutor(12) as ex: list(ex.map(known,q.itertuples())); list(ex.map(older,q.itertuples()))
def strong(S):
    q=S[(S.kind=='flare')|(S.kind=='appear')].copy(); q['nm']=[NM(a,b) for a,b in zip(q.ra,q.dec)]
    q['old']=[real(x) if x.nm in SC else np.nan for x in q.itertuples()]; return q
def lt(x):  # Mira-like when it is high in more than two separate spells
    w=np.array([a[1] for a in x.h]); b=np.median(w); lo=w<b-.45*x.amp; return int(((~lo[:-1])&lo[1:]).sum()+lo[0]) if len(w)>1 else 1
Q_=strong(S); Q_['spells']=[lt(x) for x in Q_.itertuples()]
for x in Q_[((Q_.kind=='flare')&(Q_.spells<=1)&(Q_.amp>=1.5))|((Q_.kind=='appear')&(Q_.amp>=.3)&(Q_.old>1))].sort_values('amp',ascending=False).itertuples():
    print('*',x.nm,f'{x.ra:.5f} {x.dec:.5f}',x.kind,x.amp,'old',round(x.old,1) if x.old==x.old else '-',f'red {x.red_neighbours}/{x.exp_red:.0f}',KN.get(x.nm)); print('   ',' '.join(f"{a-2000:.1f}:{b}/{c}" for a,b,c,n in x.h))


# %% cell 16
import sys,runpy
sys.argv=['vl.py','262.08926','-34.31300']; runpy.run_path('/tmp/lit/vl.py')

# %% cell 17

import inspect
for f in (known,older,eso,cut,cut2,ring,cone): 
    s=inspect.getsource(f); print(s[:1300]); print('---')
r2,d2=270.00805,-22.92980
x=[y for y in S.itertuples() if NM(y.ra,y.dec)=='J180001.93-225547.27']; print(x[0] if x else None)


# %% cell 18

a2,b2=270.00805,-22.92980
J=[]
def f1(): 
    d=cone(a2,b2,rad=6,cols="mjd,w1mpro,w2mpro,ra,dec,w1sat,w2sat,ph_qual,cc_flags,qual_frame,nb"); return d
def f2(): return viz('B/vsx/vsx',a2,b2,120,'Name,Type,Period,_r')
def f3(): return viz('II/348/vvv2',a2,b2,4,'_r,Jmag3,Hmag3,Ksmag3')
def f4(): return viz('II/246/out',a2,b2,12,'_r,Jmag,Hmag,Kmag')
def f5(): return eso(f"SELECT dp_id,t_min,em_min,em_max,obs_collection,dataproduct_type FROM ivoa.ObsCore WHERE CONTAINS(POINT('ICRS',{a2},{b2}),s_region)=1 AND instrument_name='VIRCAM' AND dataproduct_type='image'")
def f6(): return viz('II/293/glimpse',a2,b2,6,'_r,3.6mag,4.5mag,5.8mag')
with ThreadPoolExecutor(6) as ex: F=[ex.submit(f) for f in (f1,f2,f3,f4,f5,f6)]; F=[(lambda g:(g.exception() or g.result()))(g) for g in F]
d=F[0]; print(d.sort_values('mjd').to_string() if isinstance(d,pd.DataFrame) and len(d)<140 else d)
for g in F[1:4]+F[5:]: print(g)
E2=F[4]; print(E2.groupby([(E2.t_min//200)*200,E2.em_min.round(8)]).size() if isinstance(E2,pd.DataFrame) and len(E2) else E2)
x=AL.assign(dd=np.hypot((AL.RaDeg-a2)*np.cos(np.radians(b2)),AL.DecDeg-b2)*3600).nsmallest(3,'dd'); print(x[[c for c in AL.columns][:9]+['dd']].to_string())


# %% cell 19

d=F[0]; d=d[(d.dist<3)]; d['h']=half(d.mjd) if not isinstance(half(57279.),str) else 0
print(d.groupby((d.mjd//100)*100)[['mjd','w1mpro','w2mpro','w1sat','w2sat','ra','dec']].median().round(5).to_string())
K2=E2[E2.em_min>1.9e-6].sort_values('t_min').copy(); print(K2.dp_id.head(3).tolist()); print(np.unique((K2.t_min).round(0)).astype(int))
r=requests.get('https://archive.eso.org/tap_obs/sync',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',MAXREC=3000,QUERY=f"SELECT dp_id,t_min,em_min,s_fov,t_exptime,abmaglim,obs_collection FROM ivoa.ObsCore WHERE CONTAINS(POINT('ICRS',{a2},{b2}),s_region)=1 AND instrument_name='VIRCAM' AND dataproduct_type='image'"),timeout=60); E3=pd.read_csv(io.StringIO(r.text)); print(E3.groupby([E3.s_fov.round(1),E3.t_exptime]).size())
def nearest(t,b=1.99e-6): 
    q0=E3[(abs(E3.em_min-b)<1e-8)]; q0=q0.assign(k=abs(q0.t_min-t)); return q0.sort_values(['k','abmaglim']).iloc[0]
ks=E3[abs(E3.em_min-1.99e-6)<1e-8].sort_values('t_min'); ks['day']=ks.t_min.round(0); U=ks.sort_values('abmaglim',ascending=False).drop_duplicates('day').sort_values('t_min'); print(len(U))
want=[55300,55800,56200,56800,57000]; near=U[(U.t_min>57150)]; pick=pd.concat([U.iloc[[int(abs(U.t_min-w).argmin())]] for w in want]+[near]).drop_duplicates('dp_id').sort_values('t_min'); print(len(pick)); 
def g(i):
    for k in range(3):
        try: return cut2(i,a2,b2,0.006)
        except Exception as e_: er=repr(e_)[:80]
    return er
with ThreadPoolExecutor(10) as ex: C2=dict(zip(pick.dp_id,ex.map(g,pick.dp_id)))
print({k:v for k,v in C2.items() if isinstance(v,str)})
import matplotlib.pyplot as plt
ok=[p for p in pick.itertuples() if not isinstance(C2[p.dp_id],str)]; n=len(ok); fig,ax=plt.subplots(-(-n//8),8,figsize=(16,2.15*-(-n//8))); 
for a_ in np.ravel(ax): a_.axis('off')
for a_,p in zip(np.ravel(ax),ok):
    im,w=C2[p.dp_id]; X,Y=[float(t) for t in w.all_world2pix(a2,b2,0)]; m=np.nanmedian(im); s_=1.48*np.nanmedian(abs(im-m)); a_.imshow(np.arcsinh((im-m)/s_/3),cmap='gray',origin='lower',vmin=-1,vmax=6); a_.plot(X,Y,'o',mfc='none',mec='r',ms=14); a_.set_xlim(X-30,X+30); a_.set_ylim(Y-30,Y+30); a_.set_title(f'{2000+(p.t_min-51544.5)/365.25:.3f}',fontsize=9)
fig.savefig('v2.png',dpi=70,bbox_inches='tight'); plt.close(fig)


# %% cell 20

def vraw(c,a,b,r=8):
    t=requests.get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv',params={'-source':c,'-c':f'{a}{b:+}','-c.rs':r,'-out.all':'','-out.add':'_r'},timeout=50).text
    L=[l for l in t.splitlines() if l and l[0]!='#']; 
    if len(L)<4: return []
    h=L[0].split('\t'); return [dict(zip(h,l.split('\t'))) for l in L[3:]]
C_=['J/A+A/680/A92/table3','J/A+A/689/A196/table6','J/ApJ/893/65/table2','II/387/virac2','II/311/wise','II/328/allwise']
with ThreadPoolExecutor(6) as ex: R_=dict(zip(C_,ex.map(lambda c:vraw(c,a2,b2,6),C_)))
for c in C_:
    for z in R_[c]:
        if c=='II/387/virac2': print({k:v.strip() for k,v in z.items() if k in('_r','RA_ICRS','DE_ICRS','Jmag','Hmag','Ksmag','pmRA','pmDE','VIRAC2','e_Ksmag','Nobs','plx')} )
        else: print(c,{k:v.strip() for k,v in z.items() if v.strip()})
d=F[0]; d=d[(d.dist<3)]
print(d.groupby((d.mjd//100)*100)[['mjd','w1mpro','w2mpro','w1sat','w2sat','ra','dec']].median().round(5).to_string())
r=requests.get('https://archive.eso.org/tap_obs/sync',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',MAXREC=3000,QUERY=f"SELECT dp_id,t_min,em_min,s_fov,t_exptime,abmaglim,obs_collection FROM ivoa.ObsCore WHERE CONTAINS(POINT('ICRS',{a2},{b2}),s_region)=1 AND instrument_name='VIRCAM' AND dataproduct_type='image'"),timeout=60); E3=pd.read_csv(io.StringIO(r.text)); print(E3.groupby([E3.s_fov.round(1),E3.t_exptime]).size())
ks=E3[abs(E3.em_min-1.99e-6)<1e-8].sort_values('t_min'); ks['day']=ks.t_min.round(0); U=ks.sort_values('abmaglim',ascending=False).drop_duplicates('day').sort_values('t_min'); print(len(U), U.t_min.round(1).tolist())
want=[55300,55800,56200,56800,57000]; near=U[(U.t_min>57150)]; pick=pd.concat([U.iloc[[int(abs(U.t_min-w).argmin())]] for w in want]+[near]).drop_duplicates('dp_id').sort_values('t_min'); print(len(pick)); 
def g(i):
    er='?'
    for k in range(2):
        try: return cut2(i,a2,b2,0.006)
        except Exception as e_: er=repr(e_)[:80]
    return er
with ThreadPoolExecutor(12) as ex: C2=dict(zip(pick.dp_id,ex.map(g,pick.dp_id)))
print({k:v for k,v in C2.items() if isinstance(v,str)})
import matplotlib.pyplot as plt
def strip(pick,fn):
    ok=[p for p in pick.itertuples() if not isinstance(C2[p.dp_id],str)]; n=len(ok); fig,ax=plt.subplots(-(-n//8),8,figsize=(16,2.15*-(-n//8))); 
    for a_ in np.ravel(ax): a_.axis('off')
    for a_,p in zip(np.ravel(ax),ok):
        im,w=C2[p.dp_id]; X,Y=[float(t) for t in w.all_world2pix(a2,b2,0)]; m=np.nanmedian(im); s_=1.48*np.nanmedian(abs(im-m)); a_.imshow(np.arcsinh((im-m)/s_/3),cmap='gray',origin='lower',vmin=-1,vmax=6); a_.plot(X,Y,'o',mfc='none',mec='r',ms=14); a_.set_xlim(X-30,X+30); a_.set_ylim(Y-30,Y+30); a_.set_title(f'{2000+(p.t_min-51544.5)/365.25:.3f}',fontsize=9)
    fig.savefig(fn,dpi=70,bbox_inches='tight'); plt.close(fig)
strip(pick,'v2.png')


# %% cell 21

# position of the light from the 2016.54 VISTA picture minus an earlier one, and brightness of what remains
def ref(im,w,a,b,rad=1.0):
    X,Y=[float(t) for t in w.all_world2pix(a,b,0)]; sc=.34 if abs(np.linalg.det(w.pixel_scale_matrix))**.5*3600>.3 else .2
    sc=abs(np.linalg.det(w.pixel_scale_matrix))**.5*3600; yy,xx=np.indices(im.shape); r=np.hypot(xx-X,yy-Y)*sc
    if not(5<X<im.shape[1]-5 and 5<Y<im.shape[0]-5): return np.nan
    k=np.clip(rad/sc+.5-r/sc,0,1); return (np.where(np.isfinite(im),im,0)*k).sum()-np.nanmedian(im)*k.sum()
v=vraw('II/387/virac2',a2,b2,22); V2=pd.DataFrame([dict(ra=float(z.get('RAJ2000') or z.get('RA_ICRS') or z.get('_RA.icrs') or 'nan') if True else 0,Ks=float(z['Ksmag'] or 'nan') if z['Ksmag'].strip() else np.nan,r=float(z['_r'])) for z in v]) ; print(list(v[0])[:14]); 
print(vraw('J/ApJ/893/65/table2',a2,b2,6)[0]); 
for c in ('I/355/gaiadr3','II/349/ps1','II/386/vphasplus32','II/293/glimpse'):
    for z in vraw(c,a2,b2,2.5): print(c,{k:x.strip() for k,x in z.items() if x.strip() and any(s in k for s in('_r','Gmag','pmRA','pmDE','Plx','rmag','imag','zmag','ymag','objID','Source','36mag','3.6mag','mag'))and not k.startswith(('e_','q_','o_'))} if c!='x' else 0)


# %% cell 22

for z in vraw('II/386/vphasplus32',a2,b2,1): print({k:x.strip() for k,x in z.items() if x.strip()})
q0=E3[(E3.t_min>57150)&(E3.t_min<57700)]; print(q0.assign(b=(q0.em_min*1e6).round(2))[['t_min','b','s_fov','t_exptime']].to_string())
print(eso(f"SELECT instrument_name,em_min,t_min,t_exptime,dp_id FROM ivoa.ObsCore WHERE CONTAINS(POINT('ICRS',{a2},{b2}),s_region)=1 AND dataproduct_type='image' AND t_min>57100 AND instrument_name<>'VIRCAM'").to_string())
print(inspect.getsource(scene)); print(type(OUT), OUT[:3] if isinstance(OUT,list) else OUT.head(30))
print(sorted(n for n,v in globals().items() if callable(v) and getattr(v,'__module__',None)=='__main__'))
print(open('/tmp/lit/moc.out').read()[:200])
print([x for x in S[(S.kind=='appear')|(S.kind=='flare')].itertuples()][0]._fields); print(len(P))


# %% cell 23

RA1,DE1,VC1=RA,DE,VC
tm=pd.DataFrame(viz('II/246/out',a2,b2,900,'RAJ2000,DEJ2000,Jmag,Hmag,Kmag,Qflg')); 
for c in ('RAJ2000','DEJ2000','Jmag','Hmag','Kmag'): tm[c]=pd.to_numeric(tm[c],errors='coerce')
print(len(tm), tm.Kmag.min())
rs=[(1.5,2.5),(3,4),(4,5),(5,6)]
def prof(i,a,b):
    for k in range(2):
        try: im,w=cut2(i,a,b,0.006); return ring(im,w,a,b,rs)
        except Exception as e_: pass
    return np.full(4,np.nan)
ep=[(1.99,t) for t in (57224.264,57265.1537,57268.154,57269.113,57272.1026,57273.1409,57288.0633)]+[(1.5,57288.0609),(1.17,57288.0656),(0.97,57267.0756),(0.83,57267.0788),(0.97,57308.018),(0.83,57170.351)]
G=[]
for b_,t in ep:
    q0=E3[(abs(E3.em_min*1e6-b_)<.01)&(abs(E3.t_min-t)<.003)&(E3.s_fov>1.8)]; 
    if len(q0): G.append((b_,t,q0.dp_id.iloc[0]))
print(len(G)); band={1.99:'Kmag',1.5:'Hmag',1.17:'Jmag'}
def comp(b_,lo,hi,n=14): 
    c=band.get(b_,'Jmag'); x=tm[(tm[c]>lo)&(tm[c]<hi)].copy(); x['d']=np.hypot((x.RAJ2000-a2)*.921,x.DEJ2000-b2); return x[(x.d>.012)].nsmallest(n,'d')
jobs=[]; 
for b_,t,i in G:
    jobs.append((b_,t,i,a2,b2,np.nan)); c=comp(b_,3,9 if b_>1.4 else 10.5); jobs+=[(b_,t,i,x.RAJ2000,x.DEJ2000,x[band.get(b_,'Jmag')]) for _,x in c.iterrows()]
t0=time.time()
with ThreadPoolExecutor(20) as ex: Pf=list(ex.map(lambda j:prof(j[2],j[3],j[4]),jobs))
print(round(time.time()-t0),len(jobs)); GL=pd.DataFrame([(j[0],j[1],j[3],j[4],j[5],*p) for j,p in zip(jobs,Pf)],columns=['b','t','ra','dec','m','r1','r2','r3','r4'])
for (b_,t),g_ in GL.groupby(['b','t'],sort=False):
    T=g_[g_.m.isna()].iloc[0]; c=g_[g_.m.notna()]; o=[]
    for k in ('r2','r3','r4'):
        z=c.m+2.5*np.log10(c[k].where(c[k]>0)); f_=-2.5*np.log10(T[k])+np.nanmedian(z) if T[k]>0 else np.nan; o.append(f'{f_:.2f}±{1.48*np.nanmedian(abs(z-np.nanmedian(z))):.2f}')
    print(b_,t,band.get(b_,'Jmag(ref)'),len(c),c.m.min(),o,'raw',T[['r1','r2','r3','r4']].round(0).tolist())


# %% cell 24

RA,DE=270.00809,-22.92984
v=pd.DataFrame(vraw('II/387/virac2',a2,b2,22))
VC=pd.DataFrame({c:pd.to_numeric(v[c],errors='coerce') for c in ['RAJ2000','DEJ2000','pmRA','pmDE','Jmag','Hmag','Ksmag']}); VC=VC[(VC.pmRA.abs()<60)|VC.pmRA.isna()]; print(len(VC),VC1.columns.tolist()[:12])
e2=E3[(E3.s_fov>1.8)].copy(); sel2=pd.concat([e2[(abs(e2.em_min-1.99e-6)<1e-8)&((e2.t_min>57500)|((e2.t_min>56900)&(e2.t_min<57200))|(e2.t_min<55300))],e2[(abs(e2.em_min-1.17e-6)<1e-8)&((e2.t_min>57500)|(e2.t_min<55400))],e2[(abs(e2.em_min-1.5e-6)<1e-8)&((e2.t_min>57500)|(e2.t_min<55400))]]); print(len(sel2))
with ThreadPoolExecutor(12) as ex: O2=list(ex.map(cut,sel2.dp_id))
dV=np.hypot((VC.RAJ2000-RA)*np.cos(np.radians(DE)),VC.DEJ2000-DE)*3600; rng=np.random.default_rng(5); emp=[]
while len(emp)<8:
    a,b=RA+rng.uniform(-6,6)/3600/np.cos(np.radians(DE)),DE+rng.uniform(-6,6)/3600
    if (np.hypot((VC.RAJ2000-a)*np.cos(np.radians(DE)),VC.DEJ2000-b)*3600).min()>.95 and np.hypot((a-RA)*.92,b-DE)*3600>2: emp.append((a,b))
OUT2=[]
for p,o in zip(sel2.itertuples(),O2):
    if 'err' in o: print(o); continue
    bn={1.99:'Ks',1.5:'H',1.17:'J'}[round(p.em_min*1e6,2)]; yr=2000+(p.t_min-51544.5)/365.25
    try: s_=scene(o,bn,yr,[(RA,DE)]+emp)
    except Exception as ex_: print(bn,yr,repr(ex_)[:80]); continue
    f_,e_=s_['f'][0],s_['e'][0]; m=-2.5*np.log10(f_) if f_>3*e_ else -2.5*np.log10(max(f_,0)+3*e_); OUT2.append((bn,yr,f_>3*e_,m,1.086*e_/f_ if f_>3*e_ else np.nan,f_/e_,s_['zp'],s_['ng'],(s_['f'][1:]/s_['e'][1:]).round(1)))
    q9=OUT2[-1]; print(bn,round(yr,3),('' if q9[2] else '>')+f'{m:.2f}',f'±{q9[4]:.2f} snr {q9[5]:.1f} ng {q9[7]}',q9[8])
RA,DE,VC=RA1,DE1,VC1


# %% cell 25

import requests,io,numpy as np,matplotlib.pyplot as plt
from astropy.io import fits; from astropy.wcs import WCS
from concurrent.futures import ThreadPoolExecutor
a2,b2=270.00809,-22.92984
r=requests.get('https://archive.eso.org/tap_obs/sync',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=f"SELECT em_min,t_min,dp_id,obs_title FROM ivoa.ObsCore WHERE INTERSECTS(CIRCLE('ICRS',{a2},{b2},0.002),s_region)=1 AND dataproduct_type='image' AND instrument_name='OMEGACAM'"),timeout=60).text; print(r[:3000])
L=[l.split(',') for l in r.strip().splitlines()[1:]]
def g(l):
    try:
        x=requests.get('https://dataportal.eso.org/dataPortal/soda/sync',params=dict(ID=l[2],CIRCLE=f'{a2} {b2} 0.005'),timeout=50); h=fits.open(io.BytesIO(x.content)); q=[t for t in h if t.data is not None and t.data.ndim==2][0]; return q.data.astype(float),WCS(q.header)
    except Exception as e: return repr(e)[:80]
with ThreadPoolExecutor(8) as ex: I=list(ex.map(g,L))
fig,ax=plt.subplots(1,max(2,len(L)),figsize=(3*len(L),3.3))
for a,l,o in zip(ax,L,I):
    if isinstance(o,str): print(l,o); continue
    im,w=o; X,Y=[float(t) for t in w.all_world2pix(a2,b2,0)]; N=[float(t) for t in w.all_world2pix(270.00777,-22.9295,0)]; m=np.nanmedian(im); s=1.48*np.nanmedian(abs(im-m)); a.imshow(im,cmap='gray',origin='lower',vmin=m-2*s,vmax=m+12*s); a.plot(X,Y,'o',mfc='none',mec='r',ms=16); a.plot(*N,'x',c='c'); a.set_xlim(X-30,X+30); a.set_ylim(Y-30,Y+30); a.set_title(l[0]+' '+l[1][:8],fontsize=8)
    j,i=int(round(Y)),int(round(X)); print(l[0],l[1],'peak at spot in sigma',round(np.nanmax(im[j-1:j+2,i-1:i+2]-m)/s,1))
fig.savefig('.cache/e13/om.png',dpi=60); plt.close(fig)


# %% cell 26

import requests,numpy as np
a2,b2=270.00809,-22.92984
def V(c,r,cols):
    t=requests.get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv',params={'-source':c,'-c':f'{a2}{b2:+}','-c.rs':r,'-out':cols,'-out.max':3000},timeout=60).text
    L=[l.split('\t') for l in t.splitlines() if l and l[0]!='#']; return [dict(zip(L[0],x)) for x in L[3:]]
v=V('II/386/vphasplus32',40,'RAJ2000,DEJ2000,iap3,Haap3,rap3,rBap3,prim'); g=V('I/355/gaiadr3',40,'RA_ICRS,DE_ICRS,Gmag,RPmag'); f=lambda s:float(s) if s.strip() else np.nan
ga=np.array([[f(x['RA_ICRS']),f(x['DE_ICRS']),f(x['RPmag'])] for x in g]); D=[]
for x in v:
    a,b,i=f(x['RAJ2000']),f(x['DEJ2000']),f(x['iap3']); 
    if not i<18.5: continue
    dx,dy=(a-ga[:,0])*3600*np.cos(np.radians(b2)),(b-ga[:,1])*3600; k=np.hypot(dx,dy).argmin(); D.append((dx[k],dy[k],i-ga[k,2],a,b,i))
D=np.array(D); print(len(v),len(D),np.median(D[:,:3],0),D[np.hypot(D[:,0],D[:,1])>.6])
for x in v:
    if abs(f(x['RAJ2000'])-a2)<.001 and abs(f(x['DEJ2000'])-b2)<.001: print(x)
print([y for y in ga if abs(y[0]-a2)<.001 and abs(y[1]-b2)<.001])


# %% cell 27

import requests,io,re,numpy as np,csv,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS; from concurrent.futures import ThreadPoolExecutor
P={'Sco2017':(262.08926,-34.31300),'Sgr2015':(270.00810,-22.92984)}
def lst(a,b):
    q=f"SELECT p.productID,a.uri,p.time_bounds_lower FROM caom2.Observation o JOIN caom2.Plane p ON o.obsID=p.obsID JOIN caom2.Artifact a ON a.planeID=p.planeID WHERE o.collection='VLASS' AND INTERSECTS(CIRCLE('ICRS',{a},{b},0.002),p.position_bounds)=1 AND a.uri LIKE '%tt0.subim.fits'"
    return [r for r in csv.DictReader(io.StringIO(requests.get('https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/argus/sync',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q),timeout=60).text))]
def g(z):
    n,(a,b),r=z; f=r['uri'].split('/')[-1]; m=re.match(r'(VLASS[\d.]+)\.(ql|se)\.(T\d+t\d+)\.',f); base=f.replace('.pbcor.tt0.subim.fits','')
    for ep in (m[1],m[1]+'v2'):
        u=f'https://archive-new.nrao.edu/vlass/quicklook/{ep}/{m[3]}/{base}/{f}' if m[2]=='ql' else None
        if not u: return n,f,'se'
        try:
            h=fits.open(u,use_fsspec=True)[0]; w=WCS(h.header).celestial; X,Y=[float(t) for t in w.all_world2pix(a,b,0)]; i,j=int(round(Y)),int(round(X)); im=np.array(h.section[0,0,i-60:i+61,j-60:j+61])*1e6; s=1.48*np.nanmedian(abs(im-np.nanmedian(im))); return n,f[:40],round(float(r['time_bounds_lower']),1),'at spot %.0f, peak within 1.5 arcsec %.0f, noise %.0f uJy'%(im[60,60],np.nanmax(im[58:63,58:63]),s)
        except Exception as e: er=repr(e)[:120]
    return n,f[:60],er
J=[(n,p,r) for n,p in P.items() for r in lst(*p)]; print(len(J))
with ThreadPoolExecutor(8) as ex:
    for o in ex.map(g,J): print(o)


# %% cell 28

import requests,io,re,numpy as np,csv,warnings,pickle; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS; from concurrent.futures import ThreadPoolExecutor
P={'Sco2017':(262.08926,-34.31300),'Sgr2015':(270.00810,-22.92984)}
def lst(a,b):
    q=f"SELECT p.productID,a.uri,p.time_bounds_lower FROM caom2.Observation o JOIN caom2.Plane p ON o.obsID=p.obsID JOIN caom2.Artifact a ON a.planeID=p.planeID WHERE o.collection='VLASS' AND INTERSECTS(CIRCLE('ICRS',{a},{b},0.002),p.position_bounds)=1 AND a.uri LIKE '%tt0.subim.fits'"
    return [r for r in csv.DictReader(io.StringIO(requests.get('https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/argus/sync',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q),timeout=60).text))]
def g(z):
    n,(a,b),r=z; f=r['uri'].split('/')[-1]; m=re.match(r'(VLASS[\d.]+)\.(ql|se)\.(T\d+t\d+)\.',f); base=f.replace('.pbcor.tt0.subim.fits',''); base=base.replace('.image','.image'); er=''
    for ep in (m[1],m[1]+'v2'):
        for bs in (base,base.replace('.iter1.image','')):
            u=f'https://archive-new.nrao.edu/vlass/quicklook/{ep}/{m[3]}/{bs}/{f}'
            try:
                x=requests.get(u,headers={'Range':'bytes=0-57599'},timeout=30)
                if x.status_code!=206: er+=f' {x.status_code}'; continue
                t=x.content; k=re.search(rb'END {77}',t).start(); hl=(k//2880+1)*2880; H=fits.Header.fromstring(t[:hl].decode()); w=WCS(H).celestial; nx,ny=H['NAXIS1'],H['NAXIS2']; X,Y=[float(v) for v in w.all_world2pix(a,b,0)]; i,j=int(round(Y)),int(round(X)); y0=i-60; 
                y=requests.get(u,headers={'Range':f'bytes={hl+4*nx*y0}-{hl+4*nx*(y0+121)-1}'},timeout=60).content; im=np.frombuffer(y,'>f4').reshape(121,nx)[:,j-60:j+61]*1e6; s=1.48*np.nanmedian(abs(im-np.nanmedian(im)))
                return n,f[:34],H.get('DATE-OBS','')[:10],round(float(np.nanmax(im[58:63,58:63]))),round(float(im[60,60])),round(float(s)),im
            except Exception as e: er+=repr(e)[:80]
    return n,f[:34],er
J=[(n,p,r) for n,p in P.items() for r in lst(*p)]
with ThreadPoolExecutor(8) as ex: R=list(ex.map(g,J))
pickle.dump(R,open('.cache/e13/vlass.pkl','wb')); print('name, picture, date, peak within 1.5 arcsec, at spot, noise (uJy)')
for o in R: print(o[:6])


# %% cell 29

RC={}
def prof2(j):
    b_,t,i,a,b,m=j
    for k in range(2):
        try:
            im,w=cut2(i,a,b,0.009); RC[(i,round(a,5))]=(im,w); X,Y=[float(v) for v in w.all_world2pix(a,b,0)]; sc=.34; yy,xx=np.indices(im.shape); r=np.hypot(xx-X,yy-Y)*sc; bg=np.nanpercentile(im[r>20],30); return ring(im-bg+np.nanmedian(im)*0,w,a,b,rs)*1.0 if False else np.array([np.nanpercentile(im[(r>=p)&(r<q_)],35)-bg for p,q_ in rs])
        except Exception as e_: pass
    return np.full(4,np.nan)
jobs2=[j for j in jobs if (j[1] in (57224.264,57268.154,57288.0633,57288.0609,57288.0656))]; print(len(jobs2)); t0=time.time()
with ThreadPoolExecutor(24) as ex: Pf2=list(ex.map(prof2,jobs2))
print(round(time.time()-t0)); GL2=pd.DataFrame([(j[0],j[1],j[3],j[4],j[5],*p) for j,p in zip(jobs2,Pf2)],columns=['b','t','ra','dec','m','r1','r2','r3','r4'])
for (b_,t),g_ in GL2.groupby(['b','t'],sort=False):
    T=g_[g_.m.isna()].iloc[0]; c=g_[g_.m.notna()]; o=[]
    for k in ('r2','r3','r4'):
        z=c.m+2.5*np.log10(c[k].where(c[k]>0)); f_=-2.5*np.log10(T[k])+np.nanmedian(z) if T[k]>0 else np.nan; o.append(f'{f_:.2f}±{1.48*np.nanmedian(abs(z-np.nanmedian(z))):.2f}')
    print(b_,t,len(c),o,'raw',T[['r1','r2','r3','r4']].round(1).tolist()); print('   comp',[(round(x.m,1),round(x.r2,1),round(x.r3,1)) for x in c.itertuples()])


# %% cell 30

import requests,io,re,numpy as np,csv,warnings,pickle; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS; from concurrent.futures import ThreadPoolExecutor
P={'Sco2017':(262.08926,-34.31300),'Sgr2015':(270.00810,-22.92984)}
def lst(a,b):
    q=f"SELECT p.productID,a.uri FROM caom2.Observation o JOIN caom2.Plane p ON o.obsID=p.obsID JOIN caom2.Artifact a ON a.planeID=p.planeID WHERE o.collection='VLASS' AND INTERSECTS(CIRCLE('ICRS',{a},{b},0.002),p.position_bounds)=1 AND a.uri LIKE '%tt0.subim.fits'"
    return [r for r in csv.DictReader(io.StringIO(requests.get('https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/argus/sync',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q),timeout=60).text))]
def g(z):
    n,(a,b),r=z; f=r['uri'].split('/')[-1]; m=re.match(r'(VLASS[\d.]+)\.ql\.(T\d+t\d+)\..*?\.v\d',f); bs=m[0]; er=''
    for ep in (m[1],m[1]+'v2'):
        u=f'https://archive-new.nrao.edu/vlass/quicklook/{ep}/{m[2]}/{bs}/{f}'
        try:
            x=requests.get(u,headers={'Range':'bytes=0-57599'},timeout=30)
            if x.status_code!=206: er+=f' {x.status_code}'; continue
            t=x.content; k=re.search(rb'END {77}',t).start(); hl=(k//2880+1)*2880; H=fits.Header.fromstring(t[:hl].decode()); w=WCS(H).celestial; nx,ny=H['NAXIS1'],H['NAXIS2']; X,Y=[float(v) for v in w.all_world2pix(a,b,0)]; i,j=int(round(Y)),int(round(X)); y0=i-60
            y=requests.get(u,headers={'Range':f'bytes={hl+4*nx*y0}-{hl+4*nx*(y0+121)-1}'},timeout=60).content; im=np.frombuffer(y,'>f4').reshape(121,nx)[:,j-60:j+61]*1e6; s=1.48*np.nanmedian(abs(im-np.nanmedian(im)))
            return n,f[:34],H.get('DATE-OBS','')[:10],round(float(np.nanmax(im[58:63,58:63]))),round(float(im[60,60])),round(float(s)),im
        except Exception as e: er+=repr(e)[:80]
    return n,f[:34],er
J=[(n,p,r) for n,p in P.items() for r in lst(*p)]
with ThreadPoolExecutor(8) as ex: R=list(ex.map(g,J))
pickle.dump(R,open('.cache/e13/vlass.pkl','wb')); print('name, picture, date, peak within 1.5 arcsec, at spot, noise (uJy)')
for o in R: print(o[:6])


# %% cell 31

RA,DE=270.00809,-22.92984; VCs=VC1; VC=pd.DataFrame({c:pd.to_numeric(v[c],errors='coerce') for c in ['RAJ2000','DEJ2000','pmRA','pmDE','Jmag','Hmag','Ksmag']}) if hasattr(v,'columns') else VC1; VC=VC[(VC.pmRA.abs()<60)|VC.pmRA.isna()]
q0=E3[(E3.s_fov>1.8)&(((E3.t_min>57100)&(E3.t_min<57400)&(E3.em_min<1.9e-6))|((E3.em_min<1.05e-6)))].sort_values('t_min'); print(q0[['t_min','em_min','t_exptime']].to_string())
with ThreadPoolExecutor(10) as ex: O3=list(ex.map(cut,q0.dp_id))
fig,ax=plt.subplots(1,len(q0),figsize=(2.6*len(q0),2.9))
for a_,p,o in zip(np.ravel(ax),q0.itertuples(),O3):
    a_.axis('off')
    if 'err' in o: print(o); continue
    w=WCS(fits.Header.fromstring(o['hdr'])); im=o['img'].astype(float); X,Y=[float(t) for t in w.all_world2pix(RA,DE,0)]; m=np.nanmedian(im); s_=1.48*np.nanmedian(abs(im-m)); a_.imshow(np.arcsinh((im-m)/s_/3),cmap='gray',origin='lower',vmin=-.6,vmax=5); a_.plot(X,Y,'o',mfc='none',mec='r',ms=16); a_.set_xlim(X-25,X+25); a_.set_ylim(Y-25,Y+25); a_.set_title(f'{p.em_min*1e6:.2f}um {2000+(p.t_min-51544.5)/365.25:.3f}',fontsize=9)
    if 1.1e-6<p.em_min<1.6e-6 and p.t_min>57100:
        bn='J' if p.em_min<1.3e-6 else 'H'; s9=scene(o,bn,2015.73,[(RA,DE)]); print(bn,p.t_min,-2.5*np.log10(s9['f'][0]),1.086*s9['e'][0]/s9['f'][0],s9['c2'],s9['ng'],'peak',np.nanmax(im),np.nanmin(im))
fig.savefig('zyjh.png',dpi=60,bbox_inches='tight'); plt.close(fig); RA,DE,VC=RA1,DE1,VC1
from astropy.coordinates import get_constellation,SkyCoord
for a,b in ((270.00809,-22.92984),(262.08926,-34.313)): c=SkyCoord(a,b,unit='deg'); print(get_constellation(c),c.galactic.l.deg.round(3),c.galactic.b.deg.round(3))
P,S=sortall(); print(len(P),P.stars.sum(),S.kind.value_counts().to_dict())


# %% cell 32

ps=pd.DataFrame(viz('II/349/ps1',270.00809,-22.92984,40,'RAJ2000,DEJ2000,zmag,ymag')); ps=ps.apply(pd.to_numeric,errors='coerce').dropna()
def star(o,a,b,rad): 
    w=WCS(fits.Header.fromstring(o['hdr'])); im=o['img'].astype(float); X,Y=[float(t) for t in w.all_world2pix(a,b,0)]; yy,xx=np.indices(im.shape); r=np.hypot(xx-X,yy-Y)*.34; 
    if not(rad/.34+2<X<im.shape[1]-rad/.34-2 and rad/.34+2<Y<im.shape[0]-rad/.34-2): return np.nan,np.nan
    k=np.clip(rad/.34+.5-r/.34,0,1); bg=np.nanmedian(im); return (im*k).sum()-bg*k.sum(),im[r<1.2].max()
for p,o in zip(q0.itertuples(),O3):
    if p.em_min>1.05e-6: continue
    f_='zmag' if p.em_min<9e-7 else 'ymag'
    for rad in (1.0,2.0):
        Z=[]; 
        for x in ps[(ps[f_]>13.5)&(ps[f_]<16.8)].itertuples():
            fl,pk=star(o,x.RAJ2000,x.DEJ2000,rad)
            if fl>0: Z.append(getattr(x,f_)+2.5*np.log10(fl))
        fl,pk=star(o,270.00809,-22.92984,rad); zz=np.median(Z); print(round(2000+(p.t_min-51544.5)/365.25,3),f_,rad,len(Z),f'zp {zz:.2f} sc {1.48*np.median(abs(np.array(Z)-zz)):.2f}','spot',round(zz-2.5*np.log10(fl),2) if fl>0 else fl,'peak',pk,'image max',np.nanmax(o['img']))
q=S[(S.kind=='flare')|((S.kind=='appear')&(S.amp>=.3))]; q=q[[NM(a,b) not in SC for a,b in zip(q.ra,q.dec)]]
with ThreadPoolExecutor(12) as ex: list(ex.map(known,q.itertuples())); list(ex.map(older,q.itertuples()))
Q9=strong(S); Q9['spells']=[lt(x) for x in Q9.itertuples()]; seen=set(Q_.nm)
for x in Q9[~Q9.nm.isin(seen)&(((Q9.kind=='flare')&(Q9.spells<=1)&(Q9.amp>=1.5))|((Q9.kind=='appear')&(Q9.amp>=.6)&(Q9.old>1)))].sort_values('amp',ascending=False).itertuples():
    print('*',x.nm,f'{x.ra:.5f} {x.dec:.5f}',x.kind,x.amp,'old',round(x.old,1),KN.get(x.nm)); print('   ',' '.join(f"{a-2000:.1f}:{b}/{c}" for a,b,c,n in x.h))


# %% cell 33

import glob,requests,numpy as np,pickle,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import maximum_filter,median_filter
from concurrent.futures import ThreadPoolExecutor
a2,b2=270.00809,-22.92984
t=requests.get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv',params={'-source':'II/349/ps1','-c':f'{a2}{b2:+}','-c.rs':70,'-out':'RAJ2000,DEJ2000,rmag','-out.max':5000},timeout=60).text
L=[l.split('\t') for l in t.splitlines() if l and l[0]!='#'][3:]; ref=np.array([[float(x) if x.strip() else np.nan for x in l] for l in L]); ref=ref[(ref[:,2]>15)&(ref[:,2]<19)]; print(len(ref))
def one(f):
    out=[]
    h=fits.open(f,memmap=True)
    for k,e in enumerate(h[1:],1):
        if e.header.get('NAXIS')!=2: continue
        w=WCS(e.header); 
        try: X,Y=[float(v) for v in w.all_world2pix(a2,b2,0)]
        except Exception: X,Y=[float(v) for v in w.wcs_world2pix(a2,b2,0)]
        ny,nx=e.shape
        if not(100<X<nx-100 and 100<Y<ny-100): continue
        S=420; x0,y0=max(0,int(X)-S),max(0,int(Y)-S); im=e.data[y0:int(Y)+S,x0:int(X)+S].astype(float); m=np.median(im); s=1.48*np.median(abs(im-m))
        rx,ry=w.all_world2pix(ref[:,0],ref[:,1],0); rx-=x0; ry-=y0
        pk=(im==maximum_filter(im,7))&(im>m+8*s); py,px=np.nonzero(pk); best=(0,0,0)
        dx=(px[:,None]-rx[None]).ravel(); dy=(py[:,None]-ry[None]).ravel(); g=(abs(dx)<60)&(abs(dy)<60); H,xe,ye=np.histogram2d(dx[g],dy[g],bins=60,range=[[-60,60]]*2); i,j=np.unravel_index(H.argmax(),H.shape); cx,cy=xe[i]+1,ye[j]+1
        n=(np.hypot(dx-cx,dy-cy)<3); cx,cy=np.median(dx[n]),np.median(dy[n]); xs,ys=X-x0+cx,Y-y0+cy
        yy,xx=np.indices(im.shape)
        def ap(x,y,r=5): 
            d=np.hypot(xx-x,yy-y); bg=np.median(im[(d>20)&(d<32)]); k=d<r; return (im[k]-bg).sum(),im[k].max()
        Z=[]; 
        for (x,y,mg) in zip(rx+cx,ry+cy,ref[:,2]):
            if 35<x<im.shape[1]-35 and 35<y<im.shape[0]-35:
                fl,p=ap(x,y)
                if fl>0 and p<50000: Z.append(mg+2.5*np.log10(fl))
        fl,p=ap(xs,ys); zp=np.median(Z); nb=[float(v) for v in w.all_world2pix(270.00777,-22.92950,0)]
        out.append(dict(f=f[10:33],ext=k,n=int(n.sum()),off=(round(cx,1),round(cy,1)),zp=zp,sc=1.48*np.median(abs(np.array(Z)-zp)),nz=len(Z),mag=zp-2.5*np.log10(fl) if fl>0 else np.nan,peak=p,sky=m,sig=s,cut=im[int(ys)-45:int(ys)+46,int(xs)-45:int(xs)+46],c=(xs-int(xs)+45,ys-int(ys)+45),nb=(nb[0]-x0+cx-int(xs)+45,nb[1]-y0+cy-int(ys)+45),cd=w.wcs.cd if w.wcs.has_cd() else None))
    return out
with ThreadPoolExecutor(4) as ex: R=sum(ex.map(one,sorted(glob.glob('/tmp/raw/*.Z'))),[])
pickle.dump(R,open('.cache/e13/raw_r.pkl','wb'))
for r in R: print({k:v for k,v in r.items() if k not in('cut','cd')})
import matplotlib.pyplot as plt
fig,ax=plt.subplots(1,max(2,len(R)),figsize=(3*len(R),3.2))
for a,r in zip(ax,R): a.imshow(r['cut'],cmap='gray',origin='lower',vmin=r['sky']-2*r['sig'],vmax=r['sky']+20*r['sig']); a.plot(*r['c'],'o',mfc='none',mec='r',ms=18); a.plot(*r['nb'],'x',c='c'); a.set_title(r['f'],fontsize=8)
fig.savefig('.cache/e13/rawr.png',dpi=70); plt.close(fig)


# %% cell 34

import glob,requests,numpy as np,pickle,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import maximum_filter
from concurrent.futures import ThreadPoolExecutor
a2,b2=270.00809,-22.92984
t=requests.get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv',params={'-source':'II/349/ps1','-c':f'{a2}{b2:+}','-c.rs':70,'-out':'RAJ2000,DEJ2000,rmag','-out.max':5000},timeout=60).text
L=[l.split('\t') for l in t.splitlines() if l and l[0]!='#'][3:]; ref=np.array([[float(x) if x.strip() else np.nan for x in l] for l in L]); ref=ref[(ref[:,2]>15)&(ref[:,2]<19)]; print(len(ref))
def one(f):
    out=[]; h=fits.open(f,memmap=False,lazy_load_hdus=True)
    for k in range(1,33):
        e=h[k]; H0=e.header; w=WCS(H0)
        try: X,Y=[float(v) for v in w.all_world2pix(a2,b2,0)]
        except Exception: X,Y=[float(v) for v in w.wcs_world2pix(a2,b2,0)]
        ny,nx=H0['NAXIS2'],H0['NAXIS1']
        if not(0<X<nx and 0<Y<ny): continue
        D=e.data; S=420; x0,y0=max(0,int(X)-S),max(0,int(Y)-S); im=D[y0:int(Y)+S,x0:int(X)+S].astype(float); m=np.median(im); s=1.48*np.median(abs(im-m))
        rx,ry=w.all_world2pix(ref[:,0],ref[:,1],0); rx=rx-x0; ry=ry-y0
        pk=(im==maximum_filter(im,7))&(im>m+8*s); py,px=np.nonzero(pk)
        dx=(px[:,None]-rx[None]).ravel(); dy=(py[:,None]-ry[None]).ravel(); g=(abs(dx)<60)&(abs(dy)<60); H,xe,ye=np.histogram2d(dx[g],dy[g],bins=60,range=[[-60,60]]*2); i,j=np.unravel_index(H.argmax(),H.shape); cx,cy=xe[i]+1,ye[j]+1
        n=(np.hypot(dx-cx,dy-cy)<3); cx,cy=np.median(dx[n]),np.median(dy[n]); xs,ys=X-x0+cx,Y-y0+cy; print(f[9:34],k,'at',round(X),round(Y),'matched',int(n.sum()),'shift',round(cx,1),round(cy,1),flush=True)
        yy,xx=np.indices(im.shape)
        def ap(x,y,r=5): 
            d=np.hypot(xx-x,yy-y); bg=np.median(im[(d>20)&(d<32)]); k_=d<r; return (im[k_]-bg).sum(),im[k_].max()
        Z=[]
        for (x,y,mg) in zip(rx+cx,ry+cy,ref[:,2]):
            if 35<x<im.shape[1]-35 and 35<y<im.shape[0]-35:
                fl,p=ap(x,y)
                if fl>0 and p<50000: Z.append(mg+2.5*np.log10(fl))
        fl,p=ap(xs,ys); zp=np.median(Z); nb=[float(v) for v in w.all_world2pix(270.00777,-22.92950,0)]; q=np.full((91,91),np.nan); i0,j0=int(ys),int(xs)
        for a in range(-45,46):
            if 0<=i0+a<im.shape[0]: 
                l,r=max(0,j0-45),min(im.shape[1],j0+46); q[a+45,l-j0+45:r-j0+45]=im[i0+a,l:r]
        out.append(dict(f=f[15:34],ext=k,n=int(n.sum()),zp=zp,sc=1.48*np.median(abs(np.array(Z)-zp)),nz=len(Z),mag=zp-2.5*np.log10(fl) if fl>0 else np.nan,flux=fl,peak=p,sky=m,sig=s,cut=q,c=(xs-j0+45,ys-i0+45),nb=(nb[0]-x0+cx-j0+45,nb[1]-y0+cy-i0+45)))
    return out
with ThreadPoolExecutor(4) as ex: R=sum(ex.map(one,sorted(glob.glob('/tmp/raw/*.Z'))),[])
pickle.dump(R,open('.cache/e13/raw_r.pkl','wb'))
for r in R: print({k:v for k,v in r.items() if k not in('cut','cd')})
import matplotlib.pyplot as plt
if R:
    fig,ax=plt.subplots(1,max(2,len(R)),figsize=(3*max(2,len(R)),3.2))
    for a,r in zip(ax,R): a.imshow(r['cut'],cmap='gray',origin='lower',vmin=r['sky']-2*r['sig'],vmax=r['sky']+20*r['sig']); a.plot(*r['c'],'o',mfc='none',mec='r',ms=18); a.plot(*r['nb'],'x',c='c'); a.set_title(r['f'],fontsize=8)
    fig.savefig('.cache/e13/rawr.png',dpi=70); plt.close(fig)


# %% cell 35

print(inspect.getsource(erupt.patch)[:1500] if hasattr(erupt,'patch') else dir(erupt))
print(K.head(14).to_string())
import pickle as pk_
R_raw=pk_.load(open('raw_r.pkl','rb'))
# 2013 r pictures (processed): light at the spot in a 1 arcsec circle, zero point from Pan-STARRS
pr_=pd.DataFrame(viz('II/349/ps1',270.00809,-22.92984,40,'RAJ2000,DEJ2000,rmag')).apply(pd.to_numeric,errors='coerce').dropna(); pr_=pr_[(pr_.rmag>16)&(pr_.rmag<20)]
IM13={}
for i in ('ADP.2015-05-11T10:19:11.353','ADP.2015-05-11T10:20:19.547'):
    im,w=cut2(i,270.00809,-22.92984,0.009); IM13[i]=(im,w); sc=abs(np.linalg.det(w.pixel_scale_matrix))**.5*3600; yy,xx=np.indices(im.shape)
    def ap_(a,b,r=.8): X,Y=[float(t) for t in w.all_world2pix(a,b,0)]; k=np.hypot(xx-X,yy-Y)*sc<r; return (im[k]-np.nanmedian(im)).sum(),k.sum()
    z=[]; 
    for s_ in pr_.itertuples():
        f_,n=ap_(s_.RAJ2000,s_.DEJ2000)
        if n>30 and f_>0: z.append(s_.rmag+2.5*np.log10(f_))
    f_,n=ap_(270.00809,-22.92984); sg=1.48*np.nanmedian(abs(im-np.nanmedian(im)))*np.sqrt(n); print(i,'zp',np.median(z),len(z),'spot flux',f_,'noise',sg,'limit (flux+3 sigma)',np.median(z)-2.5*np.log10(max(f_,0)+3*sg))
# rough power at peak, W2 0.60 saturated
for m,name in ((0.60,'Sgr 2015'),(3.27,'Sco 2017')):
    Fj=171.787*10**(-.4*m); 
    for D in (2,4,8): print(name,round(Fj,1),'Jy',D,'kpc nuLnu/Lsun',f"{4*np.pi*(D*3.0857e21)**2*Fj*1e-23*2.998e14/4.6/3.828e33:.2e}")
# colour temperature from W1-W2
import scipy.optimize as so
B=lambda l,T:1/(l**3*(np.exp(14387.8/l/T)-1))
for a,b,n in ((3.55,.60,'Sgr'),(6.77,5.17,'Sgr 2016.2'),(9.74,8.57,'Sgr 2016.7'),(4.87,3.27,'Sco')): 
    rat=309.54*10**(-.4*a)/(171.787*10**(-.4*b)); print(n,round(so.brentq(lambda T:B(3.35,T)/B(4.6,T)-rat,150,8000)),'K without dust correction')


# %% cell 36

import os,sys,pickle; os.chdir(os.environ['CS_WORKDIR']+'/.cache/e13'); sys.path.insert(0,'.')
import erupt,pandas as pd
from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp
K=pickle.load(open('K.pkl','rb')); M=K[K.set=='main']
print(open('erupt.py').read()[3300:6500])
def f(r):
    try: return r[2],erupt.patch(r[0],r[1])
    except Exception as e: return r[2],repr(e)[:100]
with ProcessPoolExecutor(3,mp_context=mp.get_context('fork')) as ex: R=list(ex.map(f,[(r.ra,r.dec,r.patch) for r in M.itertuples()]))
pickle.dump(R,open('card12.pkl','wb'))
for p,o in R: print(p,o if isinstance(o,str) else (o[0],o[1],len(o[2])))


# %% cell 37

import subprocess,sys,os
print(subprocess.run([sys.executable,'card12.py'],cwd=os.environ['CS_WORKDIR']+'/.cache/e13',capture_output=True,text=True).stdout)


# %% cell 38

# yardsticks: how the known novae and flares in this same scan changed colour and faded, against the two lights
nm={'V549 Vel nova':'J085029.61-474528.50','V1662 Sco nova':'J164849.66-445703.28','V555 Nor nova':'J154145.37-530807.10','WTP 19aaeqit':'J143423.88-602306.99','WTP 20aabiyl':'J173822.26-311321.46','the pick (Sgr 2015)':'J180001.93-225547.27','second (Sco 2017)':'J172821.43-341846.87'}
P,S=sortall(); print(len(P),P.stars.sum()); S['nm']=[NM(a,b) for a,b in zip(S.ra,S.dec)]
for k,v_ in nm.items():
    x=S[S.nm==v_]
    if not len(x): print(k,'?'); continue
    h=x.iloc[0].h; i=int(np.argmin([a[1] for a in h])); print(k,[(round(a[0]-h[i][0],1),round(a[1]-h[i][1],1),round(a[1]-a[2],1)) for a in h[i:i+5]])
# neighbours of the pick: steady? (WISE stars 15-200 arcsec away, 2014.7 / 2015.2 / 2015.7)
def nb_(a,b):
    d=cone(a,b,rad=200,cols="mjd,w1mpro,w2mpro,ra,dec,nb"); d=d.dropna(subset=['w1mpro']); return d
for lab_,a,b in (('Sgr',270.00809,-22.92984),('Sco',262.08926,-34.313)):
    d=nb_(a,b); d['yr']=2000+(d.mjd-51544.5)/365.25; d['hh']=(d.yr*2).round()/2; hb=2015.5 if lab_=='Sgr' else 2017.0
    d['hh']=[min([2014.21,2014.7,2015.22,2015.70,2016.21,2016.69,2017.21,2017.68,2018.2,2018.65],key=lambda q_:abs(q_-t)) for t in d.yr]; d=d[(d.yr<2018.8)]
    key=[]; T0=d[d.hh==d.hh.min()]; from scipy.spatial import cKDTree as KT
    xy=np.c_[(d.ra-a)*np.cos(np.radians(b)),d.dec-b]*3600; g0=T0[(T0.w1mpro<11)&(T0.w1mpro>8)]; c0=np.c_[(g0.ra-a)*np.cos(np.radians(b)),g0.dec-b]*3600; tr=KT(xy); done=[]; out=[]
    for c in c0:
        if np.hypot(*c)<25 or any(np.hypot(*(c-q_))<8 for q_ in done): continue
        done.append(c); s_=d.iloc[tr.query_ball_point(c,2.5)]; m=s_.groupby('hh').w1mpro.agg(['median','size']); m=m[m['size']>=4]
        ep=2015.70 if lab_=='Sgr' else 2017.21
        if ep in m.index and len(m)>4: out.append(m['median'][ep]-m['median'].drop(ep).median())
    out=np.array(out); print(lab_,'neighbours',len(out),'change at the outburst epoch: median',round(np.median(out),3),'largest',round(out[abs(out).argmax()],2) if len(out) else '')
HX={}
for k,v_ in (('Sgr','J180001.93-225547.27'),('Sco','J172821.43-341846.87')): HX[k]=S[S.nm==v_].iloc[0].h


# %% cell 39

import subprocess,sys,os
r=subprocess.run([sys.executable,'card12.py'],cwd=os.environ['CS_WORKDIR']+'/.cache/e13',capture_output=True,text=True); print(r.stdout,r.stderr[-1500:])


# %% cell 40

import subprocess,sys,os
W=os.environ['CS_WORKDIR']+'/.cache/e13'; s=open(W+'/card12.py').read()
if 'sys.path' not in s: open(W+'/card12.py','w').write(f"import sys; sys.path.insert(0,'{W}')\n"+s)
r=subprocess.run([sys.executable,'card12.py'],cwd=W,capture_output=True,text=True); print(r.stdout,r.stderr[-1500:])


# %% cell 41

os.makedirs('/tmp/x',exist_ok=True); OD='PROJECT/erupt-hunt-13'; os.makedirs('out',exist_ok=True); os.makedirs('tab',exist_ok=True)
Y=lambda m:2000+(m-51544.5)/365.25
rows=[('r (0.63 um)',Y(56502.21),22.3,'','upper limit','VST, VPHAS+ processed picture'),('z (0.88 um)',Y(55806.12),19.1,'','upper limit','VISTA, 1 arcsec circle, includes a neighbour'),
('r (0.63 um)',Y(57142.389),15.84,.03,'detected','VST raw photo, 30 April 2015'),('r (0.63 um)',Y(57155.397),15.72,.03,'detected','VST raw photo, 13 May 2015'),
('z (0.88 um)',Y(57170.351),12.03,.10,'detected','VISTA, nearly saturated'),('z (0.88 um)',Y(57267.079),19.0,'','upper limit','VISTA, 1 arcsec circle, includes a neighbour'),
('Ks (2.15 um)',Y(57224.264),6.6,.2,'saturated','VISTA, from the glare 3 to 4 arcsec out'),('Ks (2.15 um)',Y(57268.154),7.1,.2,'saturated','VISTA, from the glare 3 to 4 arcsec out'),('Ks (2.15 um)',Y(57288.063),8.2,.3,'saturated','VISTA, from the glare 3 to 4 arcsec out'),
('H (1.65 um)',Y(57288.061),11.68,.1,'detected','VISTA profile fit, near saturation'),('J (1.25 um)',Y(57288.066),14.71,.05,'detected','VISTA profile fit')]
bn_={'Ks':'Ks (2.15 um)','H':'H (1.65 um)','J':'J (1.25 um)'}
for b,y,det,m,e_,snr,zp,ng,c in OUT2: rows.append((bn_[b],y,m,'' if not det else e_,'detected' if det else 'upper limit','VISTA profile fit'))
for y,w1,w2,n in HX['Sgr']: 
    st_='saturated' if w1<8 else 'detected'
    if y<2017.9 and y>2015.6: rows+= [('3.4 um',y,w1,'',st_ if y<2017 else 'neighbour mixed in',f'NEOWISE median of {n}'),('4.6 um',y,w2,'','saturated' if w2<7 else (st_ if y<2017.6 else 'neighbour mixed in'),f'NEOWISE median of {n}')]
for y,w1,w2 in ((Y(56739.79),11.07,11.22),(Y(56920.33),11.00,11.19),(Y(57102.77),11.02,11.11)): rows+=[('3.4 um',y,w1,'','upper limit','NEOWISE, light of a neighbour 3 arcsec away'),('4.6 um',y,w2,'','upper limit','NEOWISE, light of a neighbour 3 arcsec away')]
T1=pd.DataFrame(rows,columns=['band','year','magnitude','error','kind','source']).sort_values(['band','year']); T1['date']=[(pd.Timestamp('2000-01-01 12:00')+pd.Timedelta(days=(y-2000)*365.25)).strftime('%Y-%m-%d') for y in T1.year]; T1=T1.round(3); T1.to_csv('tab/sgr2015_history.csv',index=False); print(T1[T1.year<2017].to_string())
r2=[]
for o in OUT: 
    b,y,m=o[0],o[1],o[2]; s_=str(m); lim=s_.startswith('>'); r2.append((bn_.get(b,b),round(y,3),float(s_.strip('>')) if not isinstance(m,float) else m,'upper limit' if lim else 'detected','VISTA profile fit'))
r2+= [('Ks (2.15 um)',2017.474,8.5,'saturated','VISTA, from the glare'),('Ks (2.15 um)',2017.494,8.7,'saturated','VISTA, from the glare')]
for y,w1,w2,n in HX['Sco']: r2+=[('3.4 um',y,w1,'saturated' if w1<8 else 'detected',f'NEOWISE median of {n}'),('4.6 um',y,w2,'saturated' if w2<7 else 'detected',f'NEOWISE median of {n}')]
T2=pd.DataFrame(r2,columns=['band','year','magnitude','kind','source']).sort_values(['band','year']).round(3); T2.to_csv('tab/sco2017_history.csv',index=False); print(T2.to_string())
print(ls:=os.listdir('.')[:0]); print(e.columns.tolist() if hasattr(e,'columns') else type(e))


# %% cell 42

import inspect,subprocess
for f_ in (cone,half,NM,gather,sortall,known,older,real,cut,cut2,scene,ring): 
    try: print(inspect.getsource(f_))
    except Exception as x_: print(f_, x_)
print(RA,DE,VC,RA1,DE1,VC1); print(type(nm),type(d), getattr(d,'columns',None), len(d) if hasattr(d,'__len__') else ''); print(d.head(3) if hasattr(d,'head') else str(d)[:600])
print([ (x if not hasattr(x,'shape') else x.shape) for x in OUT2[0]]); print([ (x if not hasattr(x,'shape') else x.shape) for x in OUT[0]])
R12,C12=pickle.load(open('card12.pkl','rb')); print([(p,o if isinstance(o,str) else (o[0],o[1],len(o[2]))) for p,o in R12]); print(C12.label.value_counts())


# %% cell 43

t0=time.time(); print(open('hist.py').read()[:900]); print(inspect.getsource(sys.modules['erupt'].label) if 'erupt' in sys.modules else ''); print(inspect.getsource(erupt.history))
try:
    h0=erupt.history(C12.ra.iloc[0],C12.dec.iloc[0]); print(h0); print(erupt.label(h0))
except Exception as x_: print('label err',repr(x_)[:300])
P,S=sortall(); S['name']=['WISE '+NM(a,b) for a,b in zip(S.ra,S.dec)]; print(len(P),P.stars.sum(),len(S),S.kind.value_counts().to_dict()); print(S.columns.tolist())
HX={}
with ThreadPoolExecutor(2) as ex: q_=list(ex.map(lambda a:cone(*a),[(a2,b2),(RA,DE)]))
for k,x_ in zip(('Sgr','Sco'),q_): HX[k]=None if x_ is None else half(x_)
print(HX, round(time.time()-t0))


# %% cell 44

import json,os,sys,re,time,glob,io,pickle,requests,inspect,numpy as np,pandas as pd
W0=os.environ['CS_WORKDIR']; nbk=json.load(open(W0+'/notebook.ipynb'))['cells']; src=lambda i:''.join(nbk[i]['source'])
os.chdir(W0+'/.cache/e13'); sys.path.insert(0,'.')
import warnings; warnings.filterwarnings('ignore')
from concurrent.futures import ThreadPoolExecutor
from astropy.coordinates import SkyCoord; from astropy.io import fits; from astropy.wcs import WCS; from scipy.optimize import minimize; import healpy as hp, erupt
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
def grab(i,*names):
    import ast
    s=src(i); 
    for n in ast.parse(s).body:
        nm=getattr(n,'name',None) or (n.targets[0].id if isinstance(n,ast.Assign) and hasattr(n.targets[0],'id') else None)
        if nm in names: exec(ast.get_source_segment(s,n),globals())
grab(2,'gather'); grab(6,'cone','NM','half'); grab(8,'sortall'); grab(14,'viz','known'); grab(20,'cut'); grab(24,'older','real'); grab(26,'moff','scene'); grab(42,'vraw')
for i in range(len(nbk)):
    if 'def cut2' in src(i): grab(i,'cut2'); break
for i in range(len(nbk)):
    if 'def ring' in src(i): grab(i,'ring'); break
for i in range(len(nbk)):
    if 'def strong' in src(i): grab(i,'strong','lt'); print('strong in',i)
    if 'def gather' in src(i): grab(i,'gather')
AL=pd.read_csv('/tmp/alerts.csv',skipinitialspace=True); AL.columns=[c.strip().lstrip('#').strip() for c in AL.columns]; KN={}; SC={}
a2,b2=270.00809,-22.92984
P,S=sortall(); S['nm']=[NM(a,b) for a,b in zip(S.ra,S.dec)]; HX={k:S[S.nm==v].iloc[0].h for k,v in (('Sgr','J180001.93-225547.27'),('Sco','J172821.43-341846.87'))}; print(HX,S.kind.value_counts().to_dict())
r=requests.get('https://archive.eso.org/tap_obs/sync',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',MAXREC=3000,QUERY=f"SELECT dp_id,t_min,em_min,s_fov,t_exptime,abmaglim,obs_collection FROM ivoa.ObsCore WHERE CONTAINS(POINT('ICRS',{a2},{b2}),s_region)=1 AND instrument_name='VIRCAM' AND dataproduct_type='image'"),timeout=60); E3=pd.read_csv(io.StringIO(r.text)); print(len(E3))
RA1=DE1=VC1=None; RA,DE=a2,b2; VC=None
s50=src(50); s50=s50[s50.index('v=pd.DataFrame(vraw'):s50.index('RA,DE,VC=RA1')].replace("print(len(VC),VC1.columns.tolist()[:12])","print(len(VC))"); exec(s50)
VCp=VC.copy(); pickle.dump((OUT2,E3,VCp,emp),open('pickphot.pkl','wb'))


# %% cell 45

import os,sys,time,glob,pickle,requests,ast,numpy as np,pandas as pd
os.chdir(os.environ['CS_WORKDIR']+'/.cache/e13'); sys.path.insert(0,'.'); import erupt
from concurrent.futures import ThreadPoolExecutor
s=open('hist.py').read(); cs=s[s.index('def cone('):s.index("os.makedirs('hi'")]; exec(cs)
def up():
    try: t=requests.get("https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query",params=dict(catalog="neowiser_p1bs_psd",spatial="cone",radius=2.5,radunits="arcsec",objstr="270.00809 -22.92984",outfmt=1,selcols="mjd,w1mpro"),timeout=50); return t.ok and '|' in t.text
    except Exception: return False
t0=time.time()
while not up():
    if time.time()-t0>1500: print('server never came back'); raise SystemExit
    time.sleep(45)
print('up after',round(time.time()-t0),flush=True)
d=cone(262.08926,-34.313,rad=200,cols="mjd,w1mpro,w2mpro,ra,dec"); pickle.dump(d,open('sco_nb.pkl','wb')); print('sco',None if d is None else len(d),flush=True)
R12,C12=pickle.load(open('card12.pkl','rb'))
def lab(x):
    for k in range(3):
        try: h=erupt.history(x[0],x[1]); return erupt.label(h),h
        except Exception as e: time.sleep(3)
    return 'failed',[]
with ThreadPoolExecutor(4) as ex: L=list(ex.map(lab,zip(C12.ra,C12.dec)))
C12['label']=[l[0] for l in L]; C12['h']=[l[1] for l in L]; pickle.dump(C12,open('c12lab.pkl','wb')); print(C12.label.value_counts().to_dict(),flush=True)
q=[]
for f in glob.glob('pk/*.pkl'):
    for x in pickle.load(open(f,'rb'))[2].itertuples():
        k=f'{x.ra:.5f}_{x.dec:.5f}'
        if x.n>=8 and not os.path.exists(f'hi/{k}.pkl'): q.append((k,x.ra,x.dec))
print('missing',len(q),flush=True)
def job(a):
    d=cone(a[1],a[2])
    if d is not None: pickle.dump(d,open(f'hi/{a[0]}.t','wb')); os.replace(f'hi/{a[0]}.t',f'hi/{a[0]}.pkl')
    return d is not None
with ThreadPoolExecutor(6) as ex: print('done',sum(ex.map(job,q)))


# %% cell 46

os.makedirs('out',exist_ok=True); os.makedirs('tab',exist_ok=True); OD='PROJECT/erupt-hunt-13'
exec(open(os.environ["CS_PLUGINS"]+"/claude-science/skills/sci-core-figure-style/kernel.py","rb").read()); apply_figure_style(sizes=(12,11,10)); from matplotlib.lines import Line2D; from PIL import Image,ImageDraw,ImageFont
Y=lambda m:2000+(m-51544.5)/365.25
bn_={'Ks':'Ks (2.15 um)','H':'H (1.65 um)','J':'J (1.25 um)'}
rows=[('r (0.63 um)',Y(56502.21),22.3,None,'upper limit','VST, VPHAS+ processed picture, 3 sigma'),('z (0.88 um)',Y(55806.12),19.1,None,'upper limit','VISTA, 1 arcsec circle that includes neighbour light'),
('r (0.63 um)',Y(57142.389),15.84,.03,'detected','VST raw photo'),('r (0.63 um)',Y(57155.397),15.72,.03,'detected','VST raw photo'),('z (0.88 um)',Y(57170.351),12.03,.10,'saturated','VISTA, nearly saturated'),('z (0.88 um)',Y(57267.079),19.0,None,'upper limit','VISTA, 1 arcsec circle that includes neighbour light'),
('Ks (2.15 um)',Y(57224.264),6.6,.2,'saturated','VISTA, from the glare 3 to 4 arcsec out'),('Ks (2.15 um)',Y(57268.154),7.1,.2,'saturated','VISTA, from the glare 3 to 4 arcsec out'),('Ks (2.15 um)',Y(57288.063),8.2,.2,'saturated','VISTA, from the glare 3 to 4 arcsec out'),
('H (1.65 um)',Y(57288.061),11.68,.05,'detected','VISTA profile fit'),('J (1.25 um)',Y(57288.066),14.71,.05,'detected','VISTA profile fit')]
for b,y,det,m,e_,snr,zp,ng,c in OUT2: rows.append((bn_[b],y,m,e_ if det else None,'detected' if det else 'upper limit','VISTA profile fit'))
for y,w1,w2,n in HX['Sgr']:
    if y<2017.5: rows+=[('3.4 um',y,w1,None,'saturated' if w1<8 else 'detected',f'NEOWISE median of {n}'),('4.6 um',y,w2,None,'saturated' if w2<7 else 'detected',f'NEOWISE median of {n}')]
    else: rows+=[('3.4 um',y,w1,None,'neighbour mixed in',f'NEOWISE median of {n}'),('4.6 um',y,w2,None,'neighbour mixed in',f'NEOWISE median of {n}')]
rows+=[('3.4 um',Y(57102.77),11.02,None,'upper limit','NEOWISE, a neighbour star alone'),('4.6 um',Y(57102.77),11.11,None,'upper limit','NEOWISE, a neighbour star alone')]
T1=pd.DataFrame(rows,columns=['band','year','magnitude','error','kind','source']); T1['date']=[(pd.Timestamp('2000-01-01 12:00')+pd.Timedelta(days=(y-2000)*365.25)).strftime('%Y-%m-%d') for y in T1.year]; T1=T1.astype({'year':float,'magnitude':float}).round(3).sort_values(['band','year']); T1.to_csv('tab/sagittarius_2015_history.csv',index=False); print(T1.groupby('band').size().to_dict(), T1[T1.band=='r (0.63 um)'].to_string())
r2=[(bn_['J'],2015.706,19.89,None,'upper limit'),(bn_['H'],2015.706,18.24,None,'upper limit'),(bn_['Ks'],2016.549,17.22,None,'upper limit'),(bn_['Ks'],2017.474,8.5,.3,'saturated'),(bn_['Ks'],2017.494,8.7,.3,'saturated'),(bn_['Ks'],2018.288,15.41,.14,'detected'),(bn_['Ks'],2018.395,16.24,.09,'detected'),(bn_['Ks'],2018.62,16.78,.29,'detected'),(bn_['Ks'],2018.63,17.02,.31,'detected'),(bn_['Ks'],2019.62,16.5,None,'upper limit'),(bn_['J'],2018.65,19.99,.36,'detected'),(bn_['J'],2018.655,19.87,.20,'detected'),(bn_['J'],2019.18,20.31,.28,'detected')]
r2=[(*a,'VISTA glare' if a[4]=='saturated' else 'VISTA profile fit') for a in r2]
for y,w1,w2,n in HX['Sco']: r2+=[('3.4 um',y,w1,None,'saturated' if w1<8 else 'detected',f'NEOWISE median of {n}'),('4.6 um',y,w2,None,'saturated' if w2<7 else 'detected',f'NEOWISE median of {n}')]
T2=pd.DataFrame(r2,columns=['band','year','magnitude','error','kind','source']).astype({'year':float,'magnitude':float}).round(3).sort_values(['band','year']); T2.to_csv('tab/scorpius_2017_history.csv',index=False)
# empty-spot control table
pd.DataFrame([(bn_[o[0]],round(o[1],3),round(float(o[5]),1),*o[8]) for o in OUT2],columns=['band','year','spot_sigma',*[f'empty{i}_sigma' for i in range(1,9)]]).to_csv('tab/empty_spot_control.csv',index=False)
# --- tiles
Rr=pickle.load(open('raw_r.pkl','rb')); r15=[r for r in Rr if r['f'].startswith('2015-04-30T09:21')][0]
im13,w13=cut2('ADP.2015-05-11T10:19:11.353',a2,b2,0.009)
q0=E3[(E3.s_fov>1.8)&(E3.em_min<9e-7)].sort_values('t_min'); zc=[(x.t_min,cut(x.dp_id)) for x in q0.itertuples()]; print([round(Y(t),3) for t,_ in zc])
ks=E3[(E3.s_fov>1.8)&(abs(E3.em_min-1.99e-6)<1e-8)]; kk=[]
for t in (2014.707,2015.547,2016.536,2019.67): x=ks.iloc[int(abs(Y(ks.t_min)-t).argmin())]; kk.append((x.t_min,cut2(x.dp_id,a2,b2,0.009)))
print([round(Y(t),3) for t,_ in kk])
def tile(im,w,X=None,Y_=None,sc=None,half=7.5,n=300,lo=-1,hi=8,k=3,flip=None):
    if w is not None: X,Y_=[float(t) for t in w.all_world2pix(a2,b2,0)]
    # sample on a north-up east-left grid
    g=np.linspace(-half,half,n); E,N=np.meshgrid(-g,g)  # east left
    if w is not None: px,py=w.all_world2pix(a2+E/3600/np.cos(np.radians(b2)),b2+N/3600,0)
    else: px,py=X-E/sc,Y_+N/sc
    from scipy.ndimage import map_coordinates
    m=np.nanmedian(im); s=1.48*np.nanmedian(abs(im-m)); v=map_coordinates(np.nan_to_num(im,nan=m),[py,px],order=1,mode='nearest'); v=np.arcsinh((v-m)/s/k)
    return np.clip((v-np.arcsinh(lo/k))/(np.arcsinh(hi)-np.arcsinh(lo/k)),0,1)
wz=lambda o:WCS(fits.Header.fromstring(o['hdr']))
R1=[tile(im13,w13,hi=12),tile(r15['cut'],None,*[float(v) for v in r15['c']],sc=.213,hi=12),tile(zc[1][1]['img'].astype(float),wz(zc[1][1]),hi=12),tile(zc[2][1]['img'].astype(float),wz(zc[2][1]),hi=12)]
R2=[tile(o[0],o[1],hi=20) for t,o in kk]; pickle.dump((R1,R2),open('tiles.pkl','wb'))
fig,axs=plt.subplots(2,4,figsize=(10,5.7),layout='constrained')
for a,z,t in zip(axs.ravel(),R1+R2,('July 2013','30 April 2015','28 May 2015','2 September 2015','September 2014','July 2015','July 2016','September 2019')):
    a.imshow(z,origin='lower',cmap='gray',vmin=0,vmax=1); a.add_patch(plt.Circle((149.5,149.5),38,fill=False,ec='#5CE1FF',lw=2)); a.set_title(t); a.set_xticks([]); a.set_yticks([]); [s.set_visible(False) for s in a.spines.values()]
axs[0,0].set_ylabel('Red light'); axs[1,0].set_ylabel('Infrared, 2.15 µm')
axs[0,0].plot([15,115],[14,14],color='white',lw=2.5); axs[0,0].text(65,22,'5 arcseconds',color='white',ha='center',va='bottom',bbox=dict(fc='black',ec='none',alpha=.5,pad=1))
# Shows: then-and-now.png: The pick before, during and after its outburst: four red-light and four infrared photos of one patch of sky, 15 arcseconds wide. The circled spot is empty in 2013 and 2014, bright in 2015, and empty again in infrared by September 2019.
# Methods: then-and-now.png
# 1. Top: VST photos at 0.63 micrometres (July 2013 and April 2015) and VISTA photos at 0.88 micrometres (May and September 2015).
# 2. Bottom: VISTA photos at 2.15 micrometres. In July 2015 the light was so bright that its core is saturated.
# 3. Each photo has its sky level removed and is stretched by its own noise. North is up and east is left.
fig.savefig('out/then-and-now.png',dpi=200); check_figure(fig,'out/then-and-now.png',final_width_in=10,min_pt=8,pictures=False); plt.close(fig)


# %% cell 47

CB={'r (0.63 um)':('#B4232A','D'),'z (0.88 um)':('#8A5A00','^'),'J (1.25 um)':('#1B6E53','v'),'H (1.65 um)':('#4B5563','P'),'Ks (2.15 um)':('#0B6FA4','s'),'3.4 um':('#6D3FA0','o'),'4.6 um':('#C2410C','X')}
LB={'r (0.63 um)':'0.63 µm (red)','z (0.88 um)':'0.88 µm','J (1.25 um)':'1.25 µm','H (1.65 um)':'1.65 µm','Ks (2.15 um)':'2.15 µm','3.4 um':'3.4 µm','4.6 um':'4.6 µm'}
def hist_fig(T,xl,yl,title,fn,line=('Ks (2.15 um)','3.4 um','4.6 um'),radio=None,note=None,skip=()):
    fig,ax=plt.subplots(figsize=(9.4,5.8),layout='constrained'); ax.grid(axis='y',color='#E3E6EA',lw=.8); ax.set_axisbelow(True)
    for b,g in T.groupby('band'):
        c,m=CB[b]; d=g[g.kind.isin(['detected','saturated'])]; u=g[g.kind=='upper limit']; u=u[u.year>xl[0]]
        if b in line: ax.plot(d.year,d.magnitude,'-',color=c,lw=1.2,alpha=.6)
        for k,mf in (('detected',c),('saturated','white')): q=d[d.kind==k]; ax.errorbar(q.year,q.magnitude,yerr=q.error.fillna(0),fmt=m,color=c,mfc=mf,mew=1.7,ms=7.5,lw=1)
        for x in u.itertuples(): ax.annotate('',(x.year,x.magnitude+.95),(x.year,x.magnitude),arrowprops=dict(arrowstyle='->',color=c,lw=1.6)); ax.plot(x.year,x.magnitude,'_',color=c,ms=10,mew=2)
    ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_ylabel('Magnitude (brighter is up)'); ax.set_xlabel('Year'); ax.set_title(title)
    bs=[b for b in CB if b in set(T.band)]
    H=[Line2D([],[],ls='none',marker=CB[b][1],color=CB[b][0],ms=7.5,label=LB[b]) for b in bs]+[Line2D([],[],ls='none',marker='o',mfc='white',color='#4B5563',mew=1.7,ms=7.5,label='open: too bright for\nthe camera, rough'),Line2D([],[],ls='none',marker=r'$\downarrow$',color='#4B5563',ms=9,label='not seen, fainter\nthan this')]
    fig.legend(handles=H,loc='outside right center'); return fig,ax
fig,ax=hist_fig(T1[T1.kind!='neighbour mixed in'],(2014.4,2020.0),(24.2,-.6),'A star that lit up in April 2015 and was gone by 2019','x')
ax.annotate('nothing in red light in July 2013,\nat a depth of magnitude 22.3',(2014.5,21.2),color='#8E1B21',va='center'); ax.annotate('visible light\ncollapses',(2015.72,18.2),(2016.15,14.6),color='#6B4500',arrowprops=dict(arrowstyle='-',color='#6B4500'))
ax.axvspan(2017.255,2017.415,color='#DCE7F2',lw=0,zorder=0); ax.text(2017.45,3.0,'radio signal\n(April and May 2017)',color='#23496E',va='center')
# Shows: brightness-history.png: Brightness history of the pick: year across, magnitude up, seven colours of light. Red light reaches 15.7 in May 2015; 4.6 micrometres reaches 0.6 in September 2015; 2.15 micrometres fades from 6.6 to 16.7 by 2018.
# Methods: brightness-history.png
# 1. Red points come from raw VST photos of 30 April and 13 May 2015, matched to Pan-STARRS stars.
# 2. VISTA points fit the star with all its neighbours; where the star was too bright, the glare 3 to 4 arcseconds out was compared with 14 bright 2MASS stars.
# 3. The 3.4 and 4.6 micrometre points are medians of single NEOWISE readings in each half-year; readings from late 2017 on hold a neighbour star and are left out.
# 4. Arrows are limits: the spot was photographed and nothing was seen.
fig.savefig('out/brightness-history.png',dpi=200); check_figure(fig,'out/brightness-history.png',final_width_in=9.4,min_pt=8,pictures=False); plt.close(fig)
fig,ax=hist_fig(T2,(2015.3,2020.1),(21.8,2),'A second light: up by March 2017, gone by 2019','x')
# Shows: second-light.png: Brightness history of the second light in Scorpius: year across, magnitude up. It is unseen in 2015 and 2016, reaches 3.27 at 4.6 micrometres in March 2017, and fades to 17 at 2.15 micrometres in 2018.
# Methods: second-light.png
# 1. The 3.4 and 4.6 micrometre points are medians of single NEOWISE readings in each half-year.
# 2. VISTA points fit the star with all its neighbours; in June 2017 the glare was compared with bright 2MASS stars nearby.
# 3. Arrows are limits: the spot was photographed and nothing was seen.
fig.savefig('out/second-light.png',dpi=200); check_figure(fig,'out/second-light.png',final_width_in=9.4,min_pt=8,pictures=False); plt.close(fig)
nmx={'V1662 Sco (nova)':'J164849.66-445703.28','V549 Vel (nova)':'J085029.61-474528.50','V555 Nor (nova)':'J154145.37-530807.10','the pick, 2015':'J180001.93-225547.27','the second light, 2017':'J172821.43-341846.87'}
YR=[]
for k,v_ in nmx.items():
    h=S[S.nm==v_].iloc[0].h; i=int(np.argmin([a[1] for a in h]))
    for a in h[i:i+5]: 
        if 'pick' in k and a[0]>2017.5: continue
        YR.append((k,round(a[0]-h[i][0],2),round(a[1]-h[i][1],2),round(a[1]-a[2],2)))
YR=pd.DataFrame(YR,columns=['object','years_after_brightest','fade_3.4um','colour_3.4_minus_4.6']); YR.to_csv('tab/fade_beside_known_novae.csv',index=False); print(YR.to_string())
cv=Image.new('RGB',(1500,1250),'white')
for i,f in enumerate(['then-and-now.png','brightness-history.png','second-light.png']): q_=Image.open('out/'+f).convert('RGB'); q_.thumbnail((745,620)); cv.paste(q_,((i%2)*750,(i//2)*625))
cv.save(W0+'/.cache/sheet.png')


# %% cell 48

t0=time.time(); q=S[S.kind.isin(['flare','appear'])]
with ThreadPoolExecutor(16) as ex: f1=ex.map(known,q.itertuples()); list(f1); list(ex.map(older,q[(q.kind=='flare')|(q.amp>=.3)].itertuples()))
q=q.assign(vsx=[KN[x][0] for x in q.nm],ga=[KN[x][1] for x in q.nm]); print(len(q),'no answer',sum(v is None for v in q.vsx),'in VSX',sum(bool(v) for v in q.vsx),'alerts',sum(bool(v) for v in q.ga))
mainp=set(K_.patch) if 0 else set(pd.read_pickle('K.pkl').query("set=='main'").patch); PT=pd.read_pickle('K.pkl'); print(PT.columns.tolist(),PT.set.value_counts().to_dict())
Mn=P[P.patch.isin(mainp)]; print('main',Mn.stars.sum(),'bonus',P.stars.sum()-Mn.stars.sum(),S.patch.isin(mainp).sum(),S[S.patch.isin(mainp)].kind.value_counts().to_dict(), S[~S.patch.isin(mainp)].kind.value_counts().to_dict())
Q9=strong(S); Q9['spells']=[lt(x) for x in Q9.itertuples()]
for x in Q9[((Q9.kind=='flare')&(Q9.spells<=1)&(Q9.amp>=1.5))|((Q9.kind=='appear')&(Q9.amp>=.3)&(Q9.old>1))].sort_values('amp',ascending=False).itertuples(): print(x.nm,x.patch,x.kind,x.amp,round(x.old,1),KN[x.nm])
print(round(time.time()-t0))
def cds(h,fov,fn,ra=a2,de=b2,n=1000):
    for k in range(3):
        try:
            x=requests.get('https://alasky.cds.unistra.fr/hips-image-services/hips2fits',params=dict(hips=h,width=n,height=n,fov=fov,projection='TAN',coordsys='icrs',ra=ra,dec=de,format='jpg'),timeout=25)
            if x.ok: open(fn,'wb').write(x.content); return len(x.content)
            e=x.status_code
        except Exception as z_: e=repr(z_)[:80]
    return e
os.makedirs('gh',exist_ok=True)
with ThreadPoolExecutor(4) as ex: print(list(ex.map(lambda a:cds(*a),[('CDS/P/DSS2/color',.4,'gh/dss.jpg'),('CDS/P/allWISE/color',.4,'gh/wise.jpg'),('CDS/P/GLIMPSE360',.03,'gh/gl.jpg'),('CDS/P/VISTA/VVV/DR4/ColorJYZ',.03,'gh/vvv.jpg'),('CDS/P/PanSTARRS/DR1/color-i-r-g',.03,'gh/ps.jpg')])))


# %% cell 49

N3=['J192234.60+130157.06','J163830.59-471240.68','J164234.62-463753.74','J192001.72+152501.89','J171948.28-365200.64']
X3={n:S[S.nm==n].iloc[0] for n in N3}
for n,x in X3.items(): c=SkyCoord(x.ra,x.dec,unit='deg'); print(n,round(x.ra,5),round(x.dec,5),'l b',c.galactic.l.deg.round(2),c.galactic.b.deg.round(2),x.kind,[(float(a[0]),float(a[1]),float(a[2]),a[3]) for a in x.h],SC.get(n))
def esoT(x):
    r=requests.get('https://archive.eso.org/tap_obs/sync',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',MAXREC=3000,QUERY=f"SELECT dp_id,t_min,em_min,s_fov,t_exptime,instrument_name FROM ivoa.ObsCore WHERE CONTAINS(POINT('ICRS',{x.ra},{x.dec}),s_region)=1 AND instrument_name IN ('VIRCAM','OMEGACAM') AND dataproduct_type='image'"),timeout=60); return pd.read_csv(io.StringIO(r.text))
def vz(a):
    c,x,r=a
    try: return c,x.nm,vraw(c,x.ra,x.dec,r)
    except Exception as e: return c,x.nm,repr(e)[:50]
Cs=['J/A+A/680/A92/table3','II/316/gps6','II/387/virac2','I/355/gaiadr3','II/349/ps1','J/A+A/689/A196/table6','J/MNRAS/473/1059/table2','J/A+A/619/A124/catalog','VIII/107','II/293/glimpse']
with ThreadPoolExecutor(16) as ex: E9=list(ex.map(esoT,[X3[n] for n in N3[1:3]])); V9=list(ex.map(vz,[(c,X3[n],2.5) for n in N3 for c in Cs]))
for n,e_ in zip(N3[1:3],E9): v=e_[(e_.instrument_name=='VIRCAM')&(e_.s_fov>1.5)]; print(n,len(e_),{round(k*1e6,2):sorted(set(Y(g.t_min).round(2)))[-45:] for k,g in v.groupby('em_min')}, sorted(set(Y(e_[e_.instrument_name=='OMEGACAM'].t_min).round(2))))
for c,n,v in V9:
    if v: print(c,n,v if isinstance(v,str) else [{k:z[k].strip() for k in z if z[k].strip() and any(s in k for s in('_r','mag','Name','Sint','Speak','Class','class','pm'))and not k.startswith(('e_','q_'))} for z in v][:3])


# %% cell 50

def vz(a):
    c,x,r=a
    try: return c,x.nm,vraw(c,x.ra,x.dec,r)
    except Exception as e: return c,x.nm,'failed '+type(e).__name__
Cs=['J/A+A/680/A92/table3','II/316/gps6','II/387/virac2','I/355/gaiadr3','II/349/ps1','J/A+A/689/A196/table6','J/MNRAS/473/1059/table2','II/293/glimpse','VIII/113/glostar2','J/ApJ/893/65/table3']
t0=time.time()
with ThreadPoolExecutor(20) as ex: V9=list(ex.map(vz,[(c,X3[n],2.5) for n in N3 for c in Cs]))
for c,n,v in V9:
    if v: print(c,n,v if isinstance(v,str) else [{k:z[k].strip() for k in z if z[k].strip() and any(s in k for s in('_r','mag','Name','Sint','Speak','Class','class','pm'))and not k.startswith(('e_','q_'))} for z in v][:3])
print(round(time.time()-t0))


# %% cell 51

exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py","rb").read()); apply_figure_style(sizes=(12,11,10))
fdir=os.path.join(matplotlib.get_data_path(),'fonts/ttf/') if 'matplotlib' in globals() else os.path.join(__import__('matplotlib').get_data_path(),'fonts/ttf/'); FN=lambda s,b=False:ImageFont.truetype(fdir+('DejaVuSans-Bold.ttf' if b else 'DejaVuSans.ttf'),s)
fig,ax=hist_fig(T1[T1.kind!='neighbour mixed in'],(2014.4,2020.0),(24.2,-.6),'A star that lit up in April 2015 and was gone by 2019','x')
ax.annotate('nothing in red light in July 2013,\nat a depth of magnitude 22.3',(2014.5,21.8),color='#8E1B21',va='center'); ax.annotate('visible light\ncollapses',(2015.75,19.2),(2016.2,18.4),color='#6B4500',va='center',arrowprops=dict(arrowstyle='-',color='#6B4500'))
ax.axvspan(2017.255,2017.415,color='#DCE7F2',lw=0,zorder=0); ax.text(2017.45,3.0,'radio signal\n(April and May 2017)',color='#23496E',va='center')
# Shows: brightness-history.png: Brightness history of the pick: year across, magnitude up, seven colours of light. Red light reaches 15.7 in May 2015; 4.6 micrometres reaches 0.6 in September 2015; 2.15 micrometres fades from 6.6 to 16.7 by 2018.
# Changed: one label moved off a line
# Methods: brightness-history.png
# 1. Red points come from raw VST photos of 30 April and 13 May 2015, matched to Pan-STARRS stars.
# 2. VISTA points fit the star with all its neighbours; where the star was too bright, the glare 3 to 4 arcseconds out was compared with 14 bright 2MASS stars.
# 3. The 3.4 and 4.6 micrometre points are medians of single NEOWISE readings in each half-year; readings from late 2017 on hold a neighbour star and are left out.
# 4. Arrows are limits: the spot was photographed and nothing was seen.
fig.savefig('out/brightness-history.png',dpi=200); check_figure(fig,'out/brightness-history.png',final_width_in=9.4,min_pt=8,pictures=False); plt.close(fig)
C1,C2='#6D3FA0','#C2410C'
RU=[('J164234.62-463753.74','unseen before and after'),('J163830.59-471240.68','unseen before and after'),('J192234.60+130157.06','unseen before and after'),('J000427.06+640206.45','very red before the jump'),('J184300.76-034753.92','one tall peak'),('J161946.48-492722.27','one smooth peak, like a lens')]
RH=[]; fig,axs=plt.subplots(2,3,figsize=(11,6.4),sharex=True,layout='constrained')
for a_,(n_,t_) in zip(axs.ravel(),RU):
    h=S[S.nm==n_].iloc[0].h; Y_=[float(a[0]) for a in h]
    RH+=[('WISE '+n_,float(a[0]),float(a[1]),float(a[2]),a[3]) for a in h]
    a_.plot(Y_,[a[2] for a in h],'o-',color=C2,ms=5,lw=1.2); a_.plot(Y_,[a[1] for a in h],'s-',color=C1,ms=5,lw=1.2); a_.invert_yaxis(); a_.set_title(n_.split('.')[0]+n_[n_.index('.'):]+'\n'+t_,fontsize=11); a_.grid(axis='y',color='#E3E6EA',lw=.7); a_.set_axisbelow(True); a_.margins(y=.1); a_.set_xlim(2013.6,2025); a_.set_xticks([2014,2016,2018,2020,2022,2024])
RH=pd.DataFrame(RH,columns=['object','year','w1','w2','readings']); RH.to_csv('tab/runners_up_histories.csv',index=False)
fig.supylabel('Magnitude (brighter is up)',fontsize=12); fig.supxlabel('Year',fontsize=12); fig.legend(handles=[Line2D([],[],marker='o',color=C2,label='4.6 µm'),Line2D([],[],marker='s',color=C1,label='3.4 µm')],loc='outside upper center',ncols=2)
# Shows: runners-up.png: Six more lights that flared between 2014 and 2024: small line plots, year across, magnitude up, 3.4 and 4.6 micrometres. Three are seen only for one to two years; the last is a single smooth peak in 2018.
# Methods: runners-up.png
# 1. Single NEOWISE readings were grouped by half-year and the median kept.
# 2. A half-year with too few readings has no point, so a missing point means not seen or too faint for the catalogue.
fig.savefig('out/runners-up.png',dpi=180); check_figure(fig,'out/runners-up.png',final_width_in=11,min_pt=8,pictures=False); plt.close(fig)
fig,ax=plt.subplots(1,3,figsize=(12,4.5),layout='constrained')
for a_,p_,t_,rr in ((ax[0],'gh/dss.jpg','Visible light, 24 arcminutes wide',30),(ax[1],'gh/wise.jpg','Infrared (WISE, 2010), same area',30),(ax[2],'gh/vvv.jpg','Close up (VISTA), 1.8 arcminutes wide',50)): a_.imshow(Image.open(p_)); a_.add_patch(plt.Circle((499.5,499.5),rr,fill=False,ec='#5CE1FF',lw=2)); a_.set_title(t_); a_.axis('off')
# Shows: sky-photo.jpg: Three real sky pictures around the pick's place, circled: visible light from old photographs, WISE infrared from 2010, and a near-infrared close-up from VISTA. The light itself is not in them.
# Methods: sky-photo.jpg
# 1. The pictures are from the Digitized Sky Survey, WISE and the VISTA VVV survey, all through CDS sky maps.
fig.savefig('out/sky-photo.jpg',dpi=170); check_figure(fig,'out/sky-photo.jpg',final_width_in=12,min_pt=8,pictures=False); plt.close(fig)
KK=pd.read_pickle('K.pkl').merge(P[['patch','stars','n']].rename(columns={'n':'flagged'}),on='patch',how='left'); mn=(KK.set=='main').values; lw_=(KK.l.values+180)%360-180
fig,axs=plt.subplots(3,1,figsize=(10,5.6),layout='constrained')
for a,(hi,lo) in zip(axs,((182,60),(60,-60),(-60,-182))):
    a.scatter(lw_[~mn],KK.b[~mn],marker='s',s=22,fc='#B9C6D3',ec='#6B7B8C',lw=.5); a.scatter(lw_[mn],KK.b[mn],marker='D',s=46,fc='#0B6FA4',ec='white',lw=.7); a.set_xlim(hi,lo); a.set_ylim(-4.4,4.4); a.set_yticks([-3,0,3],['−3°','0°','+3°']); t_=np.arange(lo+(2 if lo==-182 else 0),hi+1,20); a.set_xticks(t_,[f'{int(x)%360}°' for x in t_])
for x_,y_,t_,dy in ((6.818,.267,'the pick, 2015',3.2),(353.492-360,.209,'the second light, 2017',-3.3)): axs[1].plot(x_,y_,'*',ms=17,color=C2,mec='white'); axs[1].text(x_,y_+dy,t_,color='#A83209',ha='center',va='center',bbox=dict(fc='white',ec='none',alpha=.85,pad=1))
axs[1].set_ylabel('Galactic latitude'); axs[2].set_xlabel('Galactic longitude'); axs[0].set_title('391 patches searched for lights that came and went')
fig.legend(handles=[Line2D([],[],marker='D',ls='none',mfc='#0B6FA4',mec='white',ms=8,label='12 main patches'),Line2D([],[],marker='s',ls='none',mfc='#B9C6D3',mec='#6B7B8C',ms=6,label='379 bonus patches')],loc='outside lower center',ncols=2)
# Shows: patch-map.png: Map of the search along the Milky Way in three strips, galactic longitude across, latitude up: 12 main and 379 bonus patches. Two stars mark the pick and the second light, both near the middle of the Galaxy on the sky.
# Methods: patch-map.png
# 1. Main centres come from the card's random recipe with seed 175645185; bonus centres are more patches of the same grid.
# 2. Marks show centres; they are not drawn to scale.
fig.savefig('out/patch-map.png',dpi=200); check_figure(fig,'out/patch-map.png',final_width_in=10,min_pt=8,pictures=False); plt.close(fig)
KK.round(4).to_csv('tab/patches.csv',index=False); print(KK.stars.isna().sum(),KK.stars.sum(),lw_.min(),KK.b.abs().max())
from scipy.ndimage import gaussian_filter
g=np.random.default_rng(1313); H_,W_=700,1100; yy_,xx_=np.mgrid[:H_,:W_]; dx=(xx_-560)/H_; dy=(yy_-350)/H_; r=np.hypot(dx,dy); th=np.arctan2(dy,dx)
def cloud(s): 
    o=np.zeros((H_,W_)); a=1.
    for k in s: z=gaussian_filter(g.standard_normal((H_//4,W_//4)),k/4,mode='wrap'); o+=a*np.asarray(Image.fromarray(((z-z.min())/np.ptp(z)*255).astype('u1')).resize((W_,H_),Image.BICUBIC))/255.; a*=.55
    return (o-o.min())/np.ptp(o)
n1,n2=cloud((60,28,12)),cloud((90,40,16,8)); R0=.30*(1+.18*(n1-.5)+.05*np.cos(5*th)); sh=np.exp(-((r-R0)/.045)**2)*(.35+1.1*n1)+.55*np.exp(-((r-.62*R0)/.05)**2)*n2; cr=np.exp(-(r/.035)**2)*3+.10/(r+.03)*np.exp(-r*3)
I_=np.zeros((H_,W_,3)); I_+=np.array([1.,.42,.16])*sh[...,None]*1.15; I_+=np.array([1.,.86,.66])*cr[...,None]*.55
st=np.zeros((H_,W_)); st[g.integers(0,H_,420),g.integers(0,W_,420)]=g.pareto(1.6,420)+.6; st=gaussian_filter(st,.9)*5+gaussian_filter(np.where(st>5,st,0),3)*8; I_+=np.clip(st,0,1.4)[...,None]*np.array([1,.9,.8])
du=np.clip((n2-.45)*2.6,0,1)*np.clip(1.15-.6*np.exp(-(r/.18)**2),0,1); I_=I_*(1-np.array([.62,.8,.92])*du[...,None])+np.array([.10,.045,.03])*du[...,None]+np.array([.012,.014,.03])
im=Image.fromarray((255*np.clip(1-np.exp(-1.5*I_),0,1)**.8).astype('u1')); d_=ImageDraw.Draw(im); d_.text((22,H_-40),'Imagined drawing, not a photo or data',font=FN(20),fill='#E6D8CC')
# Shows: imagined-nova.jpg: An imagined drawing: a small bright star inside a glowing shell of gas, with dark dust in front. It holds no data.
# Methods: imagined-nova.jpg
# 1. Painted by code from simple shapes and random clouds; it is labelled as imagined.
im.save('out/imagined-nova.jpg',quality=90)
print([np.asarray(z).shape for z in (list(R1.values()) if isinstance(R1,dict) else R1)][:2],type(R1),type(R1[0]) if not isinstance(R1,dict) else list(R1))
cv=Image.new('RGB',(1500,1500),'white')
for i,f in enumerate(['brightness-history.png','runners-up.png','sky-photo.jpg','patch-map.png','imagined-nova.jpg']): q_=Image.open('out/'+f).convert('RGB'); q_.thumbnail((745,495)); cv.paste(q_,((i%2)*750,(i//2)*500))
cv.save(W0+'/.cache/sheet.png')


# %% cell 52

shutil.copy(W0+'/.cache/sheet.png',W0+'/.cache/sheet1.png')
c0=lambda A,B: float(np.corrcoef(np.clip(A,0,1).ravel(),np.clip(B,0,1).ravel())[0,1])
msk=np.hypot(*(np.mgrid[:300,:300]-149.5))>45
cc=lambda A,B: float(np.corrcoef(A[msk],B[msk])[0,1])
print('match with July 2013: as drawn',round(cc(R1[1],R1[0]),2),'mirrored',round(cc(R1[1][:,::-1],R1[0]),2),'others',[round(cc(z,R1[0]),2) for z in R1[2:]])
if cc(R1[1][:,::-1],R1[0])>cc(R1[1],R1[0]): R1[1]=R1[1][:,::-1]; pickle.dump((R1,R2),open('tiles.pkl','wb'))
fig,axs=plt.subplots(2,4,figsize=(10,5.7),layout='constrained')
for a,z,t in zip(axs.ravel(),R1+R2,('July 2013','30 April 2015','28 May 2015','2 September 2015','September 2014','July 2015','July 2016','September 2019')):
    a.imshow(z,origin='lower',cmap='gray',vmin=0,vmax=1); a.add_patch(plt.Circle((149.5,149.5),38,fill=False,ec='#5CE1FF',lw=2)); a.set_title(t); a.set_xticks([]); a.set_yticks([]); [s.set_visible(False) for s in a.spines.values()]
axs[0,0].set_ylabel('Red light'); axs[1,0].set_ylabel('Infrared, 2.15 µm')
axs[0,0].plot([30,130],[14,14],color='white',lw=2.5); axs[0,0].text(85,24,'5 arcseconds',color='white',ha='center',va='bottom',fontsize=10,bbox=dict(fc='black',ec='none',alpha=.5,pad=1))
# Shows: then-and-now.png: The pick before, during and after its outburst: four red-light and four infrared photos of one patch of sky, 15 arcseconds wide. The circled spot is empty in 2013 and 2014, bright in 2015, and empty again in infrared by September 2019.
# Changed: the April 2015 photo was mirrored left to right and is now the same way round as the others
# Methods: then-and-now.png
# 1. Top: VST photos at 0.63 micrometres (July 2013 and April 2015) and VISTA photos at 0.88 micrometres (May and September 2015).
# 2. Bottom: VISTA photos at 2.15 micrometres. In July 2015 the light was so bright that its core is saturated.
# 3. Each photo has its sky level removed and is stretched by its own noise. North is up and east is left.
fig.savefig('out/then-and-now.png',dpi=200); check_figure(fig,'out/then-and-now.png',final_width_in=10,min_pt=8,pictures=False); plt.close(fig)
def ptile(z,px):
    q=Image.fromarray((np.clip(z,0,1)[::-1]*255).astype('u1')).resize((px,px),Image.BICUBIC).convert('RGB'); d=ImageDraw.Draw(q); rr=px*.13; d.ellipse((px/2-rr,px/2-rr,px/2+rr,px/2+rr),outline='#5CE1FF',width=max(3,px//90)); return q
sc=Image.new('RGB',(1200,630),'#0D1220'); d_=ImageDraw.Draw(sc)
for x_,k,im_ in ((56,'July 2013',R1[0]),(376,'April 2015',R1[1])): sc.paste(ptile(im_,300),(x_,208)); d_.text((x_+12,216),k,font=FN(24,True),fill='white')
d_.text((56,52),'A star flared up in 2015 and nobody told',font=FN(44,True),fill='white'); d_.text((56,122),'For months it was one of the brightest infrared lights around it',font=FN(28),fill='#BFD4EA')
for y_,t_,z_,cl in ((212,'Probably a nova',30,'white'),(252,'hidden behind dust',30,'white'),(316,'Nothing there before 2015',24,'#BFD4EA'),(352,'Seen by five telescopes',24,'#BFD4EA'),(388,'Faded away by 2019',24,'#BFD4EA'),(424,'In the constellation Sagittarius',24,'#BFD4EA'),(478,'Unconfirmed signal',26,'#FFC857')): d_.text((716,y_),t_,font=FN(z_,z_>25),fill=cl)
d_.text((56,524),'Real photos in red light, 15 arcseconds wide. Data: ESO, VST telescope',font=FN(19),fill='#8FA3BC'); d_.text((1150,570),'Star Hunter · starhunter.fun',font=FN(18),fill='#8FA3BC',anchor='ra')
# Shows: share-card.png: Share card: the empty spot in July 2013 beside the bright star in April 2015, circled, and the words that a star flared up in 2015, probably a nova hidden behind dust, unconfirmed.
# Methods: share-card.png
# 1. Two public red-light photos from the VST telescope, each stretched by its own noise.
sc.save('out/share-card.png')
fm,fb=int(KK[mn].flagged.sum()),int(KK[~mn].flagged.sum()); sm_,sb_=S.patch.isin(mainp).sum(),(~S.patch.isin(mainp)).sum(); lm=S[S.patch.isin(mainp)].kind.isin(['flare','appear']).sum(); lb=S[~S.patch.isin(mainp)].kind.isin(['flare','appear']).sum(); print(fm,fb,sm_,sb_,lm,lb)
sm=Image.new('RGB',(1400,900),'#F6F4EF'); d_=ImageDraw.Draw(sm); d_.text((50,36),'Erupting star hunt: what came out',font=FN(42,True),fill='#1B2433'); d_.text((50,94),'Seed 175645185 plus bonus patches, lights that came and went 2014 to 2024',font=FN(21),fill='#4B5768')
for x_,t_ in ((60,'12 patches'),(230,'379 bonus')): d_.text((x_+77,150),t_,font=FN(20,True),fill='#4B5768',anchor='mm')
for i_,(a_,b_,c__) in enumerate([('389,610','13,877,671','stars searched'),(str(sm_),f'{sb_:,}','flagged by the rule'),(str(lm),str(lb),'flared or came and went'),('0','2','lights picked')]):
    y_=172+i_*76
    for x_,t_ in ((60,a_),(230,b_)): d_.rounded_rectangle((x_,y_,x_+155,y_+60),12,fill='#0B6E99' if i_<3 else '#B0431A'); d_.text((x_+77,y_+30),t_,font=FN(22,True),fill='white',anchor='mm')
    d_.text((405,y_+30),c__,font=FN(24),fill='#1B2433',anchor='lm')
for x_,k,im_ in ((830,'2013',R1[0]),(1100,'2015',R1[1])): sm.paste(ptile(im_,250),(x_,165)); d_.text((x_+8,170),k,font=FN(22,True),fill='white')
d_.text((830,428),'The pick, seen by the VST in red light (data: ESO)',font=FN(20),fill='#4B5768'); d_.text((50,520),'The pick: WISE J180001.93-225547.3',font=FN(28,True),fill='#1B2433')
for i_,t_ in enumerate(['• Shape: nothing until March 2015, very bright from April 2015, faded away by 2019.','• Company: a nearby star 1.4 arcseconds away that did not change.','• Colour: red light vanished while warm dust shone. That is what a nova making dust does.','• Known? We found no report of it. Some lists could not be checked.','• Not proven: no spectrum. Two stars merging could look alike.']): d_.text((60,572+i_*44),t_,font=FN(23),fill='#1B2433')
d_.text((50,828),'Unconfirmed signal: probably a nova hidden by dust',font=FN(24,True),fill='#B0431A'); d_.text((1350,834),'Star Hunter · starhunter.fun',font=FN(18),fill='#4B5768',anchor='ra')
# Shows: summary-card.png: Summary card: stars searched, flagged and picked in main and bonus patches, two photos of the pick from 2013 and 2015, and five short facts about it. It is labelled an unconfirmed signal.
# Methods: summary-card.png
# 1. Counts come from the hunt's own tables.
sm.save('out/summary-card.png')
KNW={'J143423.88-602306.99':'WTP 19aaeqit','J181605.87-165119.48':'WTP 16aanhmb','J173822.26-311321.46':'WTP 20aabiyl','J202809.35+400906.26':'SPICY 110473'}
def row(x):
    k=x.nm; v,a=KN.get(k,([],[])) if k in KN else ([],[])
    o=dict(object='WISE '+k,ra=round(x.ra,6),dec=round(x.dec,6),radius_deg='',seed='',stars_compared='',patch=x.patch,shape=x.kind,rise_mag=x.amp if x.amp==x.amp else '',w1_peak=x.w1,w2_peak=x.w2,year_peak=round(float(x.year),1) if x.year==x.year else '')
    if k in ('J180001.93-225547.27','J172821.43-341846.87'): o.update(result='kept',reason='came and went between 2014 and 2024; not in the lists that answered; closer look done')
    elif k in KNW: o.update(result='known',reason='published as '+KNW[k])
    elif v or a: o.update(result='known',reason='listed as '+('; '.join(v+[q.split(' ')[0] for q in a]))[:120])
    elif x.kind=='wait': o.update(result='couldnt_check',reason='flagged, but the NEOWISE server stopped answering before its full history was read')
    elif x.kind in('flare','appear'): o.update(result='scored',reason='bright for part of 2014 to 2024; not in VSX or Gaia alerts; no closer look' )
    else: o.update(result='ruled_out',reason={'flat':'full history shows no flare; the quick reading misled','drop':'readings do not hold together: neighbours or bad readings'}[x.kind])
    return o
CK=pd.DataFrame([row(x) for x in S.itertuples()]); 
PC=pd.DataFrame([dict(object=f'patch {int(x.patch)}'+(f', draw {int(x.draw)} of seed 175645185' if x.set=='main' else ', bonus'),ra=round(x.ra,4),dec=round(x.dec,4),result='scored',reason=f'{int(x.stars)} stars searched, {int(x.flagged)} flagged',radius_deg=.9,seed=175645185 if x.set=='main' else '',stars_compared=int(x.stars),patch=int(x.patch)) for x in KK.itertuples()])
CK=pd.concat([CK,PC])[['object','ra','dec','result','reason','radius_deg','seed','stars_compared','patch','shape','rise_mag','w1_peak','w2_peak','year_peak']]; CK.to_csv('tab/checked.csv',index=False); print(len(CK),CK.result.value_counts().to_dict()); print(S.kind.value_counts().to_dict())
print(inspect.getsource(sortall)[:2600])
cv=Image.new('RGB',(1500,1000),'white')
for i,f in enumerate(['then-and-now.png','share-card.png','summary-card.png']): q_=Image.open('out/'+f).convert('RGB'); q_.thumbnail((745,495)); cv.paste(q_,((i%2)*750,(i//2)*500))
cv.save(W0+'/.cache/sheet2.png')


# %% cell 53

import shutil,json,inspect
cs=[''.join(c['source']) for c in json.load(open(W0+'/notebook.ipynb'))['cells'] if c['cell_type']=='code']
cs=[c for c in cs if "ptile(z,px)" in c and 'summary-card.png' in c and 'json.load' not in c][-1]
for a_,b_ in (('A star flared up in 2015 and nobody told','A star flared up in 2015, then vanished'),('For months it was one of the brightest infrared lights around it','For months it shone brightly in infrared light, behind thick dust'),('Seen by five telescopes','Seen by four telescopes')): assert a_ in cs; cs=cs.replace(a_,b_)
open('cards.py','w').write(cs); exec(cs)


# %% cell 54

CK.reason=CK.reason.str.replace(r' flagged$',' flagged by the first quick cut',regex=True); CK.to_csv('tab/checked.csv',index=False)
cv=Image.new('RGB',(1500,1000),'white')
for i,f in enumerate(['out/then-and-now.png','out/share-card.png','out/summary-card.png']): q_=Image.open(f).convert('RGB'); q_.thumbnail((745,495)); cv.paste(q_,((i%2)*750,(i//2)*500))
cv.paste(Image.open('gh/vvv.jpg').convert('RGB').crop((400,400,600,600)).resize((490,490)),(760,505)); cv.save(W0+'/.cache/sheet2.png')
h_=requests.get('https://alasky.cds.unistra.fr/VISTA/VVV_DR4/VISTA-VVV-DR4-ColorJYZ/properties',timeout=20); print(h_.status_code,h_.text[:1500])


# %% cell 55

i=[i for i,c in enumerate(json.load(open(W0+'/notebook.ipynb'))['cells']) if c['cell_type']=='code' and 'yardsticks: how the known novae' in ''.join(c['source'])][0]; print(src(i)[-1300:])
print(sorted(os.listdir('.'))[:80]); print(len(glob.glob('hi/*')))
for f in ('sco_nb.pkl','c12lab.pkl'): 
    if os.path.exists(f): z=pd.read_pickle(f); print(f,type(z),(z if hasattr(z,'head') else z)[:3] if len(z) else z); print(getattr(z,'columns',None))
print(open('tab/sagittarius_2015_history.csv').read()); print(open('tab/scorpius_2017_history.csv').read()); print(open('tab/empty_spot_control.csv').read()[:1500])


# %% cell 56

s=src(i); a0=s.index("a(subset=['w1mpro']); return d"); d0=s.rfind('def nb_',0,a0); print(s[d0:a0+40])
from scipy.spatial import cKDTree as KT
NBT=[]
def nbt(lab_,d,a,b,ep):
    d=d.copy(); d['yr']=2000+(d.mjd-51544.5)/365.25
    d['hh']=[min([2014.21,2014.7,2015.22,2015.70,2016.21,2016.69,2017.21,2017.68,2018.2,2018.65],key=lambda q_:abs(q_-t)) for t in d.yr]; d=d[(d.yr<2018.8)]
    T0=d[d.hh==d.hh.min()]; xy=np.c_[(d.ra-a)*np.cos(np.radians(b)),d.dec-b]*3600; g0=T0[(T0.w1mpro<11)&(T0.w1mpro>8)]; c0=np.c_[(g0.ra-a)*np.cos(np.radians(b)),g0.dec-b]*3600; tr=KT(xy); done=[]; out=[]
    for c,(ra_,de_) in zip(c0,g0[['ra','dec']].values):
        if np.hypot(*c)<25 or any(np.hypot(*(c-q_))<8 for q_ in done): continue
        done.append(c); s_=d.iloc[tr.query_ball_point(c,2.5)]; m=s_.groupby('hh').w1mpro.agg(['median','size']); m=m[m['size']>=4]
        if ep in m.index and len(m)>4: o=m['median'][ep]-m['median'].drop(ep).median(); out.append(o); NBT.append((lab_,round(ra_,5),round(de_,5),round(float(np.hypot(*c)),1),round(m['median'].drop(ep).median(),3),round(o,3)))
    out=np.array(out); print(lab_,'neighbours',len(out),'change: median',round(np.median(out),3),'largest',round(out[abs(out).argmax()],2))
exec(s[d0:a0+len("a(subset=['w1mpro']); return d")]); 
nbt('second light, 2017',pd.read_pickle('sco_nb.pkl'),262.08926,-34.313,2017.21)
dS=nb_(270.00809,-22.92984); print(len(dS)); nbt('pick, 2015',dS,270.00809,-22.92984,2015.70)
pd.DataFrame(NBT,columns=['field','ra','dec','distance_arcsec','usual_w1','change_at_outburst']).to_csv('tab/neighbour_control.csv',index=False)


# %% cell 57

def fin():
    global P,S
    P,S=sortall(); print(len(P),P.stars.sum(),S.kind.value_counts().to_dict())
    q=S[S.kind.isin(['flare','appear'])]; q=q[[k not in KN for k in q.nm]]; print('new',len(q))
    with ThreadPoolExecutor(12) as ex: list(ex.map(known,q.itertuples()))
    q2=q[(q.kind=='flare')|(q.amp>=.3)]
    with ThreadPoolExecutor(12) as ex: list(ex.map(older,q2.itertuples()))
    Q=strong(S); Q=Q[Q.nm.isin(q.nm)]; Q['spells']=[lt(x) for x in Q.itertuples()]
    for x in Q[((Q.kind=='flare')&(Q.spells<=1)&(Q.amp>=1.5))|((Q.kind=='appear')&(Q.amp>=.3)&(Q.old>1))].sort_values('amp',ascending=False).itertuples(): print(x.nm,round(x.ra,5),round(x.dec,5),x.patch,x.kind,x.amp,round(x.old,1),KN[x.nm],[(float(a[0]),float(a[1]),float(a[2])) for a in x.h][:14])
if 'nm' not in S: print('no nm')
fin()
L12=pd.read_pickle('card12.pkl'); print(L12[1].columns.tolist()); print(L12[1].iloc[0].to_dict())
if os.path.exists('c12lab.pkl'): z=pd.read_pickle('c12lab.pkl'); print(type(z), z.columns.tolist() if hasattr(z,'columns') else str(z)[:800])


# %% cell 58

cs_=[''.join(c['source']) for c in json.load(open(W0+'/notebook.ipynb'))['cells'] if c['cell_type']=='code']; cs_=[c for c in cs_ if 'def fin()' in c][-1]
cs_=cs_.replace("P,S=sortall();","P,S=sortall(); S['nm']=[NM(a,b) for a,b in zip(S.ra,S.dec)];").replace("if 'nm' not in S: print('no nm')\n",""); open('fin.py','w').write(cs_[:cs_.index('fin()\nL12')]); exec(cs_)
