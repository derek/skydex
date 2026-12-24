import pickle,numpy as np,warnings; warnings.filterwarnings('ignore')
c=pickle.load(open('./spherex_cutouts.pkl','rb'))
T=pickle.load(open('./spherex_detector_tables.pkl','rb'))

import pandas as pd, sys
from astropy.wcs import WCS
from astropy.io import fits
from scipy.ndimage import uniform_filter, map_coordinates
from scipy.interpolate import RegularGridInterpolator as RGI
R0,D0=82.489581,-71.7195; cd=np.cos(np.radians(D0)); U=8.8615e-4*1e3*37.70/37.70  # MJy/sr*pix->mJy (37.7 as2)
U=1e6*1e3*37.70*2.350443e-11
def tsv(f):
    L=[l.rstrip('\n').split('\t') for l in open(f) if l.strip() and l[0]!='#']; return pd.DataFrame(L[3:],columns=L[0])
def off(r,d): return (r-R0)*cd*3600,(d-D0)*3600
g=pd.read_csv('./gaia_dr3_field_80arcsec.csv',dtype={'source_id':str}); g['x'],g['y']=off(g.ra,g.dec)
def num(s): return pd.to_numeric(s,errors='coerce')
m=tsv('II_281_2mass6x.tsv'); 
for k in ['RAJ2000','DEJ2000','Jmag','Hmag','Kmag','e_Jmag','e_Hmag','e_Kmag']: m[k]=num(m[k])
for b in 'JHK': m.loc[m['e_%smag'%b].isna(),b+'mag']=np.nan
m['x'],m['y']=off(m.RAJ2000,m.DEJ2000)
s=tsv('II_305_catalog.tsv'); 
for k in ['RAJ2000','DEJ2000','[3.6]','[4.5]']: s[k]=num(s[k])
s['x'],s['y']=off(s.RAJ2000,s.DEJ2000)
def bb(l,T): return l**-3./(np.exp(14388/(l*T))-1)
lamg=np.array([.5,.78,1.235,1.662,2.159,3.55,4.49]); zp=np.array([1594.,1024.,666.7,280.9,179.7])*1e3
S=[]
def match(cat,x,y,r):
    q=np.hypot(cat.x-x,cat.y-y); return cat.loc[q.idxmin()] if q.min()<r else None
used=set()
gg=g[g.g<20.3]
def mk(x,y,G,bp,rp,name):
    a=match(m,x,y,.9); b=match(s,x,y,.9)
    f=np.full(5,np.nan)
    if a is not None: f[:3]=[a.Jmag,a.Hmag,a.Kmag]; used.add(a.name)
    if b is not None: f[3:]=[b['[3.6]'],b['[4.5]']]
    f=zp*10**(-.4*f); return dict(x=x,y=y,G=G,name=name,bprp=bp-rp,rp=rp,f=f)
for i,r in gg.iterrows(): S.append(mk(r.x,r.y,r.g,r.bp,r.rp,r.source_id))
for i,r in m.iterrows():
    if i in used or not(r.Kmag<16) : continue
    if min(np.hypot(q['x']-r.x,q['y']-r.y) for q in S)<1.5: continue
    S.append(dict(x=r.x,y=r.y,G=np.nan,name='2M_'+str(i),bprp=np.nan,rp=np.nan,f=zp*10**(-.4*np.array([r.Jmag,r.Hmag,r.Kmag,np.nan,np.nan]))))
def prior(q,l):
    ok=np.isfinite(q['f']); T=4300.
    if np.isfinite(q['bprp']): T=np.clip(9000-2600*q['bprp'],2800,20000) if q['bprp']>.3 else 9000.
    LL=lamg[2:]
    if ok.any():
        k=np.argmin(abs(np.log(LL[ok]/l))); return q['f'][ok][k]*bb(l,T)/bb(LL[ok][k],T)
    rp=q['rp'] if np.isfinite(q['rp']) else q['G']-.5
    return 2.55e6*10**(-.4*rp)*bb(l,T)/bb(.78,T)
