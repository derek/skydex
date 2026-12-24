#!/usr/bin/env python3
# Claude Science — the python cells of one conversation, exported 2026-12-24 18:28 UTC
# assembled by Claude Science from its record of each cell (the cell's code as read back after it ran) — the code that RAN, nothing re-derived but for ACCOUNT-ID-REMOVED, which stands for an account's folder in a path, and for a cell marked kept, which stands indented inside try/except and ends with the statement that failed; run it top to bottom in one interpreter

# ── cell 1 · run_884507d0r6expn7rbdp0py61ve · succeeded ─────────────────────────────────────────────
import os,sys
print(os.getcwd(), sys.version, os.environ.get('CS_WORKDIR'))
import importlib
for m in ['healpy','astropy','pyarrow','scipy','requests','photutils','psutil']:
    try: importlib.import_module(m); print(m,'ok')
    except Exception as e: print(m,e)
print(os.path.exists('../erupt-hunt-15'), os.cpu_count())
import urllib.request
try: print(urllib.request.urlopen('https://nasa-irsa-wise.s3.us-west-2.amazonaws.com/?list-type=2&max-keys=1',timeout=20).status)
except Exception as e: print('net',e)

# ── cell 2 · run_9tztt8g4h64s9wy7dw9ja5fvj5 · succeeded ─────────────────────────────────────────────
import os,sys,shutil,subprocess,requests,re,time
W=os.environ['CS_WORKDIR']+'/.cache/e16'; os.makedirs(W+'/pk',exist_ok=True); os.makedirs(W+'/gl',exist_ok=True); os.makedirs(W+'/aw',exist_ok=True); os.chdir(W)
P='../'
for s in ['erupt-hunt-15/code/erupt.py','erupt-hunt-15/code/hunt3.py','erupt-hunt-15/code/s3cut.py','erupt-hunt-15/code/sp15.py','erupt-hunt-15/code/sphx_get.py','erupt-hunt-15/code/spxs3.py','erupt-hunt-15/code/cats16.py','erupt-hunt-15/code/conelib.py','vanish-hunt-23/code/h.py']:
    shutil.copy(P+s,os.path.basename(s))
c=open(P+'erupt-hunt-15/code/cardrun.py').read().replace('WORKDIR/.cache/e15',W).replace('727392178','112549182'); open('cardrun.py','w').write(c)
g=open(P+'vanish-hunt-23/code/dl23.py').read().replace('mag4_5<11.5','mag4_5<12.1').replace(".cache/gl",W+'/gl').replace('ThreadPoolExecutor(7)','ThreadPoolExecutor(6)'); open('dl16.py','w').write(g)
card=subprocess.Popen([sys.executable,'cardrun.py'],stdout=open('card.log','w'),stderr=subprocess.STDOUT)
dl=subprocess.Popen([sys.executable,'dl16.py'],stdout=open('dl.log','w'),stderr=subprocess.STDOUT)
for f in ['hunt3.py','sp15.py','sphx_get.py','s3cut.py','spxs3.py','cats16.py','conelib.py']: print('=====',f); print(open(f).read())
B='https://nasa-irsa-wise.s3.us-west-2.amazonaws.com/'
def ls(p):
    x=requests.get(B,params={'list-type':2,'prefix':p,'delimiter':'/','max-keys':50},timeout=30).text
    return re.findall('<Prefix>([^<]*)</Prefix>',x)[1:]+re.findall('<Key>([^<]*)</Key>',x)
print(ls('wise/allwise/')); print(ls('wise/allwise/catalogs/')); print(ls('wise/allwise/catalogs/p3as_psd/')); print(ls('wise/allwise/catalogs/p3as_psd/healpix_k5/'))

# ── cell 3 · run_5edn86sp658jqmwjf4cjreq9q8 · succeeded ─────────────────────────────────────────────
code='''
import sys,os,pickle,time; sys.path.insert(0,os.getcwd()); import erupt,pandas as pd,pyarrow.parquet as pq
from concurrent.futures import ProcessPoolExecutor
S="https://nasa-irsa-wise.s3.us-west-2.amazonaws.com/wise/allwise/catalogs/p3as_psd/healpix_k5/wise-allwise.parquet/"
C=["designation","ra","dec","w1mpro","w2mpro","w3mpro","w4mpro","w1sigmpro","w2sigmpro","w2rchi2","cc_flags","ph_qual","ext_flg","nb"]
def f(p):
    o=f"aw/{p}.pkl"
    if os.path.exists(o): return p,0,None
    er=None
    for k in range(4):
        for tail in ("part0.snappy.parquet",):
            try:
                d=pq.ParquetFile(erupt.Web(S+f"healpix_k0={p>>10}/healpix_k5={p}/{tail}")).read(columns=C,use_threads=False).to_pandas()
                d=d[d.w2mpro<11.3]; d.to_pickle(o); return p,len(d),None
            except Exception as e: er=repr(e)[:200]; time.sleep(2)
    return p,0,er
if __name__=="__main__":
    L=sorted(set(pd.read_csv("../vanish-hunt-23/tables/spitzer_patches_searched.csv").patch)); t=time.time(); n=0; bad=[]
    with ProcessPoolExecutor(4) as ex:
        for i,(p,k,e) in enumerate(ex.map(f,L)):
            n+=k
            if e: bad.append((p,e)); 
            if i%20==0: print(i,n,round(time.time()-t),bad[-1:],flush=True)
    print("DONE",n,bad,flush=True)
'''
open('aw16.py','w').write(code)
aw=subprocess.Popen([sys.executable,'aw16.py'],stdout=open('aw.log','w'),stderr=subprocess.STDOUT)
time.sleep(75)
for l in ['card.log','dl.log','aw.log']: print('##',l); print(open(l).read()[-900:])

# ── cell 4 · run_7ev0apbe3paz70pc48nzeyzkd3 · cancelled — left out: it did not succeed, so a re-run skips it ──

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
__variables__(keep=3, names="W c card f", back=0)

# ── cell 5 · run_k6a3cgy0b1bcqx36wch4tyh26k · succeeded ─────────────────────────────────────────────
import os,sys,pickle,glob; W='.'; os.chdir(W); sys.path.insert(0,W); os.makedirs('hi',exist_ok=True)
import pandas as pd,erupt; from conelib import cone,ThreadPoolExecutor
C=pd.concat([pickle.load(open(f,'rb'))[1][2] for f in glob.glob('pk/card_*')],ignore_index=True)
with ThreadPoolExecutor(4) as ex: H=list(ex.map(lambda x:cone(round(x.ra,6),round(x.dec,6)),C.itertuples()))
L=[]
for d in H:
    if d is None: L.append(('couldnt',[])); continue
    h=erupt.half_years(d[['mjd','w1mpro','w2mpro']].dropna().values); L.append((erupt.label(h),h))
C['label']=[a for a,_ in L]; C['hist']=[b for _,b in L]; C.to_pickle('card.pkl')
print(C[['ra','dec','w1','w2','old1','old2','rise','red_neighbours','patch','label']].round(4).to_string())
n,r,c=erupt.patch(301.2751,36.4871); print('practice',n,r); print(c[['ra','dec','w1','old1','rise']].round(3)); print([(a[0],a[1]) for a in erupt.history(301.2751,36.4871)])

# ── Back in the earlier Python, with its variables as cell 3 left them. This file is missing a cell that ran in this Python session. If you re-run the file, the cells below may give different results ──
__variables__(keep=0, names="B P ThreadPoolExecutor W aw c card code dl e ex f g h importlib l ls m os re requests s shutil subprocess sys time urllib", back=3)

# ── cell 6 · run_ygq5pwkz6wnk9fgpmw4psw71aq · succeeded ─────────────────────────────────────────────
import os,sys,subprocess,time,pandas as pd,numpy as np; os.chdir('.')
q=subprocess.run([sys.executable,'cmp16.py'],capture_output=True,text=True); print(q.stdout[-900:],q.stderr[-1500:])
for l in ['dl.log','aw.log']: print(open(l).read()[-250:])
print(card.poll(),dl.poll(),aw.poll())

# ── cell 7 · run_82j5aasnkzy253mwhta1yktz05 · succeeded ─────────────────────────────────────────────
aw=subprocess.Popen([sys.executable,'aw16.py'],stdout=open('aw2.log','w'),stderr=subprocess.STDOUT,start_new_session=True)
C=pd.read_pickle('flags.pkl'); N=pd.read_csv('patch_counts.csv')
f=C.groupby('patch').size(); N['fl']=N.patch.map(f).fillna(0); N['fr']=N.fl/N.compared.clip(1)
print(N[N.compared>500].fr.describe()); print(N[N.compared>500].sort_values('fr').iloc[::12].to_string())
M=C[C.sp45.notna()]; print(len(M), M.w2rchi2.describe(), M.ph_qual.str[1].value_counts(), M.ext_flg.value_counts())
print(C[C.sp45.isna()][['ra','dec','w1mpro','w2mpro','w2rchi2','ph_qual','nb','patch']].sample(12,random_state=1))

# ── cell 8 · run_dgydsbrs9swrtdz5wtagew3aqs · failed — left out: it did not succeed, so a re-run skips it ──

# ── cell 9 · run_s2gjs0ycfsybcy2zvmvd2bs3c2 · succeeded ─────────────────────────────────────────────
def tap(q,t=290,n=8,up=None):
    for k in range(n):
        try:
            p=dict(QUERY=q,FORMAT='csv')
            if up is None: x=requests.get('https://irsa.ipac.caltech.edu/TAP/sync',params=p,timeout=t)
            else: x=requests.post('https://irsa.ipac.caltech.edu/TAP/sync',data=dict(p,UPLOAD='mine,param:t'),files={'t':('t.vot',up)},timeout=t)
            if x.status_code==200 and not x.text.lstrip().startswith('<'): return pd.read_csv(io.StringIO(x.text))
            er=re.sub(r'<[^>]+>',' ',x.text)[:300]
        except requests.RequestException as e: er=repr(e)[:100]
        time.sleep(2+k)
    raise RuntimeError(er)
K=C[(C.w1mpro-C.w2mpro>.4)&(C.w2rchi2<8)]; print(len(K),(K.sp45.isna()).sum(), [(t,int((K.rise45>=t).sum())) for t in (1,1.3,1.6,2)])
K2=K[(K.w1mpro-K.w2mpro>.6)&(K.w2rchi2<5)]; print(len(K2),K2.sp45.isna().sum())
for l in ['dl.log','aw2.log']: print(open(l).read()[-300:])
T=tap("select table_name from TAP_SCHEMA.tables where table_name like '%glimpse%' or table_name like '%velcar%' or table_name like '%cygx%'"); print(T.table_name.tolist())

# ── cell 10 · run_tzhfzv1024tmn7nhjs1x6f5kyw · succeeded ────────────────────────────────────────────
dl=subprocess.Popen([sys.executable,'dl16.py'],stdout=open('dl2.log','w'),stderr=subprocess.STDOUT,start_new_session=True)
time.sleep(15)
def vot(df):
    rows=''.join(f'<TR><TD>{i}</TD><TD>{a:.6f}</TD><TD>{b:.6f}</TD></TR>' for i,a,b in zip(df.index,df.ra,df.dec))
    return '<?xml version="1.0"?><VOTABLE version="1.3" xmlns="http://www.ivoa.net/xml/VOTable/v1.3"><RESOURCE><TABLE name="t"><FIELD name="id" datatype="int"/><FIELD name="ra" datatype="double" unit="deg"/><FIELD name="dec" datatype="double" unit="deg"/><DATA><TABLEDATA>'+rows+'</TABLEDATA></DATA></TABLE></RESOURCE></VOTABLE>'
def arc(df,t,rad=7/3600):
    return tap(f"select m.id,g.ra,g.dec,g.mag_ks,g.mag3_6,g.mag4_5,g.mag5_8,g.mag8_0 from TAP_UPLOAD.mine m, {t} g where contains(point('ICRS',g.ra,g.dec),circle('ICRS',m.ra,m.dec,{rad}))=1",up=vot(df),n=4)
t=time.time(); x=arc(K2[(K2.ra>264.5)&(K2.ra<270)].head(100),'glimpse2_v2arc'); print(len(x),time.time()-t); print(x.head(20).to_string())

