#!/usr/bin/env python3
# Claude Science — the python cells of one conversation, exported 2026-12-24 17:18 UTC
# assembled by Claude Science from its record of each cell (the cell's code as read back after it ran) — the code that RAN, nothing re-derived but for ACCOUNT-ID-REMOVED, which stands for an account's folder in a path, and for a cell marked kept, which stands indented inside try/except and ends with the statement that failed; run it top to bottom in one interpreter

# ── cell 1 · run_2tx7kfznx00r9rvn4pcqdyr86m · succeeded ─────────────────────────────────────────────
import os,sys,shutil,subprocess
print(os.getcwd(), {k:v for k,v in os.environ.items() if 'CS_' in k or 'CERT' in k or 'CA_' in k})
for m in ('healpy','astropy','pyarrow','requests','pypdf','scipy','cv2'):
    try: print(m,__import__(m).__version__)
    except Exception as e: print(m,repr(e))

# ── cell 2 · run_ynffv3rj3ytgn30vk65mmpcwvh · failed — kept as far as the statement that failed in the chat, since later cells may use what it set before that; a re-run prints its error and goes on ──
try:
    import os,sys,shutil,subprocess,random,time,requests
    W=os.environ['CS_WORKDIR']+'/.cache/e15'; os.makedirs(W+'/pk',exist_ok=True); os.makedirs(W+'/hi',exist_ok=True); os.chdir(W)
    shutil.copy('erupt-hunt-14/code/erupt.py','erupt.py')
    print(open('erupt.py').read()[:900])
    src=open('erupt-hunt-14/code/cardrun.py').read().replace('708735904','727392178').replace('/root/e14',W); open('cardrun.py','w').write(src)
    P1=subprocess.Popen([sys.executable,'cardrun.py'],stdout=open('card.log','w'),stderr=subprocess.STDOUT,start_new_session=True)
    import healpy as hp,numpy as np
    def disc(ra,de,r): return hp.query_disc(32,hp.ang2vec(ra,de,lonlat=True),np.radians(r),nest=True,inclusive=False)
    L=disc(80.0,-69.0,5.5); S=disc(14.5,-72.8,3.2); print(len(L),len(S))
    import erupt
except Exception:
    __import__("builtins").print("cell 2 failed; going on:", __import__("builtins").ascii(__import__("sys").exc_info()[1]))

# ── cell 3 · run_qzfsvb85ww6a7n9r1qynsp9tc1 · succeeded ─────────────────────────────────────────────
sys.path.insert(0,W); import erupt
def size(p,y):
    r=requests.get(erupt.S3+f"year{y}/neowiser-healpix_k5-year{y}.parquet/healpix_k0={p>>10}/healpix_k5={p}/part0.snappy.parquet",headers={'Range':'bytes=0-0'}); return int(r.headers['Content-Range'].split('/')[-1])/1e6 if r.status_code==206 else None
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(8) as ex: sz=list(ex.map(lambda p:size(int(p),11),list(L)+list(S)))
for p,s in zip(list(L)+list(S),sz): print(p,np.round(hp.pix2ang(32,p,nest=True,lonlat=True),1),s and round(s))
import pyarrow.parquet as pq
f=pq.ParquetFile(erupt.Web(erupt.S3+f"year11/neowiser-healpix_k5-year11.parquet/healpix_k0={L[0]>>10}/healpix_k5={L[0]}/part0.snappy.parquet")); print(f.metadata); print([n for n in f.schema.names if 'w1' in n or 'w2' in n or 'all' in n]); print(open('card.log').read()[-1500:])

# ── cell 4 · run_zfwavw4vtdw6rkvg0765h32hz2 · succeeded ─────────────────────────────────────────────
code='''"""Star Hunter erupt hunt 15 search: stars in the Magellanic Clouds that are brighter in the last NEOWISE year (2023-24) than in the first (2013-14) or in 2010 (AllWISE).
Deeper than the card (which stops at W1 = 13), because the Clouds sit near the pole of WISE's orbit and get hundreds of visits a year."""
import sys,os,time,pickle,numpy as np,pandas as pd,healpy as hp,pyarrow.parquet as pq,pyarrow.compute as pc,warnings
warnings.filterwarnings("ignore"); sys.path.insert(0,os.getcwd()); import erupt; from erupt import sky,ARC,cKDTree
COLS=["ra","dec","mjd","w1mpro","w2mpro","w1snr","w2snr","cc_flags","qual_frame","n_allwise","w1mpro_allwise","w2mpro_allwise"]
def load(pix,y,cols=COLS):
    for k in range(5):
        try:
            f=pq.ParquetFile(erupt.Web(erupt.S3+f"year{y}/neowiser-healpix_k5-year{y}.parquet/healpix_k0={pix>>10}/healpix_k5={pix}/part0.snappy.parquet")); t=f.read(columns=cols,use_threads=False); break
        except Exception as e: er=e; t=None; time.sleep(2+2*k)
    if t is None: raise er
    t=t.filter(pc.greater(t["qual_frame"],0)); t=t.filter(pc.invert(pc.match_substring_regex(pc.utf8_slice_codeunits(t["cc_flags"].cast("string"),0,2),"[DPHO]")))
    return t.drop_columns(["cc_flags","qual_frame"]).to_pandas()
def spots(d):
    d["spot"]=hp.ang2pix(2**16,d.ra.values,d.dec.values,lonlat=True); return d.groupby("spot")
def scan(pix):
    now=load(pix,11); g=spots(now).agg(n=("ra","size"),ra=("ra","median"),dec=("dec","median"),w1=("w1mpro","median"),w2=("w2mpro","median"),s2=("w2snr","median"),aw1=("w1mpro_allwise","median"),aw2=("w2mpro_allwise","median"),na=("n_allwise","median"))
    vis=np.percentile(g.n[g.w1<13],75) if (g.w1<13).sum()>20 else 12; g=g[(g.n>=max(5,.12*vis))&(g.w1>5)]; ns=int((g.w1<15).sum())
    old=load(pix,1); o=spots(old).agg(o1=("w1mpro","median"),o2=("w2mpro","median"),no=("ra","size")); g=g.join(o); g["na"]=g.na.fillna(0)
    d1=g.o1-g.w1; d2=g.o2-g.w2; e1=g.aw1-g.w1; e2=g.aw2-g.w2
    c=g[((g.w2<14.6)|(g.w1<14.8))&(((d2>=.6)&(g.w2<14.6))|(d1>=.8)|((e2>=.7)&(g.w2<14.6))|(e1>=.9)|((g.no.fillna(0)<.1*vis)&(g.n>=.4*vis)))].copy()
    T=cKDTree(sky(old)); N=cKDTree(sky(now)); R=[]
    ow1,ow2,nw1,nw2=old.w1mpro.values,old.w2mpro.values,now.w1mpro.values,now.w2mpro.values
    med=lambda a: np.nanmedian(a) if np.isfinite(a).sum()>=3 else np.nan
    c=c.sort_values("w2").reset_index(); used=[]
    for x in c.itertuples():
        if any(np.hypot((x.ra-a)*np.cos(np.radians(x.dec)),x.dec-b)*3600<5 for a,b in used): continue
        used.append((x.ra,x.dec)); v=hp.ang2vec(x.ra,x.dec,lonlat=True); i=T.query_ball_point(v,2.5*ARC); j=N.query_ball_point(v,2.5*ARC)
        R.append(dict(ra=np.median(now.ra.values[j]),dec=np.median(now.dec.values[j]),w1=med(nw1[j]),w2=med(nw2[j]),n24=len(j),o1=med(ow1[i]),o2=med(ow2[i]),n14=len(i),aw1=x.aw1 if x.na else np.nan,aw2=x.aw2 if x.na else np.nan,patch=pix,visits=vis))
    c=pd.DataFrame(R)
    if len(c):
        c["d1"]=c.o1-c.w1; c["d2"]=c.o2-c.w2; c["e1"]=c.aw1-c.w1; c["e2"]=c.aw2-c.w2
        c=c[(c.d2>=.6)|(c.d1>=.8)|(c.e2>=.7)|(c.e1>=.9)|((c.n14<.1*c.visits)&(c.n24>=.4*c.visits))]
    return ns,vis,c
if __name__=="__main__":
    t=time.time(); s=sys.argv[1]; fn=f"pk/{s}.pkl"
    try: r=scan(int(s)); pickle.dump(r,open(fn+".t","wb")); os.replace(fn+".t",fn); print(s,r[0],round(r[1]),len(r[2]),round(time.time()-t),flush=True)
    except Exception as e: print(s,"ERR",repr(e)[:200],flush=True)
'''
open('mc.py','w').write(code)
allp=[int(p) for p in list(S)+list(L)]
open('allq.sh','w').write(f'printf "%s\\n" {" ".join(map(str,allp))} | xargs -P 3 -n 1 {sys.executable} mc.py > mc.log 2>&1\n')
time.sleep(30); print(open('card.log').read()[-600:])
P2=subprocess.Popen(['bash','allq.sh'],start_new_session=True); time.sleep(50); print(open('mc.log').read())

# ── cell 5 · run_1ky573sxmwnt5zvmbrbsety07j · succeeded ─────────────────────────────────────────────
time.sleep(60); print(open('card.log').read()[-700:]); print(open('mc.log').read()); print(subprocess.run('free -g; uptime',shell=True,capture_output=True,text=True).stdout)

# ── cell 6 · run_s8ar0xb7q5ha6gpdqmwzsvys3a · succeeded ─────────────────────────────────────────────
def viz(cat,ra,de,r_deg,cols=None,mx=200000,host='https://vizier.cds.unistra.fr'):
    import io,pandas as pd
    p={'-source':cat,'-c':f'{ra:.6f}{de:+.6f}','-c.rd':str(r_deg),'-out.max':str(mx)}
    if cols: p['-out']=cols
    p['-out.add']='_RAJ2000,_DEJ2000'
    t=requests.get(host+'/viz-bin/asu-tsv',params=p,timeout=120).text
    ls=[l for l in t.splitlines() if l and l[0]!='#']
    if len(ls)<4: return t[:300]
    h=ls[0].split('\t'); return pd.DataFrame([l.split('\t') for l in ls[3:] if len(l.split('\t'))==len(h)],columns=h)
YC={}
for cat in ['J/AJ/136/18','J/ApJS/184/172','J/AJ/148/124','J/MNRAS/470/3250','J/ApJ/778/15','J/MNRAS/451/3504']:
    for nm,a,b,r in (('LMC',80,-69,6),('SMC',14.5,-72.8,4)):
        try: x=viz(cat,a,b,r)
        except Exception as e: x=repr(e)[:80]
        YC[cat,nm]=x; print(cat,nm,x if isinstance(x,str) else (len(x),list(x.columns)[:14]))

