#!/usr/bin/env python3
# Claude Science — the python cells of one conversation, exported 2027-01-01 12:33 UTC
# assembled by Claude Science from its record of each cell (the cell's code as read back after it ran) — the code that RAN, nothing re-derived but for ACCOUNT-ID-REMOVED, which stands for an account's folder in a path, and for a cell marked kept, which stands indented inside try/except and ends with the statement that failed; run it top to bottom in one interpreter

# ── cell 1 · run_p4y8a5stfvkzwymvact81xnh49 · succeeded ─────────────────────────────────────────────
import os,sys
print(os.getcwd(), os.environ.get('CS_WORKDIR'), sys.version)
for p in ['./vanish-hunt-28','/home/user','/tmp']:
    print(p, os.path.exists(p), os.access(p,os.W_OK))
for m in ['astropy','scipy','pandas','requests','matplotlib','pyarrow','healpy','photutils']:
    try: __import__(m); print(m,'ok')
    except Exception as e: print(m,e)
import urllib.request
for u in ['https://irsa.ipac.caltech.edu/','https://datalab.noirlab.edu/','https://vizier.idia.ac.za/viz-bin/asu-tsv']:
    try: print(u, urllib.request.urlopen(u,timeout=20).status)
    except Exception as e: print(u,e)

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

# ── Python restarted. Earlier variables are gone ──
__variables__(keep=0, names="e m p u", back=0)

# ── cell 2 · run_b9ebm9p9vc0zty345855wvxrjk · succeeded ─────────────────────────────────────────────
import os,shutil,json,random,math,pandas as pd,numpy as np,glob,healpy as hp
W=os.environ['CS_WORKDIR']; K=W+'/.cache/'; os.makedirs(K+'pk',exist_ok=True); os.chdir(K)
P='./'; C=P+'vanish-hunt-28/code/'
for f in os.listdir(C): shutil.copy(C+f,K+f)
s=open('v28lib.py').read().replace('SEED=976770109','SEED=247556185'); open('v29lib.py','w').write(s)
d=pd.concat([pd.read_csv(f) for f in glob.glob(P+'vanish-hunt-2*/infrared_patches_searched.csv')+glob.glob(P+'vanish-hunt-2*/tables/infrared_patches_searched.csv')])
done=set(d.patch); left=[p for p in range(12288) if p not in done]; print(len(done),len(left))
ra,dec=hp.pix2ang(32,left,nest=True,lonlat=True)
from astropy.coordinates import SkyCoord
b=SkyCoord(ra,dec,unit='deg').galactic.b.deg; print(np.histogram(abs(b),[0,5,10,20,30,45,60,90]))
o=[int(left[i]) for i in np.argsort(abs(b))]; json.dump(o,open('order.json','w'))
# coverage of card patches
L=[]
for f in glob.glob(P+'vanish-hunt-*/patches.csv')+glob.glob(P+'vanish-hunt-*/tables/patches.csv')+glob.glob(P+'vanish-hunt-*/patches_and_photos.csv'):
    x=pd.read_csv(f); 
    if 'patch_ra' in x: x=x.assign(ra=x.patch_ra,dec=x.patch_dec)
    if {'ra','dec'}<=set(x): L+=list(set(zip(x.ra.round(4),x.dec.round(4))))
import re
# memory-listed patches of hunts without tables
L+=[(10.33371,40.81978),(23.77208,30.64598),(23.69818,30.43852),(23.27445,30.87938),(10.37711,40.78341),(10.08819,40.24425),(11.51926,42.35410),(10.53694,41.81759)]
L=[x for x in L if np.isfinite(x).all()]; L=np.array(sorted(set(L))); print(len(L))
ns={}; exec(s.split("def oldlist")[0].split("GAL=")[1].join(['import math,random\nGAL=','']),ns)
g=ns['patches'](random.Random(247556185)); D=[next(g) for _ in range(3000)]
rng=np.random.default_rng(0); q=rng.uniform(-1,1,(1500,2)); q=q[np.hypot(*q.T)<1]*.12
def new(r,d,L): 
    x=q[:,0]; y=q[:,1]; c=math.cos(math.radians(d)); m=np.zeros(len(q),bool)
    for a,b in L: m|=np.hypot((a-r)*c-x,b-d-y)<.12
    return 1-m.mean()
v=[new(r,d,L) for n,r,d in D[:3000]]
print([(i,D[i],round(v[i],3)) for i in range(8)]); print(sorted([(round(x,3),i) for i,x in enumerate(v)])[-15:])

# ── cell 3 · run_v52qw8shmt0aw9f0p7b0qkypf2 · failed — left out: it did not succeed, so a re-run skips it ──

# ── cell 4 · run_hb4ab14f9rjh9etk2mbx0e7mts · succeeded ─────────────────────────────────────────────
K=os.environ['CS_WORKDIR']+'/.cache/'; os.chdir(K)
for h in (23,24,20,19,21,22,25):
    for f in glob.glob(P+f'vanish-hunt-{h}/**/*.csv',recursive=True):
        if 'skydex' in f or os.path.getsize(f)>3e6: continue
        x=pd.read_csv(f,nrows=100000,low_memory=False)
        if 'radius_deg' in x:
            y=x[x.radius_deg.notna()].drop_duplicates(['ra','dec']); print(h,os.path.basename(f),y[['ra','dec']].round(4).values.tolist()[:6])

# ── cell 5 · run_30q7q4066bnn2tms0c5sd92ebd · succeeded ─────────────────────────────────────────────
import subprocess,sys,time
open('runall.py','w').write('''import os,sys,json,time,pickle
sys.path.insert(0,os.getcwd())
import gone
from multiprocessing import Pool
def one(s):
    fn=f"pk/{s}.pkl"
    if os.path.exists(fn): return s,'had'
    er=''
    for k in range(2):
        try:
            r=gone.scan(int(s)); pickle.dump(r,open(fn+".t","wb")); os.replace(fn+".t",fn); return s,len(r[2])
        except Exception as e: er=repr(e)[:150]
    return s,er
if __name__=='__main__':
    O=json.load(open('order.json')); t=time.time(); n=0; bad=[]
    with Pool(14) as p:
        for s,r in p.imap_unordered(one,O):
            n+=1
            if isinstance(r,str) and r!='had': bad.append((s,r))
            if n%25==0: open('gone.log','a').write(f"{n} {round(time.time()-t)} bad {len(bad)} {bad[-1:]}\\n")
    json.dump(bad,open('gone_bad.json','w')); open('gone.log','a').write(f'DONE {n} {len(bad)} {time.time()-t}\\n')
''')
py=sys.executable
subprocess.Popen([py,'runall.py'],stdout=open('ra.out','w'),stderr=subprocess.STDOUT,start_new_session=True)
L2=np.vstack([L,[[9.9098,41.1527],[9.6741,40.8629],[9.5855,40.1454],[11.0339,41.8223],[11.3582,41.4559],[11.862,42.1718],[23.1557,30.7053],[10.5096,41.686],[11.8553,42.1815],[10.533,40.4916],[10.8953,40.7857],[11.0222,41.1514],[11.3676,42.0263],[9.5405,40.6287],[10.4503,41.661],[23.4656,30.4004]]])
cur=L2; ch=[]
v=np.array([new(r,d,cur) for n,r,d in D])
print('first 8',v[:8].round(2)); print(np.argsort(-v)[:12],np.sort(-v)[:12])
for k in range(4):
    i=int(np.argmax(v[:1000])); ch.append((i,)+D[i]); print(ch[-1],v[i]); cur=np.vstack([cur,[[D[i][1],D[i][2]]]]); 
    near=[j for j in range(1000) if np.hypot((D[j][1]-D[i][1])*.76,D[j][2]-D[i][2])<.25]
    for j in near: v[j]=new(D[j][1],D[j][2],cur)
json.dump(ch,open('chosen.json','w'))
time.sleep(45); print(open('gone.log').read() if os.path.exists('gone.log') else 'none',len(os.listdir('pk')),open('ra.out').read()[-500:])

# ── cell 6 · run_0cqm6yc3j93za9djdfex1h2axs · succeeded ─────────────────────────────────────────────
print(open('gone.log').read()[-300:] if os.path.exists('gone.log') else 'none',len(os.listdir('pk')),open('ra.out').read()[-500:]); print(ch)
src=open('patch28.py').read().replace('v28lib','v29lib'); open('patch29.py','w').write(src)
os.chdir(W)
import re
s=open('.cache/v29lib.py').read().replace("'vanish28'","'vanish29'").replace('.cache/vanish28','.cache/vanish29'); open('.cache/v29lib.py','w').write(s)
PR=[subprocess.Popen([py,'.cache/patch29.py',str(i)],stdout=open(f'.cache/p{i}.out','w'),stderr=subprocess.STDOUT,start_new_session=True) for i in range(5)]
time.sleep(40)
for i in range(5): print(PR[i].poll(),open(f'.cache/p{i}.out').read()[-3000:])

# ── cell 7 · run_bk9sjcbv63rmqv5bm51apqt3ag · failed — left out: it did not succeed, so a re-run skips it ──

# ── cell 8 · run_j48mvt6ampx6b0w78k955pkf5h · succeeded ─────────────────────────────────────────────
import subprocess,sys,time,os,glob,io,re,requests,pandas as pd,numpy as np
os.chdir(os.environ['CS_WORKDIR']); subprocess.run('pkill -f patch29.py',shell=True)
P='./'; L=[]
for f in glob.glob(P+'vanish-hunt-*/*photos*.csv')+glob.glob(P+'vanish-hunt-*/tables/*photos*.csv'):
    try: x=pd.read_csv(f,dtype=str)
    except Exception as e: continue
    x.columns=[c.strip() for c in x.columns]
    if {'field','ccdid','qid','obsdate','seeing','maglimit'}<=set(x): L.append(x[[c for c in ('filefracday','obsdate','field','ccdid','qid','seeing','maglimit') if c in x]])
