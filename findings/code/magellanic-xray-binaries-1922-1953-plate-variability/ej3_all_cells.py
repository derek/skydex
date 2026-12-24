#!/usr/bin/env python3
# Claude Science — the python cells of one conversation, exported 2026-12-24 04:48 UTC
# assembled by Claude Science from its record of each cell (the cell's code as read back after it ran) — the code that RAN, nothing re-derived but for ACCOUNT-ID-REMOVED, which stands for an account's folder in a path, and for a cell marked kept, which stands indented inside try/except and ends with the statement that failed; run it top to bottom in one interpreter

# ── cell 1 · run_sszcrcgxhgt6pa02edv095f3rd · succeeded ─────────────────────────────────────────────
import sys,os
print(sys.version, os.getcwd(), os.environ.get('CS_WORKDIR'))
import importlib
for m in ['numpy','scipy','pandas','matplotlib','astropy','requests','PIL']:
    try: print(m, importlib.import_module(m).__version__)
    except Exception as e: print(m, e)
import urllib.request
for u in ["https://www.astrouw.edu.pl/ogle/ogle4/OCVS/","https://vizier.cds.unistra.fr/viz-bin/VizieR","https://ogledb.astrouw.edu.pl/~ogle/OCVS/"]:
    try: print(u, urllib.request.urlopen(u,timeout=20).status)
    except Exception as e: print(u,e)

# ── cell 2 · run_w0v4wjzwrz44j99ecaxb26sb1b · succeeded ─────────────────────────────────────────────

import requests,io,re,os,json,numpy as np,pandas as pd
os.makedirs('ej3/lc',exist_ok=True)
V="https://vizier.cfa.harvard.edu/viz-bin/asu-tsv"
def viz(src,cols=None,**kw):
    p={'-source':src,'-out.max':'unlimited'}
    if cols:p['-out']=cols
    else:p['-out.all']=''
    p.update(kw)
    t=requests.get(V,params=p,timeout=110).text
    L=[l for l in t.split('\n') if l and not l.startswith('#')]
    if len(L)<4:return pd.DataFrame()
    h=L[0].split('\t');return pd.DataFrame([l.split('\t') for l in L[3:] if l.count('\t')==len(h)-1],columns=h).map(str.strip)
l1=viz('J/AJ/138/1003/table1');l3=viz('J/AJ/138/1003/table3')
s1=viz('J/AJ/140/416/table1');s3=viz('J/AJ/140/416/table3')
n=viz('J/ApJ/749/177')
y=viz('J/A+A/639/A116/table2')
for d in (l1,l3,s1,s3,n,y): print(d.shape,list(d.columns)[:20])
l1.to_csv('ej3/l1.csv');l3.to_csv('ej3/l3.csv');s1.to_csv('ej3/s1.csv');s3.to_csv('ej3/s3.csv');n.to_csv('ej3/n.csv');y.to_csv('ej3/y.csv')
print(l1.head(3).to_string());print(s1.head(3).to_string());print(n.head(3).to_string())

# ── cell 3 · run_31ts218vnsdmhge313b65mc3zs · succeeded ─────────────────────────────────────────────

f=lambda c:pd.to_numeric(c,errors='coerce')
def mk(t1,t3,cl,gal,oth):
    a=t1.copy();a['cls']=a[cl];a['gal']=gal;a['oth']=a[oth]
    m=t3.drop_duplicates('Name').set_index('Name')
    for c in('Bmag','Vmag'):a[c]=f(a.Name.map(m[c]))
    a['ra']=f(a.RAJ2000);a['de']=f(a.DEJ2000)
    return a[['Name','oth','gal','cls','Bmag','Vmag','ra','de']]
A=pd.concat([mk(l1,l3,'Class','LMC','OName'),mk(s1,s3,'CC','SMC','ANames')])
hms=lambda s:sum(float(x)/60**i for i,x in enumerate(s.split()))
dms=lambda s:-sum(abs(float(x))/60**i for i,x in enumerate(s.split()))
N=n[f(n.r)>150] if False else n.copy()
print(n.Cat.value_counts().to_dict(), n.P.value_counts().to_dict())
N['ra']=N.RAJ2000.map(hms)*15;N['de']=N.DEJ2000.map(dms);N['Vmag']=f(N.Vmag);N['Bmag']=N.Vmag+f(N['B-V']);N['Name']='2MASS '+N['2MASS'];N['oth']=N.Comm;N['gal']='LMC';N['cls']=N.SpT+' [N12 cat'+N.Cat+']'
N=N[N.Cat=='1']
Y=y[(f(y.Rank)<=2)].copy();Y['ra']=f(Y.RAJ2000);Y['de']=f(Y.DEJ2000);Y['Vmag']=f(Y.VmagM2002);Y['Bmag']=f(Y.BPmag)+.8;Y['Name']=Y.SimbadName;Y['oth']='Y20 '+Y.ID;Y['gal']='SMC';Y['cls']='RSG [Y20]'
A=pd.concat([A,N[A.columns],Y[A.columns]],ignore_index=True)
# merge within 3"
from scipy.spatial import cKDTree
r=np.radians;xyz=np.c_[np.cos(r(A.de))*np.cos(r(A.ra)),np.cos(r(A.de))*np.sin(r(A.ra)),np.sin(r(A.de))]
t=cKDTree(xyz);keep=np.ones(len(A),bool)
for i,j in sorted(t.query_pairs(np.radians(3/3600))):
    if keep[i] and keep[j]:
        keep[j]=False
        for c in('Bmag','Vmag'):
            if np.isnan(A.at[i,c]):A.at[i,c]=A.at[j,c]
A=A[keep].reset_index(drop=True)
print(len(A),A.Bmag.isna().sum(),A.groupby('gal').size().to_dict())
for c in(13,14,14.5,15,15.5,16):print(c,(A.Bmag<c).sum(),((A.Vmag<c-1.6)&A.Bmag.isna()).sum())
A.to_csv('ej3/all.csv',index=False)
U="https://api.starglass.cfa.harvard.edu/public/dasch/dr7/"
import time,csv
def post(e,p,t=60):
    err=''
    for k in range(3):
        try:
            q=requests.post(U+e,json=p,timeout=t)
            if q.status_code==200:return q.json()
            err=q.text[:200]
        except Exception as x:err=str(x)[:200]
        time.sleep(1+k)
    raise RuntimeError(err)
# S Dor and R71 quick look
for nm,ra,de in(('S Dor',79.5597,-69.2502),('R71',75.5322,-71.3370),('HV 888',76.0592,-67.2706),('mid', 82.0,-68.0)):
    t0=time.time()
    for rc in('apass','atlas'):
        c=list(csv.DictReader(post('querycat',dict(refcat=rc,ra_deg=ra,dec_deg=de,radius_arcsec=20 if nm!='mid' else 300))))
        print(nm,rc,len(c),[(x['ref_number'],x['stdmag'],x['num_matches']) for x in c][:12],round(time.time()-t0,1))

# ── cell 4 · run_hwncgahzx2s53h8jrw8rqkhmxq · succeeded ─────────────────────────────────────────────

import threading
from concurrent.futures import ThreadPoolExecutor
COL='date_jd series plate_number limiting_mag_local magcal_magdep magcal_local_rms magcal_iso mag_iso fwhm_deg plate_center_dist_deg blended_mag aflags bflags time_accuracy_days exposure_number solution_number drad_rms2 ra_deg dec_deg ellipticity'.split()
def lc(rc,rn,gb):
    l=post('lightcurve',dict(refcat=rc,ref_number=int(rn),gsc_bin_index=int(gb)))
    d=pd.read_csv(io.StringIO('\n'.join(l)),low_memory=False);d=d[[c for c in COL if c in d]];return d[d.date_jd.notna()].reset_index(drop=True)
def cat(ra,de,r):
    o=[]
    for rc in('apass','atlas'):
        for x in csv.DictReader(post('querycat',dict(refcat=rc,ra_deg=ra,dec_deg=de,radius_arcsec=r))):
            x['rc']=rc;x['n']=int(x['num_matches'] or 0);x['sep']=3600*np.hypot((float(x['ra_deg'])-ra)*np.cos(np.radians(de)),float(x['dec_deg'])-de);o.append(x)
    return o
log={}
def one(i):
    p=f'ej3/lc/{i:05d}.pkl'
    if os.path.exists(p):log[i]='have';return
    try:
        a=A.loc[i];c=[x for x in cat(a.ra,a.de,6) if x['n']>=300]
        if not c:log[i]='few';return
        x=max(c,key=lambda x:x['n']);d=lc(x['rc'],x['ref_number'],x['gsc_bin_index']);pd.to_pickle((x,c,d),p);log[i]='ok'
    except Exception as e:log[i]='err '+str(e)[:80]
J=A[(A.Bmag<15.5)|A.Bmag.isna()].sort_values('Bmag').index.tolist()
def run():
    with ThreadPoolExecutor(14) as p:list(p.map(one,J))
th=threading.Thread(target=run,daemon=True);th.start()
time.sleep(75);import collections;print(len(J),collections.Counter(v[:3] for v in log.values()))

# ── cell 5 · run_e0seqwrvvtyxhgn5njmgmgr7my · succeeded ─────────────────────────────────────────────

W=os.environ['CS_WORKDIR'];os.makedirs(W+'/.cache/ej3',exist_ok=True)
import subprocess;print(subprocess.run(f'mv {W}/ej3/lc {W}/.cache/ej3/lc && ln -s {W}/.cache/ej3/lc {W}/ej3/lc',shell=True,capture_output=True,text=True))
code='''
import pandas as pd,numpy as np,glob,os
BAD=sum(1<<k for k in (6,7,9,10,11,12,13,15,23,24,25,27))
def clean(d,minser=15):
    d=d[d.magcal_magdep.notna()&d.limiting_mag_local.notna()]
    af=d.aflags.fillna(0).astype('int64')
    d=d[((af&BAD)==0)&(d.magcal_magdep<d.limiting_mag_local-0.2)&(d.magcal_local_rms<0.6)&(d.time_accuracy_days.fillna(0)<5)].copy()
    d['yr']=2000+(d.date_jd-2451545)/365.25
    d=d[d.series.map(d.series.value_counts())>=minser]
    if len(d)<100:return None
    m=d.magcal_magdep.astype(float).values.copy();k=np.floor(d.yr.values/5).astype(int);s=d.series.values
    for _ in range(3):
        base=pd.Series(m).groupby(k).transform('median').values
        m=m-pd.Series(m-base).groupby(s).transform('median').values
    d['m']=m
    g=d.assign(nt=np.floor(d.date_jd)).groupby('nt').agg(yr=('yr','mean'),jd=('date_jd','mean'),m=('m','median'),n=('m','size'),ser=('series','first')).reset_index()
    return d,g
def win(g,W=150,step=25,base_yr=8,excl=1.5,nmin=5):
    t=g.jd.values;m=g.m.values;c=np.arange(t[0],t[-1],step);a=np.searchsorted(t,c-W/2);b=np.searchsorted(t,c+W/2);out=[]
    for C,i,j in zip(c,a,b):
        if j-i<nmin:continue
        i0,i1=np.searchsorted(t,[C-base_yr*365,C-excl*365]);j0,j1=np.searchsorted(t,[C+excl*365,C+base_yr*365])
        if i1-i0<8 or j1-j0<8:continue
        B=np.concatenate([m[i0:i1],m[j0:j1]]);w=m[i:j]
        out.append((C,j-i,np.median(w),np.median(m[i0:i1]),np.median(m[j0:j1]),np.median(B),np.percentile(w,25),np.percentile(w,75),1.4826*np.median(abs(B-np.median(B)))))
    return pd.DataFrame(out,columns='jd n med pre post base q25 q75 s'.split())
def events(w,sign=1,dmin=0.4,z=5):
    if len(w)<10:return [],np.nan
    D=(sign*(w.med-w.base)).values;S=max(1.4826*np.median(abs(D-np.median(D))),0.03)
    edge=(sign*(w.med-(w[['pre','post']].max(axis=1) if sign>0 else w[['pre','post']].min(axis=1)))).values
    q=((w.q25-w.base) if sign>0 else (w.base-w.q75)).values
    ok=(D>=dmin)&(D>=z*S)&(q>=0.5*dmin)&(edge>=0.7*dmin);ev=[];cur=None;J=w.jd.values
    for i in np.where(ok)[0]:
        if cur is not None and J[i]-J[cur[-1]]<400:cur.append(i)
        else:cur=[i];ev.append(cur)
    r=[]
    for e in ev:
        k=e[int(np.argmax(D[e]))];r.append(dict(jd=J[k],yr=2000+(J[k]-2451545)/365.25,depth=D[k],n=int(w.n[k]),z=D[k]/S,S=S,span=J[e[-1]]-J[e[0]]+25,s=w.s[k]))
    return r,S
def full(p):
    i=int(os.path.basename(p)[:-4])
    try:x,c0,d=pd.read_pickle(p);c=clean(d)
    except Exception as e:return i,None,[]
    if c is None:return i,None,[]
    d,g=c;w=win(g);E=[]
    for sg in(1,-1):
        e,S=events(w,sg)
        for q in e:
            u=d[abs(d.date_jd-q['jd'])<120];b=d[(abs(d.date_jd-q['jd'])>500)&(abs(d.date_jd-q['jd'])<2920)].groupby('series').m.median()
            v=u.groupby('series').m.median()-b;q['nser']=int((sg*v>0.5*q['depth']).sum());q['nserall']=int(v.notna().sum());E.append(dict(i=i,sg=sg,**q))
    # slow change: 3-yr bins
    bn=g.groupby(np.floor(g.yr/3)).m.agg(['median','size']);bn=bn[bn['size']>=10]['median']
    sm=1.4826*np.median(abs(g.m-g.m.median()))
    return i,dict(i=i,rc=x['rc'],std=float(x['stdmag']),sep=x['sep'],mag=g.m.median(),plates=len(d),nights=len(g),sd=sm,S=events(w)[1],yrs=len(w)*25/365.25,slow=(bn.max()-bn.min()) if len(bn)>5 else np.nan,slowyr_b=bn.idxmin()*3 if len(bn)>5 else np.nan,slowyr_f=bn.idxmax()*3 if len(bn)>5 else np.nan),E
'''
open('ej3/ejdet.py','w').write(code)
import sys;sys.path.insert(0,os.path.abspath('ej3'));import ejdet,importlib;importlib.reload(ejdet)
from multiprocessing import get_context
def search(P):
    with get_context('fork').Pool(3) as p:R=p.map(ejdet.full,P,chunksize=8)
    return pd.DataFrame([r[1] for r in R if r[1]]),pd.DataFrame([e for r in R for e in r[2]])