# ── cell 7 · run_mptv7v7nr3fdbqewprr4byk0br · succeeded ─────────────────────────────────────────────
CFA='https://vizier.cfa.harvard.edu'
for cat in ['J/AJ/136/18','J/ApJS/184/172','J/AJ/148/124','J/MNRAS/470/3250','J/ApJ/778/15','J/MNRAS/451/3504']:
    for nm,a,b,r in (('LMC',80,-69,6),('SMC',14.5,-72.8,4)):
        try: x=viz(cat,a,b,r,host=CFA)
        except Exception as e: x=repr(e)[:80]
        YC[cat,nm]=x; print(cat,nm,x[:80] if isinstance(x,str) else (len(x),list(x.columns)[:14]))

# ── cell 8 · run_bfhej4cyz84zfgwefxcq2m4sz1 · succeeded ─────────────────────────────────────────────
import glob,pickle,pandas as pd,re; from scipy.spatial import cKDTree
def vec(a,b): return hp.ang2vec(np.asarray(a,float),np.asarray(b,float),lonlat=True)
A=[]
for (cat,nm),x in YC.items():
    if isinstance(x,str): continue
    y=pd.DataFrame(dict(ra=pd.to_numeric(x['_RAJ2000'],errors='coerce'),dec=pd.to_numeric(x['_DEJ2000'],errors='coerce'))); 
    cl={'J/AJ/136/18':None,'J/ApJS/184/172':'Class','J/AJ/148/124':'LitClass','J/MNRAS/470/3250':'SpClass','J/ApJ/778/15':'Cl','J/MNRAS/451/3504':'Cl'}[cat]
    y['cl']=(x[cl].str.strip() if cl else 'YSOcand'); 
    if cat=='J/AJ/148/124': y['cl']=x.LitClass.str.strip()+'|Py'+x.ProbYSO.str.strip()+'/'+x.PosYSO.str.strip()
    y['cat']=cat.split('/')[2]+cat.split('/')[3]; A.append(y.dropna(subset=['ra']))
A=pd.concat(A,ignore_index=True); TA=cKDTree(vec(A.ra,A.dec))
def tab():
    C=pd.concat([pickle.load(open(f'pk/{p}.pkl','rb'))[2] for p in allp if os.path.exists(f'pk/{p}.pkl')],ignore_index=True)
    C['lists']=[';'.join(f"{A.cat[i]}:{A.cl[i]}" for i in TA.query_ball_point(v,3.0/206265)) for v in vec(C.ra,C.dec)]
    return C
C=tab(); print(len(C)); pd.set_option('display.width',250,'display.max_colwidth',90)
z=C[(C.lists!='')&((C.d1>=.6)|(C.d2>=.6)|(C.n14<5))].sort_values('d2',ascending=False); print(len(z)); print(z[['ra','dec','w1','w2','o1','o2','aw1','aw2','d1','d2','n24','n14','lists']].round(3).head(70).to_string())

# ── cell 9 · run_0gvgpvfyymp0ph6b882x51z8mv · succeeded ─────────────────────────────────────────────
C=tab(); q=C[(C.n14>=5)&((C.d2>=.6)|(C.d1>=.8)|(C.e2>=.7)|(C.e1>=.9))]; print(len(C),len(q),len(set(C.patch)))
src=open('erupt-hunt-14/code/hist.py').read(); src=src[:src.index("os.makedirs('hi'")]; open('conelib.py','w').write(src); from conelib import cone
def ch(a,b):
    f=f'hi/{a:.5f}_{b:.5f}.pkl'
    if os.path.exists(f): return pickle.load(open(f,'rb'))
    d=cone(round(a,6),round(b,6))
    if d is not None: pickle.dump(d,open(f,'wb'))
    return d
card=pd.concat([pickle.load(open(f,'rb'))[1][2] for f in glob.glob('pk/card_*')],ignore_index=True)
t=time.time()
with ThreadPoolExecutor(8) as ex: H=list(ex.map(lambda x:ch(x.ra,x.dec),card.itertuples()))
print(round(time.time()-t))
def lab(d):
    if d is None: return 'couldnt',[]
    h=erupt.half_years(d[['mjd','w1mpro','w2mpro']].dropna().values); return erupt.label(h),h
card['label']=[lab(d)[0] for d in H]; card['hist']=[lab(d)[1] for d in H]; card.to_pickle('card.pkl')
print(card[['ra','dec','w1','w2','rise','red_neighbours','patch','label']].round(4).to_string())

# ── cell 10 · run_nayq0tv4ktt8f41yc4zgp57q64 · succeeded ────────────────────────────────────────────
print(1)

# ── cell 11 · run_b8njgtc0k0b493qzn1j39710qa · succeeded ────────────────────────────────────────────
C=tab(); C['v']=C.n14/C.visits
# steady-field control: local year-1 coverage per 0.5 deg cell is judged from visits of candidate neighbours
q=C[(C.n14>=.15*C.visits)&(C.n14>=8)&((C.d2>=.6)|(C.d1>=.8)|(C.e2>=.7)|(C.e1>=.9))].copy(); q['col']=q.w1-q.w2
print(len(C),len(q),len(set(C.patch))); 
print(q[['d1','d2','e1','e2','w1','w2','col','n24','n14']].describe().round(2).to_string())
print(((q.d2>=.6)&(q.col>.5)).sum(), ((q.d2>=.6)&(q.d1>=.6)&(q.w2<14)).sum())
# faint red ones, too faint for LMC carbon stars (W2 > 9.5)
s=q[(q.w2>9.8)&(q.w2<14)&(q.d2>=.5)&(q.d1>=.4)&(q.col>.4)].sort_values('d2',ascending=False); print(len(s)); print(s[['ra','dec','w1','w2','o1','o2','aw1','aw2','d1','d2','n24','n14','visits','lists']].round(3).head(90).to_string())

# ── cell 12 · run_sne9zh3p8q4xcggc4gxkyscm3a · succeeded ────────────────────────────────────────────
s2=q[((q.w2>9.0)&(q.w2<14)&(q.d2>=.5)&(q.d1>=.4)&(q.col>.3))|((q.e1>=.9)&(q.e2>=.9)&(q.w2<13.9)&(q.w2>9))].sort_values('d2',ascending=False).copy(); print(len(s2))
t=time.time()
with ThreadPoolExecutor(8) as ex: H=list(ex.map(lambda x:ch(x.ra,x.dec),s2.itertuples()))
print(round(time.time()-t))
def hy(d,cl=True):
    d=d.dropna(subset=['w2mpro']); d=d[d.qual_frame>0]; k=((d.mjd-56650)/182.6).round(); g=d.groupby(k); return pd.DataFrame(dict(t=2000+(g.mjd.median()-51544)/365.25,w1=g.w1mpro.median(),w2=g.w2mpro.median(),n=g.size()))
for x,d in zip(s2.itertuples(),H):
    if d is None: print(x.ra,x.dec,'none'); continue
    h=hy(d); h=h[h.n>=3]; print(f"{x.ra:.4f} {x.dec:.4f} aw {x.aw1:.1f}/{x.aw2:.1f} | W2",' '.join(f'{v:.1f}' for v in h.w2),'| col',f'{(h.w1-h.w2).iloc[:3].mean():.2f}>{(h.w1-h.w2).iloc[-3:].mean():.2f}',x.lists[:50])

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
__variables__(keep=12, names="a b d f h", back=0)

# ── cell 13 · run_m9q4h76chrtcsy3ynjnkaq12w2 · succeeded ────────────────────────────────────────────
import os,glob,pickle,numpy as np,pandas as pd
os.chdir(os.environ['CS_WORKDIR']+'/.cache/e15')
F=[f for f in glob.glob('hi/*.pkl')]
for f in F:
    a,b=map(float,os.path.basename(f)[:-4].split('_'))
    if b>-60 or a>100 or (b>-65): continue
    if not((60<a<98 and b<-64) or (a<25)): continue
    d=pickle.load(open(f,'rb')); d=d.dropna(subset=['w2mpro']); d=d[d.qual_frame>0]; g=d.groupby(((d.mjd-56650)/182.6).round()); h=pd.DataFrame(dict(w1=g.w1mpro.median(),w2=g.w2mpro.median(),n=g.size())); h=h[h.n>=3]
    print(f"{a:.4f} {b:.4f} n{int(h.n.median())}",' '.join(f'{v:.1f}' for v in h.w2),f'| {(h.w1-h.w2).iloc[:3].mean():.2f}>{(h.w1-h.w2).iloc[-3:].mean():.2f}')

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="W", back=0)

# ── cell 14 · run_nn56jj1ea2ck6p415evead70z4 · succeeded ────────────────────────────────────────────
import os,subprocess,sys,shutil
W=os.environ['CS_WORKDIR']; ca=W+'/.cache/ca.pem'; shutil.copy(os.environ['REQUESTS_CA_BUNDLE'],ca)
env=dict(os.environ,REQUESTS_CA_BUNDLE=ca,SSL_CERT_FILE=ca,CURL_CA_BUNDLE=ca)
os.chdir(W+'/.cache/spx')
subprocess.Popen([sys.executable,'spxs3.py','A84','84.264895','-68.221470','S12','12.124900','-73.529000','B72','72.408600','-68.364600'],env=env,stdout=open('g1.log','w'),stderr=subprocess.STDOUT,start_new_session=True)

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="A L a b e ex f r s t viz", back=0)

# ── cell 15 · run_jysfqe40fyhsemteyzpm76ft0g · succeeded ────────────────────────────────────────────
import requests,io,re,numpy as np
from concurrent.futures import ThreadPoolExecutor
P={'A84':(84.264895,-68.22147),'S12':(12.1249,-73.5290),'B72':(72.4086,-68.3646)}
def allcat(k,rad):
    a,b=P[k]; t=requests.get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv',params={'-source':k_src,'-c':f'{a:.6f}{b:+.6f}','-c.rs':rad,'-out.max':20,'-out':'**','-out.add':'_r'},timeout=100).text; return t
srcs=['II/305/archive','II/305/catalog','II/351/vmc_dr4','II/375/vmcdr5','II/351','II/236','J/AJ/148/124','J/AJ/136/18','J/ApJS/184/172','II/246/out','II/328/allwise','I/355/gaiadr3','II/365/catwise','II/379/smssdr4','J/AJ/128/1606','J/A+A/554/A33','J/ApJ/696/370','J/AJ/138/1003','J/PASJ/59/615','J/ApJ/742/48','II/288','J/AJ/142/103','J/AJ/132/2034','J/ApJS/183/33']
def f(a):
    k,s=a
    try: t=requests.get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv',params={'-source':s,'-c':f'{P[k][0]:.6f}{P[k][1]:+.6f}','-c.rs':4,'-out.max':8,'-out.add':'_r'},timeout=70).text
    except Exception as e: return k,s,repr(e)[:60]
    L=[l for l in t.splitlines() if l and l[0]!='#']; return k,s,'\n'.join([L[0]]+L[3:7]) if len(L)>3 else 'none'
with ThreadPoolExecutor(10) as ex:
    for r in ex.map(f,[(k,s) for k in P for s in srcs]):
        if r[2]!='none': print(*r,sep=' || ')