A=pd.concat(L); fr=A[A.filefracday.notna()].assign(o=lambda d:d.obsdate.str[:19]).drop_duplicates('o').set_index('o').filefracday
A['filefracday']=A.filefracday.fillna(A.obsdate.str[:19].map(fr)); 
def ffd(o): 
    t=pd.to_datetime(o[:19]); f=(t.hour*3600+t.minute*60+t.second)/86400; return f'{t:%Y%m%d}{f:.6f}'.replace('0.','')
m=A.filefracday.isna(); print(m.sum(),'without number'); A=A[~m]
A=A.drop_duplicates(['filefracday','ccdid','qid']).reset_index(drop=True); print(len(A),A.obsdate.str[:10].value_counts().to_dict())
from astropy.io import fits; from astropy.wcs import WCS
def hdr(r):
    f=r.filefracday; u=f'https://irsa.ipac.caltech.edu/ibe/data/ztf/products/sci/{f[:4]}/{f[4:8]}/{f[8:]}/ztf_{f}_{int(r.field):06d}_zr_c{int(r.ccdid):02d}_o_q{int(r.qid)}_sciimg.fits'
    for k in range(4):
        try:
            b=requests.get(u,headers={'Range':'bytes=0-57599'},timeout=25).content; h=fits.Header.fromstring(b[:b.find(b'END'+b' '*77)+80].decode('latin1')); 
            w=WCS(h); q=w.all_pix2world([[0,0],[h['NAXIS1'],0],[h['NAXIS1'],h['NAXIS2']],[0,h['NAXIS2']]],0); return [v for p in q for v in p]
        except Exception as e: er=repr(e)[:80]
    return [np.nan]*8
from concurrent.futures import ThreadPoolExecutor as TP
M=A[A.field.astype(int).isin([695,1693,651,1648])|True]
with TP(8) as ex: C=list(ex.map(hdr,[r for r in M.itertuples()]))
M=M.assign(**{k:[c[i] for c in C] for i,k in enumerate(['ra1','dec1','ra2','dec2','ra3','dec3','ra4','dec4'])},filtercode='zr',imgtypecode='o'); M=M.dropna(subset=['ra1']); M.to_csv('.cache/ztf_known.csv',index=False); print(len(M),M.groupby(['field']).size().to_dict())

# ── cell 9 · run_6f8q7t7kh726m8fsn7x9amphjj · succeeded ─────────────────────────────────────────────
S3_={k:g.filefracday.unique().tolist() for k,g in M.groupby('field')}; 
ex6=[f for f in S3_['695'] if f[:8] in('20250817','20250921','20260119')]; ex9=S3_['1693']; print(ex6,ex9)
from types import SimpleNamespace as NS
def full(a):
    f,fld,c,q=a; u=f'https://irsa.ipac.caltech.edu/ibe/data/ztf/products/sci/{f[:4]}/{f[4:8]}/{f[8:]}/ztf_{f}_{int(fld):06d}_zr_c{c:02d}_o_q{q}_sciimg.fits'; er=None
    for k in range(6):
        try:
            b=requests.get(u,headers={'Range':'bytes=0-57599'},timeout=25); assert b.status_code in(200,206),b.status_code; b=b.content; h=fits.Header.fromstring(b[:b.find(b'END'+b' '*77)+80].decode('latin1')); w=WCS(h); z=w.all_pix2world([[0,0],[h['NAXIS1'],0],[h['NAXIS1'],h['NAXIS2']],[0,h['NAXIS2']]],0)
            return dict(filefracday=f,obsdate=h.get('SHUTOPEN',h.get('OBSDATE',f)),field=int(fld),ccdid=c,qid=q,seeing=h['SEEING'],maglimit=h['MAGLIM'],filtercode='zr',imgtypecode='o',**{f'{n}{i+1}':z[i][j] for i in range(4) for j,n in enumerate(('ra','dec'))})
        except Exception as e: er=repr(e)[:80]; time.sleep(1+k)
    return dict(err=er)
J=[(f,695,c,q) for f in ex6 for c in(6,7,8,10,11,12,14,15,16) for q in(1,2,3,4)]+[(f,1693,c,q) for f in set(ex9) for c in(12,15,16) for q in(1,2,3,4)]
have=set(zip(M.filefracday,M.field.astype(int),M.ccdid.astype(int),M.qid.astype(int))); J=[j for j in J if j not in have]
with TP(8) as ex: R=list(ex.map(full,J))
Z=pd.DataFrame([r for r in R if 'err' not in r]); print(len(J),len(Z),[r for r in R if 'err' in r][:2])
U=pd.concat([M,Z]); 
for c in ('field','ccdid','qid','seeing','maglimit'): U[c]=pd.to_numeric(U[c])
U['field']=U.field.astype(int);U['ccdid']=U.ccdid.astype(int);U['qid']=U.qid.astype(int); U.to_csv('.cache/ztf_known.csv',index=False); print(len(U))
s=open('.cache/v29lib.py').read()
if 'ZK=' not in s:
    s+='''
ZK=pd.read_csv('.cache/ztf_known.csv',dtype={'filefracday':str})
def ztflist(ra,dec):
    """IRSA's ZTF photo search was down: use the photos known from earlier hunts that cover the spot"""
    k=np.array([bool(inside(np.zeros((1,2)),r,ra,dec,-0.10)[0]) for _,r in ZK.iterrows()]); d=ZK[k&(ZK.seeing<2.3)&(ZK.maglimit>20)].copy(); d['score']=d.maglimit-.8*d.seeing
    return d.sort_values('score',ascending=False).reset_index(drop=True)
'''
    open('.cache/v29lib.py','w').write(s)
py=sys.executable
PR=[subprocess.Popen([py,'.cache/patch29.py',str(i)],stdout=open(f'.cache/p{i}.out','w'),stderr=subprocess.STDOUT,start_new_session=True) for i in range(5)]

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=9, names="R c dec f k ra", back=0)

# ── cell 10 · run_pmrddvnd88hc50r3ephcgex0s0 · succeeded ────────────────────────────────────────────
import os,pickle,glob,pandas as pd,numpy as np
os.chdir(os.environ['CS_WORKDIR']+'/.cache'); R=[pickle.load(open(f,'rb')) for f in glob.glob('pk/*.pkl')]
c=pd.concat([r[2] for r in R]); print(len(R),sum(r[0] for r in R),sum(r[1] for r in R),len(c)); k=c[(c.n24>=3)]; k=k.assign(d1=k.n1-k.w1,d2=k.n2-k.w2)
print(k.sort_values('w1')[['ra','dec','n','w1','w2','n1','n2','d1','d2','n24','near_bright','patch']].round(3).to_string())

# ── Back in the earlier Python, with its variables as cell 9 left them ──
__variables__(keep=0, names="A C D J K L L2 M NS P PR R S3_ SkyCoord TP U W WCS Z b c ch cur d dec done e ex ex6 ex9 f ffd fits fr full g glob h have hdr hp i io j json k left m math near new np ns o os p pd pickle py q ra random re requests rng s shutil src subprocess sys time u v x y", back=9)

# ── cell 11 · run_a7yx528evkp5pt9g8m65fm983j · succeeded ────────────────────────────────────────────
open('hist.py','w').write('''import sys,os
sys.path.insert(0,os.getcwd())
from gone import *
def hist(RA,DE,rad=14/60,tag=None):
    pix=int(hp.ang2pix(32,RA,DE,nest=True,lonlat=True))
    def y(k):
        d=load(pix,k,["ra","dec","w1mpro","w2mpro","w1sigmpro","w2sigmpro","mjd","qual_frame","cc_flags","scan_id","frame_num"]); x=(d.ra-RA)*np.cos(np.radians(DE)); r=np.hypot(x,d.dec-DE); return d[r<rad].assign(year=k,s=r*3600)
    with ThreadPoolExecutor(6) as ex: D=pd.concat(ex.map(y,range(1,12)))
    if tag: D.to_pickle(f'nbw_{tag}.pkl')
    H=D[(D.s<3)&(D.qual_frame>0)].sort_values('mjd'); H=H.assign(visit=(H.mjd.diff()>30).cumsum()); return D,H.groupby('visit').agg(mjd=('mjd','median'),n=('mjd','size'),w1=('w1mpro','median'),w2=('w2mpro','median'),s=('s','median')).round(3)
if __name__=='__main__':
    D,h=hist(float(sys.argv[1]),float(sys.argv[2]),tag=sys.argv[3]); print(sys.argv[3]); print(h.to_string())
''')
os_=subprocess.run
Q=[subprocess.Popen([py,'hist.py',*a],cwd='.cache' if os.path.exists('.cache') else '.',stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True) for a in (('23.458','30.878','m33'),('130.475','16.112','c130'))] if os.path.exists('hist.py') and False else None
import shutil; shutil.move('hist.py','.cache/hist.py')
Q=[subprocess.Popen([py,'hist.py',*a],cwd='.cache',stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True) for a in (('23.458','30.878','m33'),('130.475','16.112','c130'))]
for q in Q: print(q.communicate()[0])

# ── cell 12 · run_wgshewx9rktzww30ynk4qz1avh · succeeded ────────────────────────────────────────────
o,S,D=__import__('pickle').load(open('.cache/vanish29/patch4.pkl','rb'))
f=o[o.flag]; print(len(f),(f.dmag>90).sum()); import numpy as np
print(f.sort_values('rMeanPSFMag')[['raMean','decMean','nr','gMeanPSFMag','rMeanPSFMag','iMeanPSFMag','n_new','dmag']].round(4).head(30).to_string()); print(f.rMeanPSFMag.describe(), (o.checked&(o.rMeanPSFMag<18.5)).sum(), (o.flag&(o.rMeanPSFMag<18.5)).sum())
print(S[['filefracday','ccdid','qid','ncal','offset']].to_string())