import glob
P=sorted(glob.glob(W+'/.cache/ej3/lc/*.pkl'));t0=time.time();S,E=search(P);print(len(P),len(S),time.time()-t0,collections.Counter(v[:3] for v in log.values()))
print(S.describe().T.round(2).to_string())
def show(E,S,n=40):
    M=E.merge(S[['i','mag','sd','nights']],on='i');M['name']=A.Name[M.i].values;M['cls']=A.cls[M.i].values;M['oth']=A.oth[M.i].values
    print(M.sort_values(['sg','z'],ascending=False)[['i','name','oth','cls','sg','yr','depth','n','z','S','span','nser','nserall','mag','sd','nights']].round(2).head(n).to_string())
print(E.sg.value_counts());show(E,S,70)

# ── cell 6 · run_kmy1yk0rk1xdbnrrrhhn4p963q · failed — kept as far as the statement that failed in the chat, since later cells may use what it set before that; a re-run prints its error and goes on ──
try:

    BAD=ejdet.BAD
    def load1(p):
        try:x,c0,d=pd.read_pickle(p)
        except Exception:return None
        d=d[d.magcal_magdep.notna()&d.limiting_mag_local.notna()]
        d=d[((d.aflags.fillna(0).astype('int64')&BAD)==0)&(d.magcal_magdep<d.limiting_mag_local-0.2)&(d.magcal_local_rms<0.6)&(d.time_accuracy_days.fillna(0)<5)]
        if len(d)<100:return None
        i=int(os.path.basename(p)[:-4])
        return pd.DataFrame(dict(i=np.int32(i),jd=d.date_jd.values,ser=d.series.values,pl=d.plate_number.values.astype('int32'),ex=(d.solution_number.fillna(0).values).astype('int8'),m=d.magcal_magdep.values.astype('f4'),lim=d.limiting_mag_local.values.astype('f4')))
    def gather():
        P=sorted(glob.glob(W+'/.cache/ej3/lc/*.pkl'))
        with get_context('fork').Pool(3) as p:R=[r for r in p.map(load1,P,chunksize=16) if r is not None]
        D=pd.concat(R,ignore_index=True);D['ser']=D.ser.astype('category');return D
    def platefix(D,rad=1.2,kmin=6,kmax=25,iters=2):
        """subtract star median per series, then on each plate exposure the median residual of nearest similar-brightness stars"""
        D=D.copy();D['key']=D.groupby(['ser','pl','ex','jd'],observed=True).ngroup()
        D['ss']=D.groupby(['i','ser'],observed=True).ngroup()
        n=D.groupby('ss').m.transform('size');D=D[n>=12].copy()
        ra=A.ra.values;de=A.de.values;med=D.groupby('i').m.median()
        D['b']=D.groupby('ss').m.transform('median').astype('f4');D['r']=D.m-D.b
        D=D.sort_values('key').reset_index(drop=True)
        k=D.key.values;st=np.r_[0,np.flatnonzero(np.diff(k))+1,len(k)]
        X=np.c_[(ra*np.cos(np.radians(de)))[D.i],de[D.i],D.i.map(med).values/2.0*0.8]
        for it in range(iters):
            r=D.r.values.astype('f8');cor=np.full(len(r),np.nan);nn=np.zeros(len(r),int)
            for a,b in zip(st[:-1],st[1:]):
                if b-a<kmin+1:continue
                x=X[a:b];d2=((x[:,None,:]-x[None,:,:])**2).sum(-1);np.fill_diagonal(d2,99)
                K=min(kmax,b-a-1);idx=np.argpartition(d2,K-1,axis=1)[:,:K];dd=np.take_along_axis(d2,idx,1);v=r[a:b][idx].copy();v[dd>rad**2*1.5]=np.nan
                c=np.isfinite(v).sum(1);ok=c>=kmin
                with np.errstate(all='ignore'):
                    import warnings;warnings.simplefilter('ignore');cor[a:b][ok]=np.nanmedian(v[ok],axis=1)
                nn[a:b]=c
            D['cor']=cor;D['nn']=nn;D['m2']=D.m-D.cor
            g=D[D.cor.notna()].groupby('ss').m2.median();D['b']=D.ss.map(g);D['r']=(D.m-D.b).astype('f4')
            D=D[D.b.notna()].reset_index(drop=True) if it==0 else D
            k=D.key.values;st=np.r_[0,np.flatnonzero(np.diff(k))+1,len(k)]
            X=np.c_[(ra*np.cos(np.radians(de)))[D.i],de[D.i],D.i.map(med).values/2.0*0.8]
        D=D[D.cor.notna()].copy();D['f']=D.m2-D.b+D.i.map(med).values
        return D
    t0=time.time();D0=gather();print(len(D0),D0.i.nunique(),time.time()-t0)
except Exception:
    __import__("builtins").print("cell 6 failed; going on:", __import__("builtins").ascii(__import__("sys").exc_info()[1]))

# ── cell 7 · run_22qvr66kebctbmhawjtp2v5mwy · succeeded ─────────────────────────────────────────────

open('ej3/ejload.py','w').write('''
import pandas as pd,numpy as np,os
from ejdet import BAD
def load1(p):
    try:x,c0,d=pd.read_pickle(p)
    except Exception:return None
    d=d[d.magcal_magdep.notna()&d.limiting_mag_local.notna()]
    d=d[((d.aflags.fillna(0).astype('int64')&BAD)==0)&(d.magcal_magdep<d.limiting_mag_local-0.2)&(d.magcal_local_rms<0.6)&(d.time_accuracy_days.fillna(0)<5)]
    if len(d)<100:return None
    i=int(os.path.basename(p)[:-4])
    return pd.DataFrame(dict(i=np.int32(i),jd=d.date_jd.values,ser=d.series.values,pl=d.plate_number.values.astype('int32'),ex=(d.solution_number.fillna(0).values).astype('int8'),m=d.magcal_magdep.values.astype('f4'),lim=d.limiting_mag_local.values.astype('f4')))
''')
from ejload import load1
t0=time.time();D0=gather();print(len(D0),D0.i.nunique(),time.time()-t0)
D=platefix(D0);print(len(D),time.time()-t0)
fx=(D.f-D.i.map(D.groupby('i').f.median())).abs().groupby(D.i).median()*1.4826
raw=(D.m-D.groupby('ss').m.transform('median')).abs().groupby(D.i).median()*1.4826
print('scatter raw',raw.median(),'fixed',fx.median())
print(collections.Counter(v[:3] for v in log.values()))

# ── cell 8 · run_ywbf4sw2rfe5a61efba9h52ymn · succeeded ─────────────────────────────────────────────

print(collections.Counter(v[:70] for v in log.values() if v[:3]=='err').most_common(4))
import inspect
src=inspect.getsource(platefix).replace("['ser','pl','ex','jd']","['ser','pl','ex']")
exec(src)
def stats(D):
    fx=(D.f-D.i.map(D.groupby('i').f.median())).abs().groupby(D.i).median()*1.4826
    raw=(D.m-D.groupby('ss').m.transform('median')).abs().groupby(D.i).median()*1.4826
    return raw.median(),fx.median()
t0=time.time();D=platefix(D0);print(len(D),time.time()-t0,stats(D))

# ── cell 9 · run_9qdgbx55kcpjnjmjmpr4f4y0xs · succeeded ─────────────────────────────────────────────

open('ej3/ejev.py','w').write('''
import numpy as np,pandas as pd
from ejdet import win,events
def nights(d):
    d=d.assign(nt=np.floor(d.jd));g=d.groupby('nt').agg(jd=('jd','mean'),m=('f','median'),n=('f','size')).reset_index();g['yr']=2000+(g.jd-2451545)/365.25;return g
def star(a,**kw):
    i,d=a;g=nights(d)
    if len(g)<100:return None,[]
    w=win(g);E=[]
    if len(w)<10:return None,[]
    for sg in(1,-1):
        e,S=events(w,sg,**kw)
        for q in e:
            u=d[abs(d.jd-q['jd'])<120];b=d[(abs(d.jd-q['jd'])>500)&(abs(d.jd-q['jd'])<2920)].groupby('ser',observed=True).f.median()
            v=u.groupby('ser',observed=True).f.median()-b;q['nser']=int((sg*v>0.5*q['depth']).sum());q['nall']=int(v.notna().sum());q['npl']=len(u);E.append(dict(i=i,sg=sg,**q))
    bn=g.groupby(np.floor(g.yr/3)).m.agg(['median','size']);bn=bn[bn['size']>=8]['median'];k=len(bn)>5
    return dict(i=i,mag=g.m.median(),plates=len(d),nights=len(g),sd=1.4826*np.median(abs(g.m-g.m.median())),S=S,yrs=len(w)*25/365.25,slow=bn.max()-bn.min() if k else np.nan,y_br=bn.idxmin()*3 if k else np.nan,y_fa=bn.idxmax()*3 if k else np.nan),E
''')
import ejev;importlib.reload(ejev)
from functools import partial
def search(D,**kw):
    J=[(int(i),d[['jd','ser','f']]) for i,d in D.groupby('i')]
    with get_context('fork').Pool(3) as p:R=p.map(partial(ejev.star,**kw),J,chunksize=8)
    return pd.DataFrame([r[0] for r in R if r[0]]),pd.DataFrame([e for r in R for e in r[1]])
t0=time.time();S,E=search(D);print(time.time()-t0,len(S),S.yrs.sum())
def show(E,S,n=40,by=('sg','z')):
    M=E.merge(S[['i','mag','sd','nights']],on='i')
    for c in('Name','oth','cls'):M[c]=A[c][M.i].astype(str).str[:22].values
    print(M.sort_values(list(by),ascending=False)[['i','Name','oth','cls','sg','yr','depth','n','z','S','span','nser','nall','npl','mag','sd','nights']].round(2).head(n).to_string())
print(E.sg.value_counts().to_dict());show(E[(E.nser>=2)],S,80)
print(S.sort_values('slow',ascending=False).head(30).assign(name=lambda x:A.Name[x.i].values,oth=lambda x:A.oth[x.i].values,cls=lambda x:A.cls[x.i].values).round(2).to_string())

# ── cell 10 · run_4va5k7bz1h7mfrryc9098zezzj · succeeded ────────────────────────────────────────────

