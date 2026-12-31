import os,sys,glob,io,subprocess,json,warnings
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"):os.environ[k]="1"
warnings.filterwarnings("ignore")
import numpy as np,pandas as pd
from scipy import ndimage as ndi, optimize as opt
from concurrent.futures import ProcessPoolExecutor
W=os.environ["CS_WORKDIR"];C=W+"/.cache/macho";CUT=W+"/.cache/cut/"
def raw(F,T,s):
    p=W+f'/.cache/raw_{F}_{T}_{s}.txt'
    if not os.path.exists(p) or os.path.getsize(p)<99:
        subprocess.run(f"curl -sfL -m 100 https://macho.nci.org.au/macho_photometry/F_{F}/F_{F}.{T}.gz | zgrep '^;{F};{T};{s};' > {p}",shell=True)
    a=pd.read_csv(p,sep=';',header=None)
    return pd.DataFrame(dict(mjd=a[4],obs=a[5],pier=a[6],exp=a[7],air=a[8],r=a[9],re=a[10],fwr=a[21],b=a[24],be=a[25],fwb=a[36]))

def auto(k,t0,name,npk=2):
    a=raw(*k);a=a[(a.fwr>1.5)&(a.fwb>1.5)&((a.re<1)|(a.be<1.5))];w=a[(a.mjd>t0-45)&(a.mjd<t0+60)]
    far=a[abs(a.mjd-t0)>250];up=np.fmax(np.where(a.re<1,far.r[far.re<1].median()-a.r,np.nan),np.where(a.be<1.5,far.b[far.be<1.5].median()-a.b,np.nan));a=a.assign(up=up,fw=np.maximum(a.fwr,a.fwb));w=a[(a.mjd>t0-45)&(a.mjd<t0+60)&(a.up>0)]
    top=np.sort(w.up)[-min(4,len(w))];g=w[w.up>=.7*top];pier=g.pier.mode()[0];g=g[g.pier==pier]
    p=g.assign(q=g.fw/g.up.clip(upper=2*top)).nsmallest(npk,'q');a=a[a.pier==pier];tt=p.mjd.iloc[0];b=a[a.mjd<tt-150].nsmallest(1,'fw');c=a[a.mjd>tt+250].nsmallest(1,'fw')
    if not len(c):c=a[a.mjd<tt-150].nsmallest(2,'fw').iloc[1:]
    if not len(b):b=a[a.mjd>tt+250].nsmallest(2,'fw').iloc[1:]
    obs=list(p.obs)+list(b.obs)+list(c.obs);return dict(name=name,peaks=[int(v) for v in p.obs],refs=[int(v) for v in list(b.obs)+list(c.obs)],mjd=a.set_index('obs').mjd.reindex(obs).round(1).tolist(),fw=a.set_index('obs').fw.reindex(obs).tolist())

def cutrun(name,ra,de,obs):
    p=subprocess.run([sys.executable,W+'/.cache/cut.py',name,str(ra),str(de)]+[str(o) for o in obs],capture_output=True,text=True,env=os.environ|{'CS_WORKDIR':W});return p.stdout+p.stderr[-300:]

def prep(im):
    return im-np.nanmedian(im)

def diff(a,b):
    """a peak, b reference (both north up). fit shift, blur, scale; masked outside data"""
    a,b=prep(a),prep(b);ok=np.isfinite(a)&np.isfinite(b)&(a>-2000)&(b>-2000)
    if ok.sum()<1500: raise ValueError('few pixels')
    A0=np.where(ok,a,0);B0=np.where(ok,b,0);m=ndi.binary_erosion(ok,iterations=3);m[:5]=m[-5:]=0;m[:,:5]=m[:,-5:]=0;m[35:46,35:46]=0
    m&=(ndi.maximum_filter(np.maximum(A0,B0),3)<np.percentile(A0[ok],99.6))
    def mod(v):
        A=ndi.shift(B0,(v[0],v[1]),order=3,mode='nearest');B=A0
        if v[2]>0:A=ndi.gaussian_filter(A,v[2])
        else:B=ndi.gaussian_filter(A0,-v[2])
        X=np.c_[A[m],np.ones(m.sum())];c,*_=np.linalg.lstsq(X,B[m],rcond=None);return np.where(ndi.binary_erosion(ok,iterations=2),B-c[0]*A-c[1],np.nan),c
    f=lambda v:np.nansum(np.abs(mod(v)[0][m]))
    best=min((opt.minimize(f,[0,0,g],method='Nelder-Mead',options=dict(maxiter=90,initial_simplex=np.array([[0,0,g],[1.5,0,g],[0,1.5,g],[0,0,g*.2]]))) for g in (.8,-.8)),key=lambda r:r.fun)
    d_,c=mod(best.x);return d_,np.r_[best.x,c[0]],m