# ── cell 11 · run_7bc1ax4e1mn02t7rhd6zzsb95d · succeeded ────────────────────────────────────────────
time.sleep(20); print(open('dl2.log').read()[-300:])
q=subprocess.run([sys.executable,'cmp16.py'],capture_output=True,text=True); print(q.stdout[-900:],q.stderr[-1500:])
C=pd.read_pickle('flags.pkl').reset_index(drop=True); K=C[(C.w1mpro-C.w2mpro>.5)&(C.w2rchi2<6)&(C.rise45>=.95)&(C.ph_qual.str[1]=='A')].copy()
from astropy.coordinates import SkyCoord
g=SkyCoord(K.ra.values,K.dec.values,unit='deg').galactic; K['l']=g.l.deg; K['b']=g.b.deg
def tabs(l,b):
    T=[]
    if 9.5<l<66 or 294<l<351: T.append('glimpse_s07_ar')
    if l<10.5 or l>349.5: T.append('glimpse2_v2arc')
    if 254<l<296: T.append('velcara')
    if 74<l<85: T.append('glimpsecygxa')
    if 100<l<112: T.append('glimpsesmoga')
    if (l<32 or l>327) and abs(b)>.9: T.append('glimpse3d_v2arc')
    return T
K['tabs']=[tabs(a,b) for a,b in zip(K.l,K.b)]; print(len(K),K.sp45.isna().sum(),pd.Series([x for y in K.tabs for x in y]).value_counts().to_dict())
from concurrent.futures import ThreadPoolExecutor
J=[]
for t in set(x for y in K.tabs for x in y):
    k=K[[t in y for y in K.tabs]].sort_values('l'); J+=[(t,k.iloc[i:i+250]) for i in range(0,len(k),250)]
AR={}
def go(j):
    i,(t,k)=j
    try: AR[i]=arc(k,t); return i,len(k),len(AR[i])
    except Exception as e: return i,t,len(k),repr(e)[:150]
t0=time.time()
with ThreadPoolExecutor(5) as ex:
    for r in ex.map(go,enumerate(J)): print(r,round(time.time()-t0),flush=True)
pickle_=pd.to_pickle((K,J,AR),'arc.pkl')

# ── cell 12 · run_q16f7h9jzr2m4fj9a59h9va9q3 · succeeded ────────────────────────────────────────────
AA=pd.concat([AR[i].assign(tab=J[i][0]) for i in AR],ignore_index=True); print('failed batches',[ (J[i][0],len(J[i][1])) for i in range(len(J)) if i not in AR])
for c in ['mag_ks','mag3_6','mag4_5','mag5_8','mag8_0']: AA[c]=AA[c].where((AA[c]>0)&(AA[c]<30))
fl=lambda s:np.nansum(10**(-.4*s.values.astype(float)))
S=AA.groupby(['id','tab']).agg(f4=('mag4_5',fl),f3=('mag3_6',fl),n=('ra','size'),m4=('mag4_5','min'),m3=('mag3_6','min'),m8=('mag8_0','min')).reset_index()
S=S.sort_values('f4').groupby('id').last()   # brightest Spitzer epoch decides
K['a45']=-2.5*np.log10(S.f4.reindex(K.index).where(lambda v:v>0)); K['a36']=-2.5*np.log10(S.f3.reindex(K.index).where(lambda v:v>0)); K['m45']=S.m4.reindex(K.index);K['m36']=S.m3.reindex(K.index); K['m80']=S.m8.reindex(K.index); K['na']=S.n.reindex(K.index)
K['r45']=K.a45.fillna(13.5)-K.w2mpro; K['r36']=K.a36-K.w1mpro
print(len(K),'archive none',K.na.isna().sum(),'no45',K.a45.isna().sum())
Q=K[(K.r45>=.9)&((K.r36>=.7)|K.a36.isna())]; print(len(Q),[(t,int((Q.r45>=t).sum())) for t in(1,1.2,1.5,2)], 'a45 known',Q.a45.notna().sum())
# known Scholz et al. 2013 stars as a control
for n,a,b in [('2M1644-4604',251.0,-46.07),('2M1511-5902',227.75,-59.03)]:
    m=C[(abs(C.ra-a)<.25)&(abs(C.dec-b)<.06)&(C.w2rchi2<10)&(C.w1mpro-C.w2mpro>.3)]; print(n,m[['designation','w1mpro','w2mpro','sp45','sp36','rise45']].to_string())
print(Q.sort_values('r45',ascending=False)[['ra','dec','l','b','w1mpro','w2mpro','a36','a45','m80','r36','r45','w2rchi2','nb','na']].round(3).head(60).to_string())

# ── cell 13 · run_mwcssa8cpq5b9srztn2tff5gr7 · failed — left out: it did not succeed, so a re-run skips it ──

# ── cell 14 · run_f1ffkmkf140s9z3e0pbk95rshp · failed — left out: it did not succeed, so a re-run skips it ──

# ── cell 15 · run_4wyq13y3b853aw6n608911vcns · cancelled — left out: it did not succeed, so a re-run skips it ──

# ── Python restarted. Earlier variables are gone ──
__variables__(keep=0, names="AA B C H J K L P Q S T W a arc aw b c card code cone d e ex f fl g h k l ls m n q r s t t0 x", back=0)

# ── cell 16 · run_szgkvg301tejqzs1wjpvjk0bvy · failed — kept as far as the statement that failed in the chat, since later cells may use what it set before that; a re-run prints its error and goes on ──
try:
    def hy(d):
        d=d[(d.qual_frame>0)&~d.cc_flags.astype(str).str[1].isin(list('DPHO'))].dropna(subset=['w2mpro']).copy(); d['yr']=2000+(d.mjd-51544.5)/365.25; d['ep']=np.floor((d.mjd-56650)/182.6)
        g=d.groupby('ep').agg(yr=('yr','median'),w1=('w1mpro','median'),w2=('w2mpro','median'),n=('ra','size'),ra=('ra','median'),dec=('dec','median'),chi=('w2rchi2','median')); return g[g.n>=4]
    def summ_(ids):
        R=[]
        for i in ids:
            x=K.loc[i]; h=hy(HH[i])
            if len(h)<6: R.append((i,x.ra,x.dec)+(np.nan,)*12); continue
            off=np.hypot((h.ra.median()-x.ra)*np.cos(np.radians(x.dec)),h.dec.median()-x.dec)*3600
            R.append((i,x.ra,x.dec,x.l,x.b,x.near45,x.a45,x.w2mpro,h.w2.iloc[0],h.w2.max(),h.w2.min(),h.w2.iloc[-1],np.ptp(h.w2),x.near36,x.w1mpro,h.w1.median(),h.w1.iloc[-1],h.chi.median(),off))
        return pd.DataFrame(R,columns=['id','ra','dec','l','b','s45','s45sum','w2_10','w2_14','w2max','w2min','w2_24','ptp','s36','w1_10','w1_med','w1_24','chi','off'])
    SS=summ_(HH); SS['stay']=SS.s45sum-SS.w2max
except Exception:
    __import__("builtins").print("cell 16 failed; going on:", __import__("builtins").ascii(__import__("sys").exc_info()[1]))

# ── cell 17 · run_hzs1t8e9c87gz0j5rh28ge6939 · failed — kept as far as the statement that failed in the chat, since later cells may use what it set before that; a re-run prints its error and goes on ──
try:
    print(len(HH)); pd.to_pickle((K,AA,HH),'hist16.pkl')
except Exception:
    __import__("builtins").print("cell 17 failed; going on:", __import__("builtins").ascii(__import__("sys").exc_info()[1]))

# ── cell 18 · run_a512qj05m6bknzcbgheewcfyer · succeeded ────────────────────────────────────────────
import os,sys,subprocess,time,requests,re,io,pickle,pandas as pd,numpy as np
W='.'; os.chdir(W); sys.path.insert(0,W)
from concurrent.futures import ThreadPoolExecutor
from weed16 import weed; import erupt,pyarrow.parquet as pq
K,AA,A1,A2=weed(); print(len(A1),len(A2))
p=int(A1.patch.iloc[0]); f=pq.ParquetFile(erupt.Web(erupt.S3+f"year11/neowiser-healpix_k5-year11.parquet/healpix_k0={p>>10}/healpix_k5={p}/part0.snappy.parquet")); m=f.metadata; print(m.num_row_groups,m.num_rows,m.serialized_size)
names=f.schema_arrow.names; print([n for n in names if 'hpx' in n or 'healpix' in n or 'spt' in n or 'htm' in n])
ir=names.index('ra'); idc=names.index('dec')
for i in range(min(8,m.num_row_groups)): 
    a=m.row_group(i).column(ir).statistics; b=m.row_group(i).column(idc).statistics; print(i,m.row_group(i).num_rows,a and (a.min,a.max),b and (b.min,b.max))
print(A1.patch.nunique())

# ── cell 19 · run_m0kh9z5t999q69tj7jx1scbyme · succeeded ────────────────────────────────────────────
hs=subprocess.Popen([sys.executable,'s3hist.py'],stdout=open('hs.log','w'),stderr=subprocess.STDOUT,start_new_session=True)
def try_irsa():
    try: return requests.get('https://irsa.ipac.caltech.edu/TAP/sync',params=dict(QUERY='select top 1 ra from glimpse_s07',FORMAT='csv'),timeout=10).text[:30]
    except Exception as e: return repr(e)[:80]
time.sleep(12); print(try_irsa(), open('hs.log').read())

# ── cell 20 · run_p8fp2qy4nj036qt4k42vny03w7 · succeeded ────────────────────────────────────────────
print(A1.sort_values('r45',ascending=False)[['ra','dec','l','b','near36','near45','near58','near80','a45','w1mpro','w2mpro','w3mpro','w4mpro','r36','r45','w2rchi2','nb','na','nsep']].round(2).head(110).to_string())

# ── cell 21 · run_wb886qs1m9zctc52ay5a3dz5v6 · succeeded ────────────────────────────────────────────
import glob
def loadh():
    H={}
    L=[pd.read_pickle(f) for f in glob.glob('hs/*.pkl')]; D=pd.concat([d for d in L if len(d)],ignore_index=True)
    return dict(list(D.groupby('id')))
def hy(d):
    d=d[(d.qual_frame>0)&~d.cc_flags.astype(str).str[1].isin(list('DPHO'))].dropna(subset=['w2mpro']).copy(); d['yr']=2000+(d.mjd-51544.5)/365.25; d['ep']=np.floor((d.mjd-56650)/182.6)
    g=d.groupby('ep').agg(yr=('yr','median'),w1=('w1mpro','median'),w2=('w2mpro','median'),n=('ra','size'),ra=('ra','median'),dec=('dec','median'),chi=('w2rchi2','median')); return g[g.n>=4]
HH=loadh()
G1=A1[(A1.nsep<1.0)&(A1.w2rchi2<4.5)&(A1.near58.notna()|A1.near80.notna())].sort_values('r45',ascending=False); print(len(G1))
def show(G,cols=('near36','near45','near80','w1mpro','w2mpro','w3mpro','w4mpro','r36','r45','w2rchi2','nsep')):
    for i,x in G.iterrows():
        h=hy(HH[i]) if i in HH else None
        s='' if h is None or not len(h) else ' '.join(f'{a:.1f}:{b:.2f}/{c:.2f}' for a,b,c in zip(h.yr,h.w1,h.w2))
        print(i,f'{x.ra:.4f} {x.dec:.4f} l{x.l:.2f} b{x.b:.2f}',' '.join(f'{c}={x[c]:.2f}' for c in cols),'|',s)
show(G1); print(open('hs.log').read()[-60:])

# ── cell 22 · run_dv9kwvrxezmgtmnjav5m7mk0tr · succeeded ────────────────────────────────────────────
import time; time.sleep(45)
print(open('hs.log').read()[-40:])
HH=loadh()
for i in [198803,186267,158227,170590,157311,160790,5241,217107,6185,598,203209,136849,142271,190192,160077,145329]:
    x=A1.loc[i] if i in A1.index else None
    if i in HH and x is not None:
        d=HH[i]; h=hy(d); print(i,len(d),' '.join(f'{a:.1f}:{b:.2f}/{c:.2f}' for a,b,c in zip(h.yr,h.w1,h.w2)))
# all A1 beyond G1
G2=A1.drop(G1.index); print(len(G2), G2[(G2.nsep<1.2)].shape)

# ── cell 23 · run_7bdevtrdpn0342vaxpae4yysdk · succeeded ────────────────────────────────────────────
import subprocess,os
C={'a157311':157311,'b170590':170590,'c198803':198803,'d186267':186267,'e158227':158227,'f5241':5241,'g160790':160790}
for n,i in C.items():
    x=A1.loc[i]; print(n,f'{x.ra:.6f} {x.dec:.6f}',x.get('designation','') if hasattr(x,'get') else '',f"58={x.near58:.2f}")
    subprocess.Popen(['python3','-I','cats16.py',n,str(x.ra),str(x.dec)] if False else ['python3','cats16.py',n,str(x.ra),str(x.dec)],stdout=open(f'cat_{n}.log','w'),stderr=subprocess.STDOUT,start_new_session=True)