import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
def pl(ids,D,fn,marks={}):
    fig,ax=plt.subplots(len(ids),1,figsize=(15,2.3*len(ids)),squeeze=False)
    for a,i in zip(ax[:,0],ids):
        g=ejev.nights(D[D.i==i]);a.plot(g.yr,g.m,'.',ms=2.5,c='#888');b=g.groupby(np.floor(g.jd/60)).agg(yr=('yr','mean'),m=('m','median'),n=('m','size'));b=b[b.n>=3];a.plot(b.yr,b.m,'o',ms=3,c='#c33')
        lo,hi=np.percentile(g.m,[.5,99.5]);a.set_ylim(hi+.15,lo-.15);a.set_title(f'{i} {A.Name[i]} {A.oth[i]} {A.cls[i]}',fontsize=9,loc='left')
        for m in marks.get(i,[]):a.axvline(m,c='b',lw=.5)
        a.set_xlim(1888,1992)
    fig.tight_layout();fig.savefig(W+'/.cache/'+fn,dpi=65);plt.close(fig)
pl([1048,1015,6222,5653,3040,8025,772,60],D,'a.png',{1048:[1934.23,1945.46],1015:[1936.15],6222:[1948.88],5653:[1950.53],3040:[1943.34],8025:[1929.92],772:[1934.51]})
pl([413,687,5380,421,8253,8263,7529,1676],D,'b.png')

# ── cell 11 · run_2pcwj8dpx911s3fgqjqj4gpg6y · succeeded ────────────────────────────────────────────

def one(i):
    p=f'ej3/lc/{i:05d}.pkl'
    if os.path.exists(p):log[i]='have';return
    for k in range(6):
        try:
            a=A.loc[i];c=[x for x in cat(a.ra,a.de,6) if x['n']>=300]
            if not c:log[i]='few';return
            x=max(c,key=lambda x:x['n']);d=lc(x['rc'],x['ref_number'],x['gsc_bin_index']);pd.to_pickle((x,c,d),p);log[i]='ok';return
        except Exception as e:
            log[i]='err '+str(e)[:80];time.sleep(3+4*k)
def retry():
    th.join()
    J2=[i for i in J if log.get(i,'err')[:3]=='err' or i not in log]
    with ThreadPoolExecutor(7) as p:list(p.map(one,J2))
    global retry_done;retry_done=True
retry_done=False
th2=threading.Thread(target=retry,daemon=True);th2.start()
print(th.is_alive(),collections.Counter(v[:3] for v in log.values()),len(J)-len(log))

# ── cell 12 · run_964wtnsjeh9km4s2semjwb7zq4 · succeeded ────────────────────────────────────────────

os.makedirs(W+'/.cache/ej3/ct',exist_ok=True)
import random
tA=cKDTree(np.c_[A.ra*np.cos(np.radians(A.de)),A.de])
CT=[]
def ctone(i):
    for k in range(6):
        try:
            a=A.loc[i];M=mags.get(i);c=[x for x in cat(a.ra,a.de,400) if x['rc']=='apass' and x['n']>=300 and float(x['stdmag'])<20]
            o=[]
            for x in c:
                r_,d_=float(x['ra_deg']),float(x['dec_deg'])
                if x['sep']>30 and abs(float(x['stdmag'])-(M or 13.5))<0.8 and tA.query([r_*np.cos(np.radians(d_)),d_])[0]>6/3600:o.append(x)
            random.Random(i).shuffle(o)
            for x in o[:1]:
                p=W+f"/.cache/ej3/ct/{x['ref_number']}.pkl"
                if not os.path.exists(p):pd.to_pickle((x,[],lc(x['rc'],x['ref_number'],x['gsc_bin_index'])),p)
                CT.append(i)
            return
        except Exception as e:time.sleep(3+4*k)
mags=dict(zip(S.i,S.mag))
def ctrun():
    th2.join();ks=sorted(mags);random.Random(3).shuffle(ks)
    with ThreadPoolExecutor(7) as p:list(p.map(ctone,ks[:600]))
th3=threading.Thread(target=ctrun,daemon=True);th3.start()

# ── cell 13 · run_k54kmnj9nmc6c87yfg7pz34cyk · succeeded ────────────────────────────────────────────

print(th.is_alive(),th2.is_alive(),len(CT),collections.Counter(v[:3] for v in log.values()),len(J)-len(log),len(glob.glob(W+'/.cache/ej3/ct/*')))
t0=time.time();D0=gather();print(len(D0),D0.i.nunique(),time.time()-t0)
D=platefix(D0);print(len(D),D.i.nunique(),time.time()-t0,stats(D));D.to_pickle(W+'/.cache/ej3/D.pkl')

# ── cell 14 · run_d5jwgh557yc1hxx0ryft796gfm · succeeded ────────────────────────────────────────────

t0=time.time();S,E=search(D);print(time.time()-t0,len(S),S.yrs.sum());S.to_csv('ej3/S1.csv',index=False);E.to_csv('ej3/E1.csv',index=False)
print(E.sg.value_counts().to_dict(),(E.nser>=2).sum());show(E[(E.nser>=2)],S,90)

# ── cell 15 · run_8v7a2g15tvbn90700hskfe2kw5 · succeeded ────────────────────────────────────────────

s=open('ej3/ejev.py').read()
s=s.replace("def star(a,**kw):","def star(a,wk={},**kw):").replace("w=win(g);","w=win(g,**wk);").replace("abs(d.jd-q['jd'])<120","abs(d.jd-q['jd'])<wk.get('W',150)*.6").replace("abs(d.jd-q['jd'])>500","abs(d.jd-q['jd'])>wk.get('excl',1.5)*365").replace("abs(d.jd-q['jd'])<2920","abs(d.jd-q['jd'])<wk.get('base_yr',8)*365")
open('ej3/ejev.py','w').write(s);importlib.reload(ejev)
t0=time.time();S2,E2=search(D,wk=dict(W=365,step=60,base_yr=12,excl=3,nmin=12),dmin=0.25,z=5);print(time.time()-t0,len(S2),S2.yrs.sum())
def tab(E,S,n=60):
    M=E.merge(S[['i','mag','sd','nights']],on='i')
    for c in('Name','oth','cls'):M[c]=A[c][M.i].astype(str).str[:20].values
    return M.sort_values(['sg','z'],ascending=False)[['i','Name','oth','cls','sg','yr','depth','n','z','S','span','nser','nall','npl','mag','sd','nights']].round(2)
print(len(E2),(E2.nser>=2).sum());T2=tab(E2[E2.nser>=2],S2);print(T2.to_string())

# ── cell 16 · run_48tps9fan6wa49vx7fkf2f994k · succeeded ────────────────────────────────────────────

pl([3040,6222,7624,7205,7145,60,4481,3670],D,'a.png',{r.i:[r.yr] for r in E2.itertuples()})
pl([3815,999,4619,2368,1603,12,8025,1889],D,'b.png',{**{r.i:[r.yr] for r in E.itertuples()},**{r.i:[r.yr] for r in E2.itertuples()}})
# slow: 5-yr medians, min 15 nights and >=2 series agreeing
def slow(i,d):
    g=ejev.nights(d);g['b']=np.floor(g.yr/4);b=g.groupby('b').m.agg(['median','size']);b=b[b['size']>=15]['median']
    if len(b)<4:return None
    x,n=b.idxmax(),b.idxmin();dd=d.assign(b=np.floor((2000+(d.jd-2451545)/365.25)/4))
    v=dd[dd.b==x].groupby('ser',observed=True).f.agg(['median','size'])-0;u=dd[dd.b==n].groupby('ser',observed=True).f.agg(['median','size'])
    j=v.join(u,rsuffix='2',how='inner');j=j[(j['size']>=5)&(j['size2']>=5)];df=j['median']-j['median2']
    return dict(i=i,rng=b.max()-b.min(),yf=x*4,yb=n*4,nb=len(b),ns=len(j),nok=int((df>.5*(b.max()-b.min())).sum()),within=1.4826*np.median(abs(g.m-g.b.map(b)).dropna()))
Q=pd.DataFrame([r for r in(slow(i,d) for i,d in D.groupby('i')) if r]);Q['q']=Q.rng/Q.within
for c in('Name','oth','cls'):Q[c]=A[c][Q.i].astype(str).str[:20].values
Q['mag']=Q.i.map(S.set_index('i').mag);print(len(Q),Q.rng.quantile([.5,.9,.99]).round(2).tolist());print(Q[(Q.nok>=2)].sort_values('rng',ascending=False).head(45).round(2).to_string())

# ── cell 17 · run_d7v8t93mvac4kyky35a8ajazka · succeeded ────────────────────────────────────────────

pl([1048,4226,2980,1674,1676,830,5001,5012],D,'a.png',{r.i:[r.yr] for r in E2.itertuples()})
x=A[A.cls.str.contains('XRB')|A.oth.str.contains('XRB|SXP',na=False)];print(x.assign(got=x.index.isin(D.i.unique()),lg=[log.get(i) for i in x.index]).to_string())
for t in('J/A+A/586/A81','J/A+A/459/901','J/A+A/442/1135'):
    try:q=viz(t);print(t,q.shape,list(q.columns));
    except Exception as e:print(t,e)
print(th.is_alive(),th2.is_alive(),collections.Counter(v[:3] for v in log.values()))

# ── cell 18 · run_9pwefcy6bvmkcwthja107ezgx5 · succeeded ────────────────────────────────────────────

h1=viz('J/A+A/586/A81');h2=viz('J/A+A/707/A225');print(h2.shape,list(h2.columns));print(h1.head(3).to_string());print(h2.head(3).T.to_string())
h1.to_csv('ej3/h1.csv');h2.to_csv('ej3/h2.csv')
def notes(t):
    return requests.get(V,params={'-source':t,'-meta.all':''},timeout=60).text
print('\n'.join(l for l in notes('J/A+A/586/A81').split('\n') if l.startswith('#Column'))[:3500])
print('\n'.join(l for l in notes('J/A+A/707/A225').split('\n') if l.startswith('#Column') or l.startswith('#Name'))[:4500])

# ── cell 19 · run_2ejz0vxc7jn1m51ae7g2wcz0hd · succeeded ────────────────────────────────────────────

g1=viz('J/A+A/586/A81',['Seq','RAO','DEO','Bmag','Vmag','conf','Pspin','Porb','em','Ha1','SimbadName','RAJ2000','DEJ2000','dbib'])
g2=viz('J/A+A/707/A225',['XrayName','Type','RAGdeg','DEGdeg','Gmag','BPmag','Pspin','Porb','Halpha','GaiaDR3','RAJ2000','DEJ2000'])
print(g1.shape,g2.shape,list(g1.columns));print(g1.conf.value_counts().to_dict());print(g2.Type.value_counts().to_dict())
H=[]
for r in g1.to_dict('records'):
    if not r['RAO']:continue
    H.append(dict(Name=(r['SimbadName'] or f"HS16-{r['Seq']}"),oth=f"HS16 {r['Seq']} conf{r['conf']}",gal='SMC',cls='HMXB '+r['em'],Bmag=f(pd.Series([r['Bmag']]))[0],Vmag=f(pd.Series([r['Vmag']]))[0],ra=hms(r['RAO'])*15,de=dms(r['DEO']),conf=int(r['conf']),Pspin=r['Pspin']))
for r in g2.to_dict('records'):
    H.append(dict(Name=r['XrayName'],oth=r['GaiaDR3'],gal='LMC',cls='HMXB '+r['Type'],Bmag=float(r['BPmag']),Vmag=float(r['Gmag']),ra=float(r['RAGdeg']),de=float(r['DEGdeg']),conf=1 if '?' not in r['Type'] else 5,Pspin=r['Pspin']))
H=pd.DataFrame(H);H.index=90000+np.arange(len(H));print(len(H),(H.Vmag<16.2).sum(),H.groupby('gal').size().to_dict());H.to_csv('ej3/hmxb.csv')
AH=H
Hlog={}
def hone(i):
    p=f'ej3/lc/{i:05d}.pkl'
    if os.path.exists(p):Hlog[i]='ok';return
    a=H.loc[i]
    for k in range(8):
        try:
            c=[x for x in cat(a.ra,a.de,5) if x['n']>=200 and x['sep']<4 and (abs(float(x['stdmag'])-a.Vmag)<1.0 or not np.isfinite(a.Vmag))]
            if not c:Hlog[i]='few';return
            x=max(c,key=lambda x:x['n']);d=lc(x['rc'],x['ref_number'],x['gsc_bin_index']);pd.to_pickle((x,c,d),p);Hlog[i]='ok';return
        except Exception as e:Hlog[i]='err '+str(e)[:60];time.sleep(3+3*k)