ti=[i for i,q in enumerate(S) if q['name']=='4651701163610275328'][0]; nb=[i for i,q in enumerate(S) if q['name']=='4651701094887027968'][0]
BAD=0
for b in (0,1,2,4,5,6,7,9,10,11,14,15,17,19): BAD|=1<<b
psfc={}
def psf(d,j,conv):
    k=(d,j,conv)
    if k not in psfc:
        p=np.pad(T[d]['psf'][j],8); psfc[k]=uniform_filter(p,5,mode='constant')*25 if conv else p*25
    return psfc[k]
from functools import lru_cache
gx,gy=np.arange(19.),np.arange(19.); PX,PY=np.meshgrid(gx,gy)
def lamof(e):
    t=T[e['det']]; 
    return RGI((t['Y'],t['X']),t['V'],bounds_error=False,fill_value=None)((e['oxy'][1]+1,e['oxy'][0]+1))
xs=np.array([q['x'] for q in S]); ys=np.array([q['y'] for q in S])
def prep(e,extra=((),())):
    w=WCS(fits.Header.fromstring(e['hdr'],sep=''))
    X=np.r_[xs,extra[0]];Y=np.r_[ys,extra[1]]
    e['p']=np.array(w.all_world2pix(R0+X/3600/cd,D0+Y/3600,0)); e['lam'],e['bw']=lamof(e)
    e['d']=e['img']-e['zodi'] if e['zodi'] is not None else e['img']; e['good']=((e['fl']&BAD)==0)&np.isfinite(e['img'])&np.isfinite(e['var'])&(e['var']>0)
    e['yr']=2000+(e['t0']-51544.5)/365.25
def stamp(e,k,conv=True,dx=0,dy=0):
    p=psf(e['det'],e['j'],conv); PY,PX=np.mgrid[:e['img'].shape[0],:e['img'].shape[1]]
    return map_coordinates(p,[24+5*(PY-e['p'][1][k]-dy),24+5*(PX-e['p'][0][k]-dx)],order=1,mode='constant')/U

from multiprocessing import Pool
rng=np.random.default_rng(1)
# controls: blank spots within 45", >4.5" from G<19.7 stars; stars: bright isolated
bl=[];
while len(bl)<12:
    a=rng.uniform(-42,42,2)
    if np.hypot(*a)<10 or np.hypot(*a)>42: continue
    dd=np.hypot(xs-a[0],ys-a[1]); G=np.array([q['G'] if q['G']==q['G'] else 15 for q in S])
    if (dd[G<19.3]<4.5).any() or (dd[G<20.3]<2).any() or (dd[G<17.5]<12).any(): continue
    if bl and min(np.hypot(a[0]-b[0],a[1]-b[1]) for b in bl)<7: continue
    bl.append(a)