# ── cell 13 · run_1s8tf13n8qs57ztsjqgs7drjx6 · succeeded ────────────────────────────────────────────
open('.cache/p4img.py','w').write('''
import sys,pickle; exec(open('.cache/v29lib.py').read())
o,S,D=pickle.load(open(CACHE+'/patch4.pkl','rb')); ra0,de0=10.77,41.285; n=1800; px=0.5/3600
u=f'https://alasky.cds.unistra.fr/hips-image-services/hips2fits?hips=CDS/P/PanSTARRS/DR1/r&ra={ra0}&dec={de0}&fov={n*px}&width={n}&height={n}&projection=TAN&format=fits'
b=get(u,'ps1_field4.fits',timeout=100,check=isfits); h=fits.open(io.BytesIO(b)); w=WCS(h[0].header).celestial; a=np.squeeze(h[0].data).astype(float); print(a.shape,np.nanpercentile(a,[1,50,99]))
S2=S[(S.ccdid==11)&(S.qid==4)].reset_index(drop=True).iloc[:4]
with ThreadPoolExecutor(4) as ex: N=list(ex.map(lambda r:getbig(base(r)+'sciimg.fits',sname(r)),[r for _,r in S2.iterrows()]))
yy,xx=np.mgrid[:n,:n]; R_,D_=w.all_pix2world(xx,yy,0); I=[]
from scipy.ndimage import gaussian_filter
A=np.nan_to_num(a,nan=np.nanmedian(a)); I.append(gaussian_filter(A,1.25/2.355*2*1.3))
for p in N:
    F=Fr(os.path.basename(p)); x,y=F.w.all_world2pix(R_,D_,0); im=np.nan_to_num(F.im,nan=np.nanmedian(F.im)); I.append(map_coordinates(im,[y,x],order=1,cval=np.nan))
np.save(CACHE+'/f4.npy',np.array(I,dtype='f4'))
x,y=w.all_world2pix(o.raMean.values,o.decMean.values,0); q=(x>20)&(x<n-20)&(y>20)&(y<n-20); k=o[q].copy(); x,y=x[q],y[q]; M=[]
g=np.arange(-12,13); GY,GX=np.meshgrid(g,g,indexing='ij')
for im in I:
    v=[]
    for a_,b_ in zip(x,y):
        ix,iy=int(round(a_)),int(round(b_)); c=im[iy-12:iy+13,ix-12:ix+13]; r=np.hypot(GX-(a_-ix),GY-(b_-iy)); an=(r>6)&(r<10); v.append(np.nanmean(c[r<2.5])-np.nanmedian(c[an]))
    M.append(v)
M=np.array(M); ok=(k.rMeanPSFMag.between(16,19)&~k.flag&k.checked).values; Q=np.array([m/M[0]/np.nanmedian((m/M[0])[ok&(M[0]>0)]) for m in M[1:]]); k['ratio']=np.nanmedian(Q,0); k['ps']=M[0]; k['sc']=Q.std(0)
# expected core light for the listed brightness
e=np.nanmedian((M[0]*10**(.4*k.rMeanPSFMag))[ok]); k['ps_over_list']=M[0]*10**(.4*k.rMeanPSFMag)/e
k.to_pickle(CACHE+'/p4img.pkl'); f=k[k.flag]; print(len(f), 'in field; true light in old picture less than 40% of the listed:',(f.ps_over_list<.4).sum())
z=f[f.ps_over_list>=.25]; print(z.sort_values('ratio')[['raMean','decMean','rMeanPSFMag','dmag','ps_over_list','ratio','sc']].round(3).to_string())
print('unflagged checked',ok.sum(),np.nanpercentile(k.ratio[ok],[1,5,50,95,99]), 'flag ratio pct',np.nanpercentile(f.ratio,[5,50,95]))
''')
p4=subprocess.Popen([py,'.cache/p4img.py'],stdout=open('.cache/p4img.out','w'),stderr=subprocess.STDOUT)
time.sleep(15)
m=open('.cache/p4img.out').read(); print(m)

# ── cell 14 · run_k0h5pv7k4pjmsrg29c6rjyk6kc · succeeded ────────────────────────────────────────────
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
I=np.load('.cache/vanish29/f4.npy'); k=pd.read_pickle('.cache/vanish29/p4img.pkl'); z=k[k.flag&(k.ps_over_list>.25)&(k.ratio<.56)].sort_values('ratio').head(20)
ra0,de0=10.77,41.285
from astropy.wcs import WCS
w=WCS(naxis=2); w.wcs.ctype=['RA---TAN','DEC--TAN']; w.wcs.crval=[ra0,de0]; w.wcs.cdelt=[-.5/3600,.5/3600]; w.wcs.crpix=[900.5,900.5]
fig,ax=plt.subplots(5,12,figsize=(18,8))
for j,(_,q) in enumerate(z.iterrows()):
    x,y=w.all_world2pix(q.raMean,q.decMean,0); x,y=int(round(float(x))),int(round(float(y)))
    for m in range(3):
        a=ax[j//4,(j%4)*3+m]; c=I[m if m<2 else 3][y-25:y+26,x-25:x+26]; s0=np.nanpercentile(c,20); pk=np.nanpercentile(c,99); a.imshow((c-s0)/(pk-s0),origin='lower',cmap='gray',vmin=-.1,vmax=1.1); a.add_patch(plt.Circle((25,25),6,fill=False,ec='r')); a.set_xticks([]);a.set_yticks([]); a.set_title(f'{q.name} {q.ratio:.2f}' if m==1 else ('PS1' if m==0 else 'z2'),fontsize=7)
plt.tight_layout(); plt.savefig('.cache/p4look.png',dpi=75); plt.close()
print(z[['raMean','decMean','gMeanPSFMag','rMeanPSFMag','iMeanPSFMag','ratio','sc']].round(4).to_string())

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=14, names="R c dec f k pk ra", back=0)

# ── cell 15 · run_16s8anfpen7mpfm0byfszkxex5 · succeeded ────────────────────────────────────────────
import os,pickle,glob,pandas as pd,numpy as np
os.chdir(os.environ['CS_WORKDIR']+'/.cache'); R=[pickle.load(open(f,'rb')) for f in glob.glob('pk/*.pkl')]
c=pd.concat([r[2] for r in R]); print(len(R),sum(r[0] for r in R),len(c)); k=c[(c.n24>=3)]; k=k.assign(d1=k.n1-k.w1,d2=k.n2-k.w2)
print(k.sort_values('w1')[['ra','dec','n','w1','w2','n1','n2','d1','d2','n24','patch']].round(3).to_string())

# ── Back in the earlier Python, with its variables as cell 14 left them ──
__variables__(keep=0, names="A C D I J K L L2 M NS P PR Q R S S3_ SkyCoord TP U W WCS Z a ax b c ch cur d de0 dec done e ex ex6 ex9 f ffd fig fits fr full g glob h have hdr hp i io j json k left m math matplotlib near new np ns o os os_ p p4 pd pickle pk plt py q ra ra0 random re requests rng s s0 shutil src subprocess sys time u v w x y z", back=14)

# ── cell 16 · run_6qb4bc7n7zrew6y75dm4fr3e0k · succeeded ────────────────────────────────────────────
open('.cache/per.py','w').write('''
import sys,os,pandas as pd,numpy as np
D=pd.read_pickle('nbw_m33.pkl'); H=D[(D.s<3)&(D.qual_frame>0)].sort_values('mjd'); print(H.w1mpro.count(),H.w1sigmpro.median())
t=H.mjd.values
for b in ('w1mpro','w2mpro'):
    m=H[b].values.astype(float); ok=np.isfinite(m); P=np.arange(1000,2600,10); c=[]
    for p in P:
        f=2*np.pi*t[ok]/p; A=np.c_[np.ones(ok.sum()),np.cos(f),np.sin(f),np.cos(2*f),np.sin(2*f)]; r=m[ok]-A@np.linalg.lstsq(A,m[ok],rcond=None)[0]; c.append((r**2).mean())
    c=np.array(c); i=c.argmin(); print(b,'best P',P[i],'rms',c[i]**.5,'flat rms',m[ok].std(),'range within 20%',P[c<1.2*c[i]][[0,-1]])
''')
print(subprocess.run([py,'per.py'],cwd='.cache',capture_output=True,text=True))

# ── cell 17 · run_b53dgaen7x2e4qxj79efkvbrrw · succeeded ────────────────────────────────────────────

import os,glob,io,requests,concurrent.futures as cf
fn=max(glob.glob('/tmp/o*.txt'),key=os.path.getsize); S=pd.read_csv(fn,low_memory=False); S.to_pickle('.cache/sha_m33.pkl')
print(S.shape); print(S.groupby(['instrument_name','energy_bandpassname','calib_level','dataproduct_subtype'],dropna=False).size().to_string())
I=S[S.instrument_name.astype(str).str.contains('IRAC')]
print(I[['access_url','calib_level','dataproduct_subtype','obs_id','proposal_id','t_exptime']].drop_duplicates(['dataproduct_subtype','calib_level']).to_string())

# ── cell 18 · run_4cmm1hmam5cahsmvkkq56wr655 · succeeded ────────────────────────────────────────────