th4=threading.Thread(target=lambda:list(ThreadPoolExecutor(5).map(hone,H.index)),daemon=True);th4.start()

# ── cell 20 · run_55mnbp8kr5w49em4hxyw3ww03p · succeeded ────────────────────────────────────────────

hx=H.ra*np.cos(np.radians(H.de));tH=cKDTree(np.c_[hx,H.de])
def hm(i,rad=5):
    a=A.loc[i];d,j=tH.query([a.ra*np.cos(np.radians(a.de)),a.de]);return (H.index[j],H.Name.iloc[j],H.oth.iloc[j],H.Pspin.iloc[j],round(d*3600,1)) if d*3600<rad else None
print('fast',[(i,A.Name[i],hm(i)) for i in sorted(set(E2[E2.nser>=2].i)|set(E[E.nser>=2].i))])
print('slow',[(i,A.Name[i],hm(i)) for i in Q[Q.nok>=2].sort_values('rng',ascending=False).head(45).i if hm(i)])
A['hm']=[hm(i) is not None for i in A.index];u=set(S.i);print('searched stars that are HMXB',sum(A.hm[i] for i in u),len(u))
print(collections.Counter(v[:3] for v in Hlog.values()),collections.Counter(v[:3] for v in log.values()),th2.is_alive())

# ── cell 21 · run_t8ykbhxjxzsyz0g4x4vxabvjgf · succeeded ────────────────────────────────────────────

print(collections.Counter(v[:3] for v in Hlog.values()),collections.Counter(v[:3] for v in log.values()),th2.is_alive(),th4.is_alive(),len(CT))
B=A.copy()
m5=[(h,hm_) for h,hm_ in [(k,tA.query([H.ra[k]*np.cos(np.radians(H.de[k])),H.de[k]])) for k in H.index]]
dup={h:int(q[1]) for h,q in m5 if q[0]*3600<4};newH=[h for h in H.index if h not in dup or not os.path.exists(f'ej3/lc/{dup[h]:05d}.pkl')]
print(len(dup),len(newH),sum(os.path.exists(f'ej3/lc/{h:05d}.pkl') for h in newH))
B=pd.concat([A,H]);POS=B[['ra','de']]
src=inspect.getsource(platefix) if False else src
s2=src.replace("ra=A.ra.values;de=A.de.values;","ra=pd.Series(POS.ra);de=pd.Series(POS.de);").replace("(ra*np.cos(np.radians(de)))[D.i]","D.i.map(ra*np.cos(np.radians(de))).values").replace("de[D.i]","D.i.map(de).values")
exec(s2);print(s2[:400])
def bad_ids():  # HMXB duplicates of catalogue entries already fetched
    return {h for h in dup if os.path.exists(f'ej3/lc/{dup[h]:05d}.pkl')}

# ── cell 22 · run_3z9xbad9nx9t6wy5rgkwa38g1g · succeeded ────────────────────────────────────────────

print(collections.Counter(v[:3] for v in Hlog.values()),collections.Counter(v[:3] for v in log.values()),th2.is_alive(),th4.is_alive(),len(CT))
D0=gather();D0=D0[~D0.i.isin(bad_ids())];print(D0.i.nunique())
D=platefix(D0);D.to_pickle(W+'/.cache/ej3/D.pkl');print(len(D),D.i.nunique(),stats(D))

# ── cell 23 · run_s9yeakccrsffc5c57zpxf14gkj · succeeded ────────────────────────────────────────────

def met(i,d):
    g=ejev.nights(d);g=g[(g.yr>1922)&(g.yr<1954)]
    b=g.groupby(np.floor(g.yr)).m.agg(['median','size','std']);b=b[b['size']>=5]
    if len(b)<12 or len(g)<150:return None
    w=1.4826*np.median(abs(g.m-g.groupby(np.floor(g.yr)).m.transform('median')));err=1.25*w/np.sqrt(b['size']);v=np.var(b['median'],ddof=1)-np.mean(err**2)
    return dict(i=i,nyr=len(b),nn=len(g),within=w,exc=np.sign(v)*np.sqrt(abs(v)),rng=b['median'].max()-b['median'].min(),mag=g.m.median())
t0=time.time();MT=pd.DataFrame([r for r in(met(i,d) for i,d in D.groupby('i')) if r]);print(len(MT),time.time()-t0)
hset={dup[h]:h for h in dup}
def grp(i):
    if i>=90000:return 'HMXB' 
    if i in hset:return 'HMXB'
    c=str(A.cls[i]);
    if 'XRB' in c:return 'HMXB'
    if 'RSG' in c or re.match(r'^[\[ ]*[KM]\d?',c) or ' M' in c[:3]:return 'RSG'
    if re.search(r'\d[^ ]*e|Be|\de',c) and re.match(r'[OB]',c):return 'Be'
    if re.match(r'[OB]',c):return 'OB'
    if re.match(r'W|BAT',c):return 'WR'
    return 'other'
MT['g']=MT.i.map(grp);MT['hid']=MT.i.map(lambda i:i if i>=90000 else hset.get(i,np.nan));MT['conf']=MT.hid.map(H.conf)
print(MT.groupby('g').agg(n=('i','size'),mag=('mag','median'),w=('within','median'),exc=('exc','median'),e90=('exc',lambda v:np.percentile(v,90))).round(3))
print(MT[(MT.g=='HMXB')].groupby('conf').agg(n=('i','size'),exc=('exc','median')))
B['g']=''
x=MT[MT.g.isin(['HMXB','Be','OB'])].sort_values('exc',ascending=False).head(40);x['Name']=B.Name[x.i].values;x['cls']=B.cls[x.i].values;print(x.round(2).to_string())

# ── cell 24 · run_9cx75k5f9vcw5hje2wp2v3zx92 · succeeded ────────────────────────────────────────────

snap=dict(log);unq=[i for i,v in snap.items() if v[:3]=='err'];print('left unqueried',len(unq),'with B<15.5:',sum(A.Bmag[i]<15.5 for i in unq))
cat_real=cat
cat=lambda *a,**k:[]
time.sleep(12);print(th2.is_alive(),th3.is_alive())
for i in unq:log[i]='notqueried'
mags=dict(zip(MT.i,MT.mag))
CTlog={}
def ctone2(i):
    a=B.loc[i];M=mags[i]
    for k in range(8):
        try:
            c=[x for x in cat_real(a.ra,a.de,350) if x['n']>=300 and float(x['stdmag'])<20];o=[]
            for x in c:
                r_,d_=float(x['ra_deg']),float(x['dec_deg']);u=[r_*np.cos(np.radians(d_)),d_]
                if x['sep']>20 and abs(float(x['stdmag'])-M)<0.7 and tA.query(u)[0]>5/3600 and tH.query(u)[0]>5/3600:o.append(x)
            if not o:CTlog[i]='none';return
            x=random.Random(int(i)).choice(o);p=W+f"/.cache/ej3/ct/{i:05d}.pkl"
            if not os.path.exists(p):pd.to_pickle((x,[],lc(x['rc'],x['ref_number'],x['gsc_bin_index'])),p)
            CTlog[i]='ok';return
        except Exception as e:CTlog[i]='err '+str(e)[:60];time.sleep(2+3*k)
pool=[int(i) for i in MT.i if i>=90000 or hset.get(i)]+random.Random(3).sample([int(i) for i in MT[MT.g.isin(['OB','Be'])].i],450)
th5=threading.Thread(target=lambda:list(ThreadPoolExecutor(7).map(ctone2,pool)),daemon=True);th5.start()

# ── cell 25 · run_mtm36scyyptc2sbs0b3jcp296q · succeeded ────────────────────────────────────────────

# frozen event rules on everything: short (150 d) and long (1 yr) windows
LONG=dict(W=365,step=60,base_yr=12,excl=3,nmin=12)
t0=time.time();Dh=D[D.i.isin(set(MT[MT.g=='HMXB'].i))]
def both(D):
    s1,e1=search(D);s2,e2=search(D,wk=LONG,dmin=0.25,z=5);e1['win']='150d';e2['win']='1yr'
    return s1,s2,pd.concat([e1,e2])
sh1,sh2,eh=both(Dh);eh=eh[eh.nser>=2];eh['Name']=B.Name[eh.i].values;eh['hname']=[H.Name[h] if h in H.index else '' for h in eh.i.map(lambda i:i if i>=90000 else hset.get(i,-1))];eh['conf']=eh.i.map(lambda i:H.conf.get(i if i>=90000 else hset.get(i,-1)))
print(len(sh1),sh1.yrs.sum(),sh2.yrs.sum()*60/25);print(eh.sort_values(['i','yr'])[['i','Name','hname','conf','win','sg','yr','depth','n','z','span','nser','nall','npl']].round(2).to_string());print(time.time()-t0)

# ── cell 26 · run_sxgmkazrv00w3n7ap0ns8my514 · failed — kept as far as the statement that failed in the chat, since later cells may use what it set before that; a re-run prints its error and goes on ──
try:

    REF={}
    for p in glob.glob(W+'/.cache/ej3/lc/*.pkl'):
        try:x=pd.read_pickle(p)[0];REF[int(os.path.basename(p)[:-4])]=(x['rc'],x['ref_number'],float(x['ra_deg']),float(x['dec_deg']))
        except Exception:pass
    ids=sorted(set(D.i),key=lambda i:(i in hset or i>=90000)==False);seen={};drop=set()
    for i in ids:
        k=REF[i][:2]
        if k in seen:drop.add(i)
        else:seen[k]=i
    # same star through the two catalogues (positions within 3")
    pp=np.array([(REF[i][2]*np.cos(np.radians(REF[i][3])),REF[i][3]) for i in ids if i not in drop]);kk=[i for i in ids if i not in drop]
    for a,b in cKDTree(pp).query_pairs(3/3600):drop.add(max(kk[a],kk[b],key=lambda i:ids.index(i)))
    print('duplicates dropped',len(drop),[ (i,B.Name[i]) for i in drop if grp(i)=='HMXB'])
    D=D[~D.i.isin(drop)];MT=MT[~MT.i.isin(drop)]
    pl([90013,4226,90104,90135,90009,90007,90058,2980],D,'a.png',{r.i:[r.yr] for r in eh.itertuples()})
except Exception:
    __import__("builtins").print("cell 26 failed; going on:", __import__("builtins").ascii(__import__("sys").exc_info()[1]))

# ── cell 27 · run_96106yyzjernntb5t3jy5p0f9e · succeeded ────────────────────────────────────────────

exec(inspect.getsource(pl).replace('A.','B.') if False else """
def pl(ids,D,fn,marks={},xl=(1888,1992)):
    fig,ax=plt.subplots(len(ids),1,figsize=(15,2.3*len(ids)),squeeze=False)
    for a,i in zip(ax[:,0],ids):
        g=ejev.nights(D[D.i==i]);a.plot(g.yr,g.m,'.',ms=2.5,c='#888');b=g.groupby(np.floor(g.jd/60)).agg(yr=('yr','mean'),m=('m','median'),n=('m','size'));b=b[b.n>=3];a.plot(b.yr,b.m,'o',ms=3,c='#c33')
        lo,hi=np.percentile(g.m,[.5,99.5]);a.set_ylim(hi+.15,lo-.15);a.set_title(f'{i} {B.Name[i]} {B.oth[i]} {B.cls[i]}',fontsize=9,loc='left')
        for m in marks.get(i,[]):a.axvline(m,c='b',lw=.5)
        a.set_xlim(*xl)
    fig.tight_layout();fig.savefig(W+'/.cache/'+fn,dpi=65);plt.close(fig)
""")
plt.close('all')
pl([i for i in [90013,4226,90104,90135,90009,90007,90058,90035] if (D.i==i).any()],D,'c.png',{r.i:[r.yr] for r in eh.itertuples()})
print(D.i.nunique(),MT.groupby('g').size().to_dict(),collections.Counter(v[:3] for v in CTlog.values()))

# ── cell 28 · run_f5jbh4j7bx1zq3863awsfd9ah7 · succeeded ────────────────────────────────────────────

