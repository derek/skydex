"""Harder tests of the red dwarf: each telescope's own conditions (seeing, sky, airmass) and slow drifts are taken out of the KMTNet light curve.
Run: python3 harder_tests.py      needs numpy, scipy, pandas; about 1 minute"""
import io, os, re, tarfile, urllib.request, warnings; warnings.filterwarnings('ignore')
os.environ.setdefault('LENS4', os.path.abspath('data'))
import numpy as np, pandas as pd
from scipy.optimize import least_squares
from lumlens import *
SID,EV='4050790021483486592','KMT-2018-BLG-1807'; RA,DEC,PLX,EPLX,PM=271.8375558,-28.6947758,4.7038,.0866,(18.2138,1.4924); T0,MASS,BULGE=8189.846,.313,(-2.754,-5.189,2.69,2.44)
def raw(name,shift=0.):
    """nightly means with seeing, sky and airmass kept"""
    p=f'data/kmt/{name}.tgz'; _,y,_,n=name.split('-')
    if not os.path.exists(p):
        os.makedirs('data/kmt',exist_ok=True); b=urllib.request.urlopen(f'https://kmtnet.kasi.re.kr/ulens/event/{y}/data/KB{y[2:]}{n}/pysis/pysis.tar.gz',timeout=120).read(); open(p,'wb').write(b)
    out=[]; T=tarfile.open(p)
    for m in T.getmembers():
        q=re.search(r"KMT([ACS])(\d\d)_I\.pysis",m.name)
        if not q: continue
        a=np.genfromtxt(io.BytesIO(T.extractfile(m).read()),comments='#',invalid_raise=False)
        if a.ndim<2 or a.shape[1]<8: continue
        x=pd.DataFrame(a[:,:8],columns=['t','df','edf','mag','em','fw','sky','am']).dropna(); x.loc[x.t>2e6,'t']-=2450000
        x=x[(x.mag>5)&(x.mag<25)&(x.em>0)&(x.em<.3)]
        if len(x)<15: continue
        x=x[(x.fw<=np.percentile(x.fw,92))&(x.am<2.6)]; x['f']=10**(-.4*(x.mag-18)); x['e']=x.em*x.f/1.0857; x['lsky']=np.log(x.sky.clip(50)); k=np.floor(x.t+.2).astype(int); o=[]
        for _,g in x.groupby(k):
            md=g.f.median(); s=1.4826*(g.f-md).abs().median(); h=g[(g.f-md).abs()<4*np.maximum(s,g.e)]
            if len(h): w=1/h.e**2; o.append([np.average(h.t,weights=w)+shift,h.f.median(),max(1/np.sqrt(w.sum()),.004*md),h.fw.mean(),h.lsky.mean(),h.am.mean()])
        if len(o)>40: out.append([f'KMT{q[1]}{q[2]}',np.array(o)])
    return out
class DL:
    """photometry-only lens fit; each telescope has its own nuisance columns"""
    def __init__(s,parts,cov=(),deg=0): s.ra,s.dec,s.tp=RA,DEC,T0; s.lab=[p[0] for p in parts]; s.D=[p[1].copy() for p in parts]; s.set(cov,deg)
    def set(s,cov=(),deg=0,year=False):
        s.cov,s.deg,s.year=cov,deg,year; s.S=[W4.shifts(d[:,0],s.tp,s.ra,s.dec) for d in s.D]; s.N=[]
        for d in s.D:
            c=[np.ones(len(d))]
            for k in cov:
                v=d[:,{'fw':3,'sky':4,'am':5}[k[:-1] if k[-1]=='2' else k]]; v=(v-v.mean())/(v.std()+1e-9); c.append(v**2 if k[-1]=='2' else v)
            y=(d[:,0]-8290)/100; c+=[y**k for k in range(1,deg+1)]
            if year: w=2*np.pi*d[:,0]/365.25; c+=[np.sin(w),np.cos(w)]
            s.N.append(np.stack(c,1))
        return s
    def track(s,q,S,t):
        al=(t-q[0])/np.exp(q[1])+q[3]*S[0]+q[4]*S[1]; return al,q[2]-q[3]*S[1]+q[4]*S[0]
    def phot(s,q,full=False):
        R,F=[],[]
        for d,S,N in zip(s.D,s.S,s.N):
            A,_=mag(*s.track(q,S,d[:,0])); X=np.c_[A-1,N]/d[:,2:3]; c=np.linalg.lstsq(X,d[:,1]/d[:,2],rcond=None)[0]; R.append(d[:,1]/d[:,2]-X@c); F.append(c[0]/c[1])
        return R,F
    def scale(s,q,clip=5):
        for i,r in enumerate(s.phot(q)[0]):
            k=abs(r)<clip*1.4826*np.median(abs(r)); s.D[i]=s.D[i][k]; s.D[i][:,2]*=max(np.sqrt(np.mean(r[k]**2)),.3)
        s.set(s.cov,s.deg,s.year)
def nopar(L,t0=T0,tes=(25,47,100),u=.03):
    return min((least_squares(lambda z:np.concatenate(L.phot([z[0],z[1],z[2]*np.exp(3.87-z[1]),0,0])[0]),[t0,np.log(te),u],x_scale=[.3,.2,.01],bounds=([t0-5,1,0],[t0+5,6.2,.8]),max_nfev=60) for te in tes),key=lambda s:s.cost)
def free(L,t0=T0,tes=(30,47,90),starts=((.2,1.2),(0,.3),(-.5,-.5),(.6,-.6),(-.6,.6),(0,-1.2)),u=.03):
    b=min(((least_squares(lambda z:np.concatenate(L.phot([z[0],np.log(te),z[1],*z[2:]])[0]),[t0,v*47/te,a*47/te,c*47/te],x_scale=[.3,.01,.1,.1],max_nfev=60),te) for te in tes for v in (u,-u) for a,c in starts),key=lambda s:s[0].cost)
    J=b[0].jac; return b[0],b[0].x[2:]*b[1],np.sqrt(np.diag(np.linalg.pinv(J.T@J)))[2:]*b[1],b[1]
def dwarf(L,pm=PM,plx=PLX,eplx=EPLX,src0=((-3,-5),(-6,-2),(0,-8))): return starlens(L,T0,.03,plx,eplx,pm,MASS,sM=.1,pmprior=BULGE,src0=src0)[0]

def line(L): b,(f,s,e,_),d=nopar(L),free(L),dwarf(L); return f"chi2: no Earth motion {2*b.cost:.1f}, free {2*f.cost:.1f}, red dwarf {2*d.cost:.1f} (ahead by {2*b.cost-2*d.cost:.1f}); signal (N,E) {np.round(s,1)} +- {np.round(e,1)} days"
if __name__=='__main__':
    P=raw(EV); q0=[8189.85,np.log(47),.03,.19,1.22]; C=('fw','sky','am')
    for lab,kw in (('as measured',{}),('seeing, sky and airmass out',dict(cov=C)),('also straight drift out',dict(cov=C,deg=1)),('also curved drift out',dict(cov=C,deg=2)),('also a yearly wave out',dict(cov=C,deg=2,year=True))):
        L=DL(P); L.set(**kw); [L.scale(q0) for _ in range(2)]; print(lab,line(L),flush=True)