# ── Back in the earlier Python, with its variables as cell 12 left them ──
__variables__(keep=0, names="A C CFA H L P P1 P2 S TA ThreadPoolExecutor W YC a allp b cKDTree ca card cat ch cl code cone d disc e env erupt ex f g glob h hp hy io lab m nm np os p pd pickle pq q r random re requests s s2 shutil size src subprocess sys sz t tab time vec viz x y z", back=12)

# ── cell 16 · run_6qcjw8026rv815rzk6cqrv001h · succeeded ────────────────────────────────────────────
os.chdir(W)
r=q[(abs(q.ra-84.2649)<.001)&(abs(q.dec+68.2215)<.001)].iloc[0]; d=ch(r.ra,r.dec).dropna(subset=['w2mpro']); d=d[(d.qual_frame>0)&~d.cc_flags.astype(str).str[:2].str.contains('[DPHO]')]
d['k']=(d.mjd/30).round(); g=d.groupby('k'); m=pd.DataFrame(dict(year=2000+(g.mjd.median()-51544.5)/365.25,w1=g.w1mpro.median(),w2=g.w2mpro.median(),n=g.size(),ra=g.ra.median(),dec=g.dec.median())); m=m[m.n>=5]
m['dx']=(m.ra-84.264954)*np.cos(np.radians(-68.22))*3600; m['dy']=(m.dec+68.221521)*3600; print(m[['year','w1','w2','n','dx','dy']].round(2).to_string())
d10=cone(r.ra,r.dec,cat='allsky_4band_p1bs_psd',cols='mjd,w1mpro,w2mpro,w3mpro,ra,dec'); print(d10.describe().round(3).to_string())
print(open(W+'/mc.log').read()[-150:]); print(open(os.environ['CS_WORKDIR']+'/.cache/spx/g1.log').read())

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=16, names="e t viz", back=0)

# ── cell 17 · run_13sak4zm37ab65pcwc0dwn6mz5 · succeeded ────────────────────────────────────────────
import requests
Q=dict(gaia="https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=I/355/gaiadr3&-c=84.264954-68.221521&-c.rs=6&-out=_r,Source,RA_ICRS,DE_ICRS,Gmag,BPmag,RPmag,Plx,e_Plx,pmRA,pmDE",
 irsf="https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=II/288&-c=84.264954-68.221521&-c.rs=6&-out=_r,**",
 twomass6x="https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=II/281/2mass6x&-c=84.264954-68.221521&-c.rs=6&-out=_r,RAJ2000,DEJ2000,Jmag,Hmag,Kmag,e_Kmag",
 mcps="https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/AJ/128/1606&-c=84.264954-68.221521&-c.rs=6&-out=_r,**",
 hers="https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/AJ/148/124&-c=84.264954-68.221521&-c.rs=60&-out=_r,Name,ProbYSO,LitClass,F100,F250,F24,F70,LFIR",
 ivo="https://archive.eso.org/tap_cat/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=select table_name from TAP_SCHEMA.tables where table_name like '%25vmc%25' or table_name like '%25VMC%25'")
for k,u in Q.items():
    try: t=requests.get(u,timeout=80).text; print(k,'\n'.join(l for l in t.splitlines() if l and l[0]!='#')[:2500])
    except Exception as e: print(k,repr(e)[:100])

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="f q t", back=0)

# ── cell 18 · run_1zd610sg522emqxp4gg99ar4r6 · succeeded ────────────────────────────────────────────
import requests,io,pandas as pd
def eso(q,base='https://archive.eso.org/tap_cat/sync'):
    t=requests.get(base,params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q,MAXREC=5000),timeout=100).text
    try: return pd.read_csv(io.StringIO(t))
    except Exception: return t[:600]
for t in ['safcat.vmc_dr7_ksjy_V6','safcat.vmc_dr7_mPhotKs_V6','safcat.vmc_dr7_yjks_ysoVar_V1','safcat.vmc_dr7_yjks_varCat_V3','safcat.vmc_dr7_yjks_psfSrc_V5']:
    c=eso(f"select column_name,ucd from TAP_SCHEMA.columns where table_name='{t}'"); print(t,c if isinstance(c,str) else list(c.column_name))

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="P W a b ca eso f k m q r s t x", back=0)

# ── cell 19 · run_f288hbegwpsz4vq70kd29ptdxa · succeeded ────────────────────────────────────────────
import requests,io,pandas as pd,numpy as np,os
W=os.environ['CS_WORKDIR']+'/.cache/e15'; os.chdir(W)
def eso(q):
    t=requests.get('https://archive.eso.org/tap_cat/sync',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q,MAXREC=5000),timeout=80).text
    try: return pd.read_csv(io.StringIO(t))
    except Exception: return t[:600]
P={'A84':(84.264954,-68.221521),'S12':(12.1254,-73.52896),'B72':(72.40865,-68.36467)}
for k,(a,b) in P.items():
    r=3.2/3600; ca=r/np.cos(np.radians(b))
    s=eso(f"select IAUNAME,SOURCEID,RA2000,DEC2000,YAPERMAG3,JAPERMAG3,KSAPERMAG3,YMJD,JMJD,KSMJD,PRIMARY_SOURCE,VARFLAG,MERGEDCLASS from safcat.vmc_dr7_ksjy_V6 where RA2000 between {a-ca} and {a+ca} and DEC2000 between {b-r} and {b+r}"); print(k); print(s if isinstance(s,str) else s.to_string())
    if isinstance(s,str) or not len(s): continue
    s['sep']=np.hypot((s.RA2000-a)*np.cos(np.radians(b)),s.DEC2000-b)*3600; s.to_csv(f'vmc_{k}.csv',index=False)
    for x in s.sort_values('sep').head(2).itertuples():
        for B in ('Ks','J','Y'):
            m=eso(f"select MJD,{B}MAG,{B}ERR,{B}PPERRBITS from safcat.vmc_dr7_mPhot{B}_V6 where SOURCEID={x.SOURCEID} order by MJD")
            print(round(x.sep,2),B,m if isinstance(m,str) else [(round(2000+(v[0]-51544.5)/365.25,2),round(v[1],2)) for v in m.values if v[1]>0])
            if not isinstance(m,str): m.to_csv(f'vmcts_{k}_{x.SOURCEID}_{B}.csv',index=False)

# ── Back in the earlier Python, with its variables as cell 16 left them ──
__variables__(keep=0, names="A C CFA H L P P1 P2 S TA ThreadPoolExecutor W YC a allp b c cKDTree ca card cat ch cl code cone d d10 disc e env erupt ex f g glob h hp hy io k lab m nm np os p pd pickle pq q r random re requests s s2 shutil size src subprocess sys sz t tab time u vec viz x y z", back=16)

# ── cell 20 · run_3kpqrxewrqzkxx9pb2hqsg7spr · succeeded ────────────────────────────────────────────
import requests
open('ep.txt','w').write(requests.get('https://cdn.gea.esac.esa.int/Gaia/gdr4/Photometry/EpochPhotometry/_data_file_sizes.txt',timeout=60).text)
s19=open('vanish-hunt-19/code/ep19.py').read(); s19=s19[:s19.index('import sys,functools')]; exec(s19)
r=getp(('A84',4657837611015522944)); print(r[1] if isinstance(r[1],str) else (r[1].columns.tolist(),len(r[1])))
G=r[1]

# ── cell 21 · run_km90whyt97t6n7t5494q7n9xn4 · succeeded ────────────────────────────────────────────
SP=os.environ['CS_WORKDIR']+'/.cache/spx'; ca=os.environ['CS_WORKDIR']+'/.cache/ca.pem'; env=dict(os.environ,REQUESTS_CA_BUNDLE=ca,SSL_CERT_FILE=ca)
P3=subprocess.Popen([sys.executable,'spxs3.py','A84','84.264954','-68.221521','B72','72.40865','-68.36467','S12','12.1254','-73.52896'],cwd=SP,env=env,stdout=open(SP+'/g1.log','w'),stderr=subprocess.STDOUT,start_new_session=True)
g=r[1]; print(g.dtypes.iloc[:6]); 
def ex(c): return np.concatenate([np.atleast_1d(v) for v in g[c]])
print(g.head(3).T.to_string()[:1800])
time.sleep(8); print(P3.poll(),open(SP+'/g1.log').read())

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=21, names="a b c d eso f q t", back=0)

# ── cell 22 · run_edb4se3tw9npbj0syx4fve84dy · succeeded ────────────────────────────────────────────
import requests,io,pandas as pd
def eso(q):
    t=requests.get('https://archive.eso.org/tap_cat/sync',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q,MAXREC=5000),timeout=80).text
    try: return pd.read_csv(io.StringIO(t))
    except Exception: return t[:600]
print(eso("select * from safcat.vmc_dr7_yjks_ysoVar_V1 where RA2000 between 84.2 and 84.33 and DEC2000 between -68.24 and -68.2"))
print(eso("select count(*) as n,min(RA2000) as a,max(RA2000) as b,min(DEC2000) as c,max(DEC2000) as d from safcat.vmc_dr7_yjks_ysoVar_V1"))
for i in (558395220602,558392538609,558358057872): print(eso(f"select * from safcat.vmc_dr7_yjks_varCat_V3 where SOURCEID={i}").to_string())
# how unusual: largest Ks amplitudes in the whole VMC variable catalogue
print(eso("select count(*) as n from safcat.vmc_dr7_yjks_varCat_V3 where KSAMPL>3 and KSMEANMAG between 14 and 18"), eso("select count(*) as n from safcat.vmc_dr7_yjks_varCat_V3"))

# ── Back in the earlier Python, with its variables as cell 21 left them ──
__variables__(keep=0, names="A C CFA G H L P P1 P2 P3 S SP TA ThreadPoolExecutor W YC a allp b c cKDTree ca card cat ch cl code cone d d10 disc e env erupt ex f g glob h hp hy i io k lab m nm np os p pd pickle pq q r random re requests s s19 s2 shutil size src subprocess sys sz t tab time u vec viz x y z", back=21)

# ── cell 23 · run_8heg05yjtjejmxasfbjp1kw5ma · succeeded ────────────────────────────────────────────
g=r[1].copy(); g['year']=2000+(g.g_obs_time+55197-51544.5)/365.25; print(g[['year','g_mag','g_flux','g_flux_error','bp_mag','rp_mag','rp_flux']].round(2).to_string())