s1,s2,ea=both(D);ea=ea[ea.nser>=2].copy();ea['g']=ea.i.map(grp);ea['Name']=B.Name[ea.i].values;ea['cls']=B.cls[ea.i].values
s1['g']=s1.i.map(grp);s1.to_csv('ej3/S.csv',index=False);ea.to_csv('ej3/Eall.csv',index=False)
print(s1.groupby('g').agg(n=('i','size'),yrs=('yrs','sum')));print(ea.groupby(['g','win','sg']).size().unstack(fill_value=0));print(ea.groupby('g').i.nunique())
print(ea[ea.g!='HMXB'].sort_values('z',ascending=False)[['i','Name','cls','win','sg','yr','depth','n','z','span','nser','nall']].round(2).to_string())

# ── cell 29 · run_zeh5kjnd5sfh9hrcsj53n3h7q5 · succeeded ────────────────────────────────────────────

def corr_against(Dr,N,rad=1.2,kmin=6,kmax=25,iters=2):
    """same plate correction for new stars N (index i, positions in P2), references = Dr residuals (Dr already corrected; raw residual = m - star/series median b)"""
    N=N.copy();N['ss']=N.groupby(['i','ser'],observed=True).ngroup();N=N[N.groupby('ss').m.transform('size')>=12].copy()
    R=Dr.assign(rr=Dr.m-Dr.b);ra=POS.ra;de=POS.de;medr=Dr.groupby('i').f.median()
    rx=R.i.map(ra*np.cos(np.radians(de))).values;ry=R.i.map(de).values;rm=R.i.map(medr).values*.4;rr=R.rr.values;ri=R.i.values
    keyr={k:v for k,v in R.reset_index(drop=True).groupby(['ser','pl','ex'],observed=True).indices.items()}
    med=N.groupby('i').m.median();out=np.full(len(N),np.nan)
    nx=N.i.map(P2.ra*np.cos(np.radians(P2.de))).values;ny=N.i.map(P2.de).values;nm=N.i.map(med).values*.4;own=N.i.map(P2.own).values
    for n,(s,p,e) in enumerate(zip(N.ser.astype(str).values,N.pl.values,N.ex.values)):
        j=keyr.get((s,p,e))
        if j is None or len(j)<kmin:continue
        d2=(rx[j]-nx[n])**2+(ry[j]-ny[n])**2+(rm[j]-nm[n])**2;k=np.argpartition(d2,min(kmax,len(j)-1))[:kmax] if len(j)>kmax else np.arange(len(j))
        k=k[d2[k]<rad**2*1.5]
        if len(k)>=kmin:out[n]=np.median(rr[j[k]])
    N['cor']=out;N=N[N.cor.notna()].copy();N['m2']=N.m-N.cor;N['b']=N.groupby('ss').m2.transform('median');N['f']=N.m2-N.b+N.i.map(med).values
    return N
def gather_ct():
    P=sorted(glob.glob(W+'/.cache/ej3/ct/*.pkl'))
    with get_context('fork').Pool(3) as p:R=[r for r in p.map(load1,P,chunksize=16) if r is not None]
    P2=pd.DataFrame([(int(os.path.basename(q)[:-4]),*(lambda x:(float(x['ra_deg']),float(x['dec_deg']),x['ref_number'],float(x['stdmag']),x.get('color')))(pd.read_pickle(q)[0])) for q in P],columns='i ra de ref std col'.split()).set_index('i');P2['own']=0
    return pd.concat(R,ignore_index=True),P2
print(collections.Counter(v[:3] for v in CTlog.values()),th5.is_alive())

# ── cell 30 · run_1pw3k8e688fxjdsypc39zt3na2 · succeeded ────────────────────────────────────────────

from scipy import stats as st
print(collections.Counter(v[:3] for v in CTlog.values()),th5.is_alive())
C0,P2=gather_ct();t0=time.time();DC=corr_against(D,C0);print(len(C0),len(DC),DC.i.nunique(),time.time()-t0)
c1,c2,ec=both(DC);print('control',len(c1),c1.yrs.sum());print(ec[['i','win','sg','yr','depth','n','z','nser','nall']].round(2).to_string() if len(ec) else 'none')
MC=pd.DataFrame([r for r in(met(i,d) for i,d in DC.groupby('i')) if r])
ev=set(ea.i);a=s1[s1.g=='HMXB'].i;b=s1[s1.g.isin(['OB','Be'])].i;be=s1[s1.g=='Be'].i
def fish(x,y,E=ev):
    t=[[sum(i in E for i in x),sum(i not in E for i in x)],[sum(i in E for i in y),sum(i not in E for i in y)]];return t,st.fisher_exact(t,alternative='greater')
print('HMXB vs OB+Be',fish(a,b),'vs Be',fish(a,be))
known42=[i for i in a if i<90000 and (A.cls[i].find('XRB')<0)];new=[i for i in a if i>=90000]
print('added later only',fish(new,b))
q=lambda g:MT[MT.g.isin(g)].exc.values
print('exc>0.1: HMXB %.3f Be %.3f OB %.3f field %.3f'%tuple((v>.1).mean() for v in(q(['HMXB']),q(['Be']),q(['OB']),MC.exc.values)))
print('med exc',[np.median(v).round(4) for v in(q(['HMXB']),q(['Be']),q(['OB']),MC.exc.values)]);print(st.mannwhitneyu(q(['HMXB']),q(['Be']),alternative='greater'),st.mannwhitneyu(q(['HMXB']),q(['OB','Be']),alternative='greater'))
# magnitude-matched
rng=np.random.default_rng(1);X=MT[MT.g=='HMXB'];Y=MT[MT.g.isin(['OB','Be'])];r=[]
for _ in range(500):
    pick=[rng.choice(Y[(abs(Y.mag-x.mag)<.3)].exc.values) if (abs(Y.mag-x.mag)<.3).any() else np.nan for x in X.itertuples()];r.append(np.nanmean(np.array(pick)>.1))
print('matched share>0.1:',np.mean(r),np.max(r),'HMXB',(X.exc>.1).mean(), 'n',(X.exc>.1).sum(),len(X))
print(MT[(MT.g=='HMXB')].groupby('conf').exc.agg(['size',lambda v:(v>.1).sum()]))

# ── cell 31 · run_g5sygf10st1e3zsx55805t0f1g · succeeded ────────────────────────────────────────────

X=MT[MT.g=='HMXB'].copy();X['nm']=X.hid.map(lambda h:H.Name.get(h,'')) ;X['alt']=X.i.map(B.Name);X['ref']=X.hid.map(H.oth)
ok=X[X.conf<=3];bad=X[X.conf>=4];nc=X[X.conf.isna()];print(len(ok),(ok.exc>.1).sum(),len(bad),(bad.exc>.1).sum(),len(nc),(nc.exc>.1).sum())
beq=MT[MT.g=='Be'].exc>.1;obq=MT[MT.g=='OB'].exc>.1
F=lambda a,b:st.fisher_exact([[a.sum(),(~a).sum()],[b.sum(),(~b).sum()]],alternative='greater')
print('conf vs doubtful',F(ok.exc>.1,bad.exc>.1),'\nvs Be',F(ok.exc>.1,beq),'\nvs OB',F(ok.exc>.1,obq),beq.sum(),len(beq),obq.sum(),len(obq))
for g in('SMC','LMC'):
    gl=lambda s:s.i.map(B.gal)==g
    print(g,(ok[gl(ok)].exc>.1).sum(),gl(ok).sum(),'Be',(beq[MT[MT.g=='Be'].i.map(B.gal)==g]).sum(),(MT[MT.g=='Be'].i.map(B.gal)==g).sum(),'OB',(obq[MT[MT.g=='OB'].i.map(B.gal)==g]).sum(),(MT[MT.g=='OB'].i.map(B.gal)==g).sum())
for t in(.08,.1,.12,.15):print(t,round((ok.exc>t).mean(),3),round((MT[MT.g=='Be'].exc>t).mean(),3),round((MT[MT.g=='OB'].exc>t).mean(),3),round((MC.exc>t).mean(),3),round((bad.exc>t).mean(),3))
# matched on magnitude AND galaxy for confirmed only
Y=MT[MT.g.isin(['OB','Be'])].assign(gal=lambda x:x.i.map(B.gal));Yb=MT[MT.g=='Be'].assign(gal=lambda x:x.i.map(B.gal))
for lab,YY in(('OB+Be',Y),('Be',Yb)):
    r=[]
    for _ in range(1000):
        o=[]
        for x in ok.itertuples():
            c=YY[(abs(YY.mag-x.mag)<.4)&(YY.gal==B.gal[x.i])].exc.values
            if len(c):o.append(rng.choice(c)>.1)
        r.append(np.mean(o))
    print(lab,'matched mean',np.mean(r),'97.5%',np.percentile(r,97.5),'max',max(r))
print(X.sort_values('exc',ascending=False)[['i','nm','alt','ref','conf','mag','nyr','nn','within','exc','rng']].head(40).round(2).to_string())

# ── cell 32 · run_6zqem4e2k0y2km5zq13k288h4k · succeeded ────────────────────────────────────────────

# lead star by telescope series
L=D[D.i==1048].copy();L['yr']=2000+(L.jd-2451545)/365.25
base=L[((L.yr>1928)&(L.yr<1933.3))|((L.yr>1935.8)&(L.yr<1945.2))].groupby('ser',observed=True).f.agg(['median','size',lambda v:1.4826*np.median(abs(v-v.median()))])
for a,b in((1933.4,1935.4),(1945.3,1946.6)):
    q=L[(L.yr>a)&(L.yr<b)];print(a,b);print(q.groupby('ser',observed=True).f.agg(['median','size','min','max']).join(base,rsuffix='_base').dropna().round(2).to_string())
g=ejev.nights(L);g['q']=np.floor(g.yr*6)/6;print(g[(g.yr>1932.5)&(g.yr<1936)|(g.yr>1944)&(g.yr<1948)].groupby('q').m.agg(['median','size']).round(2).T.to_string())

# ── cell 33 · run_0abtb3285pehbykbjd47x1wx1m · succeeded ────────────────────────────────────────────
for n in ['A','B','H','D','MT','MC','s1','s2','ea','eh','DC','P2','grp','met','pl','REF','F','st','both']:
    v=globals().get(n); print(n,type(v).__name__, getattr(v,'shape',None) or (len(v) if hasattr(v,'__len__') else ''), list(v.columns)[:25] if hasattr(v,'columns') else (list(v)[:3] if isinstance(v,(dict,set,list)) else ''))
import inspect
for n in ['met','pl','platefix','grp']:
    try: print(inspect.getsource(globals()[n]))
    except Exception as e: print(n,e)
k=list(D)[0]; print(type(D[k])); print(D[k].head() if hasattr(D[k],'head') else D[k])

# ── cell 34 · run_rekk3sg4bc9a07sz7w571j05mp · failed — kept as far as the statement that failed in the chat, since later cells may use what it set before that; a re-run prints its error and goes on ──
try:
    import os,sys,json,time,gzip,base64,urllib.request,numpy as np,pandas as pd
    W=os.environ['CS_WORKDIR'];os.makedirs(W+'/.cache/ej3/cu',exist_ok=True)
    L=1048;ra0,de0=83.774908,-67.004379
    # --- neighbours during outbursts
    Db=dict(tuple(D[D.i.isin(B.index[(np.hypot((B.ra-ra0)*np.cos(np.radians(de0)),B.de-de0)<1.0)])].groupby('i')))
    def shift(d,a,b,c0,c1):
        y=2000+(d.jd-2451545)/365.25
        w=d.f[(y>a)&(y<b)];o=d.f[((y>c0)&(y<a-.5))|((y>b+.5)&(y<c1))]
        return (w.median()-o.median(),len(w),len(o)) if len(w)>=8 and len(o)>=20 else (np.nan,len(w),len(o))
    WN=[(1933.8,1934.7,1930,1939),(1945.4,1946.0,1941,1950)]
    nb=[]
    for i,d in Db.items():
        nb.append(dict(i=i,Name=B.Name[i],g=B.g[i],mag=d.f.median(),sep_arcmin=60*np.hypot((B.ra[i]-ra0)*np.cos(np.radians(de0)),B.de[i]-de0),d1934=shift(d,*WN[0])[0],d1945=shift(d,*WN[1])[0]))
    nb=pd.DataFrame(nb).sort_values('sep_arcmin');print(nb[nb.i==L].to_string());q=nb[nb.i!=L]
    print(len(q),q[['d1934','d1945']].describe().round(3).to_string());print(q[(q.d1934<-.25)|(q.d1945<-.25)].to_string())
    q[q.sep_arcmin<20].pipe(lambda x:print(len(x),x[['d1934','d1945']].agg(['median','min','max'])))
    # --- planted
    import ejev,inspect;print(inspect.signature(ejev.star))
    rs=np.random.default_rng(5);ids=[i for i in s1.i if B.g[i] in('OB','Be') ];pick=rs.choice(ids,400,replace=False)
