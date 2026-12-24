"""Compare one light's measured brightness with standard supernova curves (sncosmo). kindfit.py light z sz ebv. Fits at the galaxy's distance and with the distance free."""
import sys,os,time,json,math,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
import sncosmo; from astropy.table import Table; from concurrent.futures import ThreadPoolExecutor
C=os.environ['CS_WORKDIR']+'/.cache/'; sncosmo.conf.data_dir=C+'sncosmo'; os.makedirs(C+'sncosmo',exist_ok=True)
o,z0,sz,ebv=sys.argv[1],*map(float,sys.argv[2:5])
T=pd.read_csv(C+f'lc_{o}.csv'); T=T[(T.kind=='on')&(T.chi<4)&(T.fwhm<3)].copy()
S={'Ia':['salt3'],'Ia, 91bg-like':['nugent-sn91bg'],'Ib/c':['nugent-sn1bc','v19-2007gr-corr','v19-2009jf-corr','v19-2004gq-corr'],'IIb':['v19-1993j-corr','v19-2011dh-corr','v19-2008ax-corr'],'II':['nugent-sn2p','nugent-sn2l','v19-2013ej-corr','v19-1999em-corr','v19-2012aw-corr'],'IIn':['nugent-sn2n','v19-2010al-corr']}
def get(s):
    for k in range(4):
        try: return s,sncosmo.get_source(s)
        except Exception as e: er=repr(e)[:100]; time.sleep(1+k)
    return s,er
with ThreadPoolExecutor(3) as p: SRC=dict(p.map(get,[s for v in S.values() for s in v]))
for s,v in SRC.items():
    if isinstance(v,str): print('no template',s,v)
from scipy.optimize import least_squares
b=np.array(['des'+f for f in T.f]); t=T.mjd.values; F=T.flux.values; E0=T.err.values; ab=sncosmo.get_magsystem('ab'); pk=t[np.argmax(np.where(T.f=='r',F,0))]
DL=lambda z:5*math.log10((1+z)*299792.458/70*np.trapezoid(1/np.sqrt(.3*(1+np.linspace(0,z,400))**3+.7),np.linspace(0,z,400))*1e5)
def fit(kind,s,free):
    ia=s=='salt3'; m=sncosmo.Model(SRC[s],effects=[sncosmo.F99Dust()]+([] if ia else [sncosmo.F99Dust()]),effect_names=['mw']+([] if ia else ['host']),effect_frames=['obs']+([] if ia else ['rest'])); m.set(mwebv=ebv); best=None
    amp='x0' if ia else 'amplitude'; phs=np.arange(pk-60,pk+16,6.) if 0 else None
    p0,p1=SRC[s].minphase(),SRC[s].maxphase(); ph=np.linspace(p0,min(p1,40),300); off=0 if ia else float(ph[np.argmax(SRC[s].flux(ph,np.array([5000.,5500.,6000.])).sum(1))])
    zs=np.arange(.02,.61,.02) if free else np.arange(max(.02,z0-2*sz),z0+2*sz+.001,.01)
    for z in zs:
        for ex in ([(x1,c) for x1 in (-2,-1,0,1) for c in (-.15,-.05,.05,.15,.3)] if ia else [(e,) for e in (0,.15,.35,.6)]):
            for d in np.arange(-14,17,2.):
                m.set(z=z,t0=pk+d-off*(1+z)); m.set(**({'x1':ex[0],'c':ex[1],'x0':1} if ia else {'hostebv':ex[0],'amplitude':1}))
                try: f=m.bandflux(b,t,zp=22.5,zpsys='ab')
                except ValueError: continue
                if not np.isfinite(f).all() or f.max()<=0: continue
                e=E0; A=(F*f/e**2).sum()/(f*f/e**2).sum()
                for _ in range(3): e=np.sqrt(E0**2+(.07*A*f)**2); A=max((F*f/e**2).sum()/(f*f/e**2).sum(),1e-40)
                c=(((F-A*f)/e)**2).sum(); lp=2*np.log(e/E0).sum(); pr=0 if free else ((z-z0)/sz)**2
                if ia: pr+=ex[0]**2+(ex[1]/.1)**2
                if best is None or c+lp+pr<best['score']:
                    rm=-2.5*math.log10(A)+m.source_peakabsmag('bessellb','ab') if 0 else None
                    mm=m.copy() if hasattr(m,'copy') else m; best=dict(kind=kind,template=s,z=round(float(z),3),free=free,chi2=round(float(c),1),n=len(t),score=float(c+lp+pr),peak_mjd=round(float(pk+d),1),extra=[float(v) for v in ex],A=float(A),model=f*A)
    if best:
        m.set(z=best['z'],t0=best['peak_mjd']-off*(1+best['z'])); m.set(**({'x1':best['extra'][0],'c':best['extra'][1],'x0':best['A']} if ia else {'hostebv':best['extra'][0],'amplitude':best['A']}))
        try: best['M_B']=round(float(m.source_peakmag('bessellb','ab')-DL(best['z'])),2)
        except Exception as e: best['M_B']=None
        g=np.arange(56590,56690,1.); best['curve']={}
        for f in 'griz':
            y=np.array(m.bandflux('des'+f,g,zp=22.5,zpsys='ab')); best['curve'][f]=[float(v) for v in y]
        best['grid']=[float(v) for v in g]; best['model']=[round(float(v),3) for v in best['model']]
    return best
from multiprocessing import Pool
def go(a): 
    try: return fit(*a)
    except Exception as e: return dict(kind=a[0],template=a[1],free=a[2],err=repr(e)[:150])
J=[(k,s,fr) for fr in (False,True) for k,v in S.items() for s in v if not isinstance(SRC[s],str)]
if __name__=='__main__':
    with Pool(4) as p: R=[r for r in p.imap_unordered(go,J,chunksize=1) if r]
    json.dump(R,open(C+f'kind_{o}.json','w'))
    for fr in (False,True):
        print('distance free' if fr else f'distance held at z {z0} +- {sz}')
        for r in sorted([r for r in R if r['free']==fr and 'chi2' in r],key=lambda r:r['score']): print(r['kind'],r['template'],'z',r['z'],'chi2',r['chi2'],'n',r['n'],'score',round(r['score'],1),'peak',r['peak_mjd'],'extra',r['extra'],'M_B',r.get('M_B'))
    print([r for r in R if 'err' in r]); print('END')