# ── cell 24 · run_qp23hwdb579vgges8mdd9c37tw · succeeded ────────────────────────────────────────────
import signal
os.killpg(P3.pid,signal.SIGTERM)
s=open(SP+'/sphx_get.py').read()
s=s.replace("print(tag,len(d),d.t0.min(),d.t0.max(),flush=True)","n0=len(d); b=d.uri.str.extract(r'D(\\d)_spx')[0]; d=pd.concat([x.sample(min(len(x),int(os.environ.get('NPB','220'))),random_state=15) for _,x in d.groupby(b)]).sort_values('t0'); print(tag,n0,'images, using',len(d),d.t0.min(),d.t0.max(),flush=True)")
open(SP+'/sphx_get.py','w').write(s); env['NPB']='220'
P3=subprocess.Popen([sys.executable,'spxs3.py','A84','84.264954','-68.221521','B72','72.40865','-68.36467'],cwd=SP,env=env,stdout=open(SP+'/g1.log','w'),stderr=subprocess.STDOUT,start_new_session=True)
P4=subprocess.Popen([sys.executable,'spxs3.py','S12','12.1254','-73.52896'],cwd=SP,env=env,stdout=open(SP+'/g2.log','w'),stderr=subprocess.STDOUT,start_new_session=True)
m.to_csv('A84_neowise.csv'); g.to_csv('A84_gaia.csv')
# the same source in B72 and S12: Gaia DR4 epochs
for k,(a,b) in {'B72':(72.40865,-68.36467),'S12':(12.1254,-73.52896)}.items():
    t=requests.get(f"https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=I/355/gaiadr3&-c={a}{b}&-c.rs=1.5&-out=_r,Source,Gmag,BPmag,RPmag,Plx,e_Plx",timeout=60).text; print(k,[l for l in t.splitlines() if l and l[0]!='#'][3:])

# ── cell 25 · run_95d7fmc7n8t3bp25dpda14q8e5 · succeeded ────────────────────────────────────────────
shutil.copy('vanish-hunt-20/code/cats16.py','cats16.py')
PC1=subprocess.Popen([sys.executable,'cats16.py','A84','84.264954','-68.221521'],env=env,stdout=open('cats_A84.log','w'),stderr=subprocess.STDOUT,start_new_session=True)
import hunt3 as h3
def pic(k,a,b,key):
    f=f'pic_{k}_{key}.npy'
    if os.path.exists(f): return np.load(f)
    x=h3.picture(a,b,key); np.save(f,x); return x
h3.SETS['2017']=("neowiser/p1bm_frm",57850,57950)
from concurrent.futures import ThreadPoolExecutor
def tryp(a):
    try: return a[0],a[3],pic(*a)
    except Exception as e: return a[0],a[3],repr(e)[:150]
def bg():
    with ThreadPoolExecutor(2) as ex: return list(ex.map(tryp,[('A84',84.264954,-68.221521,k) for k in ('2010','2014','2017','2024')]))
import threading; th=threading.Thread(target=lambda:globals().__setitem__('PICS',bg())); th.start(); th.join(17); print(th.is_alive()); print(open(SP+'/g1.log').read(),open(SP+'/g2.log').read())

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=25, names="F L a b d e i m s z", back=0)

# ── cell 26 · run_vk34gg92knvbb089s416h04y20 · succeeded ────────────────────────────────────────────
import pickle,glob,os,numpy as np,pandas as pd
os.chdir(os.environ['CS_WORKDIR']+'/.cache/e15')
# luminosities at the LMC distance, 49.59 kpc (Pietrzynski et al. 2019)
d=49.59e3*3.0857e18; L=3.828e33
def nufnu(lams,mags,z): 
    F=np.array([zz*10**(-.4*m) for zz,m in zip(z,mags)]); return F
lam=np.array([.62,.78,2.147,3.35,4.60]); Z=[3229,2555,666.7,306.7,171.8]
F=nufnu(lam,[19.39,17.98,13.85,11.97,10.58],Z)   # peak 2017 
nu=2.998e14/lam; o=np.argsort(nu); I=0
for i in range(len(o)-1):
    a,b=o[i],o[i+1]; s=np.log(F[b]/F[a])/np.log(nu[b]/nu[a]); I+=F[a]*nu[a]/(s+1)*((nu[b]/nu[a])**(s+1)-1)
print('peak mJy',F*1e3,'L(0.62-4.6um)/Lsun',4*np.pi*d*d*I*1e-23/L,'nuLnu 4.6',4*np.pi*d*d*F[-1]*1e-23*nu[-1]/L)
F0=np.array([281*10**(-.4*14.592),179.7*10**(-.4*13.722),115*10**(-.4*12.877),64.1*10**(-.4*11.996),5.637e-3,99.66e-3,103.5e-3,246.1e-3,217.2e-3])
l0=np.array([3.6,4.5,5.8,8,24,70,100,160,250.]); n0=2.998e14/l0; I=0
for i in range(len(l0)-1):
    a,b=i+1,i; s=np.log(F0[b]/F0[a])/np.log(n0[b]/n0[a]); I+=F0[a]*n0[a]/(s+1)*((n0[b]/n0[a])**(s+1)-1)
print('pre-outburst L(3.6-250)/Lsun',4*np.pi*d*d*I*1e-23/L)

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="d e ex g k o s size x y", back=0)

# ── cell 27 · run_jqg28zr525mtfc20k5238npq5c · succeeded ────────────────────────────────────────────
import sys,os,numpy as np,pandas as pd,healpy as hp
os.chdir(os.environ['CS_WORKDIR']+'/.cache/e15'); sys.path.insert(0,'.'); import mc
from concurrent.futures import ProcessPoolExecutor
ra,de=84.264954,-68.221521; pix=int(hp.ang2pix(32,ra,de,nest=True,lonlat=True))
def ld(y):
    d=mc.load(pix,y,["ra","dec","mjd","w1mpro","w2mpro","cc_flags","qual_frame"]); return d[(abs(d.dec-de)<.17)&(abs(d.ra-ra)<.45)]
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(3) as ex: D=dict(zip((1,4,11),ex.map(ld,(1,4,11))))
o=D[1]; o=o.assign(s=hp.ang2pix(2**15,o.ra.values,o.dec.values,lonlat=True)); g=o.groupby('s').agg(n=('ra','size'),ra=('ra','median'),dec=('dec','median'),w1=('w1mpro','median'),w2=('w2mpro','median')); g=g[(g.n>60)&(g.w2.between(10.4,13.2))]
R=[]
for x in g.itertuples():
    v=[x.ra,x.dec]
    for y in (1,4,11):
        e=D[y]; k=np.hypot((e.ra-x.ra)*np.cos(np.radians(de)),e.dec-x.dec)*3600<2.5; v+=[e.w1mpro[k].median(),e.w2mpro[k].median(),int(k.sum())]
    R.append(v)
N=pd.DataFrame(R,columns=['ra','dec','w1_2014','w2_2014','n_2014','w1_2017','w2_2017','n_2017','w1_2024','w2_2024','n_2024']); N=N[(N.n_2017>=10)&(N.n_2024>=10)]; N['sep_arcmin']=np.hypot((N.ra-ra)*np.cos(np.radians(de)),N.dec-de)*60; N=N.sort_values('sep_arcmin'); N.round(4).to_csv('A84_neighbours.csv',index=False)
print(pix,len(N)); print((N.w2_2014-N.w2_2017).describe().round(3)); print((N.w2_2014-N.w2_2024).describe().round(3)); print(N.head(6).round(3).to_string())

# ── Back in the earlier Python, with its variables as cell 25 left them ──
__variables__(keep=0, names="A C CFA D G H I L N P P1 P2 P3 P4 PC1 R S SP TA ThreadPoolExecutor W YC a allp b bg c cKDTree ca card cat ch cl code cone d d10 de disc e env erupt ex f g glob h h3 hp hy i io k lab lam m mc n0 nm np o os p pd pic pickle pix pq q r ra random re requests s s19 s2 shutil signal size src subprocess sys sz t tab th threading time tryp u v vec viz x y z", back=25)

# ── cell 28 · run_xsq7kv7ha5cn8hhamr6e1mx3we · succeeded ────────────────────────────────────────────
th.join(12); print(th.is_alive(), [(p[0],p[1],p[2] if isinstance(p[2],str) else p[2].shape) for p in globals().get('PICS',[])]); print(open(SP+'/g1.log').read(),open(SP+'/g2.log').read()); print(open('cats_A84.log').read()[-6000:])

# ── cell 29 · run_7ewt0sbt8zpe9tja9eg0t4yxx4 · succeeded ────────────────────────────────────────────
v=pd.read_csv('vmc_A84.csv'); print(len(v),list(v.columns)); v['s']=np.hypot((v.iloc[:,1]-84.264954)*np.cos(np.radians(-68.2215)),v.iloc[:,2]+68.221521)*3600 if v.shape[1]>3 else 0
print(v.sort_values('s').head(6).to_string()); print(pd.read_csv('vmc_B72.csv').shape)
import astropy.units as u
t=cone(84.264954,-68.221521,70,'catwise_2020') if 'cone' in globals() else None
print(None if t is None else (len(t), list(t.columns)[:12]))
import inspect; print(inspect.signature(cone)); print(open('hunt3.py').read()[:2500])
print(os.popen('ps aux | grep -c "[p]ython.*sphx"').read(), th.is_alive())

# ── cell 30 · run_egwxs3kej9ftrzr5xj3dps1895 · failed — kept as far as the statement that failed in the chat, since later cells may use what it set before that; a re-run prints its error and goes on ──
try:
    import subprocess
    pf=subprocess.Popen([sys.executable,'sp15.py','A84','84.264954','-68.221521'],stdout=open('sp_A84.log','w'),stderr=subprocess.STDOUT,env=env,cwd=os.getcwd())
    print(th.is_alive(),[(p[0]) for p in PICS])
except Exception:
    __import__("builtins").print("cell 30 failed; going on:", __import__("builtins").ascii(__import__("sys").exc_info()[1]))

# ── cell 31 · run_s7pbdg5xpvvqgw0xxgdfyfygfc · succeeded ────────────────────────────────────────────
import time
P5=subprocess.Popen([sys.executable,'sp15.py','S12','12.1254','-73.52896'],stdout=open('sp_S12.log','w'),stderr=subprocess.STDOUT,env=env,cwd=os.getcwd()) if False else None
th2=__import__('threading').Thread(target=lambda: np.save('pic_A84_2017b.npy',h3.picture(84.264954,-68.221521,'2017'))); 
if not os.path.exists('pic_A84_2017.npy'): th2.start()
pr=ch if False else None
x=cone(301.2751,36.4871); print(len(x), list(x.columns)); x['y']=(2000+(x.mjd-51544.5)/365.25); x['yb']=(x.y*2).round()/2
print(x.groupby('yb')[['w1mpro','w2mpro']].median().round(2).T.to_string())
time.sleep(8); print(open('sp_A84.log').read())

# ── cell 32 · run_0rmhkte256fs0a53m8rj0jwrt8 · succeeded ────────────────────────────────────────────
pf=subprocess.Popen([sys.executable,'sp15.py','A84','84.264954','-68.221521'],stdout=open('sp_A84.log','w'),stderr=subprocess.STDOUT,env=env,cwd=os.getcwd())
C=tab() if callable(globals().get('tab')) else None
import pickle
cd=pickle.load(open('card.pkl','rb')); print(type(cd), list(cd.keys()) if isinstance(cd,dict) else cd.columns.tolist()); print(cd['label'].value_counts() if not isinstance(cd,dict) and 'label' in cd else '')
print(None if C is None else (type(C),len(set(C.patch)),len(C)))
print(pf.poll())

