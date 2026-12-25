# Helpers for boom hunt 4 (exec'd in the notebook). Mostly reused from boom hunt 3.
import os,sys,shutil,re,glob,subprocess,time,json,math,random,pickle,io,importlib,warnings
import numpy as np,pandas as pd,requests
from concurrent.futures import ThreadPoolExecutor
warnings.filterwarnings('ignore'); pd.set_option('display.width',250); pd.set_option('display.max_columns',40)
W=os.environ['CS_WORKDIR']+'/.cache/'; sys.path[:0]=[W+'code']
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from astropy.io import fits; from astropy.wcs import WCS; from astropy.time import Time
from astropy.coordinates import SkyCoord,get_constellation
import boom,smp,vet
from chip import find
from dl import cut
SEED=741048177; OUT=W+'out/'; os.makedirs(OUT,exist_ok=True)
def bg(name,*a): return subprocess.Popen([sys.executable,W+f'code/{name}.py',*map(str,a)],stdout=open(W+f'{name}{"_".join(map(str,a))[:60]}.log','w'),stderr=subprocess.STDOUT,start_new_session=True)
def day(m): return Time(m,format='mjd').iso[:10]
def season(m): return np.array([(x.year if x.month>=7 else x.year-1) for x in Time(np.asarray(m),format='mjd').to_datetime()])
def patch(n): return tuple(map(float,open(W+n).read().split()[1:]))
def wil(k,n,z=1.96):
    p=k/n; d=1+z*z/n; c=(p+z*z/2/n)/d; h=z*math.sqrt(p*(1-p)/n+z*z/4/n/n)/d; return round(100*(c-h),1),round(100*(c+h),1)
def plant(E,D,P,n,seed,tag='fake'):
    rg=np.random.default_rng(seed); cc=math.cos(math.radians(P[1])); out=[]; info=[]
    m,f,q,er,ed,ex=E.mjd.values,E['filter'].values,E.depth95.values,E.ra.values,E.dec.values,E.exposure.values
    for i in range(n):
        ra=P[0]+rg.uniform(-.5,.5)/cc; dec=P[1]+rg.uniform(-.5,.5); t0=rg.uniform(m.min(),m.max()); pk=rg.uniform(20,22.5); fade=rg.uniform(30,60)
        d=m-t0; mag=np.where(d<0,pk+3*(d/10)**2,pk+3*d/fade); mag=np.where((d<-12)|(d>fade*1.5),99,mag)
        ok=(np.hypot((ra-er)*cc,dec-ed)<.9)&(mag<q-.3); k=np.flatnonzero(ok)
        err=np.hypot(.2*10**(.4*(mag[k]-q[k])),.01)
        for j,e in zip(k,err): out.append((f'{tag}{i}',ra+rg.normal(0,.03)/3600/cc,dec+rg.normal(0,.03)/3600,m[j],mag[j]+rg.normal(0,e),e,f[j],ex[j],rg.uniform(.8,1.6),np.clip(rg.normal(.9,.08),0,1)))
        info.append((f'{tag}{i}',ra,dec,t0,pk,fade,len(k),len(set(np.floor(m[k]-.67)))))
    return pd.DataFrame(out,columns=D.columns),pd.DataFrame(info,columns='id ra dec peak_mjd peak_mag fade_days photos nights'.split())
def search_with(D2,E2,N2,P):
    o=(boom.dots,boom.expo,boom.near); boom.dots=lambda *a:D2; boom.expo=lambda *a:E2; boom.near=lambda *a:N2
    try: return boom.search('x',*P)
    finally: boom.dots,boom.expo,boom.near=o
def runplant(D,E,N,P,n,seed):
    F,I=plant(E,D,P,n,seed); F2=F.groupby('objectid').filter(lambda g:np.ptp(g.mjd)<120)
    r,cc_,*_=search_with(F2,E,N,P); I['caught']=I.id.isin(F2.objectid)&(I.photos>=2); I['found']=I.id.isin(r.id); return I,cc_
def uonly(D,R): # lights whose every photo is in the u filter are ordinary blue/bright stars
    s=D.groupby('objectid')['filter'].agg(lambda x:set(x)=={'u'}); return R.id.map(s).fillna(False).values