open('.cache/irac.py','w').write('''
import pandas as pd,numpy as np,requests,io,os,sys,warnings
from astropy.io import fits; from astropy.wcs import WCS; from astropy.time import Time
from concurrent.futures import ThreadPoolExecutor
from photutils.aperture import CircularAperture,CircularAnnulus,aperture_photometry,ApertureStats
warnings.filterwarnings('ignore')
S=pd.read_pickle('.cache/sha_m33.pkl'); I=S[S.instrument_name.eq('IRAC')&S.access_url.str.contains('_maic.fits')&S.energy_bandpassname.isin(['IRAC1','IRAC2'])].drop_duplicates('access_url')
os.makedirs('.cache/irac',exist_ok=True)
RA,DE=23.4578,30.87818
def get(u):
    f='.cache/irac/'+u.split('/')[-1]
    if not os.path.exists(f):
        for k in range(4):
            try: b=requests.get(u,timeout=60); b.raise_for_status(); open(f,'wb').write(b.content); break
            except Exception as e: er=e
        else: return None
    return f
N=pd.read_pickle('.cache/nbw_m33.pkl')
# comparison stars: bright sources seen in the WISE lists near the star
g=N[(N.s<400)&(N.w1mpro<14.5)&(N.w1mpro>10.5)].copy(); g['k']=(g.ra*1800).round().astype(int).astype(str)+'_'+(g.dec*1800).round().astype(int).astype(str)
c=g.groupby('k').agg(ra=('ra','median'),dec=('dec','median'),n=('ra','size'),w1=('w1mpro','median'),sd=('w1mpro','std')).query('n>60&sd<0.12').reset_index(drop=True)
def one(r):
    u,b,prop=r; f=get(u)
    if f is None: return []
    h=fits.open(f); H=h[0].header; d=h[0].data.astype(float); w=WCS(H); ny,nx=d.shape; out=[]
    px=abs(w.wcs.cd[0,0] if w.wcs.has_cd() else w.wcs.cdelt[0]) if 0 else np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3600
    for i,(a,e) in enumerate([(RA,DE)]+list(zip(c.ra,c.dec))):
        x,y=w.all_world2pix(a,e,0)
        if not(12<x<nx-13 and 12<y<ny-13): continue
        q=1.5/px; yy,xx=np.mgrid[0:ny,0:nx][:, int(y-q-1):int(y+q+2),int(x-q-1):int(x+q+2)]; z=d[int(y-q-1):int(y+q+2),int(x-q-1):int(x+q+2)]
        if not np.isfinite(z).all(): continue
        zz=np.clip(z-np.median(z),0,None); x1,y1=(xx*zz).sum()/zz.sum(),(yy*zz).sum()/zz.sum()
        ap=CircularAperture((x1,y1),2.4/px); an=CircularAnnulus((x1,y1),4.8/px,8.4/px); bg=ApertureStats(d,an).median; s=aperture_photometry(d,ap)['aperture_sum'][0]-bg*ap.area
        out.append(dict(i=i,band=b,mjd=H.get('MJDMEAN') or H.get('MJD_OBS') or Time(H['DATE_OBS']).mjd,f=s*23.5045*px**2,exp=H.get('EXPTIME'),prop=prop,file=os.path.basename(f),off=np.hypot(x1-x,y1-y)*px))
    return out
with ThreadPoolExecutor(12) as ex: R=[q for v in ex.map(one,zip(I.access_url,I.energy_bandpassname,I.proposal_id)) for q in v]
D=pd.DataFrame(R); D.to_pickle('.cache/irac_m33.pkl'); c.to_pickle('.cache/irac_comp.pkl'); print(len(I),len(D),len(c))
t=D[D.i==0].sort_values('mjd').copy(); t['mag']=-2.5*np.log10(t.f/1e6/t.band.map({'IRAC1':280.9,'IRAC2':179.7})); print(t[['band','mjd','f','mag','exp','prop','off','file']].round(2).to_string())
''')
p=subprocess.Popen([open('/tmp/py').read().strip(),'.cache/irac.py'],stdout=open('.cache/irac.out','w'),stderr=subprocess.STDOUT,start_new_session=True)
os.makedirs('.cache/spx',exist_ok=True); import shutil; shutil.copy('./supernova-hunt/spectra/s3cut.py','.cache/spx/s3cut.py')
s3=pd.read_csv('/tmp/s3.csv'); print(s3.iloc[0].to_dict()); print(s3.calib_level.value_counts(), s3.t_min.min(),s3.t_min.max())
time.sleep(45); print(open('.cache/irac.out').read()[-9000:])

# ── cell 19 · run_m6mhh03g9kwtz5yeej9rjfhc8q · succeeded ────────────────────────────────────────────

m=pd.read_pickle('.cache/nbw_m33.pkl')
t=[l.split() for l in open('/tmp/t3') if l[0] not in '\\|']
a=pd.DataFrame([(float(x[4]),float(x[5]),float(x[6]),float(x[7]),float(x[8])) for x in t if 'null' not in x[4:9]],columns='mjd w1 e1 w2 e2'.split())
a['v']=(a.sort_values('mjd').mjd.diff()>30).cumsum(); print(a.groupby('v').agg(mjd=('mjd','median'),n=('mjd','size'),w1=('w1','median'),w2=('w2','median')).round(3))
g=m[(m.s<3)&(m.qual_frame>0)].sort_values('mjd'); g['v']=(g.mjd.diff()>30).cumsum()+10
V=pd.concat([a[['mjd','w1','w2','v']],g.rename(columns=dict(w1mpro='w1',w2mpro='w2'))[['mjd','w1','w2','v']]]).groupby('v').agg(mjd=('mjd','median'),n=('mjd','size'),w1=('w1','median'),w2=('w2','median'),s1=('w1','std'),s2=('w2','std')).reset_index(drop=True)
V['e1']=V.s1*1.25/np.sqrt(V.n); V['e2']=V.s2*1.25/np.sqrt(V.n); V.to_csv('.cache/m33_wise.csv',index=False); print(V.round(3).to_string())
def fit(t,y,e,nh=2,P=None):
    P=np.arange(300,4000,5) if P is None else P; out=[]
    for p in P:
        A=np.column_stack([np.ones_like(t)]+[f(2*np.pi*k*(t-58000)/p) for k in range(1,nh+1) for f in (np.sin,np.cos)])/e[:,None]; c,*_=np.linalg.lstsq(A,y/e,rcond=None); out.append((((A@c-y/e)**2).sum(),c))
    return P,np.array([o[0] for o in out]),[o[1] for o in out]
for b in '12':
    e=np.hypot(V['e'+b],.05).values
    for nh in (1,2):
        P,x,c=fit(V.mjd.values,V['w'+b].values,e,nh); i=x.argmin(); x0=(((V['w'+b]-np.average(V['w'+b],weights=e**-2))/e)**2).sum(); s=x.min()/(len(V)-2*nh-2); ok=P[x<x.min()+s]; print('W'+b,nh,'P',P[i],ok.min(),ok.max(),'chi2',x.min().round(1),'flat',x0.round(1),'n',len(V))

# ── cell 20 · run_99x7hqy04cjdvydhrb3cjpcedv · succeeded ────────────────────────────────────────────

L=[l for l in open('/tmp/cwg') if l[0]!='|']; rows=[l.split() for l in L]
cw=pd.DataFrame([(float(r[0]),float(r[1]),float(r[4]),float(r[5]) if r[5]!='null' else np.nan) for r in rows],columns=['ra','dec','w1','w2'])
cw['sep']=np.hypot((cw.ra-23.4578)*np.cos(np.radians(30.878)),cw.dec-30.87818)*3600
print(cw.sort_values('sep').head(12).round(4).to_string())
nb=cw[(cw.sep>4.5)&(cw.w1<15.5)].sort_values('sep')
for t in ('m33','m33b'): nb.to_csv(f'.cache/nb_{t}.csv',index=False)
pr=[subprocess.Popen([open('/tmp/py').read().strip(),'.cache/spfit28.py',t,'23.4578','30.87818','[]'],stdout=open(f'.cache/spf_{t}.out','w'),stderr=subprocess.STDOUT) for t in ('m33','m33b')]
[p.wait(80) for p in pr]
for t in ('m33','m33b'): print(open(f'.cache/spf_{t}.out').read()[-400:])
X=pd.concat([pd.read_csv(f'.cache/spx_{t}.csv') for t in ('m33','m33b')]); X['ep']=pd.cut(X.mjd,[60000,60950,61150,61400],labels=['2025 Jul-Aug','2026 Jan-Feb','2026 Jul-Aug'])
z={'W1':(2.9,3.8,306.68),'W2':(4.1,5.0,170.66)}
for e,g in X.groupby('ep',observed=True):
    print(e,len(g),g.mjd.min().round(1),g.mjd.max().round(1),{b:(round(-2.5*np.log10(np.nanmean([h.f.median() for _,h in g[(g.lam>a)&(g.lam<c)].groupby(((g.lam-a)/.1).astype(int))])/1000/zz),2),int(((g.lam>a)&(g.lam<c)).sum())) for b,(a,c,zz) in z.items()})
B=X.assign(b=(X.lam/.2).round()*.2).groupby(['ep','b'],observed=True).agg(f=('f','median'),sd=('f','std'),n=('f','size'),e=('e','median')).reset_index(); print(B.pivot(index='b',columns='ep',values=['f','n','sd']).round(2).to_string())

# ── cell 21 · run_zx2729zcva5tgk2dhh2ym3dd1n · succeeded ────────────────────────────────────────────

# control 1: steady neighbours in the same lists; control 2: period search on all data
m=pd.read_pickle('.cache/nbw_m33.pkl'); g=m[(m.qual_frame>0)&(m.s<840)&(m.w1mpro<14.6)].copy()
g['k']=(g.ra*1200).round().astype(int).astype(str)+'_'+(g.dec*1200).round().astype(int).astype(str)
g['v']=np.digitize(g.mjd,V.mjd[3:].values+60)
r=[]
for k,h in g.groupby('k'):
    if len(h)<150: continue
    q=h.groupby('v').w1mpro.median(); r.append((k,h.ra.median(),h.dec.median(),h.s.median(),h.w1mpro.median(),len(h),q.max()-q.min(),q.std()))
C=pd.DataFrame(r,columns='k ra dec s w1 n range sd'.split()).sort_values('range',ascending=False); C.to_csv('.cache/m33_controls.csv',index=False)
print(len(C),C.range.describe().round(3).to_string()); print(C.head(8).round(4).to_string())
S3=pd.read_pickle('.cache/irac_m33.pkl'); cc=pd.read_pickle('.cache/irac_comp.pkl')
S3['mag']=-2.5*np.log10(S3.f/1e6/S3.band.map({'IRAC1':280.9,'IRAC2':179.7}))
s0=S3[S3.i==0]; ks=set(s0.file); c=S3[(S3.i>0)&S3.file.isin(ks)]; n=c.groupby(['i','band']).mag.agg(['size','std','max','min']); n['rng']=n['max']-n['min']; n=n[n['size']==6]; print('Spitzer comps',n.groupby('band').rng.describe().round(3).to_string())
# WISE minus IRAC colour offsets from comparison stars
w=pd.read_pickle('.cache/nbw_m33.pkl'); off=[]
for i in c.i.unique():
    ra,de=cc.ra[i-1],cc.dec[i-1]; h=w[(np.hypot((w.ra-ra)*.858,w.dec-de)*3600<2)]; off.append((h.w1mpro.median()-c[(c.i==i)&(c.band=='IRAC1')].mag.median(),h.w2mpro.median()-c[(c.i==i)&(c.band=='IRAC2')].mag.median()))