print(list(A1.columns)); print(open('cats16.py').read()[:1800])

# ── cell 24 · run_p8ssyjav1cpzt9gqeym85dzbs6 · succeeded ────────────────────────────────────────────
from concurrent.futures import ThreadPoolExecutor as TP
from PIL import Image, ImageDraw; import io as _io
from urllib.parse import quote
def hips(h,ra,dec,fov,w=300,fmt='jpg'):
    u=f'https://alasky.cds.unistra.fr/hips-image-services/hips2fits?hips={quote(h)}&ra={ra}&dec={dec}&fov={fov}&width={w}&height={w}&projection=TAN&format={fmt}'
    for k in range(3):
        try:
            r=requests.get(u,timeout=25)
            if r.ok: return r.content
        except Exception: pass
    return None
HS=['CDS/P/2MASS/color','CDS/P/SPITZER/color','CDS/P/allWISE/color','CDS/P/DECaPS/DR2/color','CDS/P/VISTA/VVV/DR4/ColorJYZ']
jobs=[(n,h) for n in C for h in HS]
with TP(12) as ex: R=dict(zip(jobs,ex.map(lambda j:hips(j[1],A1.loc[C[j[0]]].ra,A1.loc[C[j[0]]].dec,0.03),jobs)))
im=Image.new('RGB',(5*300,len(C)*300))
for a,n in enumerate(C):
    for b,h in enumerate(HS):
        c=R[(n,h)]
        if c:
            try: p=Image.open(_io.BytesIO(c)).convert('RGB'); d=ImageDraw.Draw(p); d.ellipse([138,138,162,162],outline='lime'); d.text((3,3),n+h[6:],fill='yellow'); im.paste(p,(b*300,a*300))
            except Exception as e: print(n,h,e)
im.save('look1.png'); print(open('hs.log').read()[-25:])

# ── cell 25 · run_43vvxffczxtzrktp51nn5zs5rn · succeeded ────────────────────────────────────────────
HH=loadh()
for i in C.values():
    d=HH[i]; h=hy(d); print(i,len(d),' '.join(f'{a:.1f}:{b:.2f}/{c:.2f}' for a,b,c in zip(h.yr,h.w1,h.w2)))

# ── cell 26 · run_ynmran1wzzfg9fj775z88xarjm · succeeded ────────────────────────────────────────────
os.makedirs('../spx',exist_ok=True)
for n in ['a157311','e158227']:
    x=A1.loc[C[n]]; subprocess.Popen(['python3','-u','spxs3.py',n[0]+'16',str(x.ra),str(x.dec)],stdout=open(f'spx_{n}.log','w'),stderr=subprocess.STDOUT,start_new_session=True); time.sleep(3)
time.sleep(10)
for n in ['a157311','e158227']: print(open(f'spx_{n}.log').read()[-500:])

# ── cell 27 · run_3qa3791jcj49z8emqv196njmwa · succeeded ────────────────────────────────────────────
def eso(q,t=40):
    try:
        r=requests.get('https://archive.eso.org/tap_cat/sync',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q),timeout=t); return r.text
    except Exception as e: return repr(e)[:200]
qs=["select table_name,description from TAP_SCHEMA.tables where table_name like '%VVV%' or table_name like '%virac%' or table_name like '%VIRAC%' or table_name like '%vvv%'"]
print(eso(qs[0])[:4000])
print(open('hunt3.py').read().count('tap_cat'), subprocess.run("grep -n 'tap_cat' -A6 ../erupt-hunt-15/code/*.py | cut -c1-500 | head -20; tail -2 spx_a157311.log spx_e158227.log; tail -1 hs.log",shell=True,capture_output=True,text=True).stdout)

# ── cell 28 · run_zk3jrx2qddjzcz2he5be343wyn · succeeded ────────────────────────────────────────────
for t in ['VVVX_VIRAC_V2_LC','VVVX_VIRAC_V2_OBS','VVVX_VIRAC_V2_SOURCES']:
    print(t, eso(f"select column_name from TAP_SCHEMA.columns where table_name='safcat.{t}'").replace('\n',' ')[:1200])
r=subprocess.run('tail -c 300 spx_a157311.log; tail -c 300 spx_e158227.log; tail -1 hs.log',shell=True,capture_output=True,text=True).stdout; print(r)
VS={'a16':16052572001777,'e16':16057413002891}
for k,s in VS.items(): print(eso(f"select top 3 * from safcat.VVVX_VIRAC_V2_LC where sourceid={s}",60)[:900])

# ── cell 29 · run_gph69350j2nj6whcx0246mfw8d · succeeded ────────────────────────────────────────────
LC={}
for k,s in VS.items():
    d=pd.read_csv(_io.StringIO(eso(f"select mjdobs,filter,ra,de,mag,emag,phot_flag,cnf_ctr,chi from safcat.VVVX_VIRAC_V2_LC where sourceid={s}",60))); d['yr']=2000+(d.mjdobs-51544.5)/365.25; LC[k]=d
    d.to_pickle(f'virac_{k}.pkl'); g=d.groupby(['filter',np.floor(d.yr*4)/4]).agg(yr=('yr','median'),m=('mag','median'),lo=('mag','min'),hi=('mag','max'),n=('mag','size')); print(k,len(d)); print(g.round(2).to_string())
P=[subprocess.Popen(['python3','sp15.py',k,str(A1.loc[C[n]].ra),str(A1.loc[C[n]].dec)],stdout=open(f'fit_{k}.log','w'),stderr=subprocess.STDOUT,start_new_session=True) for k,n in [('a16','a157311')]]

# ── cell 30 · run_4bc7bbfhjn7v0vjbaph3hnq05e · succeeded ────────────────────────────────────────────
P+=[subprocess.Popen(['python3','sp15.py','e16',str(A1.loc[158227].ra),str(A1.loc[158227].dec)],stdout=open('fit_e16.log','w'),stderr=subprocess.STDOUT,start_new_session=True)]
x=A1.loc[158227]
nb=pd.read_csv(_io.StringIO(eso(f"select sourceid,ra,de,phot_j_mean_mag,phot_h_mean_mag,phot_ks_mean_mag,phot_ks_std_mag,ks_n_det from safcat.VVVX_VIRAC_V2_SOURCES where 1=contains(point('ICRS',ra,de),circle('ICRS',{x.ra},{x.dec},0.0035))",60)))
nb['s']=np.hypot((nb.ra-209.660921)*np.cos(np.radians(x.dec)),nb.de+62.290419)*3600; print(nb.sort_values('s').drop(columns=['ra','de']).round(2).to_string())
time.sleep(12); print(open('fit_a16.log').read()[:3500]); print(open('fit_e16.log').read()[:3500])

# ── cell 31 · run_2ej164911pz3gfakqxf9dnrv1s · succeeded ────────────────────────────────────────────
print(open('fit_e16.log').read()[3300:]); print(open('fit_a16.log').read()[3300:5200])
S=pd.read_pickle('spx_e16.pkl'); f=S[[c for c in S if c.startswith('blank')]]
b=S[S.lam.between(4.3,5)|S.lam.between(3.9,4.2)]; print(b.groupby((b.year*4).round()/4).star.agg(['median','std','size']))
print(open('hs.log').read()[-30:])

# ── cell 32 · run_3pre52s74knm82s25c5rjyw324 · succeeded ────────────────────────────────────────────
x=A1.loc[158227]; print(x[['sp45','sp36','near45','near36','near58','near80','a45','a36','na','nsep','rise45','rise36','patch','nb','sp45']].to_dict())
r=nb[nb.s<3][['ra','de','s','phot_ks_mean_mag']]; r['dE']=(r.ra-209.660921)*np.cos(np.radians(-62.29))*3600; r['dN']=(r.de+62.290419)*3600; print(r); print('spitzer off',(209.660788-209.660921)*np.cos(np.radians(-62.29))*3600,(-62.290328+62.290419)*3600)
l2=pd.read_csv(_io.StringIO(eso("select mjdobs,filter,mag,ra,de from safcat.VVVX_VIRAC_V2_LC where sourceid=16057413005101",60))); l2['yr']=2000+(l2.mjdobs-51544.5)/365.25; print(l2.groupby(['filter',np.floor(l2.yr)]).mag.agg(['median','std','size']).round(2))

# ── cell 33 · run_a5tbm5eqjhg57nxsq49ebkeq2p · succeeded ────────────────────────────────────────────
import s3hist, importlib
Q=pd.concat([A1,A2]); g=Q[Q.patch==10420]; s_=list(zip(g.index,g.ra,g.dec))
def cl(i): return Q.loc[i]
with TP(6) as ex: list(ex.map(lambda y:s3hist.f((y,10420,s_)),range(1,12)))
HH=loadh(); h=hy(HH[158227]); h['s']=np.hypot((h.ra-209.660921)*np.cos(np.radians(-62.29)),h.dec+62.290419)*3600; print(len(HH[158227])); print(h.round(3).drop(columns=['ra','dec']).to_string())
t0=time.time()
try: r=requests.get('https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query',params=dict(catalog='allwise_p3as_mep',spatial='cone',objstr='209.660921 -62.290419',radius=2.5,radunits='arcsec',outfmt=1,selcols='ra,dec,mjd,w1mpro_ep,w2mpro_ep,w3mpro_ep,w4mpro_ep'),timeout=45); mep=r.text; print(len(mep),mep[-1500:])
except Exception as e: print(repr(e)[:100])
print(time.time()-t0)

# ── cell 34 · run_gsammnh99nj6sded490c6xk6qv · succeeded ────────────────────────────────────────────
pos=pd.read_csv('spx_e16_pos.csv'); n0=len(pos)-5
def cone2m(cat,cols,r=2):
    u=f"https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source={cat}&-c=209.660921%20-62.290419&-c.rm={r}&-out={','.join(cols)}&-out.max=5000"
    t=[l for l in requests.get(u,timeout=40).text.split('\n') if l and l[0]!='#']; return pd.DataFrame([l.split('\t') for l in t[3:]],columns=t[0].split('\t')).apply(pd.to_numeric,errors='coerce')
tm=cone2m('II/246/out',['RAJ2000','DEJ2000','Jmag','Hmag','Kmag']); aw=cone2m('II/328/allwise',['RAJ2000','DEJ2000','W1mag','W2mag'])
S['bl']=S[[f'blank{i}' for i in range(5)]].median(axis=1)
def near(t,r,d): 
    s=np.hypot((t.RAJ2000-r)*np.cos(np.radians(d)),t.DEJ2000-d)*3600; i=s.idxmin(); return t.loc[i] if s[i]<1.5 else None
rows=[]
W=[('K',2.0,2.3,667,2.16),('W1',3.1,3.7,309.5,3.35),('W2',4.3,5.02,171.8,4.6)]
for i in range(1,n0):
    a,b_=near(tm,*pos.values[i]),near(aw,*pos.values[i])
    if a is None or b_ is None or f'f{i}' not in S: continue
    q=S[f'f{i}']-S.bl; m=[-2.5*np.log10(max(q[S.lam.between(l,u)].median(),1e-3)/z/1e3) for _,l,u,z,_ in W]
    if b_.W2mag<10.8: rows.append((i,a.Kmag,m[0],b_.W1mag,m[1],b_.W2mag,m[2]))
T=pd.DataFrame(rows,columns='i K Ks W1 W1s W2 W2s'.split()); print(T.round(2).to_string()); print((T.Ks-T.K).describe().round(2).to_dict(),(T.W2s-T.W2).median(),(T.W1s-T.W1).median())
q=S.star-S.bl; print('pick',[round(-2.5*np.log10(q[S.lam.between(l,u)].median()/z/1e3),2) for _,l,u,z,_ in W]); print('H',q[S.lam.between(1.5,1.8)].median(),'J',q[S.lam.between(1.15,1.35)].median())
sk=S[S.lam.between(2.0,2.35)]; print(pd.DataFrame(dict(yr=sk.year,lam=sk.lam,f=sk.star-sk.bl)).round(2).sort_values('yr').to_string())