# ── cell 33 · run_n58chnx2kypahym09bmsynx2ks · succeeded ────────────────────────────────────────────
from concurrent.futures import ThreadPoolExecutor
# epochs of W2 colour, power-law of decline; also three nearest neighbours' check of blended star not needed
try: pf.wait(75)
except Exception as e: print('wait')
print(open('sp_A84.log').read())

# ── cell 34 · run_n3gx9q8ke0ctqxdpvw0cjxstcd · succeeded ────────────────────────────────────────────
d=pd.read_pickle('spx_A84.pkl'); pos=pd.read_csv('spx_A84_pos.csv')
def st(v):
    v=v[np.isfinite(v)]; m=np.median(v); s=1.48*np.median(abs(v-m)); v=v[abs(v-m)<5*s+1e-9]; return np.median(v),1.25*np.std(v)/len(v)**.5,len(v)
E=[.75,.9,1.05,1.2,1.35,1.5,1.65,1.8,1.95,2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.88,2.96,3.04,3.12,3.2,3.26,3.32,3.38,3.45,3.55,3.65,3.75,3.85,3.95,4.05,4.13,4.2,4.235,4.265,4.3,4.35,4.42,4.5,4.6,4.7,4.8,4.9,5.02]
S=[]
bk=[c for c in d if c.startswith('blank')]; fk=[c for c in d if c[0]=='f']
for a,b in zip(E[:-1],E[1:]):
    q=d[d.lam.between(a,b)]
    if len(q)<4: continue
    x=st(q.star.values); r=dict(lam=q.lam.median(),lo=a,hi=b,mJy=x[0],err=x[1],n=x[2])
    for nm,m in (('2025',q.year<2026.1),('2026',q.year>=2026.1)):
        r['mJy_'+nm],r['err_'+nm]=st(q.star[m].values)[:2] if m.sum()>3 else (np.nan,np.nan)
    r['blank_median']=np.median([st(q[c].values)[0] for c in bk]); r['blank_scatter']=np.std([st(q[c].values)[0] for c in bk])
    for c in fk: r[c]=st(q[c].dropna().values)[0] if q[c].notna().sum()>3 else np.nan
    S.append(r)
S=pd.DataFrame(S); S.round(4).to_csv('A84_spherex_spectrum.csv',index=False); print(S[['lam','mJy','err','n','mJy_2025','mJy_2026','blank_scatter']].round(3).to_string())
# optical depth with a local straight continuum (log-log)
def tau(col,a,band,name):
    x=S[S.lam.between(*a[0])|S.lam.between(*a[1])]; p=np.polyfit(np.log(x.lam),np.log(x[col].clip(1e-4)),1); b=S[S.lam.between(*band)]; t=-np.log(b[col].clip(1e-4)/np.exp(np.polyval(p,np.log(b.lam)))); return round(float(t.mean()),2)
cs=['mJy']+[f for f in fk if S[f].median()>.8]
print('fieldstars',[(f,round(np.hypot((pos.iloc[int(f[1:]),0]-84.264954)*.371,pos.iloc[int(f[1:]),1]+68.221521)*3600,1),round(S[f].median(),2)) for f in cs[1:]])
print('tau CO2 4.27',{c:tau(c,((4.05,4.21),(4.33,4.45)),(4.235,4.30),'') for c in cs}); print('tau H2O 3.0',{c:tau(c,((2.6,2.8),(3.45,3.75)),(2.95,3.2),'') for c in cs})
# bootstrap
rng=np.random.default_rng(3); B1=[];B2=[]
def md(q,a,b): v=q[(q.lam>a)&(q.lam<b)].star.values; return np.median(rng.choice(v,len(v)))
for _ in range(1000):
    l,h=md(d,4.05,4.21),md(d,4.33,4.45); B1.append(-np.log(md(d,4.235,4.3)/np.sqrt(l*h))); l,h=md(d,2.6,2.8),md(d,3.45,3.75); w=(np.log(3.07)-np.log(2.7))/(np.log(3.6)-np.log(2.7)); B2.append(-np.log(md(d,2.95,3.2)/np.exp((1-w)*np.log(l)+w*np.log(h))))
print('boot CO2',np.percentile(B1,[2.5,50,97.5]).round(2),'H2O',np.percentile(B2,[2.5,50,97.5]).round(2))
t=d[d.lam.between(3.9,5)]; t=t.assign(h=(t.year*2).round()/2); print(t.groupby('h').star.agg(['median','size']))

# ── cell 35 · run_w2pcdvd4fd438b0aa9n7n4rcp7 · succeeded ────────────────────────────────────────────
for t_,a,b in (('B72','72.40865','-68.36467'),('S12','12.1254','-73.52896')):
    subprocess.Popen([sys.executable,'sp15.py',t_,a,b],stdout=open(f'sp_{t_}.log','w'),stderr=subprocess.STDOUT,env=env,cwd=os.getcwd())
for c in ['star','f3','f4','f7','f10']:
    q=d[d.lam.between(3.0,3.6)][['lam',c]].dropna().sort_values('lam'); g3=q.groupby(pd.cut(q.lam,np.arange(3.0,3.61,.05)))[c].agg(['median','size']); print(c,g3['median'].round(2).tolist(),g3['size'].tolist())
R=[]
def add(b,before,after,eb='',ea=''): R.append(dict(band=b,before=before,after=after,rise_mag=round(before-after,2)))
z=lambda m,z0:z0*1e3*10**(-.4*m)
nb1,nb2=z(15.45,281),z(15.03,180)
pk1,pk2=z(11.98,309.54)-nb1,z(10.59,171.79)-nb2
print('peak mJy',pk1,pk2,'before (Spitzer 2005-06)',z(14.592,280.9),z(13.722,179.7),'ratio',pk1/z(14.592,280.9),pk2/z(13.722,179.7),'mag',2.5*np.log10(pk1/z(14.592,280.9)),2.5*np.log10(pk2/z(13.722,179.7)))
print('2024 W2 ratio',(z(12.18,171.79)-nb2)/z(13.722,179.7),'2026 SPHEREx 4.4-4.7',d[(d.lam.between(4.4,4.7))&(d.year>=2026.1)].star.median()/z(13.722,179.7),'n',((d.lam.between(4.4,4.7))&(d.year>=2026.1)).sum())
print(d.year.min(),d.year.max(),d[d.year>=2026.1].year.min())
print(m.tail(4).to_string())

# ── cell 36 · run_g8dakk73t4xx5ksfcrpm6dtzzd · succeeded ────────────────────────────────────────────
print({k:(type(v).__name__,getattr(v,'shape',None) if not isinstance(v,dict) else len(v)) for k,v in globals().items() if not k.startswith('_') and k in ('hy','tab','C','q','s2','card','r','g','m','d','YC','A','TA','viz','CFA','lab','env','ch')})
print(m.columns.tolist() if hasattr(m,'columns') else m)
print(C.head(2).T.to_string()); import glob; print(len(glob.glob('hi/*.pkl')), glob.glob('hi/*.pkl')[:3])
x=pickle.load(open(glob.glob('hi/*.pkl')[0],'rb')); print(type(x), x.head(2).to_string() if hasattr(x,'head') else x)
print(inspect.getsource(tab)); print(inspect.getsource(hy)[:900]); print(open('mc.log').read()[:500])

# ── cell 37 · run_wpwqnvb5p15dtb72c9vpgrbcq9 · succeeded ────────────────────────────────────────────
exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py","rb").read()); apply_figure_style(sizes=(12,11,10))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.lines import Line2D; from matplotlib.ticker import NullFormatter
os.makedirs('out',exist_ok=True)
P={k:np.load(f'pic_A84_{k}.npy') for k in ('2010','2014','2017','2024')}
yr=lambda t:2000+(np.asarray(t)-51544.5)/365.25
N=pd.read_csv('A84_neowise.csv'); GA=pd.read_csv('A84_gaia.csv'); GA=GA[GA.source_id.astype(str)=='4657837611015522944'] ; K=pd.read_csv('vmcts_A84_558395220602_Ks.csv'); print(K.assign(y=yr(K.MJD)).round(3).to_string())
fig,axs=plt.subplots(1,4,figsize=(11,3.3),layout='constrained'); vm=np.nanmax((P['2017']-np.nanmedian(P['2017']))[41:50,41:50]); print(vm,[np.nanmax((p-np.nanmedian(p))[42:49,42:49]) for p in P.values()])
for a,(k,p) in zip(axs,P.items()):
    a.imshow(np.arcsinh((p-np.nanmedian(p))/vm*12)/np.arcsinh(12),origin='lower',cmap='gray',vmin=-.05,vmax=1); a.add_patch(plt.Circle((45,45),7,fill=False,ec='#5CE1FF',lw=2)); a.set_title({'2010':'2010','2014':'2014','2017':'2017, near the peak','2024':'2024'}[k]); a.set_xticks([]);a.set_yticks([]); [s.set_visible(False) for s in a.spines.values()]; a.set_xlim(14.5,75.5); a.set_ylim(14.5,75.5)