print('W1-I1, W2-I2 comp medians',np.nanmedian(off,0),np.nanstd(off,0),len(off))

# ── cell 22 · run_p0ye3s71yrrpgjsasncv5edmtp · succeeded ────────────────────────────────────────────

# ---- all epochs, W1-like: WISE + Spitzer(3.6) + SPHEREx synthetic
ir=s0.pivot_table(index='mjd',columns='band',values='mag').reset_index().sort_values('mjd')
# small visit corrections from the comparison stars
c0=c.assign(v=c.mjd.round(-0)); med=c.groupby('i').mag.transform; c0['d']=c.mag-c.groupby(['i','band']).mag.transform('median'); zp=c0.groupby(['v','band']).d.median().unstack(); print(zp.round(3).to_string())
ir.columns=['mjd','i1','i2']; ir['i1']-=zp.IRAC1.values; ir['i2']-=zp.IRAC2.values; print(ir.round(3).to_string())
def sph(e):
    g=X[X.ep==e]; o=[g.mjd.median()]
    for b,(a,cc_,zz) in z.items():
        q=g[(g.lam>a)&(g.lam<cc_)]; k=((q.lam-a)/.1).astype(int); rng_=np.random.default_rng(1); bs=[]
        for _ in range(300):
            s=q.sample(len(q),replace=True,random_state=rng_.integers(1<<31)); bs.append(-2.5*np.log10(s.groupby(((s.lam-a)/.1).astype(int)).f.median().mean()/1000/zz))
        o+=[-2.5*np.log10(q.groupby(k).f.median().mean()/1000/zz),np.std(bs)]
    return o
SP=pd.DataFrame([sph(e) for e in ['2025 Jul-Aug','2026 Jan-Feb','2026 Jul-Aug']],columns=['mjd','w1','e1','w2','e2']); print(SP.round(3).to_string())
# ---- blind forecast: fit 2014-2024 only, 2 harmonics
N_=V.iloc[3:]; rows=[]
def des(t,p,nh): return np.column_stack([np.ones_like(t)]+[f(2*np.pi*k*(t-58000)/p) for k in range(1,nh+1) for f in (np.sin,np.cos)])
for b in '12':
    e=np.hypot(N_['e'+b],.05).values
    for nh in (1,2):
        P,x,co=fit(N_.mjd.values,N_['w'+b].values,e,nh,np.arange(900,2400,5)); i=x.argmin(); s=x[i]/(22-2*nh-2); ok=P[x<x[i]+s]
        f=lambda t:des(np.asarray(t,float),P[i],nh)@co[i]
        print(f'W{b} nh{nh} 2014-24 only P={P[i]} ({ok.min()}-{ok.max()}); forecast vs seen 2010-11:',f(V.mjd[:3]).round(2),V['w'+b][:3].round(2).values,' SPHEREx:',f(SP.mjd).round(2),SP['w'+b].round(2).values,' Spitzer:',f(ir.mjd).round(2),ir['i'+b].round(2).values)

# ── cell 23 · run_zbz0xng57qassgkzvac58ayz8f · succeeded ────────────────────────────────────────────

# finer spectrum in the bright visit of 2026 and the faint visit of 2025
for e in ['2026 Jul-Aug','2025 Jul-Aug','2026 Jan-Feb']:
    g=X[X.ep==e].copy(); g['b']=np.floor(g.lam/.1)*.1+.05; q=g.groupby('b').apply(lambda h:pd.Series(dict(f=np.average(h.f,weights=h.e**-2),e=max((h.e**-2).sum()**-.5,h.f.std()/np.sqrt(len(h)) if len(h)>2 else 0),n=len(h))),include_groups=False)
    print(e,' '.join(f'{b:.2f}:{r.f:.2f}±{r.e:.2f}({int(r.n)})' for b,r in q.iterrows()))

# ── cell 24 · run_tvykpg24qc4banen2fa5tdwz4f · succeeded ────────────────────────────────────────────

from scipy.optimize import minimize
tall=np.r_[V.mjd.values,SP.mjd.values]; yall=np.r_[V.w1.values,SP.w1.values]; eall=np.hypot(np.r_[V.e1,SP.e1],.05)
tr=np.zeros(len(tall),bool); tr[3:25]=True; te=~tr
def cov(t,lt,ls,e): return np.exp(2*ls)*np.exp(-np.abs(t[:,None]-t)/np.exp(lt))+np.diag(e**2)
def nll(p,t,y,e):
    K=cov(t,p[0],p[1],e); L=np.linalg.cholesky(K); o=np.ones_like(t); a=np.linalg.solve(L,y); b=np.linalg.solve(L,o); m_=(a@b)/(b@b); r_=a-m_*b; return .5*r_@r_+np.log(np.diag(L)).sum()+.5*np.log(b@b)
best=min((minimize(nll,x0,args=(tall,yall,eall),method='Nelder-Mead',bounds=[(3,9),(-4,2)]) for x0 in [(5,-.5),(6,-.5),(7,0)]),key=lambda q:q.fun); print('random walk fit tau d',np.exp(best.x[0]),'sigma',np.exp(best.x[1]))
PG=np.arange(900,2400,15); DS=[des(tall,p,1) for p in PG]; PI=[np.linalg.pinv(D_[tr]/eall[tr,None]) for D_ in DS]
def stat(y):
    b_=(1e99,)
    for D_,Q in zip(DS,PI):
        c_=Q@(y[tr]/eall[tr]); r_=((D_[tr]@c_-y[tr])/eall[tr])**2; s_=r_.sum()
        if s_<b_[0]: b_=(s_,D_@c_)
    flat=(((y[tr]-np.average(y[tr],weights=eall[tr]**-2))/eall[tr])**2).sum(); rms=np.sqrt(np.mean((b_[1][te]-y[te])**2)); return 1-b_[0]/flat,rms,rms/np.std(y)
o=stat(yall); print('star: explained share',o[0],'forecast rms on 6 unseen visits',o[1],'relative',o[2])
rg=np.random.default_rng(29); nS=4000; L=np.linalg.cholesky(cov(tall,*best.x,eall)); Y=(L@rg.normal(size=(len(tall),nS))).T
Z=np.array([stat(y) for y in Y]); print('random: share explained as well',(Z[:,0]>=o[0]).mean(),'; explained AND forecast as good (relative)',((Z[:,0]>=o[0])&(Z[:,2]<=o[2])).sum(),'of',nS,'; explained AND forecast rms',((Z[:,0]>=o[0])&(Z[:,1]<=o[1])).sum())
import glob
h=pd.read_csv('./erupt-hunt-17/tables/control_histories.csv'); print(h.head(3).to_string(), h.shape)
# all-epoch fit with Spitzer included (offset -0.15 for the redder band unknown: free offset)
P_=np.arange(1300,1700,5); T_=np.r_[tall,ir.mjd]; Y_=np.r_[yall,ir.i1]; E_=np.r_[eall,np.full(6,.1)]; isS=np.r_[np.zeros(len(tall)),np.ones(6)]
for nh in (1,2):
    q=[]
    for p in P_:
        A=np.column_stack([des(T_,p,nh),isS])/E_[:,None]; c_,*_=np.linalg.lstsq(A,Y_/E_,rcond=None); q.append((((A@c_-Y_/E_)**2).sum(),np.std((A@c_*E_-Y_)),c_[-1]))
    i=int(np.argmin([a[0] for a in q])); print('all 21 years nh',nh,'P',P_[i],'rms mag',q[i][1],'offset',q[i][2])

# ── cell 25 · run_vxaa54bk0d946jwra8cs5gwd0r · failed — kept as far as the statement that failed in the chat, since later cells may use what it set before that; a re-run prints its error and goes on ──
try:

    rows=pd.read_pickle('.cache/vanish29/p4img.pkl'); print(type(rows), getattr(rows,'columns',None)); print(np.load('.cache/f4.npy',allow_pickle=True).shape)
except Exception:
    __import__("builtins").print("cell 25 failed; going on:", __import__("builtins").ascii(__import__("sys").exc_info()[1]))

# ── cell 26 · run_en6rpfnzq7ht544zn23053knbt · succeeded ────────────────────────────────────────────

import shutil
O='out29/'; T=O+'tables/'; os.makedirs(T,exist_ok=True)
yr=lambda m:2000+(np.asarray(m)-51544.5)/365.25
rowsB=[]
for _,r in V.iterrows():
    tel='AllWISE 2010-11' if r.mjd<56000 else 'NEOWISE'
    rowsB.append(dict(mjd=r.mjd,telescope=tel,readings=int(r.n),mag_3p4um=r.w1,err_3p4um=r.e1,mag_4p6um=r.w2,err_4p6um=r.e2))