bl=np.array(bl)
fk=np.array([prior(q,3.0) for q in S]); fx=np.array([prior(q,1.7) for q in S])
r=np.hypot(xs,ys); G=np.array([q['G'] for q in S]);
cs=[i for i in np.argsort(r) if 8<r[i]<46 and i!=ti and fk[i]>0.10 and all(fk[(np.hypot(xs-xs[i],ys-ys[i])<4)&(np.arange(len(S))!=i)]<.5*fk[i])][:16]
edges=np.exp(np.arange(np.log(.74),np.log(5.05),.035))
def run(a):
    b,opt=a; E=[e for e in c if edges[b]<=e['lam']<edges[b+1]]
    if len(E)<4: return []
    N=len(S); n=len(E); l0=np.sqrt(edges[b]*edges[b+1]); eps=opt.get('eps',.02); pw=opt.get('pw',.5); dx=opt.get('dx',0);dy=opt.get('dy',0)
    keep=np.array([not(q['G']>opt.get('G',99)) or i in(ti,) for i,q in enumerate(S)])
    p0=np.array([prior(q,l0) for q in S]); drop=opt.get('drop',[])
    As=[];ys_=[];sg=[];
    for e in E:
        A=np.array([stamp(e,i,False,dx,dy).ravel()*prior(S[i],e['lam'])/p0[i]*keep[i]*(i not in drop) for i in range(N)]).T
        gd=e['good'].ravel(); As.append(A); ys_.append(np.where(gd,e['d'].ravel(),0)); sg.append(np.where(gd,np.sqrt(np.where(gd,e['var'].ravel(),1)+(eps*np.where(gd,e['d'].ravel(),0))**2),1e9))
    w=[np.ones(len(y)) for y in ys_]; sp=np.r_[p0*pw+1e-3]; sp[ti]=1e-9; 
    for it in range(3):
        H=np.diag(1/sp**2); hv=p0/sp**2; hv[ti]=0; loc=[]
        for A,y,sig,ww in zip(As,ys_,sg,w):
            W=ww/sig**2; B=np.c_[np.ones(len(y)),A[:,ti]]; BW=B.T*W; Ci=np.linalg.inv(BW@B+1e-12*np.eye(2)); AW=A.T*W
            BA=BW@A; H=H+AW@A-BA.T@Ci@BA; hv=hv+AW@y-BA.T@Ci@(BW@y)
        f=np.linalg.solve(H,hv); f[ti]=0
        out=[]; w=[]
        for e,A,y,sig in zip(E,As,ys_,sg):
            B=np.c_[np.ones(len(y)),A[:,ti]]; y1=y-A@f; W=1/sig**2; C=np.linalg.inv((B.T*W)@B); q=C@((B.T*W)@y1); rr=(y1-B@q)/sig; w.append((abs(rr)<4.5).astype(float))
            out.append([q[1],np.sqrt(C[1,1]),(rr[(abs(rr)<4.5)&(sig<1e8)]**2).mean(),(sig.reshape(e['img'].shape)[int(round(e['p'][1][ti]))-1:int(round(e['p'][1][ti]))+2,int(round(e['p'][0][ti]))-1:int(round(e['p'][0][ti]))+2]<1e8).mean(),q[0]])
    rows=[]
    for e,A,y,sig,ww,o in zip(E,As,ys_,sg,w,out):
        base=dict(det=e['det'],j=e['j'],mjd=e['t0'],yr=e['yr'],lam=e['lam'],b=b,l0=l0,nb=f[nb],f=o[0],ef=o[1],chi=o[2],good=o[3],bg=o[4],uri=e['uri'].split('/')[-1].split('.fits')[0])
        if opt.get('ctl'):
            f2=f.copy();f2[ti]=o[0]; Y=y-A@f2-o[4]; W=ww/sig**2
            for i in cs:
                B=np.c_[np.ones(len(y)),A[:,i]]; C=np.linalg.inv((B.T*W)@B+1e-12*np.eye(2)); q=C@((B.T*W)@Y); base['s%d'%i]=q[1]+f2[i]; base['e%d'%i]=np.sqrt(C[1,1])
            nq=len(S)
            for m_ in range(len(bl)):
                B=np.c_[np.ones(len(y)),e['bl'][m_]]; C=np.linalg.inv((B.T*W)@B+1e-12*np.eye(2)); q=C@((B.T*W)@Y); base['b%d'%m_]=q[1]; base['eb%d'%m_]=np.sqrt(C[1,1])
        if opt.get('res'): base['R']=((y-A@f-o[4]).astype('f4'),np.where(sig<1e8,ww/sig**2,0).astype('f4'))
        rows.append(base)
    return rows
def init(e):
    prep(e,(bl[:,0],bl[:,1])); e['bl']=[stamp(e,len(S)+m,False).ravel() for m in range(len(bl))]; return e
def go(opt,pool): return pd.DataFrame([r for R in pool.map(run,[(b,opt) for b in range(len(edges)-1)],chunksize=1) for r in R])
for e in c: init(e)
if __name__=='__main__':
    print('ctl',[(i,round(fk[i],2),round(r[i])) for i in cs],np.round(bl))
    V={'base':dict(ctl=1),'pw1.5':dict(pw=1.5),'pw.2':dict(pw=.2),'dx+':dict(dx=.08),'dy+':dict(dy=.08),'G19':dict(G=19),'eps5':dict(eps=.05),'eps0':dict(eps=.0),'nonb':dict(drop=[nb])}
    with Pool(4) as p:
        for k in sys.argv[1:]: go(V[k],p).to_csv('j_%s.csv'%k,index=False); print(k,flush=True)