axs[0].plot([20,35],[18.5,18.5],color='white',lw=2.5); axs[0].text(27.5,20.5,'30 arcseconds',color='white',ha='center',va='bottom',fontsize=10,bbox=dict(fc='black',ec='none',alpha=.6,pad=1))
# Shows: then-and-now.png: Four infrared photos of one spot in the Large Magellanic Cloud, 2010, 2014, 2017 and 2024. The circled source is faint in 2010 and brightest in 2017.
# Methods: then-and-now.png
# 1. Each photo is the middle value of up to three public WISE pictures at 4.6 micrometres, 2 arcminutes wide, north up.
# 2. All four use one brightness scale.
fig.savefig('out/then-and-now.png',dpi=200); check_figure(fig,'out/then-and-now.png',final_width_in=11,min_pt=8,pictures=False); plt.close(fig)
# history
nb2=z(15.03,180); nb1=z(15.45,281)
H=[('4.6 um',2005.8,z(13.722,179.7),'Spitzer 4.5 um'),('4.6 um',2010.4,z(14.04,171.79)-nb2,'WISE')]+[('4.6 um',y,z(w,171.79)-nb2,'NEOWISE') for y,w in zip(N.year,N.w2)]
sp=d[d.lam.between(4.4,4.75)]; H+=[('4.6 um',q_.year.median(),st(q_.star.values)[0],'SPHEREx') for _,q_ in sp.groupby(((sp.year*2).round()/2)) if len(q_)>5]
H+=[('2.2 um',2003.0,z(16.60,667),'IRSF')]+[('2.2 um',yr(t_),z(v_,667),'VISTA') for t_,v_ in zip(K.MJD,K.KsMAG)]
H+=[('0.62 um',y,3228.75e3*10**(-.4*g_),'Gaia G') for y,g_ in zip(GA.year,GA.g_mag) if np.isfinite(g_)]
H=pd.DataFrame(H,columns=['band','year','mJy','telescope']); H.round(4).to_csv('A84_history.csv',index=False); print(H.groupby(['band','telescope']).mJy.agg(['min','max','size']))
fig,a=plt.subplots(figsize=(10,5.2),layout='constrained')
mk={'Spitzer 4.5 um':'D','WISE':'s','NEOWISE':'o','SPHEREx':'^','IRSF':'D','VISTA':'s','Gaia G':'o'}; cl={'4.6 um':'#C2410C','2.2 um':'#6D3FA0','0.62 um':'#0B6FA4'}
for (b,t_),q_ in H.groupby(['band','telescope']): a.plot(q_.year,q_.mJy,mk[t_],color=cl[b],ms=7,mec='white',mew=.6)
q_=H[(H.band=='4.6 um')].sort_values('year'); a.plot(q_.year,q_.mJy,'-',color=cl['4.6 um'],lw=1,alpha=.6)
q_=H[(H.band=='2.2 um')].sort_values('year'); q2=q_.groupby((q_.year*4).round())[['year','mJy']].median(); a.plot(q2.year,q2.mJy,'-',color=cl['2.2 um'],lw=1,alpha=.5)
for x_,y_,s_,c_ in ((2010.8,.95,'Spitzer 2005, WISE 2010, NEOWISE 2014-24,\nSPHEREx 2025-26: infrared, 4.6 µm','#A83209'),(2006.4,.155,'IRSF 2003, VISTA 2014-23:\nnear infrared, 2.2 µm','#6D3FA0'),(2010.3,.03,'Gaia 2016-19:\nvisible light, 0.6 µm','#0B4F75')): a.text(x_,y_,s_,color=c_,ha='left' if x_<2010.5 else 'right',va='bottom')
a.set_yscale('log'); a.set_yticks([.01,.1,1,10],['0.01','0.1','1','10']); a.set_ylim(.007,20); a.set_xlim(2002,2028); a.set_xlabel('Year'); a.set_ylabel('Brightness (millijansky)'); a.set_title('Three kinds of light rose together and peaked in 2017'); a.grid(axis='y',color='#E3E6EA',lw=.7); a.set_axisbelow(True)
fig.savefig('out/brightness-history.png',dpi=200); check_figure(fig,'out/brightness-history.png',final_width_in=10,min_pt=8,pictures=False); plt.close(fig)
print(open('sp_B72.log').read()[:200], [round(x,3) for x in (pk2,)])

# ── cell 38 · run_fy1ska1618camzsmzyg21spgwm · succeeded ────────────────────────────────────────────
def spec(tag):
    x=pd.read_pickle(f'spx_{tag}.pkl'); o=[]
    for a_,b_ in zip(E[:-1],E[1:]):
        q_=x[x.lam.between(a_,b_)]
        if len(q_)>=5: s_=st(q_.star.values); o.append((q_.lam.median(),*s_[:2],len(q_)))
    return pd.DataFrame(o,columns=['lam','mJy','err','n'])
SB=spec('B72'); print(SB.round(3).T.to_string()); 
if os.path.exists('spx_S12.pkl'): SS=spec('S12'); print(SS.round(3).T.to_string())
H.loc[H.telescope=='WISE','mJy']=z(13.857,171.79)-nb2; H.round(4).to_csv('A84_history.csv',index=False)
cl={'4.6 um':'#C2410C','2.2 um':'#6D3FA0','0.62 um':'#0B6FA4'}
fig,a=plt.subplots(figsize=(10,5.2),layout='constrained')
for (b,t_),q_ in H.groupby(['band','telescope']): a.plot(q_.year,q_.mJy,mk[t_],color=cl[b],ms=7,mec='white',mew=.6)
q_=H[(H.band=='4.6 um')].sort_values('year'); a.plot(q_.year,q_.mJy,'-',color=cl['4.6 um'],lw=1,alpha=.6)
q_=H[(H.band=='2.2 um')].sort_values('year'); q2=q_.groupby((q_.year*4).round())[['year','mJy']].median(); a.plot(q2.year,q2.mJy,'-',color=cl['2.2 um'],lw=1,alpha=.5)
for x_,y_,s_,c_ in ((2002.6,1.6,'Infrared, 4.6 µm:\nSpitzer 2005, WISE 2010,\nNEOWISE 2014-24, SPHEREx 2025-26','#A83209'),(2002.6,.055,'Near infrared, 2.2 µm:\nIRSF 2003, VISTA 2014-23','#6D3FA0'),(2002.6,.0125,'Visible light, 0.6 µm:\nGaia 2016-19','#0B4F75')): a.text(x_,y_,s_,color=c_,ha='left',va='bottom')
a.set_yscale('log'); a.set_yticks([.01,.1,1,10],['0.01','0.1','1','10']); a.set_ylim(.007,20); a.set_xlim(2002,2028); a.set_xlabel('Year'); a.set_ylabel('Brightness (millijansky)'); a.set_title('Three kinds of light rose together and peaked in 2017'); a.grid(axis='y',color='#E3E6EA',lw=.7); a.set_axisbelow(True)
# Shows: brightness-history.png: Brightness of the pick, 2003 to 2026, on a log scale, in infrared (4.6 micrometres), near infrared (2.2) and visible light (0.6). All three peak in 2017; the infrared went from 0.58 millijansky in 2005 to 9.9 in 2017 and 1.9 in 2026.
# Methods: brightness-history.png
# 1. NEOWISE points are the middle value of all single readings in a visit; the Spitzer, WISE, IRSF, VISTA and Gaia points come from their public lists.
# 2. SPHEREx points are half-year middle values of our own fits at 4.4 to 4.75 micrometres.
# 3. The steady light of a neighbour 2.3 arcseconds away (0.17 millijansky) is taken off the WISE and SPHEREx points.
fig.savefig('out/brightness-history.png',dpi=200); check_figure(fig,'out/brightness-history.png',final_width_in=10,min_pt=8,pictures=False); plt.close(fig)
fig,a=plt.subplots(figsize=(10,5),layout='constrained')
a.axvspan(2.85,3.2,color='#CFE6F5',lw=0); a.axvspan(4.235,4.30,color='#CFE6F5',lw=0)
a.errorbar(S.lam,S.mJy,S.err,fmt='o-',color='#C2410C',ms=5,lw=1.2,mec='white',mew=.4,label='the pick'); a.plot(S.lam,S.f3/S.f3[S.lam.between(4,4.2)].mean()*1.75*.9,'s--',color='#5B6673',ms=3.5,lw=1,label='an ordinary neighbour star, 13 arcseconds away (scaled)')
a.set_ylim(-.1,2.7); a.set_xlim(.7,5.15); a.text(3.02,2.45,'water ice',ha='center',color='#0B4F75'); a.text(4.27,2.45,'frozen carbon\ndioxide',ha='center',va='center',color='#0B4F75'); a.set_xlabel('Wavelength (µm)'); a.set_ylabel('Brightness (millijansky)'); a.legend(loc='upper left',fontsize=11); a.set_title('Two ices leave their dents in the light of the pick'); a.grid(axis='y',color='#E3E6EA',lw=.7); a.set_axisbelow(True); print('f3 max scaled',(S.f3/S.f3[S.lam.between(4,4.2)].mean()*1.575).max())
fig.savefig(SP+'/../sp.png',dpi=110); plt.close(fig)
from PIL import Image; cv=Image.new('RGB',(1400,1500),'white'); yy=0
for f in ('out/then-and-now.png','out/brightness-history.png',SP+'/../sp.png'): i=Image.open(f).convert('RGB'); i.thumbnail((1100,560)); cv.paste(i,(0,yy)); yy+=i.height
cv.crop((0,0,1100,yy)).save(SP+'/../sheet.png'); print(SP)

# ── cell 39 · run_ryg7afhwy3cm4250rpk5p8r5t6 · succeeded ────────────────────────────────────────────
fig,(a,b)=plt.subplots(2,1,figsize=(10,6.6),layout='constrained',sharex=True,height_ratios=[1.7,1])
for x_ in (a,b): x_.axvspan(2.85,3.2,color='#CFE6F5',lw=0); x_.axvspan(4.235,4.30,color='#CFE6F5',lw=0); x_.grid(axis='y',color='#E3E6EA',lw=.7); x_.set_axisbelow(True)
a.errorbar(S.lam,S.mJy,S.err,fmt='o-',color='#C2410C',ms=5,lw=1.2,mec='white',mew=.4); a.set_ylim(-.1,2.9); a.set_xlim(.7,5.15); a.text(3.02,2.5,'water ice',ha='center',color='#0B4F75'); a.text(4.27,2.65,'frozen carbon dioxide',ha='center',va='center',color='#0B4F75'); a.set_ylabel('Brightness (millijansky)'); a.set_title('The pick, 2025 and 2026: dents where two ices absorb light')
for c_,mk_,col,n_ in (('f3','s','#5B6673','13 arcseconds away'),('f4','^','#0B6FA4','18 arcseconds away')): q_=S[S.lam>2]; b.plot(q_.lam,q_[c_],mk_+'-',color=col,ms=4,lw=1,label=n_)
b.set_ylim(0,None); b.set_ylabel('Brightness (millijansky)'); b.set_xlabel('Wavelength (µm)'); b.set_title('Two ordinary stars in the same pictures: no dents'); b.legend(loc='upper left',bbox_to_anchor=(.02,.98)); 
# Shows: spectrum.png: Colour spectrum of the pick, 0.8 to 5 micrometres, brightness up, with two ordinary stars below. The pick dips near 3 micrometres (water ice) and at 4.27 (carbon dioxide ice); the two ordinary stars do not.
# Methods: spectrum.png
# 1. 1,201 public SPHEREx pictures from 2025 and 2026; in each one the pick and its neighbours were fitted together.
# 2. The steady light of two very close neighbours was taken off, using their known brightness.
# 3. Each point is the middle value of all pictures in a narrow colour range; bars show the uncertainty of that middle value.
fig.savefig('out/spectrum.png',dpi=200); check_figure(fig,'out/spectrum.png',final_width_in=10,min_pt=8,pictures=False); plt.close(fig)
def hist(ra,de):
    f=min(glob.glob('hi/*.pkl'),key=lambda f:np.hypot((float(f[3:-4].split('_')[0])-ra)*np.cos(np.radians(de)),float(f[3:-4].split('_')[1])-de)); s_=np.hypot((float(f[3:-4].split('_')[0])-ra)*np.cos(np.radians(de)),float(f[3:-4].split('_')[1])-de)*3600; return hy(pickle.load(open(f,'rb'))),s_