for _,r in ir.iterrows(): rowsB.append(dict(mjd=r.mjd,telescope='Spitzer IRAC (3.6 and 4.5 um)',readings=1,mag_3p4um=r.i1,err_3p4um=.06,mag_4p6um=r.i2,err_4p6um=.08))
for _,r in SP.iterrows(): rowsB.append(dict(mjd=r.mjd,telescope='SPHEREx (averaged over the WISE bands)',readings=None,mag_3p4um=r.w1,err_3p4um=r.e1,mag_4p6um=r.w2,err_4p6um=r.e2))
B_=pd.DataFrame(rowsB).sort_values('mjd'); B_.insert(1,'year',yr(B_.mjd)); B_.round(3).to_csv(T+'brightness_all_telescopes.csv',index=False)
C.rename(columns=dict(s='arcsec_from_star',w1='mag_3p4um',n='readings',range='range_of_visit_medians')).drop(columns='k').round(4).to_csv(T+'neighbours.csv',index=False)
pd.DataFrame(Z,columns=['explained_share','forecast_rms_mag','forecast_rms_over_scatter']).assign(kind='random').pipe(lambda d:pd.concat([pd.DataFrame([[*o,'the star']],columns=d.columns),d])).round(4).to_csv(T+'random_light_curves.csv',index=False)
X.assign(year=yr(X.mjd)).rename(columns=dict(lam='wavelength_um',f='light_mJy',e='err_mJy',ep='visit'))[['mjd','year','visit','wavelength_um','light_mJy','err_mJy']].round(4).to_csv(T+'spherex_by_image.csv',index=False)
# cycle fit to all infrared visits (WISE + SPHEREx), 1 and 2 waves, bootstrap error on the period
for b in '12':
    yy_=np.r_[V['w'+b],SP['w'+b]]; ee=np.hypot(np.r_[V['e'+b],SP['e'+b]],.05); P,x,co=fit(tall,yy_,ee,2,np.arange(1400,1650,5)); i=x.argmin(); res=yy_-des(tall,P[i],2)@co[i]; rb=np.random.default_rng(3); pb=[]
    for _ in range(300):
        P2,x2,_c=fit(tall,des(tall,P[i],2)@co[i]+rb.choice(res,len(res)),ee,2,np.arange(1400,1650,5)); pb.append(P2[x2.argmin()])
    g_=np.arange(53000,64000,5.); m_=des(g_,P[i],2)@co[i]; mn=[g_[j] for j in range(1,len(g_)-1) if m_[j]<m_[j-1] and m_[j]<m_[j+1]]; mx=[g_[j] for j in range(1,len(g_)-1) if m_[j]>m_[j-1] and m_[j]>m_[j+1]]
    print('band',b,'P',P[i],'+-',np.std(pb).round(1),'rms',res.std().round(3),'bright at',yr(mn).round(2),'dim at',yr(mx).round(2),'max-min',(m_.max()-m_.min()).round(2))
    if b=='1': fitW1=(P[i],co[i])
q=V.copy(); print('swing 2014-24 W1',V.w1[3:].max()-V.w1[3:].min(),'light ratio',10**(-.4*(V.w1[3:].max()-V.w1[3:].min())), 'W2',V.w2[3:].max()-V.w2[3:].min(),10**(-.4*(V.w2[3:].max()-V.w2[3:].min())))
# absorption test, bright visit 2026
g=X[X.ep=='2026 Jul-Aug']
def av(a,b): h=g[(g.lam>a)&(g.lam<b)]; w_=h.e**-2; return np.average(h.f,weights=w_),w_.sum()**-.5*max(1,np.sqrt((((h.f-np.average(h.f,weights=w_))/h.e)**2).mean())),len(h)
for nm,lo,mid,hi in (('water 1.8-2.0',(1.55,1.8),(1.82,2.0),(2.05,2.28)),('CO 2.3-2.6',(2.05,2.28),(2.32,2.6),(2.65,2.9))):
    A_,B1,C_=av(*lo),av(*mid),av(*hi); t=(np.mean(mid)-np.mean(lo))/(np.mean(hi)-np.mean(lo)); ex=A_[0]*(1-t)+C_[0]*t; ee=np.sqrt(((1-t)*A_[1])**2+(t*C_[1])**2); print(nm,'seen',np.round(B1,3),'expected',round(ex,3),round(ee,3),'depth',round(1-B1[0]/ex,2),'sigma',round((ex-B1[0])/np.hypot(ee,B1[1]),1))

# ── cell 27 · run_g4jwn7fa735bs1rh3ctqgawx6n · succeeded ────────────────────────────────────────────

exec(open(os.environ["CS_PLUGINS"] + "/skills/sci-core-figure-style/kernel.py", "rb").read())
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, pickle, warnings; warnings.filterwarnings('ignore')
from PIL import Image
apply_figure_style(sizes=(11,10,9)); BL,RD,DK,GY,OR='#1f77b4','#d1495b','#333333','#8a8a8a','#b07d00'
Sg=pickle.load(open('.cache/look/wst_m33.pkl','rb')); st=lambda b,e:np.nanmedian([s['d'] for s in Sg if s.get('b')==b and s['ep']==e],0)
EP=[(1,'Jan 2014'),(3,'Jul 2016'),(5,'Jan 2018'),(7,'Jan 2020'),(9,'Jul 2022'),(11,'Jul 2024')]
def pic(a,d,t,col='k'):
    d=d-np.nanmedian(d); a.imshow(np.arcsinh(d/300),origin='lower',cmap='gray',vmin=-.3,vmax=np.arcsinh(5000/300),extent=[60,-60,-60,60]); a.add_patch(plt.Circle((0,0),9,fill=False,color='#f2a900',lw=1.8)); a.set_title(t,color=col); a.set_xticks([]); a.set_yticks([]); a.spines[:].set_visible(False)
g_=np.arange(53000,61900,5.); P,x,co=fit(N_.mjd.values,N_.w2.values,np.hypot(N_.e2,.05).values,2,np.arange(900,2400,5)); fc=des(g_,P[x.argmin()],2)@co[x.argmin()]; print('curve period',P[x.argmin()])
def lc(a,leg=True):
    a.axvspan(yr(56660),yr(60530),color='#eef2f7',lw=0,zorder=0); a.plot(yr(g_),fc,c=GY,lw=1.2,zorder=1,label='rhythm of 2014 to 2024')
    w=V.iloc[3:]; a.errorbar(yr(w.mjd),w.w2,w.e2,fmt='o',c=BL,ms=5,label='NEOWISE'); w=V.iloc[:3]; a.errorbar(yr(w.mjd),w.w2,w.e2,fmt='s',c=DK,ms=6,label='WISE 2010-11')
    a.plot(yr(ir.mjd),ir.i2,'^',c=OR,ms=7,label='Spitzer (4.5 µm)'); a.errorbar(yr(SP.mjd),SP.w2,SP.e2,fmt='D',c=RD,ms=6,label='SPHEREx')
    a.set_ylim(13.75,11.3); a.set_xlim(2003,2027.5); a.set_xticks([2005,2010,2015,2020,2025]); a.set_yticks([11.5,12,12.5,13,13.5]); a.set_ylabel('4.6 µm magnitude (bright is up)'); a.set_xlabel('Year')
# Shows: 1_then_and_now.png: Six infrared photos of one spot at 4.6 microns, January 2014 to July 2024. The ringed star is bright in 2014, 2018 and 2022 and dim in 2016, 2020 and 2024; its neighbours stay the same.
# Methods: 1_then_and_now.png
# 1. Public NEOWISE single pictures, ten for each visit, picked at random.
# 2. Each panel is the median of its ten pictures, with the empty sky level taken off.
# 3. All panels share one grey scale. The ring is 9 arcseconds in radius; each panel is 2 arcminutes wide.
fig,ax=plt.subplots(2,3,figsize=(7.5,5.3),layout='constrained')
for a,(e,t) in zip(ax.T.flat,EP): pic(a,st(2,e),t+(', bright' if e in(1,5,9) else ', dim'))
fig.savefig(O+'1_then_and_now.png',dpi=200); check_figure(fig,O+'1_then_and_now.png',final_width_in=7.5,min_pt=8,pictures=False); plt.close(fig)
# Shows: 2_brightness_over_years.png: 4.6 micron brightness against year, 2004 to 2026, from Spitzer, WISE, NEOWISE and SPHEREx. A curve fitted to 2014 to 2024 alone also meets the 2010, 2011 and 2026 points; the Spitzer bright spell of 2004 came early.
# Methods: 2_brightness_over_years.png
# 1. WISE and NEOWISE: median of 7 to 24 readings a visit; bars are errors of the median.
# 2. Spitzer: light in a 2.4 arcsecond circle on each public mosaic, at 4.5 microns, not shifted to match WISE.
# 3. SPHEREx: readings from 4.1 to 5.0 microns averaged to mimic the WISE band; bars from resampling.
# 4. Curve: one repeating wave with one overtone, fitted only to the shaded years.
fig,a=plt.subplots(figsize=(8.4,4.9),layout='constrained'); lc(a); a.set_title('A star that dims and brightens about every four years'); fig.legend(*a.get_legend_handles_labels(),loc='outside lower center',ncols=5); fig.savefig(O+'2_brightness_over_years.png',dpi=200); check_figure(fig,O+'2_brightness_over_years.png',final_width_in=8.4,min_pt=8,pictures=False); plt.close(fig)
# Shows: 3_controls.png: Left, swing in 3.4 micron magnitude of 359 neighbours against brightness; the star has the largest, 1.86. Right, 4,000 random light curves by how well a repeating wave fits and forecasts them; none reaches the star.
# Methods: 3_controls.png
# 1. Left: every light brighter than 14.6 within 14 arcminutes with at least 150 NEOWISE readings; swing is the largest minus the smallest visit median.
# 2. Right: random wandering light curves with the star's own typical size and memory, seen on the star's dates.
# 3. Each got the same wave fit on 2014 to 2024; the forecast error is for six visits outside those years, divided by the curve's scatter.
fig,ax=plt.subplots(1,2,figsize=(8.6,4.1),layout='constrained'); n=C[C.s>3]; me=C[C.s<3].iloc[0]; ax[0].scatter(n.w1,n.range,s=9,c=GY,lw=0,alpha=.7); ax[0].scatter([me.w1],[me.range],s=130,marker='*',c=RD); ax[0].set_xlabel('3.4 µm magnitude'); ax[0].set_ylabel('Swing, 2014 to 2024 (magnitudes)'); ax[0].set_title('Against 358 neighbours'); ax[0].annotate('the star',(me.w1-.2,me.range),ha='right',va='center',color=RD)
ax[1].scatter(Z[:,0],Z[:,2],s=4,c=GY,lw=0,alpha=.4,rasterized=True); ax[1].scatter([o[0]],[o[2]],s=130,marker='*',c=RD); ax[1].set_ylim(0,3); ax[1].set_xlim(-.02,1.04); ax[1].annotate('the star',(o[0],o[2]-.17),ha='center',va='center',color=RD); ax[1].set_xlabel('Share of the changes the wave explains'); ax[1].set_ylabel('Forecast error (share of scatter)'); ax[1].set_title('Against 4,000 random light curves'); fig.savefig(O+'3_controls.png',dpi=200); check_figure(fig,O+'3_controls.png',final_width_in=8.6,min_pt=8,pictures=False); plt.close(fig); print('beyond axis',(Z[:,2]>3).sum(),'best random',Z[:,0].max())
# Shows: 4_light_by_colour.png: SPHEREx light against wavelength, 0.75 to 5 microns, in three visits. Light rises steeply toward long wavelengths and grows at every infrared colour from summer 2025 to summer 2026; 2026 dips near 1.9 and 2.4 microns.
# Methods: 4_light_by_colour.png
# 1. The star was fitted together with its neighbours in each public SPHEREx image, using the telescope's own star shape.
# 2. Points are error-weighted means in steps of 8 percent in wavelength; bars are the larger of the formal error and the error from the scatter.
fig,a=plt.subplots(figsize=(7.4,4.6),layout='constrained'); Bq=np.geomspace(.74,5.1,26); sp=[]
for e,c_,mk in (('2026 Jul-Aug',RD,'o'),('2026 Jan-Feb',OR,'s'),('2025 Jul-Aug',BL,'^')):
    r=[]
    for lo,hi in zip(Bq,Bq[1:]):
        h=X[(X.ep==e)&X.lam.between(lo,hi)]
        if len(h)<2: continue
        w_=h.e**-2; f_=np.average(h.f,weights=w_); er=max(w_.sum()**-.5,np.sqrt(np.average((h.f-f_)**2,weights=w_)/(len(h)-1))); r.append((e,np.sqrt(lo*hi),f_,er,len(h)))
    r=pd.DataFrame(r,columns=['visit','wavelength_um','light_mJy','err_mJy','images']); sp.append(r); a.errorbar(r.wavelength_um,r.light_mJy,r.err_mJy,fmt=mk+'-',c=c_,ms=4.5,lw=1,label={'2026 Jul-Aug':'July and August 2026','2026 Jan-Feb':'January and February 2026','2025 Jul-Aug':'July and August 2025'}[e])
