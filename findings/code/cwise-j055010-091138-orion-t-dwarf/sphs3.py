# SPHEREx photometry of one spot, byte ranges of the public S3 copy (the IRSA cut-out service was unstable)
import sys,os,io,time,pickle,re; os.environ['CS_WORKDIR']='work'; sys.path.insert(0,'work/code')
import numpy as np,pandas as pd,requests,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits
from concurrent.futures import ThreadPoolExecutor
from scipy.interpolate import RegularGridInterpolator
import h3base as h3
def retry(f,n=12):
    for k in range(n):
        try: return f()
        except Exception as e: er=e; time.sleep(1+k/2)
    raise er
def lst(ra,dec):
    def g():
        q=f"select a.uri,p.time_bounds_lower as t0,p.energy_bandpassname as band from spherex.artifact a join spherex.plane p on a.planeid=p.planeid where 1=contains(point('ICRS',{ra},{dec}),p.poly)"
        r=requests.post("https://irsa.ipac.caltech.edu/TAP/sync",data=dict(QUERY=q,FORMAT="csv"),timeout=40); d=pd.read_csv(io.StringIO(r.text)); assert 'uri' in d; return d
    return retry(g)
KT='work/.cache/spx/detector_tables.pkl'
def tables(l):
    def one(d):
        u=[x for x in l.uri if re.search(rf'1D{d}_spx',x)][0]; k=u.split('?')[0].split('/ibe/data/spherex/')[1] if '/ibe/data/spherex/' in u else u.split('data/spherex/')[1]
        h=fits.open(io.BytesIO(retry(lambda:requests.get('https://nasa-irsa-spherex.s3.us-east-1.amazonaws.com/'+k,timeout=90)).content)); t=h[5].data; w=h[6].data
        return d,dict(xc=np.array(t['XCENTER']),yc=np.array(t['YCENTER']),psf=np.array(t['EPSF']).astype('f4'),X=np.array(w['X'][0]),Y=np.array(w['Y'][0]),V=np.array(w['VALUES'][0]))
    with ThreadPoolExecutor(3) as ex: D=dict(ex.map(one,'123456'))
    pickle.dump(D,open(KT,'wb'))
def near(ra,dec,rad=45,skip=5):   # CatWISE neighbours from VizieR (CfA)
    def g():
        x=requests.get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv',params={'-source':'II/365/catwise','-c':f'{ra:.6f}{dec:+.6f}','-c.rs':rad,'-out':'Name,RA_ICRS,DE_ICRS,W1mproPM,W2mproPM','-out.max':900},timeout=50).text; assert '#Column' in x and '#INFO' in x and x.endswith('\n\n'),'cut'
        return x
    R=[l.split('\t') for l in retry(g).splitlines() if l and l[0]!='#']; R=[r for r in R if len(r)>4 and re.match(r'\s*\d',r[1])]
    f=lambda v: float(v) if v.strip() else np.nan
    c=pd.DataFrame([[r[0].strip()]+[f(v) for v in r[1:5]] for r in R],columns=['source_name','ra','dec','w1','w2'])
    c['sep']=np.hypot((c.ra-ra)*np.cos(np.radians(dec)),c.dec-dec)*3600
    return c[(c.sep>skip)&((c.w1<16.6)|(c.w2<16.2))].sort_values('sep').reset_index(drop=True)
def run(tag,ra,dec,nb=None,workers=24):
    f=f'work/sx/{tag}.pkl'
    if os.path.exists(f): return pickle.load(open(f,'rb'))
    im=lst(ra,dec)
    if not os.path.exists(KT): tables(im)
    im['uri']=['x/ibe/data/spherex/'+re.split('data/spherex/',u)[1] for u in im.uri]
    import s3cut; DT=s3cut.DT; c=near(ra,dec) if nb is None else nb
    with ThreadPoolExecutor(workers) as po: S=s3cut.galaxy(po,tag,ra,dec,list(im.uri))
    T=dict(zip(im.uri,im.t0)); II={d:RegularGridInterpolator((t['Y'],t['X']),t['V'],bounds_error=False,fill_value=None) for d,t in DT.items()}; F=[];raw=[]
    for r in S:
        if 'err' in r: raw.append(r); continue
        t=DT[r['det']]; lam,bw=II[r['det']]([(r['oxy'][1]+1,r['oxy'][0]+1)])[0]; r.update(psf=t['psf'][r['j']],lam=float(lam),bw=float(bw),t0=T[r['uri']]); raw.append(r)
        try: q=h3.fit(r,ra,dec,c)
        except Exception: q=None
        if q: F.append(q)
    o=dict(n=len(im),err=sum('err' in r for r in raw),used=len(F),near=c,F=F,raw=raw); pickle.dump(o,open(f,'wb')); return o
if __name__=='__main__':
    import sphx
    for a in sys.argv[1:]:
        n,ra,dec=a.split(','); t=time.time(); o=run(n,float(ra),float(dec)); print('####',n,o['n'],o['err'],o['used'],len(o['near']),round(time.time()-t)); print(o['near'].head(5).to_string()); print(sphx.spectrum(o).round(1).to_string()); print({k:tuple(np.round(v,1)) for k,v in sphx.index(o).items()},flush=True)
        if o['err']: print([r['err'] for r in o['raw'] if 'err' in r][:2])