RR={}; PT={}; PLNT={}
def run(n,pf,big=2000):
    p=patch(pf); PT[n]=p; r,c_,d,e,nn=boom.search(n,*p); u=uonly(d,r); r['u_only']=u; print(n,p,get_constellation(SkyCoord(*p,unit='deg')),'u-only dropped:',int(u.sum())); print(*c_,sep='\n'); r=r[~u].reset_index(drop=True)
    r.to_csv(W+f'ranked_{n}.csv',index=False); RR[n]=(r,c_,d,e,nn); nt=np.floor(e.mjd-.67); s=season(e.mjd); print('nights',nt.nunique(),'seasons',len(set(s)),'deep seasons',len(set(s[(e.depth95>23).values])),'exposures',len(e),{k:int(v) for k,v in e['filter'].value_counts().items()})
    print(r.head(40)[['id','ra','dec','photos','nights','first','days','miss','before','after','mags','err','star','sharp','gal','score']].round(3).to_string())
    r[['id','ra','dec']].rename(columns={'id':'light'}).to_csv(W+f'lists/l_{n}.csv',index=False)
    I,_=runplant(d,e,nn,p,30,SEED); J,_=runplant(d,e,nn,p,big,7); k=int(I.found.sum()); k2=int(J.found.sum()); PLNT[n]=(k,wil(k,30),k2,wil(k2,big)); I.to_csv(W+f'planted30_{n}.csv',index=False); J.to_csv(W+f'planted{big}_{n}.csv',index=False); print('planted: 30 ->',k,wil(k,30),'|',big,'->',k2,wil(k2,big))
    return I,J
def ktc(n): return subprocess.Popen([sys.executable,W+'code/ktc.py',f'l_{n}.csv',f'r_{n}.csv'],cwd=W+'lists',stdout=open(W+f'lists/ktc_{n}.log','w'),stderr=subprocess.STDOUT,start_new_session=True)
def load(f):
    H=[h for h in fits.open(f) if h.data is not None and h.data.ndim==2][0]; return H.data.astype(float),WCS(H.header),H.header
def sheet(n,ids,out,cols=11,h=30):
    PL=pd.read_csv(W+f'plan_cuts_{n}.csv',dtype={'id':str}); fig,ax=plt.subplots(len(ids),cols,figsize=(cols*1.35,len(ids)*1.5)); ax=np.atleast_2d(ax)
    for a in ax.flat: a.axis('off')
    for i,o in enumerate(ids):
        g=PL[PL.id==o].sort_values('mjd'); g=g[[os.path.exists(W+f'vr/{o}_{e}.fits') for e in g.exp]]
        if len(g)>cols:
            on=g[g.on]; k=max(0,cols-min(len(on),6)); of=g[~g.on]; of=of.iloc[np.unique(np.linspace(0,len(of)-1,k).astype(int))]; g=pd.concat([on.iloc[np.unique(np.linspace(0,len(on)-1,min(len(on),6)).astype(int))],of]).sort_values('mjd')
        for j,q in enumerate(g.itertuples()):
            d,w,_=load(W+f'vr/{o}_{q.exp}.fits'); x,y=map(float,w.all_world2pix(q.ra,q.dec,0)); x0,y0=int(round(x)),int(round(y)); c=np.full((2*h+1,2*h+1),np.nan)
            ya,yb,xa,xb=max(0,y0-h),min(d.shape[0],y0+h+1),max(0,x0-h),min(d.shape[1],x0+h+1)
            if yb>ya and xb>xa: c[ya-y0+h:yb-y0+h,xa-x0+h:xb-x0+h]=d[ya:yb,xa:xb]
            m=np.nanmedian(d); s=1.48*np.nanmedian(abs(d-m)); a=ax[i,j]; a.imshow((c-m)/s if s>0 else c,cmap='gray',vmin=-2,vmax=10,origin='lower'); a.add_patch(plt.Circle((h,h),7,fill=False,ec='lime' if q.on else 'orange',lw=1))
            a.set_title(f"{day(q.mjd)[2:]} {q.f}{'*' if q.on else ''}",fontsize=7,color='green' if q.on else 'k',pad=1)
        ax[i,0].text(-.05,.5,o,transform=ax[i,0].transAxes,rotation=90,va='center',ha='right',fontsize=7)
    fig.subplots_adjust(0.03,0,1,.97,.03,.12); fig.savefig(out,dpi=100); plt.close(fig)
def nightly(o):
    T=pd.read_csv(W+f'lc_{o}.csv'); T=T[T.err>0].copy(); T['night']=np.floor(T.mjd-.67); T['bad']=T.chi>4; out=[]
    for (n,f),g in T[~T.bad].groupby(['night','f']):
        w=1/(g.err**2*np.clip(g.chi,1,None)); F=(g.flux*w).sum()/w.sum(); e=1/math.sqrt(w.sum())
        out.append((day(g.mjd.mean()),g.mjd.mean(),f,len(g),g.kind.iloc[0],F,e,F/e,22.5-2.5*math.log10(F) if F>3*e else np.nan,1.0857*e/F if F>3*e else np.nan,22.5-2.5*math.log10(max(F,0)+3*e)))
    return pd.DataFrame(out,columns='date mjd f photos kind flux err sn mag mag_err lim3'.split()).sort_values('mjd'),T
def rd(L,s=3.5):
    for o in L:
        if not os.path.exists(W+f'lc_{o}.csv'): print(o,'not measured'); continue
        n1,_=nightly(o); g=n1[n1.sn.abs()>s]; print(o,'nights',len(n1),'off',(n1.kind=='off').sum()); print(g[['date','f','photos','kind','flux','err','sn','mag','mag_err','lim3']].round(2).to_string(index=False,header=False) if len(g) else '   none over limit')