pd.concat(sp).round(4).to_csv(T+'spherex_spectrum.csv',index=False)
a.set_xticks([1,2,3,4,5]); a.set_yticks([0,1,2,3,4]); a.set_ylim(-.15,4.6); a.set_xlabel('Wavelength (µm)'); a.set_ylabel('Light received (mJy)'); a.set_title('Climbing back, in every infrared colour'); a.legend(loc='upper left'); fig.savefig(O+'4_light_by_colour.png',dpi=200); check_figure(fig,O+'4_light_by_colour.png',final_width_in=7.4,min_pt=8,pictures=False); plt.close(fig)
# Shows: 0_summary.png: Six infrared photos of the star, bright and dim by turns from 2014 to 2024, above its 4.6 micron brightness from 2004 to 2026 with the four-year rhythm drawn through it.
# Methods: 0_summary.png, share-card.png
# 1. Photos: medians of ten NEOWISE pictures at 4.6 microns for each visit, one grey scale.
# 2. Below: Spitzer, WISE, NEOWISE and SPHEREx, as in picture 2; the curve is fitted to the shaded years only.
fig=plt.figure(figsize=(9,6.4),layout='constrained'); gs=fig.add_gridspec(2,1,height_ratios=[1,2.3]); u=gs[0].subgridspec(1,6)
for j,(e,t) in enumerate(EP): pic(fig.add_subplot(u[j]),st(2,e),t)
a=fig.add_subplot(gs[1]); lc(a); fig.legend(*a.get_legend_handles_labels(),loc='outside lower center',ncols=5); fig.savefig(O+'0_summary.png',dpi=200); check_figure(fig,O+'0_summary.png',final_width_in=9,min_pt=8,pictures=False); plt.close(fig)
# Shows: share-card.png: Wide card with four infrared photos of the star, bright in 2018, dim in 2020, bright in 2022, dim in 2024.
with plt.rc_context({'savefig.bbox':'standard'}):
    fig=plt.figure(figsize=(12,6.3),facecolor='#10131a'); fig.text(.05,.87,'A giant star that dims and returns every four years',color='w',fontsize=31,va='center')
    for j,(e,t) in enumerate(((5,'2018'),(7,'2020'),(9,'2022'),(11,'2024'))): a=fig.add_axes([.05+.23*j,.2,.215,.41]); pic(a,st(2,e),''); a.set_title(t,color='w',fontsize=23)
    fig.text(.05,.075,'Infrared light, NEOWISE, Triangulum Galaxy. An unconfirmed signal from Star Hunter vanish hunt 29.',color='#c9ced8',fontsize=16); fig.savefig(O+'share-card.png',dpi=100,facecolor=fig.get_facecolor()); plt.close(fig)

# ── cell 28 · run_yey5z5jndancscsv8h9q2jr3gt · succeeded ────────────────────────────────────────────

ch=json.load(open('.cache/chosen.json')) if 'json' in globals() else __import__('json').load(open('.cache/chosen.json')); import json; print(ch)
cs=[(0,None,11.30615,41.54254),(1,459,9.51920,40.47217),(2,142,11.28167,41.12261),(3,689,9.82267,40.78542),(4,517,10.84531,41.30970)]
p4=pd.read_pickle('.cache/vanish29/p4img.pkl').set_index('objID'); PR_=[];RW=[];pts=[]
for i,n,r,d in cs:
    ob,Sb,_=pd.read_pickle(f'.cache/vanish29/patch{i}.pkl'); dt=sorted(set(str(x)[:10] for x in Sb.obsdate)); pts.append(ob)
    row=dict(patch=i or 'practice',draw=n,ra=r,dec=d,old=len(ob),checked=int(ob.checked.sum()),crowded=int(ob.crowded.sum()),too_few_new_photos=int((~ob.checked.astype(bool)&~ob.crowded.astype(bool)).sum()),flagged=int(ob.flag.sum()),would_be_flagged_if_gone=int(ob.would_flag_if_gone.sum()),photo_dates=' '.join(dt)); PR_.append(row)
    if i==0: 
        q=ob[ob.flag].iloc[0]; RW.append(dict(object=f'PS1 {int(q.objID)}',ra=q.raMean,dec=q.decMean,result='known',reason='practice star M31-2014-DS1, known to have faded',patch='practice')); continue
    RW.append(dict(object=f'patch {i}',ra=r,dec=d,result='ruled_out' if i<4 else 'couldnt_check',reason='patch searched, no star shown to be gone' if i<4 else 'bright core of Andromeda: searched, none shown to be gone, but the test is weak there',radius_deg=.12,patch=i,seed=247556185))
    for q in ob.itertuples():
        if q.flag and i==1: re=('ruled_out','nearby star that moved, Gaia DR3 380762427183487744')
        elif q.flag:
            z_=p4.loc[q.objID] if q.objID in p4.index else None
            re=('couldnt_check','outside the picture test') if z_ is None else (('couldnt_check','little of the listed light in the old photo itself, bad list entry') if z_.ps_over_list<.4 else ('ruled_out','light of the bright core still there in the new photos'))
        else: re=('ruled_out','still there') if q.checked else ('couldnt_check','crowded spot' if q.crowded else 'fewer than 2 usable new photos')
        RW.append(dict(object=f'PS1 {int(q.objID)}',ra=round(q.raMean,6),dec=round(q.decMean,6),result=re[0],reason=re[1],patch=i,old_r_mag=round(q.rMeanPSFMag,3) if q.rMeanPSFMag>0 else None,fading_mag=round(q.dmag,3) if q.checked and abs(q.dmag)<90 else None,new_photos=q.n_new))
PR_=pd.DataFrame(PR_); PR_.to_csv(T+'patches.csv',index=False); RW=pd.DataFrame(RW); RW.to_pickle('.cache/rows29.pkl'); print(PR_.drop(columns='photo_dates').to_string()); print(RW.result.value_counts().to_dict(),len(RW), RW.reason.value_counts().to_string())
p4.reset_index()[['objID','raMean','decMean','rMeanPSFMag','dmag','flag','ps_over_list','ratio','sc']].round(4).to_csv(T+'patch4_picture_test.csv',index=False)
# Shows: 5_patch_map.png: Four round patches of Andromeda, each star a dot by position. Checked stars are filled, unchecked open, flagged crosses. Patch 1 has one flag, patches 2 and 3 none, patch 4 on the bright core 144.
# Methods: 5_patch_map.png
# 1. Old stars from Pan-STARRS 2010 to 2014 inside each circle of 0.12 degrees.
# 2. Checked means at least two usable new ZTF photos and no crowding. Flagged means two or more magnitudes fainter or missing in the new lists.
fig,ax=plt.subplots(2,2,figsize=(8,8.6),layout='constrained')
for a,ob,(_,p) in zip(ax.flat,pts[1:],PR_.iloc[1:].iterrows()):
    c_=np.cos(np.radians(p.dec)); x_=(ob.raMean-p.ra)*c_*60; y_=(ob.decMean-p.dec)*60; k=ob.checked.astype(bool); f=ob.flag.astype(bool); a.scatter(x_[~k],y_[~k],s=9,fc='none',ec=GY,lw=.6,label='not checked'); a.scatter(x_[k&~f],y_[k&~f],s=6,c=BL,lw=0,label='checked'); a.scatter(x_[f],y_[f],s=26,c=RD,marker='x',lw=1.1,label='flagged'); a.add_patch(plt.Circle((0,0),7.2,fill=False,ec=DK,lw=.8)); a.set_xlim(8,-8); a.set_ylim(-8,8); a.set_aspect('equal'); a.set_title(f'Patch {p.patch}: {p.checked} of {p.old} checked, {p.flagged} flagged')