# ── cell 35 · run_rakwh3tv77g29y40s6ah8eyhgs · succeeded ────────────────────────────────────────────
HL=['CDS/P/2MASS/K','CDS/P/VISTA/VVV/DR4/H/Disk','CDS/P/VISTA/VVV/DR4/J','CDS/P/DECaPS/DR2/color','CDS/P/SPITZER/color','CDS/P/NEOWISER/Color','CDS/P/allWISE/W2','CDS/P/ATLASGAL']
with TP(8) as ex: R2=list(ex.map(lambda h:hips(h,209.660921,-62.290419,0.012 if 'WISE' not in h and 'ATLAS' not in h else .05),HL))
im=Image.new('RGB',(1200,600))
for i,c in enumerate(R2):
    if c:
        try: p=Image.open(_io.BytesIO(c)).convert('RGB'); d=ImageDraw.Draw(p); d.text((3,3),HL[i][6:],fill='yellow'); im.paste(p,((i%4)*300,(i//4)*300))
        except Exception as e: print(HL[i],e,c[:80])
im.save('look2.png'); print(open('hs.log').read()[-30:])

# ── cell 36 · run_7vz62zp44m5v5mgtzkzgeta4j7 · succeeded ────────────────────────────────────────────
import hunt3 as h3
def q1():
    try:
        t=h3.field(209.6609232,-62.2904502,62); return t
    except Exception as e: return e
def viz(cat,cols='*',r=90):
    u=f"https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source={cat}&-c=209.660921%20-62.290419&-c.rs={r}&-out={cols}&-out.max=20"
    try: return '\n'.join(l for l in requests.get(u,timeout=30).text.split('\n') if l and l[0]!='#')[:900]
    except Exception as e: return repr(e)[:80]
def obs():
    q="select dp_id,obs_id,em_min,t_min,t_exptime,dataproduct_subtype,access_url from ivoa.ObsCore where obs_collection='VVV' and dataproduct_type='image' and 1=contains(point('ICRS',209.660921,-62.290419),s_region)"
    try: return requests.get('https://archive.eso.org/tap_obs/sync',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q,MAXREC=500),timeout=35).text
    except Exception as e: return repr(e)[:80]
cats=['J/MNRAS/473/1059/table5','J/MNRAS/504/2742/table2','J/A+A/549/A45','J/MNRAS/471/100','J/A+A/568/A41','J/ApJ/867/105']
with TP(9) as ex:
    a=ex.submit(q1); o=ex.submit(obs); v=[ex.submit(viz,c) for c in cats[:5]]
    t=a.result(); O=o.result(); [print('##',c,x.result()) for c,x in zip(cats,v)]
print(O[:300], O.count('\n')); open('vvv_obs.csv','w').write(O)
print(type(t), t.head(3).to_string() if hasattr(t,'columns') else t)

# ── cell 37 · run_5fdajbemrrkj21mf1f4bsn68d4 · succeeded ────────────────────────────────────────────
from astropy.io import fits
V=pd.read_csv(_io.StringIO(O)); V['yr']=2000+(V.t_min-51544.5)/365.25; V['b']=(V.em_min*1e6).round(2)
print(V.groupby('b').yr.describe()[['count','min','max']]); print(V[V.b<1.9].sort_values(['b','yr'])[['dp_id','b','yr','t_exptime']].to_string())
def soda(i,r=0.006):
    for u in ['https://archive.eso.org/dataset-soda/sync','https://dataportal.eso.org/dataPortal/soda/sync','https://dataportal.eso.org/dataportal_new/soda/sync']:
        try:
            r_=requests.get(u,params=dict(ID=i,CIRCLE=f'209.660921 -62.290419 {r}'),timeout=25); print(u,r_.status_code,len(r_.content),r_.content[:60])
            if r_.ok and r_.content[:6]==b'SIMPLE': return r_.content
        except Exception as e: print(u,repr(e)[:90])
c=soda(V.dp_id[0])

# ── cell 38 · run_eq9r85brffrkjysggcg4rbdxdr · succeeded ────────────────────────────────────────────
from astropy.wcs import WCS; from scipy.ndimage import map_coordinates
K_=V[V.b>1.9].sort_values('yr'); pick=[('J 2010',V[(V.b==1.17)].dp_id.iloc[0]),('J 2015',V[(V.b==1.17)].dp_id.iloc[1]),('H 2010',V[V.b==1.5].dp_id.iloc[0]),('H 2015',V[V.b==1.5].dp_id.iloc[1])]+[(f'Ks {q.yr:.2f}',q.dp_id) for q in K_.iloc[[0,30,60,90,120,-1]].itertuples()]
SU='https://dataportal.eso.org/dataPortal/soda/sync'
def cut(a):
    for k in range(3):
        try:
            r=requests.get(SU,params=dict(ID=a[1],CIRCLE='209.660921 -62.290419 0.012'),timeout=40)
            if r.content[:6]==b'SIMPLE': return a[0],r.content
        except Exception: pass
    return a[0],None
with TP(5) as ex: CU=dict(ex.map(cut,pick))
import pickle; pickle.dump(CU,open('vvvcut.pkl','wb'))
ra0,de0=209.660921,-62.290419
def regr(c,half=15,px=.2):
    H=fits.open(_io.BytesIO(c)); x=[q for q in H if q.data is not None and q.data.ndim==2][0]; n=int(half/px); o=np.arange(-n,n+1)*px/3600; dd,rr=np.meshgrid(o,-o,indexing='ij'); X,Y=WCS(x.header).all_world2pix(ra0+rr/np.cos(np.radians(de0)),de0+dd,0); return map_coordinates(np.nan_to_num(x.data.astype(float)),[Y,X],order=1),x.header,H[0].header
G={k:regr(v) for k,v in CU.items() if v}; print(G.keys()); h_=list(G.values())[0]; print({k:(h_[1].get(k),h_[2].get(k)) for k in ['PHOTZP','MAGZPT','EXPTIME','SEEING','PSF_FWHM','ABMAGLIM','DATE-OBS']})
im=Image.new('L',(5*250,500))
for i,(k,(d,_,_2)) in enumerate(G.items()):
    b=np.median(d); s=1.48*np.median(abs(d-b)); z=np.clip(np.arcsinh((d-b)/s/3)/np.arcsinh(40),0,1); p=Image.fromarray((z[::-1]*255).astype('u1')).resize((250,250)); ImageDraw.Draw(p).text((4,4),k,fill=255); im.paste(p,((i%5)*250,(i//5)*250))
im.save('look3.png')

# ── cell 39 · run_hvb5vf1sww3ckac31dc03y0csn · succeeded ────────────────────────────────────────────
from scipy.ndimage import gaussian_filter
px=.2; yy,xx=np.mgrid[-75:76,-75:76]*px  # yy north arcsec, xx west arcsec
def ap(d,x,y,r): m=np.hypot(xx-x,yy-y)<r; an=(np.hypot(xx-x,yy-y)>r+1)&(np.hypot(xx-x,yy-y)<r+3); return d[m].sum()-np.median(d[an])*m.sum()
f=nb.copy(); ctrl=pd.read_csv(_io.StringIO(eso("select sourceid,ra,de,phot_j_mean_mag j,phot_h_mean_mag h,phot_ks_mean_mag k,phot_ks_std_mag ks from safcat.VVVX_VIRAC_V2_SOURCES where 1=contains(point('ICRS',ra,de),circle('ICRS',209.660921,-62.290419,0.0042))",60)))
ctrl['x']=-(ctrl.ra-ra0)*np.cos(np.radians(de0))*3600; ctrl['y']=(ctrl.de-de0)*3600
iso=[]
for i,c_ in ctrl.iterrows():
    s=np.hypot(ctrl.x-c_.x,ctrl.y-c_.y); 
    if max(abs(c_.x),abs(c_.y))<13 and np.hypot(c_.x,c_.y)>5 and ((s>0)&(s<2)&(ctrl.k<c_.k+2)).sum()==0 and c_.h<17: iso.append(i)
sec=(np.hypot(xx,yy)>1.2)&(np.hypot(xx,yy)<5)&(xx>0)&(yy>-0.3)&(yy<4)
import itertools
for B in 'JH':
    a,b_=[gaussian_filter(G[f'{B} {y}'][0]-np.median(G[f'{B} {y}'][0]),s) for y,s in ((2010,3.2),(2015,2.2))]
    r=[ap(b_,ctrl.x[i],ctrl.y[i],2)/ap(a,ctrl.x[i],ctrl.y[i],2) for i in iso]; sc=np.median(r); print(B,'field scale',round(sc,3),'scatter',round(1.48*np.median(np.abs(np.array(r)/sc-1)),3),len(iso))
    tot=ap(b_,.7,.4,4)/ap(a,.7,.4,4)/sc; 
    # nebula: remove star by its mirror (opposite sector)
    mir=sec[::-1,::-1]; n1=(a[sec].sum()-a[mir].sum()); n2=(b_[sec].sum()-b_[mir].sum())/sc; print('star+nebula change x',round(tot,2),'nebula change x',round(n2/n1,2))
    m0=ctrl.loc[iso]; zp=np.median([m0['j' if B=='J' else 'h'][i]+2.5*np.log10(ap(a,ctrl.x[i],ctrl.y[i],2)) for i in iso]); print('nebula mag 2010',round(zp-2.5*np.log10(n1),2),'total 2010',round(zp-2.5*np.log10(ap(a,.7,.4,4)),2))
# 2MASS catalogue neighbourhood check: K limit & VIRAC K of same 2MASS stars
z=[]
for q in tm.itertuples():
    s=np.hypot((ctrl.ra-q.RAJ2000)*np.cos(np.radians(de0)),ctrl.de-q.DEJ2000)*3600
    if s.min()<.6: i=s.idxmin(); z.append((round(q.Kmag,2),round(ctrl.k[i],2),round(ctrl.ks[i],2),round(s.min(),2)))
print('2MASS K, VIRAC K',z)
print('NEOWISE spread',h.w2.min(),h.w2.max(),h.w2.std(), 'trend',np.polyfit(h.yr,h.w2,1))
kk=K[(K.patch==10420)] if 'patch' in K else K; print(list(K.columns))

# ── cell 40 · run_8qvtw2vk8qzn3ys2mwqwamg4ft · succeeded ────────────────────────────────────────────
a=G['H 2010'][0]-np.median(G['H 2010'][0]); np.set_printoptions(linewidth=200)
print(np.round(gaussian_filter(a,2)[95:54:-4,55:100:4]/1).astype(int)); print(yy[95:54:-4,0]); print(xx[0,55:100:4])
print(ctrl[np.hypot(ctrl.x,ctrl.y)<6][['x','y','j','h','k']].round(2))

# ── cell 41 · run_zkk84e0vpbzvdyg91ef2ps5818 · succeeded ────────────────────────────────────────────
for B in 'JH':
    a,b_=[gaussian_filter(G[f'{B} {y}'][0]-np.median(G[f'{B} {y}'][0]),s) for y,s in ((2010,3.2),(2015,2.2))]
    r=[ap(b_,ctrl.x[i],ctrl.y[i],2)/ap(a,ctrl.x[i],ctrl.y[i],2) for i in iso]; sc=np.median(r); b_=b_/sc
    col='j' if B=='J' else 'h'; refs=[i for i in iso if ctrl[col][i]<16.2]
    S1=lambda d,x,y,r:d[np.hypot(xx-x,yy-y)<r].sum()
    out=[]
    for d in (a,b_):
        w=[S1(d,ctrl.x[i]+dx,ctrl.y[i]+dy,1.0)/S1(d,ctrl.x[i],ctrl.y[i],.6) for i in refs for dx,dy in ((2.2,1.7),)]
        core=S1(d,-.15,-.15,.6); neb=S1(d,2.2,1.7,1.0); out.append((neb,np.median(w)*core,neb-np.median(w)*core))
    # same-size control: field star aperture ratios after matching
    rr=[S1(b_,ctrl.x[i],ctrl.y[i],1.0)/S1(a,ctrl.x[i],ctrl.y[i],1.0) for i in iso]
    print(B,np.round(out,1),'nebula ratio',round(out[1][2]/out[0][2],2),'star core ratio',round(S1(b_,-.15,-.15,.6)/S1(a,-.15,-.15,.6),2),'control',np.round([np.median(rr),1.48*np.median(abs(np.array(rr)-1))],3), len(refs))

# ── cell 42 · run_c4c7vew9aqg412bpsrq938hszg · succeeded ────────────────────────────────────────────
F0=dict(K=666.7,I1=280.9,I2=179.7,I3=115.0,I4=64.13,W1=309.54,W2=171.787,W3=31.674,W4=8.363,H=1024,J=1594)
fl=lambda m,b:F0[b]*1e3*10**(-.4*m)
q=S.star-S.bl
spec=[(l,q[(S.lam-l).abs()<.05*(1 if l<4 else .8)]) for l in np.arange(2.0,5.0,.05)]
sb=pd.DataFrame([(round(l,2),v.median(),1.25*1.48*np.median(abs(v-v.median()))/max(len(v),1)**.5,len(v)) for l,v in spec if len(v)>2],columns=['lam','f','e','n'])
# continuum for ice: log-log line through 2.3-2.6 and 3.6-3.9,  and for CO2 4.0-4.2 & 4.35-4.5
def tau(y,band,cont,deg):
    m=np.zeros(len(S),bool)
    for a_,b2 in cont: m|=S.lam.between(a_,b2).values
    ok=m&(y.values>0); p=np.polyfit(np.log(S.lam[ok]),np.log(y[ok]),deg); 
    for _ in range(3):
        res=np.log(y[ok])-np.polyval(p,np.log(S.lam[ok])); s=1.48*np.median(abs(res)); g=(abs(res)<3*s).values; p=np.polyfit(np.log(S.lam[ok][g]),np.log(y[ok][g]),deg)
    j=S.lam.between(*band).values&(y.values>0); t=np.polyval(p,np.log(S.lam[j]))-np.log(y[j]); return np.median(t),1.25*1.48*np.median(abs(t-np.median(t)))/len(t)**.5,len(t)
print('water',tau(q,(2.95,3.15),[(2.3,2.6),(3.65,3.95)],1),'CO2',tau(q,(4.23,4.31),[(4.0,4.2),(4.36,4.55)],1),'CO 4.67',tau(q,(4.64,4.70),[(4.45,4.6),(4.74,4.9)],1))
bri=[i for i in range(1,n0) if f'f{i}' in S and (S[f'f{i}']-S.bl)[S.lam.between(3.6,4)].median()>6]
for i in bri:
    y=S[f'f{i}']-S.bl; print('control',i,round(y[S.lam.between(3.6,4)].median(),1),'water',np.round(tau(y,(2.95,3.15),[(2.3,2.6),(3.65,3.95)],1),2),'CO2',np.round(tau(y,(4.23,4.31),[(4.0,4.2),(4.36,4.55)],1),2))
print(S[S.lam.between(4.2,4.33)].assign(d=q)[['lam','year','d']].round(2).to_string())
print('Spitzer mJy',{b:round(fl(m,b),2) for b,m in (('I1',12.339),('I2',11.141),('I3',10.507),('I4',10.07))},'WISE2010',fl(10.507,'W1'),fl(8.946,'W2'),fl(6.933,'W3'),fl(5.719,'W4'))
s1=q[S.lam.between(3.2,3.9)].median(); s2=q[S.lam.between(4.05,5)].median(); print('SPHEREx in Spitzer bands',s1,s2,'rise mag',2.5*np.log10(s1/fl(12.339,'I1')),2.5*np.log10(s2/fl(11.141,'I2')))

# ── cell 43 · run_13rf8rb70t0n5evwg935gga2gf · succeeded ────────────────────────────────────────────
c=np.cos(np.radians(de0)); D=K[np.hypot((K.ra-ra0)*c,K.dec-de0)<.35]; D=D[(D.near_as<1.5)&D.sp45.notna()&(D.w2rchi2<3)]; D=D.assign(rise=D.sp45-D.w2mpro); dd=D.rise.drop(158227,errors='ignore'); print(len(dd),dd.describe(percentiles=[.005,.05,.5,.95,.995]).round(3).to_dict(), (dd>1).sum(), (dd>2).sum())
iD=D[D.near_as<1]; print('0.5 mag+',(dd>.5).sum())
def lum(p,d):
    l=np.array([a for a,_ in p])*1e-6; F=np.array([b for _,b in p])*1e-29; nu=3e8/l; o=np.argsort(nu); return 4*np.pi*(d*3.086e19)**2*np.trapezoid(F[o],nu[o])/3.828e26
aft=[(1.65,.7),(2.15,5.9),(3.35,18.6),(4.6,50),(12,53),(22,43)]; bef=[(2.15,fl(14.41,'K')),(3.55,3.26),(4.49,6.28),(5.73,7.21),(7.87,6.01)]
for d in (3,6.8): print(d,'after 1.6-12',lum(aft[:5],d),'to 22',lum(aft,d),'before 2-8',lum(bef,d),'after 2-8 (interp)',lum([a for a in aft[1:4]]+[(7.87,51)],d))
def pic(k):
    try: return k,h3.picture(ra0,de0,k)
    except Exception as e: return k,repr(e)[:100]
import inspect; print(inspect.getsource(h3).split('SETS')[1][:300])
tp=TP(3); FU=[tp.submit(pic,k) for k in ('2010','2014','2024')]; time.sleep(14); print([type(f.result()[1]) if f.done() else 'wait' for f in FU])

# ── cell 44 · run_e3qygcvqzf4ervds31cj6hf8a4 · succeeded ────────────────────────────────────────────
aw1=pd.read_pickle('aw/10420.pkl'); print(aw1.columns.tolist()[:20],len(aw1)); import glob
gf=sorted(glob.glob('gl/*.pkl')); g0=pd.read_pickle(gf[0]); print(gf[:60:8],g0.columns.tolist())
print([ (f.result()[1].shape if f.done() and hasattr(f.result()[1],'shape') else (f.result()[1] if f.done() else 'wait')) for f in FU])
tb=subprocess.run("tail -1 hs.log; ls hs|wc -l",shell=True,capture_output=True,text=True).stdout; print(tb)

# ── cell 45 · run_b1q69d834h2c5ga34nyxn2d62j · succeeded ────────────────────────────────────────────
from scipy.spatial import cKDTree
g1=pd.concat([pd.read_pickle(f) for f in ('gl/glimpse_s07_310.pkl','gl/glimpse_s07_305.pkl') if os.path.exists(f)]); 
if not len(g1) or not ((g1.ra-ra0).abs()<.3).any():
    g1=pd.concat([d for d in (pd.read_pickle(f) for f in gf if 'glimpse_s07' in f) if ((d.ra-ra0).abs()<.3).any()])
g1=g1[(abs(g1.dec-de0)<.4)&(abs(g1.ra-ra0)<.8)]; w=aw1[(np.hypot((aw1.ra-ra0)*c,aw1.dec-de0)<.35)&(aw1.w2mpro.between(7.7,11))]
for k_ in ('mag3_6','mag4_5'): g1[k_]=pd.to_numeric(g1[k_],errors='coerce')
g1=g1.dropna(subset=['mag4_5']); t_=cKDTree(np.c_[g1.ra*c,g1.dec]); s,j=t_.query(np.c_[w.ra*c,w.dec]); w=w.assign(sep=s*3600,sp45=g1.mag4_5.values[j],sp36=g1.mag3_6.values[j]); w=w[(w.sep<1)&(w.w2rchi2<5)&(w.nb==1)]; w['rise45']=w.sp45-w.w2mpro; w['rise36']=w.sp36-w.w1mpro
me=np.hypot((w.ra-ra0)*c,w.dec-de0)*3600<2; print('pick row',w[me][['sp45','w2mpro','rise45']].values); wo=w[~me]; print(len(wo),wo.rise45.describe(percentiles=[.005,.05,.5,.95,.995]).round(3).to_dict(),(wo.rise45>.5).sum(),(wo.rise45.abs()<.3).mean()); print(wo.nlargest(5,'rise45')[['ra','dec','sp45','w2mpro','rise45','w2rchi2']])
OUT='out/'; T_=OUT+'tables/'; os.makedirs(T_,exist_ok=True); os.makedirs(OUT+'code',exist_ok=True)
wo.assign(is_pick=0)._append if False else None
pd.concat([wo.assign(pick=0),aw1[aw1.designation=='J135838.62-621725.6'].assign(sep=.49,sp45=11.141,sp36=12.339,rise45=2.195,rise36=1.832,pick=1)])[['designation','ra','dec','w1mpro','w2mpro','sp36','sp45','rise36','rise45','pick']].round(5).to_csv(T_+'neighbour_control.csv',index=False)
h[['yr','w1','w2','n','chi','s']].round(3).rename(columns=dict(yr='year',w1='W1_mag',w2='W2_mag',n='readings',chi='w2rchi2',s='offset_arcsec')).to_csv(T_+'pick_neowise_visits.csv',index=False)
sb.round(4).rename(columns=dict(lam='wavelength_um',f='mJy',e='error_mJy',n='readings')).to_csv(T_+'pick_spectrum.csv',index=False)
S2=S[['lam','mjd','year','star']+[f'blank{i}' for i in range(5)]+[f'f{i}' for i in bri]].round(4); S2.to_csv(T_+'pick_spherex_readings.csv',index=False)
LC['e16'].groupby(['filter',LC['e16'].mjdobs.round(0)]).agg(year=('yr','median'),mag=('mag','median'),n=('mag','size')).reset_index().drop(columns='mjdobs').round(3).to_csv(T_+'pick_vista_nights.csv',index=False)
# leads: yearly histories of the point-like ones
HH=loadh(); R_=[]
for i in Q.index:
    if i in HH:
        z=hy(HH[i]); 
        if len(z)>=2: R_.append(dict(i=i,n=len(z),first=z.w2.iloc[0],last=z.w2.iloc[-1],faint=z.w2.max(),bright=z.w2.min(),stay=Q.a45[i]-z.w2.max() if i in A1.index else np.nan))
R_=pd.DataFrame(R_).set_index('i'); L_=G1.join(R_,how='left')[['designation','ra','dec','near45','near36','w1mpro','w2mpro','r45','w4mpro','first','last','faint','bright','stay']]; print(L_[(L_.stay>.9)].round(2).to_string()); print('followed',len(R_),len(A1.index.intersection(R_.index)))

# ── cell 46 · run_1c64wys5gv4q8y932b0eqjv4zj · succeeded ────────────────────────────────────────────
for i in [217107,142279,168958]:
    x=A1.loc[i]; subprocess.Popen(['python3','-u','cats16.py',f'L{i}',str(x.ra),str(x.dec)],stdout=open(f'cat_L{i}.log','w'),stderr=subprocess.STDOUT,start_new_session=True)
    z=hy(HH[i]); print(i,x.designation,round(x.near45,2),' '.join(f'{a:.1f}:{b:.2f}/{c_:.2f}' for a,b,c_ in zip(z.yr,z.w1,z.w2)))
print([ (f.result()[1].shape if f.done() and hasattr(f.result()[1],'shape') else (f.result()[1] if f.done() else 'wait')) for f in FU])
HS2=['CDS/P/SPITZER/IRAC2','CDS/P/SPITZER/IRAC1','CDS/P/GLIMPSE/IRAC2','CDS/P/allWISE/W2','CDS/P/NEOWISER/W2','CDS/P/2MASS/K']
def hf(h,fov=.02,w=300):
    try:
        r=requests.get('https://alasky.cds.unistra.fr/hips-image-services/hips2fits',params=dict(hips=h,ra=ra0,dec=de0,fov=fov,width=w,height=w,projection='TAN',format='fits'),timeout=30); return fits.open(_io.BytesIO(r.content))[0].data if r.ok else r.text[:80]
    except Exception as e: return repr(e)[:80]
with TP(6) as ex: HF=dict(zip(HS2,ex.map(hf,HS2)))
print({k:(getattr(v,'shape',v),np.nanmax(v) if hasattr(v,'shape') else '') for k,v in HF.items()}); print(requests.get('https://alasky.cds.unistra.fr/MocServer/query?expr=ID=*SPITZER*&get=id',timeout=20).text[:600])

# ── cell 47 · run_22kw24xxbzyfzx8cdw8tnw6pew · succeeded ────────────────────────────────────────────
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
try: exec(open(os.environ["CS_PLUGINS"]+"/claude-science/skills/sci-core-figure-style/kernel.py","rb").read())
except (KeyError,OSError):
    print("helpers not loaded"); apply_figure_style=set_frame=check_figure=lambda *a,**k:{}
OR,BL,PU,GR='#C2410C','#0B6FA4','#6D3FA0','#6B6B6B'
apply_figure_style(sizes=(11,10,9))
# Shows: brightness-history.png: Brightness of the pick, 2000 to 2026, magnitude up, in two infrared colours. Both rise by about 2 magnitudes before 2010 and stay up; 4.6 micrometres holds within half a magnitude from 2014 to 2024.
# Methods:
# 1. 4.5-4.6 um: Spitzer (GLIMPSE, 2004), AllWISE (2010), half-year medians of NEOWISE readings, and a SPHEREx value for 2025-26.
# 2. 2.2 um: 2MASS (2000), nightly medians of VISTA readings (2010 to 2019), and a SPHEREx value for 2025-26.
# 3. Error bars show the catalogue error, or the scatter of the readings within a visit; SPHEREx bars are the scatter between readings.
fig,ax=plt.subplots(figsize=(7,4.3)); D16=LC['e16']; ks=D16[D16['filter']=='Ks']; kn=ks.groupby(ks.mjdobs.round()).agg(yr=('yr','median'),m=('mag','median'))
mm=HH[158227]; mm=mm[(mm.qual_frame>0)&~mm.cc_flags.astype(str).str[1].isin(list('DPHO'))]; ep=np.floor((mm.mjd-56650)/182.6); sd=mm.groupby(ep).w2mpro.std()
sy=2025.95; w2s=-2.5*np.log10(s2/F0['W2']/1e3); ksyn=12.64
ax.errorbar([2004.5],[11.141],yerr=.08,fmt='s',color=OR,ms=6); ax.errorbar([2010.3],[8.946],yerr=.02,fmt='D',color=OR,ms=5); ax.errorbar(h.yr,h.w2,yerr=sd.reindex(h.index),fmt='o',color=OR,ms=4,lw=1); ax.errorbar([sy],[w2s],yerr=.1,xerr=.55,fmt='^',color=OR,ms=6)
ax.errorbar([2000.14],[14.411],yerr=.104,fmt='s',color=PU,ms=6,mfc='w'); ax.plot(kn.yr,kn.m,'o',color=PU,ms=4,mfc='w'); ax.errorbar([sy],[ksyn],yerr=.2,xerr=.55,fmt='^',color=PU,ms=6,mfc='w')
ax.invert_yaxis(); ax.set_xlim(1999,2028); ax.set_ylim(15.1,7.6); ax.set_xlabel('Year'); ax.set_ylabel('Brightness (magnitudes, brighter is up)')
for x_,y_,t_,co in [(2004.5,11.75,'Spitzer 2004',OR),(2010.2,8.45,'WISE 2010',OR),(2016,7.95,'4.6 µm: NEOWISE',OR),(2025.6,9.5,'SPHEREx',OR),(2000,14.95,'2MASS 2000',PU),(2014.5,13.1,'2.2 µm: VISTA',PU),(2025.6,13.4,'SPHEREx',PU)]: ax.text(x_,y_,t_,color=co,ha='left' if x_==2000 else 'center',va='center')
ax.set_title('It jumped before 2010 and has stayed bright'); fig.savefig(OUT+'brightness-history.png'); check_figure(fig,OUT+'brightness-history.png',final_width_in=7,min_pt=8); plt.close(fig)
# Shows: spectrum.png: Spectrum of the pick in 2025-26, 2 to 5 micrometres, brightness up, with the Spitzer values from 2004 below. It climbs to the red and dips near 3 micrometres; a neighbour star in the same pictures does not.
# Methods:
# 1. SPHEREx readings from July 2025 to 2026, each fitted together with the neighbours; the median of five empty spots was taken off.
# 2. Medians in steps of 0.05 um; error bars are the standard error from the scatter in each step.
# 3. The dashed line is a straight line in log space through 2.3-2.6 and 3.65-3.95 um.
fig,ax=plt.subplots(figsize=(7,4.3)); ax.errorbar(sb.lam,sb.f,yerr=sb.e,fmt='o-',color=OR,ms=4,lw=1); m=(S.lam.between(2.3,2.6)|S.lam.between(3.65,3.95))&(q>0); p=np.polyfit(np.log(S.lam[m]),np.log(q[m]),1); l=np.linspace(2.3,3.95,50); ax.plot(l,np.exp(np.polyval(p,np.log(l))),'--',color=GR,lw=1)
y38=S['f38']-S.bl; n38=pd.DataFrame([(l_,y38[(S.lam-l_).abs()<.05].median()) for l_ in np.arange(2.05,5,.1)]).dropna(); ax.plot(n38[0],n38[1]/5,'-',color=BL,lw=1.2)
ax.plot([3.55,4.49],[3.26,6.28],'s',color='k',ms=6); ax.set_yscale('log'); ax.set_yticks([2,5,10,20,50]); ax.set_yticklabels(['2','5','10','20','50']); ax.minorticks_off(); ax.set_ylim(1,90); ax.set_xlim(1.95,5.05); ax.set_xlabel('Wavelength (µm)'); ax.set_ylabel('Brightness (mJy)')
ax.text(4.2,33,'pick, 2025-26',color=OR); ax.text(3.0,9.3,'dip where water\nice absorbs',ha='center',va='top'); ax.text(4.0,3.0,'pick, 2004 (Spitzer)',ha='center'); ax.text(2.2,1.35 if n38[1].iloc[0]/5>2.5 else 6,'a neighbour star, ÷5',color=BL)
ax.set_title('Eight times brighter than in 2004, with a dip at 3 µm'); fig.savefig(OUT+'spectrum.png'); check_figure(fig,OUT+'spectrum.png',final_width_in=7,min_pt=8); plt.close(fig)
# Shows: neighbour-control.png: Scatter plot, WISE 2010 brightness across, change since Spitzer 2004 up, for 1,392 neighbour stars and the pick. The neighbours stay near zero, at most 0.71 magnitudes; the pick is 2.2 magnitudes up.
# Methods:
# 1. AllWISE stars of 7.7 to 11 mag at 4.6 um within 0.35 degrees of the pick, matched within 1 arcsecond to the GLIMPSE list.
# 2. Change = Spitzer 4.5 um magnitude minus WISE 4.6 um magnitude; blended and badly fitted stars were left out.
fig,ax=plt.subplots(figsize=(7,4)); ax.plot(wo.w2mpro,wo.rise45,'.',color='#8A8A8A',ms=3); ax.plot([8.946],[2.195],'*',color=OR,ms=15); ax.text(9.05,2.2,'the pick',color=OR,va='center'); ax.text(9.6,.95,f'{len(wo):,} neighbour stars',color=GR,ha='center'); ax.set_xlabel('Brightness in 2010 at 4.6 µm (magnitudes)'); ax.set_ylabel('Brightening since 2004\n(magnitudes)'); ax.set_ylim(-.8,2.6); ax.set_title('None of its neighbours changed like this'); fig.savefig(OUT+'neighbour-control.png'); check_figure(fig,OUT+'neighbour-control.png',final_width_in=7,min_pt=8); plt.close(fig)

# ── cell 48 · run_jarvrbsr18bph3vm3vbvwhm581 · succeeded ────────────────────────────────────────────
a_=[Image.open(OUT+f).convert('RGB') for f in ('brightness-history.png','spectrum.png','neighbour-control.png')]; a_=[i.resize((900,int(i.height*900/i.width))) for i in a_]; im=Image.new('RGB',(1800,1200),'white'); im.paste(a_[0],(0,0)); im.paste(a_[1],(900,0)); im.paste(a_[2],(0,600)); im.save('look4.png')
print([ (f.result()[1].shape if f.done() and hasattr(f.result()[1],'shape') else (f.result()[1] if f.done() else 'wait')) for f in FU])

# ── cell 49 · run_3yqcyygh7vazd9thfbgbtf6g0w · succeeded ────────────────────────────────────────────
from PIL import ImageFont
FD=os.path.join(matplotlib.get_data_path(),'fonts/ttf/'); FN=lambda s,b=False:ImageFont.truetype(FD+('DejaVuSans-Bold.ttf' if b else 'DejaVuSans.ttf'),s)
res={}
for f in FU:
    if f.done() and hasattr(f.result()[1],'shape'): res[f.result()[0]]=f.result()[1]
print(res.keys())
pickle.dump((res,HF),open('pics.pkl','wb'))
apply_figure_style(sizes=(11,10,9))
def stretch(d,vmax,vmin=None):
    b=np.nanmedian(d) if vmin is None else vmin; return np.clip(np.arcsinh(np.nan_to_num((d-b)/vmax*12))/np.arcsinh(12),0,1)
# Shows: nebula.png: Four VISTA infrared photos of the pick, 24 arcseconds wide: 1.25 and 1.65 micrometres, in 2010 and 2015. A curved cloud beside the star is about twice as bright in 2015.
# Methods:
# 1. VISTA (VVV survey) pictures from the ESO archive, March 2010 and June 2015.
# 2. Each pair was blurred to the same sharpness and scaled so that eight to ten field stars match.
fig,ax=plt.subplots(1,4,figsize=(7.6,2.5))
k=0
for B,wl in (('J','1.25 µm'),('H','1.65 µm')):
    a,b_=[gaussian_filter(G[f'{B} {y}'][0]-np.median(G[f'{B} {y}'][0]),s) for y,s in ((2010,2.2),(2015,.6))]
    b_=b_/np.median([ap(b_,ctrl.x[i],ctrl.y[i],2)/ap(a,ctrl.x[i],ctrl.y[i],2) for i in iso]); vm=np.percentile(b_[45:106,45:106],99)
    for d,y in ((a,2010),(b_,2015)): ax[k].imshow(stretch(d,vm,0)[15:136,15:136],origin='lower',cmap='gray',extent=(-12,12,-12,12)); ax[k].set_title(f'{wl}, {y}'); ax[k].axis('off'); ax[k].annotate('',(3.2,3.4),(8,8),arrowprops=dict(arrowstyle='->',color='#5CE1FF',lw=1.6)); k+=1
fig.subplots_adjust(wspace=.04,left=0,right=1); fig.savefig(OUT+'nebula.png'); check_figure(fig,OUT+'nebula.png',final_width_in=7.6,min_pt=8); plt.close(fig)
# Shows: search-map.png: Map of the Milky Way band, galactic longitude across and latitude up, with 318 searched patches as pale dots, 181 brightenings as blue dots and the pick as a star at longitude 311.
# Methods:
# 1. Pale squares are the centres of the 318 sky patches where both Spitzer and WISE lists were compared.
# 2. Dots are the 181 stars that passed the brightness, colour and double-star checks.
from astropy.coordinates import SkyCoord
import glob as _g
try: pc=pd.read_csv('patch_counts.csv'); print(pc.columns.tolist(),len(pc))
except Exception as e: print(e)

# ── cell 50 · run_pdcq7qmxnka97hedya3sag14vt · succeeded ────────────────────────────────────────────
if FU[2].done() and hasattr(FU[2].result()[1],'shape'): res['2024']=FU[2].result()[1]
elif FU[2].done(): FU[2]=tp.submit(pic,'2024')
for q_ in ('2010','2014','2024'): print(q_, q_ in res)
hp_ok=True
from astropy.wcs.utils import proj_plane_pixel_scales
def pixcen(p): # nested HEALPix order 5 centre from the AllWISE lists
    f=f'aw/{p}.pkl'; d=pd.read_pickle(f) if os.path.exists(f) else None
    if d is None or not len(d): return None
    x_,y_,z_=[np.mean(v) for v in (np.cos(np.radians(d.dec))*np.cos(np.radians(d.ra)),np.cos(np.radians(d.dec))*np.sin(np.radians(d.ra)),np.sin(np.radians(d.dec)))]; return np.degrees(np.arctan2(y_,x_))%360,np.degrees(np.arctan2(z_,np.hypot(x_,y_)))
pc2=pc[pc.compared>0].copy(); 
with TP(6) as ex: ce=list(ex.map(pixcen,pc2.patch))
pc2['ra']=[a[0] if a else np.nan for a in ce]; pc2['dec']=[a[1] if a else np.nan for a in ce]; print(len(pc2),pc2.compared.sum(),pc2.matched.sum())
pc2.round(4).to_csv(T_+'spitzer_wise_patches.csv',index=False)
g_=SkyCoord(pc2.ra.values,pc2.dec.values,unit='deg').galactic; L1=(g_.l.deg+180)%360-180
fig,ax=plt.subplots(figsize=(7.6,2.9)); ax.scatter(L1,g_.b.deg,marker='s',s=16,color='#C9D6E2',lw=0); l1=(A1.l+180)%360-180; ax.scatter(l1,A1.b,s=9,color=BL); ax.plot([310.6565-360],[-.431],'*',ms=16,color=OR,mec='w')
ax.set_xlim(172,-108); ax.set_ylim(-7,6.5); ax.set_xticks([150,100,50,0,-50,-100]); ax.set_xticklabels(['150','100','50','0','310','260']); ax.set_xlabel('Position along the Milky Way (galactic longitude, degrees)'); ax.set_ylabel('Degrees from\nthe midline'); ax.text(-49.3,-3.6,'the pick',color=OR,ha='center'); ax.text(100,4.9,'181 brightenings (dots) in the searched patches (pale)',ha='left' if False else 'center',color=GR)
fig.savefig(OUT+'search-map.png'); check_figure(fig,OUT+'search-map.png',final_width_in=7.6,min_pt=8); plt.close(fig)
# Shows: runners-up.png: Six other stars that rose between 2004 and 2010 and are still up or have fallen back: year across, 4.6 micrometre magnitude up, Spitzer value as a dashed line. J133815 fell back below its Spitzer level by 2024.
# Methods:
# 1. Points are half-year medians of NEOWISE readings; the diamond is AllWISE 2010.
# 2. The dashed line is the Spitzer 4.5 um brightness from 2004 to 2009.
LEAD=[217107,157311,142279,198803,186267,170590]; fig,axs=plt.subplots(2,3,figsize=(7.6,4.6),sharex=True)
for a_,i in zip(axs.ravel(),LEAD):
    z=hy(HH[i]); x=A1.loc[i]; a_.axhline(x.near45,ls='--',color='k',lw=1); a_.plot([2010.3],[x.w2mpro],'D',color=OR,ms=5); a_.plot(z.yr,z.w2,'o',color=OR,ms=4); a_.invert_yaxis(); a_.margins(.08,.12); a_.set_title('WISEA '+x.designation.split('.')[0],fontsize=10); a_.set_xticks([2010,2015,2020,2025])
axs[0,0].set_ylabel('4.6 µm (mag)'); axs[1,0].set_ylabel('4.6 µm (mag)'); axs[1,1].set_xlabel('Year (dashed line: Spitzer, 2004 to 2009)'); fig.tight_layout(); fig.savefig(OUT+'runners-up.png'); check_figure(fig,OUT+'runners-up.png',final_width_in=7.6,min_pt=8); plt.close(fig)
ims_=[Image.open(OUT+f).convert('RGB') for f in ('search-map.png','runners-up.png')]; im=Image.new('RGB',(1100,1150),'white'); y0=0
for i in ims_: i.thumbnail((1100,700)); im.paste(i,(0,y0)); y0+=i.height
im.crop((0,0,1100,y0)).save('look5.png')

# ── cell 51 · run_mn3855y593wbs6cptvzwzyecpq · succeeded ────────────────────────────────────────────
print(subprocess.run("grep -n -iE '19.?11.?38|19 11|1911|142279' /tmp/pap16/2311.18187.txt | head; grep -n -iE '12.?41.?58|124158' /tmp/pap16/*.txt | head -5; for f in cat_L*.log; do echo $f; grep -E '^## (J/|B/)|^failed' $f | cut -c1-160;done; grep -E '7381' card.log",shell=True,capture_output=True,text=True).stdout)
if '2024' not in res:
    t0=time.time()
    while time.time()-t0<16 and not FU[2].done(): time.sleep(1)
    if FU[2].done(): v=FU[2].result()[1]; print(v if isinstance(v,str) else v.shape); res.update({'2024':v} if hasattr(v,'shape') else {})
print(res.keys())

# ── cell 52 · run_3gac3a5rbdvrxx4na6y1cxnhpm · succeeded ────────────────────────────────────────────
for n,r_,d_ in (('97855','19:05:26.31','+05:57:34.87'),('99341','19:11:38.79','+09:02:59.11'),('100587','19:17:17.93','+11:16:32.29'),('109331','20:24:32.55','+37:49:49.22')):
    p_=SkyCoord(r_+' '+d_,unit=('hourangle','deg')); 
    for nm,Z in (('A1',A1),('A2',A2),('K',K)):
        s=np.hypot((Z.ra-p_.ra.deg)*np.cos(p_.dec.rad),Z.dec-p_.dec.deg)*3600
        if s.min()<3: x=Z.loc[s.idxmin()]; print(n,nm,round(x.w2mpro,2),round(x.sp45,2)); break
    else: print(n,'not flagged')
F2=[tp.submit(pic,'2024') for _ in range(2)]; t0=time.time()
while time.time()-t0<15 and not any(f.done() and hasattr(f.result()[1],'shape') for f in F2): time.sleep(.5)
for f in F2:
    if f.done() and hasattr(f.result()[1],'shape'): res['2024']=f.result()[1]
print(res.keys())
hdr=requests.get('https://nasa-irsa-wise.s3.us-west-2.amazonaws.com/?list-type=2&delimiter=/&prefix=wise/',timeout=15).text[:600]; print(hdr)

# ── cell 53 · run_rcp2rgggsv38jsbd5fytrgamyk · succeeded ────────────────────────────────────────────
B3='https://nasa-irsa-wise.s3.us-west-2.amazonaws.com/'
def ls3(p): return re.findall(r'<(?:Prefix|Key)>([^<]+)<',requests.get(B3+f'?list-type=2&delimiter=/&prefix={p}&max-keys=30',timeout=15).text)[1:]
import re
print(ls3('wise/neowiser/')[:8]); 
t=pq.ParquetFile(erupt.Web(erupt.S3+"year11/neowiser-healpix_k5-year11.parquet/healpix_k0=10/healpix_k5=10420/part0.snappy.parquet")).read(columns=['ra','dec','mjd','scan_id','frame_num']); j_=np.where((abs(t['dec'].to_numpy()-de0)<3/3600)&(abs(t['ra'].to_numpy()-ra0)*c<3/3600))[0]; fr=t.take(j_).to_pandas(); print(fr.tail(4))
for p in ls3('wise/neowiser/'): print(p,ls3(p)[:4])

# ── cell 54 · run_3by4kjb44r5xv2yexktnz9nrd4 · succeeded ────────────────────────────────────────────
def g24(q,b=1):
    s,n=q; u=f'{B3}wise/neowiser/images/p1bm_frm/{s[-2:]}/{s}/{n:03d}/{s}{n:03d}-w{b}-int-1b.fits'
    try:
        r=requests.get(u,timeout=40); 
        if not r.ok: return r.status_code
        f=[x for x in fits.open(_io.BytesIO(r.content)) if x.data is not None][0]; d=f.data.astype(float)*10**(-.4*(f.header['MAGZP']-20.5)); w_=WCS(f.header)
        off=(np.arange(91)-45)*2/3600; DD=de0+off[:,None]*np.ones(91); RR=ra0-off[None,:]*np.ones((91,1))/np.cos(np.radians(DD)); X,Y=w_.all_world2pix(RR,DD,0); d=d-np.nanmedian(d); return map_coordinates(np.nan_to_num(d),[Y,X],order=1,cval=np.nan)
    except Exception as e: return repr(e)[:90]
qs=[(a,int(b)) for a,b in fr.sort_values('mjd')[['scan_id','frame_num']].values[-6:-1]]
with TP(5) as ex: o24=list(ex.map(g24,qs))
print([getattr(o,'shape',o) for o in o24]); ok_=[o for o in o24 if hasattr(o,'shape') and np.isfinite(o).mean()>.9]
if ok_: m_=np.nanmedian(ok_,0); res['2024']=m_-np.nanmedian(m_); print({k:np.nanmax(v[40:51,40:51]) for k,v in res.items()})

# ── cell 55 · run_qqjyq697qbe4vmjv6gsjdgy585 · succeeded ────────────────────────────────────────────
HF['I1w']=hf('CDS/P/SPITZER/IRAC1',182/3600,455) # 0.4 arcsec/pix, 182 arcsec wide
sp=gaussian_filter(HF['I1w']-np.nanmedian(HF['I1w']),2.35/.4)
off=(np.arange(91)-45)*2; iy,ix=np.meshgrid(off,off,indexing='ij')
def samp(d,sg): return map_coordinates(d,[iy*sg/.4+227,ix/.4+227],order=1)
o10=res['2010']-np.nanmedian(res['2010'])
cc=[np.corrcoef(samp(sp,sg)[(np.hypot(iy,ix)>12)],o10[np.hypot(iy,ix)>12])[0,1] for sg in (1,-1)]; sg=1 if cc[0]>cc[1] else -1; s0=samp(sp,sg); m=(np.hypot(iy,ix)>14)&(o10>np.percentile(o10,95)); s0=s0*np.median(o10[m]/s0[m]); print(cc,s0[43:48,43:48].max())
P4={'2004 (Spitzer)':s0,'2010':o10,'2014':res['2014']-np.nanmedian(res['2014']),'2024':res['2024']}; VM=1900
def ptile(p,px,half=20):
    q=stretch(p,VM,0)[45-half:46+half,45-half:46+half]; q=Image.fromarray((q[::-1]*255).astype('u1')).resize((px,px),Image.BICUBIC).convert('RGB'); d=ImageDraw.Draw(q); r=px*.14; d.ellipse((px/2-r,px/2-r,px/2+r,px/2+r),outline='#5CE1FF',width=max(3,px//90)); return q
apply_figure_style(sizes=(12,11,10))
# Shows: then-and-now.png: Four infrared photos of one spot, 80 arcseconds wide, in 2004, 2010, 2014 and 2024. The circled star is faint in 2004 and bright in the other three.
# Methods:
# 1. Spitzer 3.6 um (2004) and WISE 3.4 um pictures (2010, 2014, 2024); each WISE tile is the middle value of three to five exposures.
# 2. The Spitzer picture was blurred to the sharpness of WISE and scaled so that the other stars match.
fig,ax=plt.subplots(1,4,figsize=(9,2.6))
for a_,(k,v) in zip(ax,P4.items()): a_.imshow(np.asarray(ptile(v,420))); a_.set_title(k); a_.axis('off')
fig.subplots_adjust(wspace=.04,left=0,right=1); fig.savefig(OUT+'then-and-now.png',dpi=250); check_figure(fig,OUT+'then-and-now.png',final_width_in=9,min_pt=8,pictures=False); plt.close(fig)
# Shows: sky-photo.jpg: Three real sky pictures around the pick, circled: visible light, Spitzer infrared from 2004 with glowing gas, and a VISTA near-infrared close-up in which a curved cloud sits beside the star.
# Methods:
# 1. DECaPS (visible) and Spitzer (3.6 to 8 um) colour pictures come from CDS sky maps.
# 2. The close-up is VISTA 1.65 um (June 2015), 24 arcseconds wide.
I1_=Image.open(_io.BytesIO(hips('CDS/P/DECaPS/DR2/color',ra0,de0,.15,900))); I2_=Image.open(_io.BytesIO(hips('CDS/P/SPITZER/color',ra0,de0,.15,900)))
bb=G['H 2015'][0]-np.median(G['H 2015'][0]); vv=np.percentile(bb[45:106,45:106],99); I3_=(stretch(gaussian_filter(bb,.5),vv,0)[15:136,15:136][::-1]*255).astype('u1')
fig,ax=plt.subplots(1,3,figsize=(11,4))
for a_,p_,t_,r_ in ((ax[0],I1_,'Visible light, 9 arcminutes wide',35),(ax[1],I2_,'Infrared (Spitzer, 2004), same area',35),(ax[2],I3_,'Close-up (VISTA, 2015), 24 arcsec wide',0)):
    a_.imshow(np.asarray(p_),cmap='gray',interpolation='bicubic'); a_.set_title(t_); a_.axis('off')
    if r_: a_.add_patch(plt.Circle((449.5,449.5),r_,fill=False,ec='#5CE1FF',lw=1.8))
fig.subplots_adjust(wspace=.04,left=0,right=1); fig.savefig(OUT+'sky-photo.jpg',dpi=170); check_figure(fig,OUT+'sky-photo.jpg',final_width_in=11,min_pt=8,pictures=False); plt.close(fig)
# Shows: search-map.png: Map of the Milky Way band, galactic longitude across and latitude up, with 318 searched patches as pale squares, 181 brightenings as blue dots and the pick as a star at longitude 311.
# Methods:
# 1. Pale squares are the centres of the 318 sky patches where both the Spitzer and WISE lists were compared.
# 2. Dots are the 181 stars that passed the brightness, colour and double-star checks.
# Changed: moved the note above the plot.
apply_figure_style(sizes=(11,10,9)); fig,ax=plt.subplots(figsize=(7.6,2.9)); ax.scatter(L1,g_.b.deg,marker='s',s=16,color='#C9D6E2',lw=0); ax.scatter(l1,A1.b,s=9,color=BL); ax.plot([310.6565-360],[-.431],'*',ms=16,color=OR,mec='w'); ax.set_xlim(118,-108); ax.set_ylim(-5,6); ax.set_xticks([100,50,0,-50,-100]); ax.set_xticklabels(['100','50','0','310','260']); ax.set_xlabel('Position along the Milky Way (galactic longitude, degrees)'); ax.set_ylabel('Degrees from\nthe midline'); ax.text(-49.3,-4.4,'the pick',color=OR,ha='center'); ax.set_title('181 brightenings (dots) in 318 searched patches (squares)')
fig.savefig(OUT+'search-map.png'); check_figure(fig,OUT+'search-map.png',final_width_in=7.6,min_pt=8,pictures=False); plt.close(fig)

# ── cell 56 · run_6b6td4hwhtzqryyr46v55w4kta · succeeded ────────────────────────────────────────────
I_=HF['I1w'] if hasattr(HF['I1w'],'shape') else None; print(HF['I1w'] if I_ is None else (I_.shape,np.isnan(I_).mean()))
sp=gaussian_filter(np.nan_to_num(I_-np.nanmedian(I_)),2.35/.4); o10=np.nan_to_num(o10)
cc=[np.corrcoef(samp(sp,sg)[(np.hypot(iy,ix)>12)],o10[np.hypot(iy,ix)>12])[0,1] for sg in (1,-1)]; sg=1 if cc[0]>cc[1] else -1; s0=samp(sp,sg); s0-=np.median(s0); m=(np.hypot(iy,ix)>14)&(o10>np.percentile(o10,95)); s0=s0*np.median(o10[m]/s0[m]); print(cc,s0[43:48,43:48].max(),o10[43:48,43:48].max())
P4['2004 (Spitzer)']=s0
apply_figure_style(sizes=(12,11,10))
# Shows: then-and-now.png: Four infrared photos of one spot, 80 arcseconds wide, in 2004, 2010, 2014 and 2024. The circled star is faint in 2004 and bright in the other three.
# Methods:
# 1. Spitzer 3.6 um (2004) and WISE 3.4 um pictures (2010, 2014, 2024); each WISE tile is the middle value of three to five exposures.
# 2. The Spitzer picture was blurred to the sharpness of WISE and scaled so that the other stars match.
fig,ax=plt.subplots(1,4,figsize=(9,2.6))
for a_,(k,v) in zip(ax,P4.items()): a_.imshow(np.asarray(ptile(v,420))); a_.set_title(k); a_.axis('off')
fig.subplots_adjust(wspace=.04,left=0,right=1); fig.savefig(OUT+'then-and-now.png',dpi=250); plt.close(fig)
r_=np.random.default_rng(1616); H_,W_=700,1100; yy_,xx_=np.mgrid[:H_,:W_]; dx=(xx_-470)/H_; dy=(yy_-430)/H_; rr=np.hypot(dx,dy); th=np.arctan2(-dy,dx)
def cloud(s):
    o_=np.zeros((H_,W_)); a_=1.
    for k in s: z_=gaussian_filter(r_.standard_normal((H_//4,W_//4)),k/4,mode='wrap'); o_+=a_*np.asarray(Image.fromarray(((z_-z_.min())/np.ptp(z_)*255).astype('u1')).resize((W_,H_),Image.BICUBIC))/255.; a_*=.55
    return (o_-o_.min())/np.ptp(o_)
n1,n2=cloud((60,28,12)),cloud((110,50,20,8)); A_=np.zeros((H_,W_,3))+np.array([.012,.012,.03]); sf=np.zeros((H_,W_)); sf[r_.integers(0,H_,700),r_.integers(0,W_,700)]=r_.pareto(1.6,700)+.5; A_+=np.clip(gaussian_filter(sf,.9)*4,0,1.2)[...,None]*np.array([.85,.9,1]); A_*=(1-.85*np.clip((n2-.3)*2,0,1))[...,None]
A_+=(np.exp(-(rr/.6)**2)*(.3+n1))[...,None]*np.array([.4,.15,.08])*.7
arc=np.exp(-((th-(.35+1.5*rr))/.33)**2)*np.exp(-((rr-.2)/.17)**2)*(.4+n1); arc+=.5*np.exp(-((th-(1.9-.6*rr))/.3)**2)*np.exp(-((rr-.12)/.09)**2)*(.4+n1); A_+=arc[...,None]*np.array([1.0,.72,.5])*1.1
ca,sa=np.cos(-.55),np.sin(-.55); u_=dx*ca+dy*sa; v_=-dx*sa+dy*ca; e_=np.hypot(u_,v_/.3); A_+=(np.exp(-(e_/.1)**2)*(.6+.6*n1))[...,None]*np.array([1.5,.7,.25]); A_+=(np.exp(-(rr/.018)**2)*3+.03/(rr+.03)*np.exp(-rr*4))[...,None]*np.array([1,.86,.62])
im=Image.fromarray((255*np.clip(1-np.exp(-1.5*A_),0,1)**.8).astype('u1')); ImageDraw.Draw(im).text((22,H_-40),'Imagined drawing, not a photo or data',font=FN(20),fill='#E6D8CC'); im.save(OUT+'imagined-star.jpg',quality=90)
sc=Image.new('RGB',(1200,630),'#0D1220'); dd=ImageDraw.Draw(sc)
for x_,k,t_ in ((56,'2004 (Spitzer)','2004'),(376,'2014','2014')): sc.paste(ptile(P4[k],300),(x_,208)); dd.text((x_+12,216),t_,font=FN(24,True),fill='white')
dd.text((56,46),'A hidden young star jumped',font=FN(44,True),fill='white'); dd.text((56,108),'in brightness and stayed bright',font=FN(44,True),fill='white')
for y_,t_,z_,c_ in ((212,'Probably a star still growing',26,'white'),(262,'About 8 times brighter',24,'#BFD4EA'),(294,'in 2026 than in 2004',24,'#BFD4EA'),(344,'Bright for over 14 years',24,'#BFD4EA'),(394,'A curved cloud glows beside it',22,'#BFD4EA'),(474,'Unconfirmed signal',26,'#FFC857')): dd.text((716,y_),t_,font=FN(z_,z_>25),fill=c_)
dd.text((56,524),'Real infrared photos, 80 arcseconds wide. Data: NASA Spitzer and WISE',font=FN(19),fill='#8FA3BC'); dd.text((1150,580),'Star Hunter · starhunter.fun',font=FN(18),fill='#8FA3BC',anchor='ra'); sc.save(OUT+'share-card.png')
sm=Image.new('RGB',(1400,900),'#F6F4EF'); dd=ImageDraw.Draw(sm); dd.text((50,36),'Erupting star hunt 16: what came out',font=FN(42,True),fill='#1B2433'); dd.text((50,94),'Seed 112549182, plus a bonus search for stars that jumped before 2010',font=FN(21),fill='#4B5768')
for i_,(a_,c_) in enumerate([('527,949','stars compared in the 12 patches'),('20','of them brightened since 2014'),('4.8 million','bonus: stars compared, Spitzer and WISE'),('181','brightenings left after checks'),('1','pick, with several runners-up')]):
    y_=140+i_*70; dd.rounded_rectangle((60,y_,245,y_+56),12,fill='#0B6E99' if i_<4 else '#B0431A'); dd.text((152,y_+28),a_,font=FN(22,True),fill='white',anchor='mm'); dd.text((262,y_+28),c_,font=FN(22),fill='#1B2433',anchor='lm')
for x_,k,t_ in ((830,'2004 (Spitzer)','2004'),(1100,'2014','2014')): sm.paste(ptile(P4[k],250),(x_,165)); dd.text((x_+8,170),t_,font=FN(22,True),fill='white')
dd.text((830,428),'The pick at 3.4 to 3.6 µm',font=FN(20),fill='#4B5768'); dd.text((50,520),'The pick: WISEA J135838.62-621725.6',font=FN(28,True),fill='#1B2433')
for i_,t_ in enumerate(['• Jump: 7 times brighter at 4.6 µm between 2004 and 2010, up to 13 times in 2015.','• Since then: steady within half a magnitude from 2014 to 2024, and still bright in 2026.','• Beside it: a curved cloud that about doubled in brightness from 2010 to 2015.','• Known? Listed as a young-star candidate and a variable. We found no report of the jump.','• Not proven: it needs a near-infrared spectrum.']): dd.text((60,572+i_*44),t_,font=FN(23),fill='#1B2433')
dd.text((50,828),'Unconfirmed signal: probably a growing young star',font=FN(24,True),fill='#B0431A'); dd.text((1350,834),'Star Hunter · starhunter.fun',font=FN(18),fill='#4B5768',anchor='ra'); sm.save(OUT+'summary-card.png')
cv=Image.new('RGB',(1500,1500),'white')
for i,f in enumerate(['then-and-now.png','sky-photo.jpg','search-map.png','imagined-star.jpg','share-card.png','summary-card.png']): z_=Image.open(OUT+f).convert('RGB'); z_.thumbnail((745,495)); cv.paste(z_,((i%2)*750,(i//2)*500))
cv.save('look6.png')

# ── cell 57 · run_zjrzh3d3g5qpjrabadvv3rqpnj · succeeded ────────────────────────────────────────────
apply_figure_style(sizes=(11,10,9))
# Shows: spectrum.png: Spectrum of the pick in 2025-26, 2 to 5 micrometres, brightness up, with the Spitzer values from 2004 below. It climbs to the red and dips near 3 micrometres; a neighbour star in the same pictures does not.
# Methods:
# 1. SPHEREx readings from July 2025 to 2026, each fitted together with the neighbours; the median of five empty spots was taken off.
# 2. Medians in steps of 0.05 um; error bars are the standard error from the scatter in each step.
# 3. The dashed line is a straight line in log space through 2.3-2.6 and 3.65-3.95 um.
# Changed: moved the 2004 label off its marker.
fig,ax=plt.subplots(figsize=(7,4.3)); ax.errorbar(sb.lam,sb.f,yerr=sb.e,fmt='o-',color=OR,ms=4,lw=1); m=(S.lam.between(2.3,2.6)|S.lam.between(3.65,3.95))&(q>0); p=np.polyfit(np.log(S.lam[m]),np.log(q[m]),1); l=np.linspace(2.3,3.95,50); ax.plot(l,np.exp(np.polyval(p,np.log(l))),'--',color=GR,lw=1)
ax.plot(n38[0],n38[1]/10,'-',color=BL,lw=1.2); ax.plot([3.55,4.49],[3.26,6.28],'s',color='k',ms=6); ax.set_yscale('log'); ax.set_yticks([2,5,10,20,50]); ax.set_yticklabels(['2','5','10','20','50']); ax.minorticks_off(); ax.set_ylim(1,90); ax.set_xlim(1.95,5.05); ax.set_xlabel('Wavelength (µm)'); ax.set_ylabel('Brightness (mJy)')
ax.text(4.2,33,'pick, 2025-26',color=OR); ax.text(3.0,9.3,'dip where water\nice absorbs',ha='center',va='top'); ax.text(4.02,4.35,'pick, 2004 (Spitzer)',ha='center'); ax.text(2.2,1.3,'a neighbour star, ÷10',color=BL); ax.set_title('Eight times brighter than in 2004, with a dip at 3 µm'); fig.savefig(OUT+'spectrum.png'); check_figure(fig,OUT+'spectrum.png',final_width_in=7,min_pt=8); plt.close(fig)
HH=loadh(); R_=[]; HR=[]
for i in Q.index:
    if i in HH:
        z=hy(HH[i]); 
        if len(z): R_.append(dict(i=i,visits=len(z),W2_first=z.w2.iloc[0],W2_last=z.w2.iloc[-1],W2_faintest=z.w2.max(),W2_brightest=z.w2.min()))
        if i in LEAD: HR+=[(A1.designation[i],round(u.yr,3),round(u.w1,3),round(u.w2,3),int(u.n)) for u in z.itertuples()]
R_=pd.DataFrame(R_).set_index('i'); cols=['designation','ra','dec','near36','near45','near58','near80','w1mpro','w2mpro','w3mpro','w4mpro','w2rchi2','nsep','r36','r45']
X1=A1[cols].join(R_); X1.round(4).rename(columns=dict(near36='spitzer36',near45='spitzer45',near58='spitzer58',near80='spitzer80',nsep='offset_arcsec',r36='rise36_mag',r45='rise45_mag')).to_csv(T_+'spitzer_wise_181.csv',index=False); print(len(X1),X1.visits.notna().sum(),X1.visits.median())
pd.DataFrame(HR,columns='object year W1 W2 readings'.split()).to_csv(T_+'runners_up_histories.csv',index=False)
card_=pd.read_pickle('card.pkl'); print(card_.columns.tolist(),len(card_)); print(card_.drop(columns=['hist']).round(3).to_string()[:2500] if hasattr(card_,'columns') else type(card_)); print(open('hs.log').read()[-20:])

# ── cell 58 · run_8g9pzggbczre4z8g436w5qf6wj · running — left out: it did not succeed, so a re-run skips it ──