def cent(d,m):
    q=ndi.gaussian_filter(np.nan_to_num(d),1.2);s=1.4826*np.median(abs(q[m]-np.median(q[m])));bx=q[34:47,34:47];j,i=np.unravel_index(bx.argmax(),bx.shape);j+=34;i+=34
    y,x=np.mgrid[:81,:81];mm=(abs(y-j)<=3)&(abs(x-i)<=3)&(np.nan_to_num(d)>0);return (x[mm]*d[mm]).sum()/d[mm].sum()-40,(y[mm]*d[mm]).sum()/d[mm].sum()-40,q[j,i]/s


def coords(rows):
    """rows: list of (F,T,s) -> dict to ra,dec"""
    out={}
    for F in {r[0] for r in rows}:
        fn=[p for p in (C+f'/stars/ds{F}.gz',C+f'/stars/DS{F}.gz') if os.path.exists(p)][0]
        a=pd.read_csv(fn,sep=';',header=None,usecols=[1,2,3,4]);a.columns=['T','s','ra','de'];a=a.drop_duplicates(['T','s']).set_index(['T','s'])
        for r in rows:
            if r[0]==F:
                v=a.loc[(r[1],r[2])];h=[float(q) for q in v.ra.split(':')];d=[float(q) for q in v.de.split(':')];out[r]=(15*(h[0]+h[1]/60+h[2]/3600),-(abs(d[0])+d[1]/60+d[2]/3600))
    return out
def vet(a):
    k,t0,nm,ra,de=a;o=CUT+f'vet_{nm}.json'
    if os.path.exists(o):return json.load(open(o))
    try:
        u=auto(k,t0,nm);u.update(key=list(k),ra=ra,de=de,t0=t0);u['log']=cutrun(nm,ra,de,u['peaks']+u['refs'])[-300:]
        for bd in 'RB':
            best=None
            for p in u['peaks']:
                fp=CUT+f'{nm}_{p}.npz'
                if not os.path.exists(fp):continue
                z=np.load(fp)
                for q in u['refs']:
                    fq=CUT+f'{nm}_{q}.npz'
                    if not os.path.exists(fq):continue
                    y=np.load(fq)
                    if bd not in z or bd not in y:continue
                    try:dd,pp,m=diff(z[bd],y[bd])
                    except Exception:continue
                    c=cent(dd,m);r=dict(E=-c[0]*.628,N=c[1]*.628,snr=c[2],peak=p,ref=q,edge=float(np.nanmin(z[bd+'edge'])))
                    if best is None or np.hypot(r['E'],r['N'])<2.5 and r['snr']>best['snr']:best=r;np.savez(CUT+f'dif_{nm}_{bd}.npz',d=dd,p=z[bd],r=y[bd])
            u[bd]=best
        json.dump(u,open(o,'w'),default=float);return u
    except Exception as e:return dict(name=nm,key=list(k),err=repr(e)[:150])
if __name__=='__main__':
    J=[(tuple(j[0]),j[1],j[2]) for j in json.load(open(sys.argv[1]))];P=coords([j[0] for j in J])
    with ProcessPoolExecutor(int(sys.argv[2])) as p:
        for u in p.map(vet,[(k,t,n,*P[k]) for k,t,n in J]):print(json.dumps({q:u.get(q) for q in ('name','key','R','B','err')},default=float),flush=True)
    print('DONE',flush=True)