for a in ax[1]: a.set_xlabel('Arcminutes east')
for a in ax[:,0]: a.set_ylabel('Arcminutes north')
fig.legend(*ax[0,0].get_legend_handles_labels(),loc='outside lower center',ncols=3); fig.savefig(O+'5_patch_map.png',dpi=170); check_figure(fig,O+'5_patch_map.png',final_width_in=8,min_pt=8,pictures=False); plt.close(fig)
# Shows: 6_flagged_stars.png: Rows of three red photos, old, new and old minus new. The practice star M31-2014-DS1 is gone in the new photo; the patch 1 star moved; four core spots in patch 4 show the same lumps of light in both.
# Methods: 6_flagged_stars.png
# 1. Old: Pan-STARRS 2010 to 2014, blurred to the sharpness of the new photos. New: ZTF, 2025 and 2026.
# 2. New photos are scaled to the old by a straight-line fit of all pixels, then subtracted.
# 3. Each row has one grey scale. Patch 4 shows the four flagged spots with the least light left among those truly seen in the old photo.
FP=pickle.load(open('.cache/flagpics.pkl','rb')); fig,ax=plt.subplots(len(FP),3,figsize=(6.2,11.6),layout='constrained')
for rr,f in zip(ax,FP):
    old=f['old']; d_,new=f['new'][0]; m_=np.hypot(*(np.mgrid[:81,:81]-40))>8; mm=m_&(old<np.percentile(old,98)); k1,k0=np.polyfit(new[mm],old[mm],1); nw=k1*new+k0; med=np.median(old); s=1.48*np.median(abs(old-med)); cc_=max(old[32:49,32:49].max()-med,6*s)
    for a,im,t in zip(rr,(old,nw,old-nw+med),('old','new, '+d_[:4],'old minus new')):
        a.imshow(im,origin='lower',cmap='gray',vmin=med-.4*cc_,vmax=med+1.1*cc_); a.add_patch(plt.Circle((40,40),6,fill=False,ec='#f2a900',lw=1.3)); a.set_xticks([]); a.set_yticks([]); a.spines[:].set_visible(False); a.set_title(t)
    rr[0].set_ylabel({'M31-2014-DS1':'practice star'}.get(f['name'],f['name']))
fig.savefig(O+'6_flagged_stars.png',dpi=150); check_figure(fig,O+'6_flagged_stars.png',final_width_in=6.2,min_pt=8,pictures=False); plt.close(fig)
# Shows: 7_sky_photo.png: Left, colour photo of the Triangulum Galaxy with a ring on the star in its northern arm. Right, one arcminute around it; almost nothing shows at the ring in visible light.
# Methods: 7_sky_photo.png
# 1. Public Pan-STARRS DR1 colour pictures served by CDS. Left 37 arcminutes wide, right 1 arcminute wide.
fig,ax=plt.subplots(1,2,figsize=(9,4.9),layout='constrained'); im=Image.open('.cache/m33sky.jpg'); ax[0].imshow(im,extent=[18.6,-18.6,-18.6,18.6]); xs=(23.4578-23.46)*np.cos(np.radians(30.8))*60; ys=(30.87818-30.75)*60; ax[0].add_patch(plt.Circle((xs,ys),1,fill=False,ec='#ffd34d',lw=1.8)); ax[1].imshow(Image.open('.cache/zoom.jpg'),extent=[30,-30,-30,30]); ax[1].add_patch(plt.Circle((0,0),3,fill=False,ec='#ffd34d',lw=1.8)); ax[0].set_title('The Triangulum Galaxy'); ax[1].set_title('One arcminute around the star'); [a.axis('off') for a in ax]; fig.savefig(O+'7_sky_photo.png',dpi=150); check_figure(fig,O+'7_sky_photo.png',final_width_in=9,min_pt=8,pictures=False); plt.close(fig)

# ── cell 29 · run_yw6m7ehf69s76pj548f5v0t2ga · succeeded ────────────────────────────────────────────

# Columba lead, infrared candidates and final patch list
def pic(a,d,t,col='k'):
    d=d-np.nanmedian(d); a.imshow(np.arcsinh(d/250),origin='lower',cmap='gray',vmin=-.3,vmax=np.arcsinh(3000/250),extent=[60,-60,-60,60]); a.add_patch(plt.Circle((0,0),9,fill=False,color='#f2a900',lw=1.8)); a.set_title(t,color=col); a.set_xticks([]); a.set_yticks([]); a.spines[:].set_visible(False)
# Shows: 1_then_and_now.png: Six infrared photos of one spot at 4.6 microns, January 2014 to July 2024. The ringed star is bright in 2014, 2018 and 2022 and dim in 2016, 2020 and 2024; its neighbours stay the same.
# Changed: brighter grey scale.
# Methods: 1_then_and_now.png
# 1. Public NEOWISE single pictures, ten for each visit, picked at random.
# 2. Each panel is the median of its ten pictures, with the empty sky level taken off.
# 3. All panels share one grey scale. The ring is 9 arcseconds in radius; each panel is 2 arcminutes wide.
fig,ax=plt.subplots(2,3,figsize=(7.5,5.3),layout='constrained')
for a,(e,t) in zip(ax.T.flat,EP): pic(a,st(2,e),t+(', bright' if e in(1,5,9) else ', dim'))
fig.savefig(O+'1_then_and_now.png',dpi=200); check_figure(fig,O+'1_then_and_now.png',final_width_in=7.5,min_pt=8,pictures=False); plt.close(fig)
# Shows: 0_summary.png: Six infrared photos of the star, bright and dim by turns from 2014 to 2024, above its 4.6 micron brightness from 2004 to 2026 with the four-year rhythm drawn through it.
# Changed: brighter grey scale.
# Methods: 0_summary.png, share-card.png
# 1. Photos: medians of ten NEOWISE pictures at 4.6 microns for each visit, one grey scale.
# 2. Below: Spitzer, WISE, NEOWISE and SPHEREx, as in picture 2; the curve is fitted to the shaded years only.
fig=plt.figure(figsize=(9,6.4),layout='constrained'); gs=fig.add_gridspec(2,1,height_ratios=[1,2.3]); u=gs[0].subgridspec(1,6)
for j,(e,t) in enumerate(EP): pic(fig.add_subplot(u[j]),st(2,e),t)
a=fig.add_subplot(gs[1]); lc(a); fig.legend(*a.get_legend_handles_labels(),loc='outside lower center',ncols=5); fig.savefig(O+'0_summary.png',dpi=200); check_figure(fig,O+'0_summary.png',final_width_in=9,min_pt=8,pictures=False); plt.close(fig)
# Shows: share-card.png: Wide card with four infrared photos of the star, bright in 2018, dim in 2020, bright in 2022, dim in 2024.
# Changed: brighter grey scale.
with plt.rc_context({'savefig.bbox':'standard'}):
    fig=plt.figure(figsize=(12,6.3),facecolor='#10131a'); fig.text(.05,.87,'A giant star that dims and returns every four years',color='w',fontsize=31,va='center')
    for j,(e,t) in enumerate(((5,'2018'),(7,'2020'),(9,'2022'),(11,'2024'))): a=fig.add_axes([.05+.23*j,.2,.215,.41]); pic(a,st(2,e),''); a.set_title(t,color='w',fontsize=23)
    fig.text(.05,.075,'Infrared light, NEOWISE, Triangulum Galaxy. An unconfirmed signal from Star Hunter vanish hunt 29.',color='#c9ced8',fontsize=16); fig.savefig(O+'share-card.png',dpi=100,facecolor=fig.get_facecolor()); plt.close(fig)
# Shows: 6_flagged_stars.png: Rows of three red photos: 2010 to 2014, 2018, and 2025 or 2026. The practice star fades away; the patch 1 star slides out of the ring; four core spots in patch 4 show no clear separate star in any photo.
# Changed: middle column is now the ZTF picture of 2018.
# Methods: 6_flagged_stars.png
# 1. Old: Pan-STARRS 2010 to 2014, blurred to the sharpness of the later photos. Middle: ZTF deep picture, mostly 2018. New: one ZTF photo.
# 2. Later photos are scaled to the old one by a straight-line fit of all pixels. Each row has one grey scale. Each photo is 40 arcseconds wide.
# 3. Patch 4 shows the four flagged spots with the least light left among those with real light in the old photo.
FP=pickle.load(open('.cache/flagpics.pkl','rb')); fig,ax=plt.subplots(len(FP),3,figsize=(6.2,11.6),layout='constrained')
for rr,f in zip(ax,FP):
    old=f['old']; d_,new=f['new'][0]; ref=f.get('ref'); rad=np.hypot(*(np.mgrid[:81,:81]-40)); mm=(rad>8)&(old<np.percentile(old,98)); med=np.median(old); s=1.48*np.median(abs(old-med)); cc_=max(old[32:49,32:49].max()-med,6*s)
    def sc(im): g__=mm&np.isfinite(im); k1,k0=np.polyfit(im[g__],old[g__],1); return k1*im+k0
    for a,im,t in zip(rr,(old,None if ref is None else sc(ref),sc(new)),('2010 to 2014','2018',d_[:4])):
        if im is None: a.text(.5,.5,'no picture',ha='center',transform=a.transAxes)
        else: a.imshow(im,origin='lower',cmap='gray',vmin=med-.4*cc_,vmax=med+1.1*cc_); a.add_patch(plt.Circle((40,40),6,fill=False,ec='#f2a900',lw=1.3))
        a.set_xticks([]); a.set_yticks([]); a.spines[:].set_visible(False); a.set_title(t)
    rr[0].set_ylabel({'M31-2014-DS1':'practice star'}.get(f['name'],f['name']))
fig.savefig(O+'6_flagged_stars.png',dpi=150); check_figure(fig,O+'6_flagged_stars.png',final_width_in=6.2,min_pt=8,pictures=False); plt.close(fig)
m_=RW.reason.eq('light of the bright core still there in the new photos'); RW.loc[m_,'result']='couldnt_check'; RW.loc[m_,'reason']='flagged in the bright core, no clear separate star in the old photo to compare'
RW.to_pickle('.cache/rows29.pkl'); print(RW.result.value_counts())