LE=[('Large Cloud, best runner-up',72.40865,-68.36467),('Small Cloud, may be a galaxy',12.1254,-73.52896),('Listed young-star candidate',77.8806,-67.9308),('Very red, up 2017-18',83.0539,-70.0469),('New riser in 2024',82.8762,-68.0732),('New riser in 2024, second',85.6518,-69.5471)]
fig,axs=plt.subplots(2,3,figsize=(11,6),sharex=True,layout='constrained'); RH=[]
for a,(t_,x_,y_) in zip(axs.ravel(),LE):
    h_,s_=hist(x_,y_); h_=h_[h_.n>=10]; print(t_,round(s_,1),len(h_)); a.plot(h_.t,h_.w2,'o-',color='#C2410C',ms=5,lw=1); a.invert_yaxis(); a.margins(.06,.12); a.set_title(f'{t_}\n{x_:.4f} {y_:.4f}',fontsize=11); a.grid(axis='y',color='#E3E6EA',lw=.7); a.set_xticks([2014,2017,2020,2023])
    RH+=[(f'{x_:.4f} {y_:.4f}',round(u.t,3),round(u.w1,3),round(u.w2,3),int(u.n)) for u in h_.itertuples()]
axs[0,0].set_ylabel('4.6 µm magnitude'); axs[1,0].set_ylabel('4.6 µm magnitude'); axs[1,1].set_xlabel('Year (up is brighter)')
# Shows: runners-up.png: Six other sources that brightened in the Magellanic Clouds: small line plots, year 2014 to 2024 across, 4.6 micrometre magnitude up. Two of them were still climbing in 2024.
# Methods: runners-up.png
# 1. Each point is the middle value of all NEOWISE readings in one half-year; half-years with under 10 readings are left out.
fig.savefig('out/runners-up.png',dpi=180); check_figure(fig,'out/runners-up.png',final_width_in=11,min_pt=8,pictures=False); plt.close(fig)
pd.DataFrame(RH,columns='source year w1 w2 readings'.split()).to_csv('runners_up_histories.csv',index=False)
allp_=allp; import healpy as hp
fig,axs=plt.subplots(1,2,figsize=(11,5.4),layout='constrained',width_ratios=[1.5,1])
lon,lat=hp.pix2ang(32,np.array(allp_),nest=True,lonlat=True); GG=1200 if False else 0
for a,(c0,d0,t_,sm_) in zip(axs,((80,-69,'Large Magellanic Cloud',1),(14.5,-72.8,'Small Magellanic Cloud',0))):
    X=lambda r_,d_:((r_-c0+180)%360-180)*np.cos(np.radians(d0)); Y=lambda d_:d_
    k=C[(abs(X(C.ra,0))<8)&(abs(C.dec-d0)<7)]; k=k.sample(min(len(k),20000),random_state=1); a.scatter(X(k.ra,0),k.dec,s=1,color='#C9D3DD',lw=0,rasterized=True)
    for p_ in allp_:
        bl,bt=hp.vec2ang(hp.boundaries(32,p_,step=6,nest=True).T,lonlat=True) if False else (None,None)
        v_=hp.boundaries(32,p_,step=6,nest=True); bl=np.degrees(np.arctan2(v_[1],v_[0]))%360; bt=np.degrees(np.arcsin(v_[2]))
        if abs(X(bl.mean(),0))<9 and abs(bt.mean()-d0)<8: a.plot(np.r_[X(bl,0),X(bl[0],0)],np.r_[bt,bt[0]],color='#5B6673',lw=.7)
    q_=s2; a.scatter(X(q_.ra,0),q_.dec,s=26,fc='#0B6FA4',ec='white',lw=.5,zorder=3)
    if sm_: a.plot(X(84.265,0),-68.2215,'*',ms=20,color='#C2410C',mec='white',zorder=4)
    a.set_title(t_); a.set_aspect('equal'); w_=6.6 if sm_ else 4.4; a.set_xlim(w_,-w_); a.set_ylim(d0-w_*.95,d0+w_*.95); a.set_xlabel('Degrees east of the centre'); a.set_ylabel('Declination (degrees)')
fig.legend(handles=[Line2D([],[],color='#5B6673',lw=1,label='patch searched'),Line2D([],[],marker='o',ls='none',color='#0B6FA4',ms=6,label='85 brightenings followed'),Line2D([],[],marker='*',ls='none',color='#C2410C',ms=14,label='the pick')],loc='outside lower center',ncols=3)
# Shows: search-map.png: Two sky maps, the Large and the Small Magellanic Cloud, with the 37 searched patches outlined, 85 followed brightenings as dots, and the pick as a star in the Large Cloud's north-east.
# Methods: search-map.png
# 1. Outlines are the 37 sky patches read from the public NEOWISE lists.
# 2. Pale dots are a random sample of all infrared sources the search flagged first.
fig.savefig('out/search-map.png',dpi=170); check_figure(fig,'out/search-map.png',final_width_in=11,min_pt=8,pictures=False); plt.close(fig)
cv=Image.new('RGB',(1000,1900),'white'); yy=0
for f in ('out/spectrum.png','out/runners-up.png','out/search-map.png'): i=Image.open(f).convert('RGB'); i.thumbnail((1000,640)); cv.paste(i,(0,yy)); yy+=i.height
cv.crop((0,0,1000,yy)).save(SP+'/../sheet.png')

# ── cell 40 · run_kgcamhafkcjepd44a03t69bxnz · succeeded ────────────────────────────────────────────
L=[l.split() for l in open('mc.log') if len(l.split())>=5]; print(len(L),sum(int(l[1]) for l in L)); NST=sum(int(l[1]) for l in L); mcp=pd.DataFrame(L).iloc[:,:3]
from PIL import ImageDraw,ImageFont; from scipy.ndimage import gaussian_filter
FD=os.path.join(matplotlib.get_data_path(),'fonts/ttf/'); FN=lambda s,b=False:ImageFont.truetype(FD+('DejaVuSans-Bold.ttf' if b else 'DejaVuSans.ttf'),s)
fig,axs=plt.subplots(1,2,figsize=(11,5.6),layout='constrained',width_ratios=[1.45,1])
for a,(c0,d0,t_,big) in zip(axs,((80,-69,'Large Magellanic Cloud: 29 patches',1),(14.5,-72.8,'Small Magellanic Cloud: 8 patches',0))):
    X=lambda r_:((r_-c0+180)%360-180)*np.cos(np.radians(d0)); xs=[];ys=[]
    for p_ in allp:
        v_=hp.boundaries(32,p_,step=6,nest=True); bl=np.degrees(np.arctan2(v_[1],v_[0]))%360; bt=np.degrees(np.arcsin(v_[2]))
        if abs(X(bl.mean()))<9 and abs(bt.mean()-d0)<8 and (big==(bl.mean()>40 and bl.mean()<200)): a.fill(X(bl),bt,fc='#EAF0F5',ec='#5B6673',lw=.7); xs+=list(X(bl)); ys+=list(bt)
    q_=s2[abs(X(s2.ra))<9]; a.scatter(X(q_.ra),q_.dec,s=26,fc='#0B6FA4',ec='white',lw=.5,zorder=3)
    if big: a.plot(X(84.265),-68.2215,'*',ms=20,color='#C2410C',mec='white',zorder=4)
    a.set_title(t_); a.set_aspect('equal'); a.set_xlim(max(xs)+.3,min(xs)-.3); a.set_ylim(min(ys)-.3,max(ys)+.3); a.set_xlabel('Degrees east of the centre'); a.set_ylabel('Declination (degrees)')