except Exception:
    __import__("builtins").print("cell 34 failed; going on:", __import__("builtins").ascii(__import__("sys").exc_info()[1]))

# ── cell 35 · run_z8x3vv63efbcdkj00cmkt9nmpz · succeeded ────────────────────────────────────────────
import time,ejev
print(s1.g.value_counts().to_dict())
rs=np.random.default_rng(5);ids=s1.i[s1.g.isin(['OB','Be'])].values;pick=rs.choice(ids,min(300,len(ids)),replace=False)
G={i:d for i,d in D[D.i.isin(pick)].groupby('i')}
wk1=dict(W=365,step=60,base_yr=12,excl=3,nmin=12)
def run(d,i):
    E=[]
    for wk,kw in(({},{}),(wk1,dict(dmin=.25,z=5))):
        E+=[e for e in ejev.star((i,d),wk,**kw)[1] if e['nser']>=2]
    return E
rows=[];t0=time.time()
for amp,dur in((.3,1.),(.5,.5),(.5,1.),(.5,3.),(.8,1.)):
    for i,d in G.items():
        c=rs.uniform(1924,1951);y=2000+(d.jd-2451545)/365.25;m=(abs(y-c)<dur/2)
        E=run(d.assign(f=d.f-amp*m),i);rows.append((i,amp,dur,round(c,2),int(m.sum()),any(e['sg']<0 and abs(e['yr']-c)<max(dur,.75) for e in E)))
    x=[r for r in rows if r[1]==amp and r[2]==dur];print(amp,dur,sum(r[5] for r in x),len(x),round(time.time()-t0),flush=True)
PL=pd.DataFrame(rows,columns='star amp_mag dur_yr centre n_plates found'.split());PL.to_csv(W+'/.cache/ej3/PL.csv',index=False)

# ── cell 36 · run_p59jnq6xny74yejhhpb8a1vv73 · succeeded ────────────────────────────────────────────
import requests,csv,io,re
from concurrent.futures import ThreadPoolExecutor
API="https://api.starglass.cfa.harvard.edu/public/dasch/dr7/"
def post(n,p):
    for k in range(6):
        try:
            r=requests.post(API+n,json=p,timeout=70)
            if r.ok:return r.json()
        except Exception as e:r=None
        time.sleep(3+4*k)
    raise RuntimeError(getattr(r,'text','x')[:100])
cat=pd.DataFrame(list(csv.DictReader(post('querycat',dict(refcat='apass',ra_deg=ra0,dec_deg=de0,radius_arcsec=900)))))
for c in('ra_deg','dec_deg','stdmag','color','num_matches'):cat[c]=pd.to_numeric(cat[c],errors='coerce')
cat['sep']=3600*np.hypot((cat.ra_deg-ra0)*np.cos(np.radians(de0)),cat.dec_deg-de0)
CO=cat[(cat.sep>40)&cat.stdmag.between(12.2,16.2)&(cat.num_matches>250)];print(len(CO))
x=D[D.i==L].assign(yr=lambda d:2000+(d.jd-2451545)/365.25);x['ser']=x.ser.astype(str);SS=[]
for a,b,t in((1930,1933.2,'before34'),(1933.8,1934.7,'during34'),(1935.2,1938,'after34'),(1942,1945,'before45'),(1945.4,1946.0,'during45'),(1946.8,1949,'after45')):
    q=x[(x.yr>a)&(x.yr<b)&x.ser.isin(['a','b','mf'])];SS.append(q.assign(tag=t).sort_values('lim',ascending=False).groupby('ser').head(5))
SS=pd.concat(SS);print(SS.groupby(['tag','ser']).size().unstack())
def g1(r):
    pid=f"{r.ser}{int(r.pl):05d}";p=W+f'/.cache/ej3/cu/{r.tag}_{pid}.fits'
    try:
        if not os.path.exists(p):open(p,'wb').write(gzip.decompress(base64.b64decode(post('cutout',dict(plate_id=pid,solution_number=int(r.ex),center_ra_deg=ra0,center_dec_deg=de0)))))
        return p
    except Exception as e:return 'ERR '+pid+str(e)[:80]
with ThreadPoolExecutor(5) as p:res=list(p.map(g1,SS.itertuples()))
print(sum(not r.startswith('ERR') for r in res),[r for r in res if r.startswith('ERR')][:3])
b=open([r for r in res if r[0]=='/'][0],'rb').read(2880*4);print('\n'.join(b[i:i+80].decode('latin1') for i in range(0,80*70,80)))

# ── cell 37 · run_temyrjgecfnk2vbyb6sqy047h6 · succeeded ────────────────────────────────────────────
import glob,shutil
os.makedirs('code',exist_ok=True)
SC=1.44
CO2=CO[(CO.sep<560)&(CO.stdmag<15.8)];ok=[ (np.hypot((cat.ra_deg-r.ra_deg)*np.cos(np.radians(de0)),cat.dec_deg-r.dec_deg)*3600<18)[cat.stdmag<r.stdmag+1.5].sum()==1 for r in CO2.itertuples()];CO2=CO2[ok];print('isolated comparison stars',len(CO2))
def proj(ra,de):
    a,d,a0,d0=map(np.radians,(ra,de,ra0,de0));c=np.sin(d0)*np.sin(d)+np.cos(d0)*np.cos(d)*np.cos(a-a0)
    return 417-np.degrees(np.cos(d)*np.sin(a-a0)/c)/.0004,417+np.degrees((np.cos(d0)*np.sin(d)-np.sin(d0)*np.cos(d)*np.cos(a-a0))/c)/.0004
def rd(p):
    b=open(p,'rb').read();h=b[:28800].decode('latin1');e=h.index('END'+' '*77);n=(e//2880+1)*2880
    H={h[i:i+8].strip():h[i+9:i+80].split('/')[0].strip() for i in range(0,e,80)};nx,ny=int(H['NAXIS1']),int(H['NAXIS2'])
    im=np.frombuffer(b,'>i2',nx*ny,n).reshape(ny,nx).astype(float)*float(H.get('BSCALE',1))+float(H.get('BZERO',0));return im
def ap(im,x,y,r):
    n=int(np.ceil(r*4));xi,yi=int(round(x)),int(round(y))
    if min(xi-n,yi-n)<0 or max(xi,yi)+n+1>im.shape[0]:return np.nan
    s=im[yi-n:yi+n+1,xi-n:xi+n+1];Y,X=np.mgrid[-n:n+1,-n:n+1]
    if (s==0).mean()>.05:return np.nan
    b=np.median(s)
    for _ in range(3):
        w=(np.hypot(X-(x-xi),Y-(y-yi))<r)*np.clip(s-b,0,None)
        if w.sum()<=0:return np.nan
        x,y=xi+(w*X).sum()/w.sum(),yi+(w*Y).sum()/w.sum()
    R=np.hypot(X-(x-xi),Y-(y-yi));b=np.median(s[(R>2*r)&(R<4*r)]);return (s[R<r]-b).sum()
R=[];IM={}
for p in sorted(glob.glob(W+'/.cache/ej3/cu/*.fits')):
    im=rd(p);v=im[im!=0]
    if len(v)<1e5:continue
    if np.median(v)-np.percentile(v,.2)>np.percentile(v,99.8)-np.median(v):im=np.where(im==0,0,v.max()-im+1)
    tag,pid=os.path.basename(p)[:-5].split('_');r=6 if not pid.startswith('a') or pid.startswith('am') else 5
    f0=ap(im,417,417,r);F=[(q.stdmag,ap(im,*proj(q.ra_deg,q.dec_deg),r)) for q in CO2.itertuples()]
    F=np.array([(m,-2.5*np.log10(f)) for m,f in F if f>0])
    if not f0>0 or len(F)<20:R.append((tag,pid,len(F),0,np.nan,np.nan));continue
    m0=-2.5*np.log10(f0);q=np.ones(len(F),bool)
    for _ in range(6):
        c=np.polyfit(F[q,1],F[q,0],2);e=F[:,0]-np.polyval(c,F[:,1]);s=1.48*np.median(abs(e[q]));q=abs(e)<3*max(s,.05)
    R.append((tag,pid,len(F),int(q.sum()),round(s,2),round(np.polyval(c,m0),2)));IM[(tag,pid)]=im[417-80:417+81,417-80:417+81].astype('f4')
R=pd.DataFrame(R,columns='tag plate n used rms mag'.split());R['ser']=R.plate.str.extract('^([a-z]+)')
good=R[(R.rms<.35)&R.mag.notna()].copy();print(len(R),len(good));good['m']=good.mag-good.groupby('ser').mag.transform('median')
print(good.groupby('tag').mag.agg(['median','std','size']).round(2));print(good.pivot_table(index='tag',columns='ser',values='mag',aggfunc=['median','size']).round(2))
j=SS.assign(plate=[f"{r.ser}{int(r.pl):05d}" for r in SS.itertuples()])[['tag','plate','yr','f']].drop_duplicates(['tag','plate'])
R=R.merge(j,on=['tag','plate'],how='left').rename(columns={'f':'dasch_corrected'});g2=R[(R.rms<.35)];print(g2[['mag','dasch_corrected']].corr().round(2));R.round(3).to_csv('plate_remeasurement.csv',index=False)
from scipy.stats import mannwhitneyu
for k in('34','45'):
    a=g2.mag[g2.tag=='during'+k];b=g2.mag[g2.tag.isin(['before'+k,'after'+k])];print(k,round(a.median()-b.median(),2),len(a),len(b),mannwhitneyu(a,b,alternative='less').pvalue)

# ── cell 38 · run_gzx0pkf70afvvvypecc7jk3389 · succeeded ────────────────────────────────────────────
from scipy.stats import fisher_exact
MT['hot']=MT.exc>.1
def fr(q):return int(q.hot.sum()),len(q)
h=MT[MT.g=='HMXB'];S4={'psr':fr(h[h.conf==1]),'firm':fr(h[h.conf<=3]),'doubt':fr(h[h.conf>=4]),'Be':fr(MT[MT.g=='Be']),'OB':fr(MT[MT.g=='OB']),'RSG':fr(MT[MT.g=='RSG']),'WR':fr(MT[MT.g=='WR'])}
MC['hot']=MC.exc>.1;S4['field']=fr(MC);print(S4)
f=lambda a,b:fisher_exact([[a[0],a[1]-a[0]],[b[0],b[1]-b[0]]])
print('pulsars vs Be',f(S4['psr'],S4['Be']),'pulsars vs doubtful',f(S4['psr'],S4['doubt']))
print(h[h.conf.isna()].to_string())
# excluding stars suspected by us in earlier pattern: independent sample 90000+
x=h[(h.i>=90000)&(h.conf<=3)];print('added later, firm',fr(x),f(fr(x),S4['Be']))
# yearly table for all, and control events >=2 series
import inspect
print([n for n in globals() if n.lower().startswith(('ct','ec','ev','e'))][:40])
Y=[]
for i in list(h.i):
    g=ejev.nights(D[D.i==i]);y=g.groupby(np.floor(g.yr)).m.agg(['median','size']);Y.append(y[y['size']>=3].assign(i=i))
Y=pd.concat(Y);print(len(Y))
l=ejev.nights(D[D.i==L]);y=l.groupby(np.floor(l.yr)).m.agg(['median','size']);print(y.round(2).T.to_string())

# ── cell 39 · run_sd7355qxpavqfx0d2m7fb1q7pc · succeeded ────────────────────────────────────────────
import os
exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
import matplotlib.pyplot as plt
apply_figure_style(sizes=(11,10,9))
BL,OR,GR='#0B6FA4','#C2410C','#8A8A8A'
g=ejev.nights(D[D.i==L]);z=pd.read_csv('plate_remeasurement.csv');z=z[z.rms<.35]
# Shows: lead-star-history.png: Three scatter panels of blue brightness against year for RX J0535.0-6700, with neighbour stars in the close-ups. The star was 0.45 mag brighter in 1934 and 0.42 mag brighter in 1945 on remeasured plates.
# Methods: lead-star-history.png
# 1. Harvard plate readings (DASCH DR7), damaged or uncertain readings left out.
# 2. Each reading corrected by the median offset of similar nearby stars on the same plate; one point per night.
# 3. Line: median of each 60 days with at least three nights.
# 4. Orange squares: our own aperture measurements of the plate pictures.
fig=plt.figure(figsize=(8.4,6.2),layout='constrained');gs=fig.add_gridspec(2,2);ax=[fig.add_subplot(gs[0,:]),fig.add_subplot(gs[1,0]),fig.add_subplot(gs[1,1])]
for a,(lo,hi) in zip(ax,((1889,1954),(1931.5,1937.5),(1943,1948.5))):
    q=g[(g.yr>lo)&(g.yr<hi)];a.plot(q.yr,q.m,'o',ms=3,color=GR,alpha=.6,mew=0,label='one night')
    k=np.floor((q.yr if a is not ax[0] else q.yr)*6);b=q.groupby(k).agg(yr=('yr','mean'),m=('m','median'),n=('m','size'));b=b[b.n>=3]
    if a is not ax[0]:a.plot(b.yr,b.m,'-o',color=BL,ms=5,label='two-month median')
    else:
        y=q.groupby(np.floor(q.yr)).agg(yr=('yr','mean'),m=('m','median'),n=('m','size'));y=y[y.n>=3];a.plot(y.yr[y.yr>1920],y.m[y.yr>1920],'-o',color=BL,ms=5,label='yearly median');a.plot(y.yr[y.yr<1920],y.m[y.yr<1920],'o',color=BL,ms=5)
    if a is not ax[0]:
        w=z[(z.yr>lo)&(z.yr<hi)];a.plot(w.yr,w.mag,'s',color=OR,ms=5,mfc='none',label='measured again from plate picture')
    a.set_ylim(15.35,13.7);a.set_xlim(lo,hi);a.set_ylabel('Blue magnitude (brighter is up)')
ax[0].set_title('RX J0535.0-6700 brightened twice, in 1934 and 1945');ax[1].set_title('First brightening');ax[2].set_title('Second brightening');ax[2].set_xlabel('Year');ax[1].set_xlabel('Year')
ax[0].legend(bbox_to_anchor=(1,1),loc='lower right',ncols=2);h_,l_=ax[1].get_legend_handles_labels();fig.legend(h_,l_,loc='outside lower center',ncols=3)
fig.savefig('lead-star-history.png');check_figure(fig,'lead-star-history.png',8.4,8,pictures=False);plt.close(fig)
# Shows: changes-by-kind.png: Dot chart of the share of stars that changed a lot, by kind. 34% of firm X-ray pairs, 6% of doubtful ones, 10% of disc-throwing Be stars, 3% of ordinary O and B stars.
# Methods: changes-by-kind.png
# 1. Yearly median brightness 1922-1953 for each star with at least 12 usable years.
# 2. Expected measuring noise subtracted; "changed a lot" means more than 0.10 mag of scatter left.
# 3. Bars: 95% Wilson intervals. The 0.10 limit was chosen after seeing the data; other limits give the same order.
from math import sqrt
def wil(k,n,z=1.96):
    p=k/n;c=(p+z*z/2/n)/(1+z*z/n);h=z*sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n);return c-h,c+h