def master(ns):
    M=pd.concat([pd.read_csv(W+f'master_{n}.csv',dtype={'id':str,'brick':str}) for n in ns if os.path.exists(W+f'master_{n}.csv')]).drop_duplicates('id'); M.to_csv(W+'master.csv',index=False); return M.set_index('id')
def neigh(M,rad=12):
    out=[]
    for b,g in M.reset_index().groupby('brick'):
        T=fits.open(W+f'trac/{b}.fits',memmap=True)[1].data; ra=np.array(T['ra']); de=np.array(T['dec'])
        for z in g.itertuples():
            r=np.hypot((ra-z.ra)*math.cos(math.radians(z.dec)),de-z.dec)*3600; k=np.flatnonzero((r<rad)&np.array(T['brick_primary']))
            for i in k[np.argsort(r[k])]:
                t=T[i]; mg=lambda f:22.5-2.5*math.log10(t['flux_'+f]) if t['flux_'+f]>0 else np.nan
                out.append((z.id,round(r[i],2),str(t['type']).strip(),*[round(mg(f),2) for f in 'griz'],round(float(t['shape_r']),2),int(t['nobs_r']),float(ra[i]),float(de[i])))
    return pd.DataFrame(out,columns='id sep type g r i z rad nobs ra dec'.split())
from scipy.optimize import least_squares
def posfit(s):
    h=s['im'].shape[0]; yy,xx=np.mgrid[0:h,0:h]; m=(s['iw']>0)&(np.hypot(xx-s['x'],yy-s['y'])<7); Pf=s.setdefault('Pf',smp.spline_filter(s['P'],order=3)); d=s['im'][m]; sw=np.sqrt(s['iw'][m])
    def f(p):
        q=s['J']@np.array(p[:2]); return (p[2]*smp.psf_at(Pf,xx[m]-s['x']-q[0],yy[m]-s['y']-q[1])+p[3]-d)*sw
    r=least_squares(f,[0,0,2,0]); V=np.linalg.inv(r.jac.T@r.jac); return r.x,np.sqrt(np.diag(V)),2*r.cost/m.sum()
def direct(s,de=0,dn=0):
    h=s['im'].shape[0]; yy,xx=np.mgrid[0:h,0:h]; q=s['J']@np.array([de,dn]); m=(s['iw']>0)&(np.hypot(xx-s['x']-q[0],yy-s['y']-q[1])<9); Pf=s.setdefault('Pf',smp.spline_filter(s['P'],order=3)); p=smp.psf_at(Pf,xx[m]-s['x']-q[0],yy[m]-s['y']-q[1]); w=s['iw'][m]; d=s['im'][m]
    A=np.c_[p,np.ones_like(p)]; H=A.T@(A*w[:,None]); r=np.linalg.solve(H,A.T@(w*d)); res=d-A@r; c=(res**2*w).sum()/m.sum(); return r[0],math.sqrt(np.linalg.inv(H)[0,0]*max(1,c)),c
CTRL=[(3.2*math.cos(t),3.2*math.sin(t)) for t in np.arange(8)*math.pi/4]
def stamps(o): return sorted(pickle.load(open(W+f'st_{o}.pkl','rb')),key=lambda s:s['mjd'])
def table(o,S,lo,hi,post=60):
    rows=[]
    for s in S:
        f,e,c=direct(s); cs=[(lambda a_:a_[0]/a_[1])(direct(s,*k)) for k in CTRL]; rows.append((s['mjd'],s['f'],f,e,c,s['fwhm'],*cs))
    T=pd.DataFrame(rows,columns='mjd f flux err chi fwhm'.split()+[f'c{i}' for i in range(8)]); T['sn']=T.flux/T.err; T['date']=[day(m) for m in T.mjd]; T['mag']=np.where(T.sn>3,22.5-2.5*np.log10(T.flux.clip(1e-9)),np.nan); T['lim']=22.5-2.5*np.log10(T.flux.clip(0)+3*T.err); T['season']=season(T.mjd); T['on']=(T.mjd>lo-1)&(T.mjd<hi+post); return T
def seas(T):
    out=[]
    for (se,f),g in T[~T.on].groupby(['season','f']): w=1/g.err**2; F=(g.flux*w).sum()/w.sum(); e=w.sum()**-.5; out.append((f'{se}/{se+1-2000}',f,len(g),round(F,3),round(e,3),round(F/e,1),round(22.5-2.5*math.log10(max(F,0)+3*e),2)))
    return pd.DataFrame(out,columns='season f n flux err sn faintest'.split())
def logs(*pat,k=300):
    for p in pat:
        for l in sorted(glob.glob(W+p)): print('--',os.path.basename(l),'|',open(l).read()[-k:].replace('\n',' / '))