fig.legend(handles=[Line2D([],[],marker='s',ls='none',mfc='#EAF0F5',mec='#5B6673',ms=10,label='patch searched'),Line2D([],[],marker='o',ls='none',color='#0B6FA4',ms=6,label='85 brightenings followed'),Line2D([],[],marker='*',ls='none',color='#C2410C',ms=14,label='the pick')],loc='outside lower center',ncols=3)
# Shows: search-map.png: Two sky maps, the Large and the Small Magellanic Cloud, with the 37 searched patches outlined, 85 followed brightenings as dots, and the pick as a star in the Large Cloud.
# Methods: search-map.png
# 1. Outlines are the 37 sky patches read from the public NEOWISE lists.
# 2. Dots are the 85 sources that passed the brightness cuts and were followed for ten years.
fig.savefig('out/search-map.png',dpi=170); check_figure(fig,'out/search-map.png',final_width_in=11,min_pt=8,pictures=False); plt.close(fig)
fig,ax=plt.subplots(1,3,figsize=(12,4.5),layout='constrained')
for a_,p_,t_,rr in ((ax[0],'im_dss.jpg','Visible light, 24 arcminutes wide',30),(ax[1],'im_wise.jpg','Infrared (WISE, 2010), same area',30),(ax[2],'im_spit.jpg','Close up (Spitzer, 2005), 3.6 arcminutes wide',45)): a_.imshow(Image.open(p_)); a_.add_patch(plt.Circle((499.5,499.5),rr,fill=False,ec='#5CE1FF',lw=2)); a_.set_title(t_); a_.axis('off')
# Shows: sky-photo.jpg: Three real sky pictures around the pick, circled: visible light from old photographs, WISE infrared from 2010, and a Spitzer infrared close-up from 2005. All were taken before the brightening.
# Methods: sky-photo.jpg
# 1. The pictures are from the Digitized Sky Survey, WISE and Spitzer, all through CDS sky maps.
fig.savefig('out/sky-photo.jpg',dpi=170); check_figure(fig,'out/sky-photo.jpg',final_width_in=12,min_pt=8,pictures=False); plt.close(fig)
g_=np.random.default_rng(1515); H_,W_=700,1100; yy_,xx_=np.mgrid[:H_,:W_]; dx=(xx_-560)/H_; dy=(yy_-360)/H_; ca,sa=np.cos(.32),np.sin(.32); u_=dx*ca+dy*sa; v_=-dx*sa+dy*ca; rr=np.hypot(dx,dy)
def cloud(s):
    o_=np.zeros((H_,W_)); a_=1.
    for k in s: z_=gaussian_filter(g_.standard_normal((H_//4,W_//4)),k/4,mode='wrap'); o_+=a_*np.asarray(Image.fromarray(((z_-z_.min())/np.ptp(z_)*255).astype('u1')).resize((W_,H_),Image.BICUBIC))/255.; a_*=.55
    return (o_-o_.min())/np.ptp(o_)
n1,n2=cloud((60,28,12)),cloud((110,50,20,8)); I_=np.zeros((H_,W_,3))+np.array([.012,.012,.03])
sf=np.zeros((H_,W_)); sf[g_.integers(0,H_,700),g_.integers(0,W_,700)]=g_.pareto(1.6,700)+.5; I_+=np.clip(gaussian_filter(sf,.9)*4,0,1.2)[...,None]*np.array([.85,.9,1])
I_*=(1-.85*np.clip((n2-.3)*2,0,1))[...,None]
neb=np.exp(-(rr/.55)**2)*(.3+n1); I_+=neb[...,None]*np.array([.42,.16,.08])*.8
e_=np.hypot(u_/1,v_/.24); disc=np.exp(-((e_-.0)/.2)**2)*(e_>.03); I_+=disc[...,None]*np.array([1.4,.62,.2])*(.6+.6*n1)[...,None]
lane=np.exp(-((v_+.012)/.016)**2)*np.exp(-(u_/.24)**4); I_*=(1-.8*lane)[...,None]
jet=np.exp(-(u_/(.012+.1*abs(v_)))**2)*np.exp(-abs(v_)/.2)*(abs(v_)>.02); I_+=jet[...,None]*np.array([.75,.8,1.])*.55*(.5+n1)[...,None]
I_+=(np.exp(-(rr/.022)**2)*3+.03/(rr+.03)*np.exp(-rr*4))[...,None]*np.array([1,.86,.62])
im=Image.fromarray((255*np.clip(1-np.exp(-1.5*I_),0,1)**.8).astype('u1')); ImageDraw.Draw(im).text((22,H_-40),'Imagined drawing, not a photo or data',font=FN(20),fill='#E6D8CC')
# Shows: imagined-baby-star.jpg: An imagined drawing: a bright young star in a glowing, dusty disc with two faint jets, inside a dark cloud. It holds no data.
# Methods: imagined-baby-star.jpg
# 1. Painted by code from simple shapes and random clouds; it is labelled as imagined.
im.save('out/imagined-baby-star.jpg',quality=90)
def ptile(p,px):
    q=np.nan_to_num(np.arcsinh((p-np.nanmedian(p))/vm*12)/np.arcsinh(12))[25:66,25:66]; q=Image.fromarray((np.clip(q,0,1)[::-1]*255).astype('u1')).resize((px,px),Image.BICUBIC).convert('RGB'); dd=ImageDraw.Draw(q); r_=px*.15; dd.ellipse((px/2-r_,px/2-r_,px/2+r_,px/2+r_),outline='#5CE1FF',width=max(3,px//90)); return q
sc=Image.new('RGB',(1200,630),'#0D1220'); dd=ImageDraw.Draw(sc)
for x_,k in ((56,'2010'),(376,'2017')): sc.paste(ptile(P[k],300),(x_,208)); dd.text((x_+12,216),k,font=FN(24,True),fill='white')
dd.text((56,46),'A baby star flared up',font=FN(46,True),fill='white'); dd.text((56,108),'in another galaxy',font=FN(46,True),fill='white')
for y_,t_,z_,c_ in ((212,'Probably a young star',28,'white'),(250,'gulping down gas',28,'white'),(312,'17 times brighter by 2017',24,'#BFD4EA'),(348,'Still about 3 times brighter in 2026',22,'#BFD4EA'),(384,'Wrapped in dust and ice',24,'#BFD4EA'),(420,'Large Magellanic Cloud',24,'#BFD4EA'),(474,'Unconfirmed signal',26,'#FFC857')): dd.text((716,y_),t_,font=FN(z_,z_>25),fill=c_)
dd.text((56,524),'Real infrared photos, 80 arcseconds wide. Data: NASA WISE',font=FN(19),fill='#8FA3BC'); dd.text((1150,580),'Star Hunter · starhunter.fun',font=FN(18),fill='#8FA3BC',anchor='ra')
# Shows: share-card.png: Share card: one spot in 2010 and in 2017, circled, with the words that a baby star flared up in another galaxy, 17 times brighter by 2017, unconfirmed.
# Methods: share-card.png
# 1. Two public WISE pictures at 4.6 micrometres, shown on one brightness scale.
sc.save('out/share-card.png')
sm=Image.new('RGB',(1400,900),'#F6F4EF'); dd=ImageDraw.Draw(sm); dd.text((50,36),'Erupting star hunt 15: what came out',font=FN(42,True),fill='#1B2433'); dd.text((50,94),'Seed 727392178, plus a bonus search of the two Magellanic Clouds',font=FN(21),fill='#4B5768')
for i_,(a_,c_) in enumerate([('356,247','stars compared in the 12 patches'),('28','of them brightened since 2014'),(f'{NST/1e6:.1f} million','bonus: stars in the Magellanic Clouds'),('85','brightenings there followed for ten years'),('1','pick, with two runners-up')]):
    y_=140+i_*70; dd.rounded_rectangle((60,y_,60+175,y_+56),12,fill='#0B6E99' if i_<4 else '#B0431A'); dd.text((147,y_+28),a_,font=FN(23,True),fill='white',anchor='mm'); dd.text((255,y_+28),c_,font=FN(24),fill='#1B2433',anchor='lm')
for x_,k in ((830,'2010'),(1100,'2017')): sm.paste(ptile(P[k],250),(x_,165)); dd.text((x_+8,170),k,font=FN(22,True),fill='white')
dd.text((830,428),'The pick, seen by WISE at 4.6 µm',font=FN(20),fill='#4B5768'); dd.text((50,520),'The pick: SSTISAGEMA J053703.58-681317.4',font=FN(28,True),fill='#1B2433')
for i_,t_ in enumerate(['• Rise: slow from 2014, then a jump in 2016-17 to about 17 times its 2005 brightness.','• Now: still about 3 times brighter in 2026. Three telescopes saw the peak.','• Colour: water ice and frozen carbon dioxide dim its light, as around a very young star.','• Known? Listed as a young star, but we found no report of the outburst.','• Not proven: a sharp spectrum is needed. A merger of two stars is less likely.']): dd.text((60,572+i_*44),t_,font=FN(23),fill='#1B2433')
dd.text((50,828),'Unconfirmed signal: probably a growing baby star',font=FN(24,True),fill='#B0431A'); dd.text((1350,834),'Star Hunter · starhunter.fun',font=FN(18),fill='#4B5768',anchor='ra')
# Shows: summary-card.png: Summary card: 356,247 stars compared, 28 brightened, a bonus search of the Magellanic Clouds, 85 followed, one pick. Two photos of the pick and five short facts. It is labelled an unconfirmed signal.
# Methods: summary-card.png
# 1. Counts come from the hunt's own tables.
sm.save('out/summary-card.png')
cv=Image.new('RGB',(1500,1500),'white')
for i,f in enumerate(['search-map.png','sky-photo.jpg','imagined-baby-star.jpg','share-card.png','summary-card.png']): z_=Image.open('out/'+f).convert('RGB'); z_.thumbnail((745,495)); cv.paste(z_,((i%2)*750,(i//2)*500))
cv.save(SP+'/../sheet.png')

# ── cell 41 · run_h3mm3e2gf3w19f07eyg9fn75fr · succeeded ────────────────────────────────────────────
dd=ImageDraw.Draw(sc); dd.rectangle((40,30,1190,180),fill='#0D1220'); dd.text((56,46),'A baby star seems to have flared up',font=FN(44,True),fill='white'); dd.text((56,108),'in another galaxy',font=FN(44,True),fill='white')
# Shows: share-card.png: Share card: one spot in 2010 and in 2017, circled, with the words that a baby star seems to have flared up in another galaxy, 17 times brighter by 2017, unconfirmed.
# Changed: the headline now says "seems to have"
# Methods: share-card.png
# 1. Two public WISE pictures at 4.6 micrometres, shown on one brightness scale.
sc.save('out/share-card.png')
os.makedirs('tab',exist_ok=True); import shutil
cp=[(326.999,52.172,17705,41,0,3518),(96.622,14.639,7335,15,0,5962),(187.761,-61.883,69103,704,8,10755),(67.682,50.547,8186,35,1,481),(101.599,-1.257,8749,19,1,5519),(146.449,-52.341,28185,40,2,9431),(298.43,25.345,51965,154,3,3600),(286.692,5.38,65603,507,2,7648),(337.354,55.921,16989,56,0,3564),(343.366,58.684,18500,348,5,3576),(298.173,27.995,53575,126,1,3603),(106.216,-10.923,10352,299,5,5411)]
cp=pd.DataFrame(cp,columns='ra dec stars red brightened patch'.split()); print(cp.stars.sum(),cp.brightened.sum(),len(card)); cp.to_csv('tab/card_patches.csv',index=False)
card.drop(columns=['hist']).round(4).to_csv('tab/card_28_brightened.csv',index=False)
lon,lat=hp.pix2ang(32,np.array(allp),nest=True,lonlat=True); ns={int(l[0]):int(l[1]) for l in L}
mp=pd.DataFrame(dict(patch=allp,ra=lon.round(4),dec=lat.round(4),stars=[ns.get(int(p)) for p in allp],cloud=['LMC' if 40<x<200 else 'SMC' for x in lon])); mp.to_csv('tab/magellanic_patches.csv',index=False); print(mp.stars.isna().sum(),mp.groupby('cloud').stars.agg(['size','sum']))
s2.round(4).to_csv('tab/magellanic_85_followed.csv',index=False)
H.round(4).to_csv('tab/pick_history.csv',index=False); shutil.copy('A84_spherex_spectrum.csv','tab/pick_spectrum.csv'); shutil.copy('A84_neighbours.csv','tab/neighbour_control.csv'); shutil.copy('runners_up_histories.csv','tab/runners_up_histories.csv')
d[['lam','mjd','star']+bk+fk].round(5).to_csv('tab/pick_spherex_readings.csv',index=False); N.drop(columns=['dx','dy']).round(4).to_csv('tab/pick_neowise_visits.csv',index=False)
rows=['object,ra,dec,result,reason,radius_deg,stars,w2_old,w2_2024']
f4=lambda v: '' if v is None or (isinstance(v,float) and not np.isfinite(v)) else f'{v:.3f}'
for u in cp.itertuples(): rows.append(f'NEOWISE patch {u.patch},{u.ra},{u.dec},scored,card patch: {u.brightened} brightened,0.9,{u.stars},,')
for u in mp.itertuples(): rows.append(f'NEOWISE patch {u.patch},{u.ra},{u.dec},scored,Magellanic bonus patch,0.9,{u.stars},,')
for u in card.itertuples(): rows.append(f'WISE {u.ra:.5f} {u.dec:.5f},{u.ra:.5f},{u.dec:.5f},scored,brightened in card patch: {u.label},,,{f4(u.old2)},{f4(u.new if not isinstance(u.new,(tuple,list)) else np.nan)}')
LEAD=[(72.40865,-68.36467),(12.1254,-73.52896),(77.8806,-67.9308),(83.0539,-70.0469),(82.8762,-68.0732),(85.6518,-69.5471),(86.2066,-70.1405),(80.2155,-67.0954),(78.7771,-74.1199),(85.6857,-67.4314),(76.1002,-70.4930)]
for u in s2.itertuples():
    k=min(np.hypot((u.ra-a)*np.cos(np.radians(u.dec)),u.dec-b)*3600 for a,b in LEAD); p=np.hypot((u.ra-84.264954)*.371,u.dec+68.221521)*3600
    rows.append(f'WISE {u.ra:.5f} {u.dec:.5f},{u.ra:.5f},{u.dec:.5f},{"kept" if min(k,p)<4 else "scored"},{"the pick" if p<4 else "lead: brightened" if k<4 else "brightened in the Magellanic Clouds"},,,,{f4(u.w2)}')
open('tab/checked.csv','w').write('\n'.join(rows)+'\n'); print(len(rows)-1,sum('kept' in r_ for r_ in rows)); print(s2.columns.tolist()); print(card.head(2).to_string())
xs=pd.read_csv('tab/checked.csv'); print(xs.result.value_counts())