rowsK=[('X-ray pairs with a known pulsar','psr',OR),('Firm X-ray pairs (pulsars included)','firm',OR),('Doubtful X-ray pairs','doubt',GR),('Be stars, not known in X-rays','Be',BL),('Other O and B stars','OB',BL),('Ordinary field stars','field',GR)]
fig,a=plt.subplots(figsize=(8,3.6),layout='constrained')
for j,(n,k,c) in enumerate(rowsK):
    u,t=S4[k];lo,hi=wil(u,t);a.plot([100*lo,100*hi],[j,j],color=c,lw=2.5);a.plot(100*u/t,j,'o',color=c,ms=9);a.text(50,j,f'{u} of {t:,}',va='center')
a.set_yticks(range(6),[r[0] for r in rowsK]);a.set_ylim(5.6,-.6);a.set_xlim(0,58);a.set_xticks([0,10,20,30,40,50]);a.grid(axis='x',color='#e5e5e5');a.set_axisbelow(True);a.set_xlabel('Share of stars that changed a lot, 1922 to 1953 (%), with 95% ranges');a.set_title('Massive stars with a dead companion changed most often')
fig.savefig('changes-by-kind.png');check_figure(fig,'changes-by-kind.png',8,8,pictures=False);plt.close(fig)
# Shows: nine-histories.png: Nine small line panels of yearly blue brightness against year for nine X-ray pairs, showing slow rises, fades and outbursts.
# Methods: nine-histories.png
# 1. Yearly medians of corrected Harvard plate readings, years with at least 5 nights.
# 2. Each panel is shifted so that the star's median is zero. Bars: standard error of the median.
sel=[(L,'RX J0535.0-6700'),(3040,'SMC X-2'),(90009,'IGR J01054-7253'),(90013,'XTE J0055-727'),(4226,'XMMU J010030.2-722035'),(2980,'XMMU J005403.8-722632'),(90135,'IGR J01217-7257'),(6222,'RX J0117.6-7330'),(90007,'SXP7.92')]
fig,A9=plt.subplots(3,3,figsize=(8.4,6.4),sharex=True,sharey=True,layout='constrained')
for a,(i,n) in zip(A9.flat,sel):
    q=ejev.nights(D[D.i==i]);q=q[q.yr>1921.9];y=q.groupby(np.floor(q.yr)).m.agg(['median','size']);y=y[y['size']>=5];w=1.4826*np.median(abs(q.m-q.groupby(np.floor(q.yr)).m.transform('median')))
    a.axhline(0,color='#cccccc',lw=1,zorder=0);a.errorbar(y.index+.5,y['median']-y['median'].median(),1.25*w/np.sqrt(y['size']),fmt='-o',ms=3.5,lw=1.2,color=BL);a.set_title(n)
A9[0,0].set_ylim(.6,-.65);fig.supylabel('Magnitudes brighter (up) or fainter (down) than usual',fontsize=11);fig.supxlabel('Year',fontsize=11)
fig.savefig('nine-histories.png');check_figure(fig,'nine-histories.png',8.4,8,pictures=False);plt.close(fig)
# Shows: tests.png: Two panels. Left, change of 261 neighbour stars in the two outburst windows, histogram, with the star far outside. Right, share of 300 planted brightenings found, 30 to 66%.
# Methods: tests.png
# 1. Left: change of every massive star within one degree in the same months, same correction.
# 2. Right: fake brightenings added to 300 real corrected histories and searched with the same rules.
fig,a=plt.subplots(1,2,figsize=(8.4,3.5),layout='constrained')
bins=np.arange(-.5,.51,.04);a[0].hist(-q0 if False else -q_nb.d1934.dropna() if 'q_nb' in globals() else -nb[nb.i!=L].d1934.dropna(),bins,histtype='step',lw=2,color=BL,label='neighbours, 1934');a[0].hist(-nb[nb.i!=L].d1945.dropna(),bins,histtype='step',lw=2,ls='--',color='#444',label='neighbours, 1945')
me=nb[nb.i==L].iloc[0];a[0].plot([-me.d1934],[4],'v',color=OR,ms=10,label='the star, 1934');a[0].plot([-me.d1945],[4],'^',color=OR,ms=10,mfc='none',label='the star, 1945')
a[0].set_xlabel('Magnitudes brighter than usual');a[0].set_ylabel('Number of stars');a[0].set_title('Neighbours stayed steady');a[0].legend(loc='upper left',fontsize=9)
P=PL.groupby(['amp_mag','dur_yr']).found.mean();lab=[f'{x:g} mag\n{int(round(y*12))} months' for x,y in P.index];a[1].plot(range(len(P)),100*P.values,'o',color=BL,ms=9);[a[1].plot([k,k],[0,100*v],color=BL,lw=1.5) for k,v in enumerate(P.values)]
[a[1].text(k,100*v+4,f'{100*v:.0f}%',ha='center') for k,v in enumerate(P.values)];a[1].set_xticks(range(len(P)),lab);a[1].set_ylim(0,100);a[1].set_ylabel('Planted brightenings found (%)');a[1].set_title('The search misses many real events')
fig.savefig('tests.png');check_figure(fig,'tests.png',8.4,8,pictures=False);plt.close(fig);print(P)
# plates
print(z.sort_values('rms')[['tag','plate','yr','rms','mag']].groupby('tag').head(5).sort_values('yr').to_string())

# ── cell 40 · run_z2t2j37wybp51zct81pj7wwcg7 · succeeded ────────────────────────────────────────────
from scipy.signal import lombscargle
def LS(t,m,P):
    t=t-t.mean();m=m-m.mean();return lombscargle(t,m,2*np.pi/P,normalize=True)
P_=1/np.linspace(1/6000,1/400,4000);rng2=np.random.default_rng(3)
out=[]
for i in h[(h.conf<=3)&h.hot].i:
    q=ejev.nights(D[D.i==i]);q=q[(q.yr>1922)&(q.yr<1954)];p=LS(q.jd.values,q.m.values,P_);k=p.argmax()
    # null: red-noise-aware? shuffle whole observing seasons (years) of brightness
    out.append((i,B.Name[i],P_[k],p[k],len(q)))
o=pd.DataFrame(out,columns='i name P power n'.split()).sort_values('power',ascending=False);print(o.head(14).round(2).to_string())
i=90013;q=ejev.nights(D[D.i==i]);q=q[(q.yr>1922)&(q.yr<1954)];p=LS(q.jd.values,q.m.values,P_)
s=pd.Series(p);pk=[(round(P_[k]),round(p[k],2)) for k in range(1,len(p)-1) if p[k]>p[k-1] and p[k]>p[k+1] and p[k]>.12];print(pk)
for a,b in((1922,1938),(1938,1954)):
    w=q[(q.yr>a)&(q.yr<b)];pp=LS(w.jd.values,w.m.values,P_);print(a,b,len(w),round(P_[pp.argmax()]),round(pp.max(),2))

# ── cell 41 · run_s2s9wk27f9n0yx80qwsaxnycz4 · succeeded ────────────────────────────────────────────
from PIL import Image
import matplotlib.image as mpimg
plt.close('all')
# Shows: nine-histories.png: Nine small line panels of yearly brightness change against year for nine X-ray pairs, showing slow rises, fades and outbursts.
# Methods: nine-histories.png
# 1. Yearly medians of corrected Harvard plate readings, years with at least 5 nights; no line across gaps over 3 years.
# 2. Each panel is shifted so that the star's median is zero. Bars: standard error of the median.
fig,A9=plt.subplots(3,3,figsize=(8.4,6.4),sharex=True,sharey=True,layout='constrained')
for a,(i,n) in zip(A9.flat,sel):
    q=ejev.nights(D[D.i==i]);q=q[(q.yr>1921.9)&(q.yr<1955)];y=q.groupby(np.floor(q.yr)).m.agg(['median','size']);y=y[y['size']>=5];w=1.4826*np.median(abs(q.m-q.groupby(np.floor(q.yr)).m.transform('median')))
    a.axhline(0,color='#cccccc',lw=1,zorder=0);a.errorbar(y.index+.5,-(y['median']-y['median'].median()),1.25*w/np.sqrt(y['size']),fmt='-o',ms=3.5,lw=1.2,color=BL);a.set_title(n)
A9[0,0].set_ylim(-.65,.65);A9[0,0].set_xlim(1921,1956);fig.supylabel('Magnitudes brighter (up) or fainter (down) than usual',fontsize=11);fig.supxlabel('Year',fontsize=11)
fig.savefig('nine-histories.png');check_figure(fig,'nine-histories.png',8.4,8,pictures=False);plt.close(fig)
# tests again with an honest title
# Shows: tests.png: Two panels. Left, change of neighbour stars in the two outburst windows, histogram, most near zero and the star near 0.4 to 0.5. Right, share of 300 planted brightenings found, 30 to 66%.
# Methods: tests.png
# 1. Left: change of every massive star within one degree in the same months, same correction.
# 2. Right: fake brightenings added to 300 real corrected histories and searched with the same rules.
fig,a=plt.subplots(1,2,figsize=(8.4,3.5),layout='constrained')
a[0].hist(-nb[nb.i!=L].d1934.dropna(),bins,histtype='step',lw=2,color=BL,label='neighbours, 1934');a[0].hist(-nb[nb.i!=L].d1945.dropna(),bins,histtype='step',lw=2,ls='--',color='#444',label='neighbours, 1945')
a[0].plot([-me.d1934],[4],'v',color=OR,ms=10,label='the star, 1934');a[0].plot([-me.d1945],[4],'^',color=OR,ms=10,mfc='none',label='the star, 1945')
a[0].set_xlabel('Magnitudes brighter than usual');a[0].set_ylabel('Number of stars');a[0].set_title('Almost all neighbours stayed steady');a[0].legend(loc='upper left',fontsize=9)
a[1].plot(range(len(P)),100*P.values,'o',color=BL,ms=9);[a[1].plot([k,k],[0,100*v],color=BL,lw=1.5) for k,v in enumerate(P.values)]
[a[1].text(k,100*v+4,f'{100*v:.0f}%',ha='center') for k,v in enumerate(P.values)];a[1].set_xticks(range(len(P)),lab);a[1].set_xlim(-.6,4.6);a[1].set_ylim(0,100);a[1].set_ylabel('Planted brightenings found (%)');a[1].set_title('The search misses many real events')
fig.savefig('tests.png');check_figure(fig,'tests.png',8.4,8,pictures=False);plt.close(fig)
# Shows: plate-pictures.png: Five Harvard plate cut-outs of RX J0535.0-6700 from 1930 to 1947, the star marked. It looks larger in the 1934 and 1945 plates than in the others.
# Methods: plate-pictures.png
# 1. Cut-outs from the DASCH service, all from the same telescope series (a), stretched the same way and shown as negatives.
# 2. Magnitudes: our own aperture measurement, calibrated on 171 or more nearby stars per plate where listed.
want=[('before34','a15041'),('during34','a16724'),('after34','a19851'),('during45','a25079'),('after45','a26060')]
fig,ax=plt.subplots(1,5,figsize=(10,2.7),layout='constrained');os.makedirs('sk',exist_ok=True)
for a,k in zip(ax,want):
    s=IM[k][30:131,30:131][::1];lo,hi=np.percentile(s,20),np.percentile(s,99.6);v=np.clip((s-lo)/(hi-lo),0,1)
    r=R[R.plate==k[1]].iloc[0];a.imshow(v,cmap='gray_r',origin='lower');c=OR if 'during' in k[0] else BL
    for dx,dy in((1,0),(0,1)):a.plot([50+dx*7,50+dx*16],[50+dy*7,50+dy*16],color=c,lw=2)
    a.set_xticks([]);a.set_yticks([]);a.set_title(f"{r.yr:.1f}: magnitude {r.mag:.1f}")
    im8=Image.fromarray(np.uint8(255*(1-v[::-1]))).resize((512,512),Image.BICUBIC);im8.save(f'sk/{k[1]}.webp',quality=80);print(k,r.yr,r.mag,os.path.getsize(f'sk/{k[1]}.webp'))
fig.suptitle('The star on five plates from the same telescope (each picture 2.4 arcminutes wide)',fontsize=11)
fig.savefig('plate-pictures.png');check_figure(fig,'plate-pictures.png',10,8,pictures=False);plt.close(fig)
# Shows: sky-field.png: Colour sky photo around RX J0535.0-6700 with the star marked.
# Methods: sky-field.png
# 1. DSS2 colour survey picture, 7.2 arcminutes wide, from the CDS picture service.
sk=mpimg.imread(W+'/.cache/sky.jpg');fig,a=plt.subplots(figsize=(6,6.3),layout='constrained');a.imshow(sk);a.set_xticks([]);a.set_yticks([])
for dx,dy in((1,0),(0,-1)):a.plot([600+dx*25,600+dx*75],[600+dy*25,600+dy*75],color='#FFD54A',lw=2.5)
a.plot([60,60+1200/7.2],[1140,1140],color='w',lw=3);a.text(60,1115,'1 arcminute',color='w');a.set_title('RX J0535.0-6700 in the Large Magellanic Cloud (DSS2 colour)');fig.savefig('sky-field.png',dpi=220);plt.close(fig)
# Shows: share-card.png: Summary card with the yearly history of the star and one line of result.
# Methods: share-card.png
# 1. Same yearly medians as lead-star-history.png.
def card(fn,w,h,summ):
    fig=plt.figure(figsize=(w/100,h/100),facecolor='#0B1420')
    def T(x,y,s,sz,c='white',**k):fig.text(x,y,s,fontsize=sz,color=c,va='top',**k)
    if summ:
        T(.05,.95,'Stars with a dead companion change the most',30,weight='bold');T(.05,.875,'Magellanic Clouds, 1922 to 1953, on Harvard glass plates',17,'#A9BBD0');box=[.09,.42,.86,.38]
    else:
        T(.05,.93,'Stars paired with a dead star\nchange the most',34,weight='bold',linespacing=1.15);T(.05,.70,'34% of 88 firm X-ray pairs changed a lot, against 10% of 202 similar stars.',17,'#A9BBD0');box=[.09,.17,.86,.42]
    a=fig.add_axes(box,facecolor='#0B1420');y=g[g.yr>1922].groupby(np.floor(g.yr)).agg(yr=('yr','mean'),m=('m','median'),n=('m','size'));y=y[(y.n>=3)&(y.yr<1955)]
    a.plot(y.yr,y.m,'-o',color='#5BC0F8',lw=2.5,ms=6);a.set_ylim(15.1,14.0);a.tick_params(colors='#A9BBD0',labelsize=13)
    for s in a.spines.values():s.set_color('#54677D')
    a.set_ylabel('Blue magnitude',color='#A9BBD0',fontsize=13);a.text(1934.8,14.33,'1934',color='#FFB37A',fontsize=16);a.text(1946.5,14.22,'1945',color='#FFB37A',fontsize=16)
    if summ:
        T(.05,.335,'RX J0535.0-6700 brightened by about 0.45 magnitudes in 1934 and 1945.\nTwo telescopes saw both, and most neighbours stayed steady.',16,linespacing=1.4)
        T(.05,.225,'Changed a lot: 30 of 88 firm X-ray pairs, 3 of 52 doubtful ones,\n20 of 202 Be stars, 60 of 2,226 other O and B stars.',16,linespacing=1.4);T(.05,.115,'Unconfirmed signal. These stars already varied in modern data; the old record is new.',14,'#A9BBD0')
    T(.05,.055,'Star Hunter · starhunter.fun',15,'#FFB37A');fig.savefig(fn,dpi=100,bbox_inches=None,facecolor=fig.get_facecolor());plt.close(fig);print(fn,Image.open(fn).size)
with plt.rc_context({'savefig.bbox':None}):
    card('share-card.png',1200,630,False);card('summary-card.png',1200,1000,True)

# ── cell 42 · run_hyxvsfn56cxsnepgawkbyh60wp · succeeded ────────────────────────────────────────────
T='tables/';os.makedirs(T,exist_ok=True)
gn={'HMXB':'X-ray pair','Be':'Be star','OB':'other O or B star','RSG':'red supergiant','WR':'Wolf-Rayet star','other':'other massive star'}
M=MT.copy();M['name']=B.Name.reindex(M.i).values;M['other_name']=B.oth.reindex(M.i).values;M['galaxy']=B.gal.reindex(M.i).values;M['ra']=B.ra.reindex(M.i).values;M['dec']=B.de.reindex(M.i).values;M['type']=B.cls.reindex(M.i).values;M['group']=M.g.map(gn)
M=M.rename(columns=dict(nyr='years',nn='nights',within='night_scatter_mag',exc='year_to_year_scatter_mag',rng='yearly_range_mag',mag='blue_mag',conf='xray_class',hot='changed_a_lot'))[['name','other_name','galaxy','type','group','xray_class','ra','dec','blue_mag','years','nights','night_scatter_mag','year_to_year_scatter_mag','yearly_range_mag','changed_a_lot']]
M.round({'ra':6,'dec':6,'blue_mag':2,'night_scatter_mag':3,'year_to_year_scatter_mag':3,'yearly_range_mag':2}).sort_values('year_to_year_scatter_mag',ascending=False).to_csv(T+'changes_by_star.csv',index=False)
MC2=MC.rename(columns=dict(i='nearest_target',nyr='years',nn='nights',within='night_scatter_mag',exc='year_to_year_scatter_mag',rng='yearly_range_mag',mag='blue_mag',hot='changed_a_lot'));MC2.round(3).to_csv(T+'ordinary_star_control.csv',index=False)
ev_=pd.concat([ea.assign(gg=ea.g.map(gn))]);ev_['ra']=B.ra.reindex(ev_.i).values;ev_['dec']=B.de.reindex(ev_.i).values;ev_['direction']=np.where(ev_.sg<0,'brighter','fainter')
ev_=ev_.rename(columns=dict(Name='name',cls='type',gg='group',yr='year',depth='size_mag',n='nights',nser='telescope_series_agreeing',win='window'))[['name','type','group','ra','dec','direction','year','size_mag','nights','z','telescope_series_agreeing','window']];ev_.round({'ra':6,'dec':6,'year':2,'size_mag':2,'z':1}).to_csv(T+'flagged_events.csv',index=False)
print(ev_.group.value_counts(),len(ev_))
ld=D[D.i==L].sort_values('jd');pd.DataFrame(dict(jd=ld.jd.round(4),year=(2000+(ld.jd-2451545)/365.25).round(3),series=ld.ser.astype(str),plate=ld.pl,blue_mag=ld.m.round(3),blue_mag_corrected=ld.f.round(3),plate_limit=ld.lim.round(2))).to_csv(T+'lead_star_history.csv',index=False)
n_=nb.drop(columns='i').rename(columns=dict(Name='name',g='group',mag='blue_mag',d1934='change_1934_mag',d1945='change_1945_mag'));n_.round(3).to_csv(T+'neighbour_stars.csv',index=False)
PL.groupby(['amp_mag','dur_yr']).found.agg(['sum','size','mean']).reset_index().rename(columns=dict(sum='found',size='planted',mean='share')).round(3).to_csv(T+'planted_brightenings.csv',index=False)
Yh=[]
for i in h.i:
    q=ejev.nights(D[D.i==i]);y=q.groupby(np.floor(q.yr)).agg(year=('yr','mean'),blue_mag=('m','median'),nights=('m','size'));y=y[y.nights>=3];Yh.append(y.assign(name=B.Name[i]))
pd.concat(Yh)[['name','year','blue_mag','nights']].round(3).to_csv(T+'xray_pairs_yearly.csv',index=False)
shutil.copy('plate_remeasurement.csv',T+'plate_remeasurement.csv')
# checked list
used=set(s1.i);C=B.assign(object=B.Name,dec=B.de).reset_index(drop=False).rename(columns={'index':'i'})
C['i']=B.index;hits=set(ea.i)|set(MT.i[MT.hot]);firmhot=set(h.i[(h.conf<=3)&h.hot])
C['result']=['kept' if i in firmhot or i==L else 'known' if False else 'scored' if i in used else 'couldnt_check' for i in C.i]
C['reason']=['X-ray pair that changed a lot 1922-1953' if i in firmhot or i==L else 'changed a lot or flagged, not followed up' if i in hits else 'plate history measured, steady' if i in used else 'too few usable plates' for i in C.i]
C['blue_mag']=s1.set_index('i').mag.reindex(C.i).round(2).values
C=C.sort_values('result',key=lambda s:s.map(dict(kept=0,scored=1,couldnt_check=2)),kind='stable').drop_duplicates('object').head(5000);C[['object','ra','dec','result','reason','blue_mag']].round({'ra':6,'dec':6}).to_csv(T+'checked.csv',index=False)
print(C.result.value_counts(),C[C.object.str.len()<4].head().object.tolist());print({f:os.path.getsize(T+f) for f in os.listdir(T)})
print(M[M.changed_a_lot].group.value_counts());print(q_ if 'q_' in globals() else '', [n for n in('CTE','ECT','E2') if n in globals()])
code='''#!/usr/bin/env python3
"""Rebuild the 1934 and 1945 brightenings of RX J0535.0-6700 from the public DASCH DR7 service (no login).

Downloads the star and up to 20 nearby stars of similar brightness, cleans them the same way, and prints how
much each changed in the two windows (negative = brighter). Needs numpy, pandas, requests; takes under a minute.
This short version removes one offset per plate series; the full search also corrects each plate.
"""
'''
src=open('/mnt/project-files/ejections-hunt-1/code/recheck.py').read() if os.path.exists('/mnt/project-files/ejections-hunt-1/code/recheck.py') else None;print(bool(src));print(src[-900:] if src else '')

