# downloads SPHEREx cut-outs (public S3 copy) for a sky position
import requests,io,os,re,time,pickle,sys,numpy as np,pandas as pd
from astropy.io import fits
from concurrent.futures import ThreadPoolExecutor
C=os.environ['CS_WORKDIR']+'/.cache/spx/'
def lst(tag,ra,de):
    fn=C+f'list_{tag}.csv'
    if os.path.exists(fn): return pd.read_csv(fn)
    q=f"select 'https://irsa.ipac.caltech.edu/' || a.uri || '?center={ra},{de}d&size=0.03' as uri,p.time_bounds_lower as t0,p.energy_bandpassname as band from spherex.artifact a join spherex.plane p on a.planeid=p.planeid where 1=contains(point('ICRS',{ra},{de}),p.poly) order by p.time_bounds_lower"
    for k in range(4):
        try:
            t=requests.get('https://irsa.ipac.caltech.edu/TAP/sync',params=dict(QUERY=q,FORMAT='csv'),timeout=240).text; d=pd.read_csv(io.StringIO(t)); assert 'uri' in d and len(d),t[:200]; open(fn,'w').write(t); return d
        except Exception as e: er=e; time.sleep(2)
    raise er
def tables(d):
    if os.path.exists(C+'detector_tables.pkl'): return
    k=d.uri.str.extract(r'1?D(\d)_spx')[0]
    def f(s):
        for i in range(4):
            try:
                h=fits.open(io.BytesIO(requests.get('https://nasa-irsa-spherex.s3.us-east-1.amazonaws.com/'+s[1].split('?')[0].split('/ibe/data/spherex/')[1],timeout=80).content)); t=h[5].data; return s[0],{c:np.array(t[c]) for c in('XCENTER','YCENTER','EPSF')},{c:np.array(h[6].data[c][0]) for c in('X','Y','VALUES')}
            except Exception as e: er=e; time.sleep(2)
        raise er
    with ThreadPoolExecutor(6) as po: P=list(po.map(f,[(x,d.uri[k==x].iloc[1]) for x in '123456']))
    pickle.dump({q[0]:dict(xc=q[1]['XCENTER'],yc=q[1]['YCENTER'],psf=q[1]['EPSF'].astype('f4'),X=q[2]['X'],Y=q[2]['Y'],V=q[2]['VALUES']) for q in P},open(C+'detector_tables.pkl','wb'))
def grab(tag,ra,de,hw=9):
    fn=C+f'cut_{tag}.pkl'
    if os.path.exists(fn): return pickle.load(open(fn,'rb'))
    d=lst(tag,ra,de); print(tag,len(d),d.t0.min(),d.t0.max(),flush=True); tables(d)
    ns={}; exec(open(C+'s3cut.py').read(),ns)
    with ThreadPoolExecutor(20) as po: R=ns['galaxy'](po,tag,ra,de,d.uri.tolist(),hw)
    t0=dict(zip(d.uri,d.t0))
    for r in R: r['t0']=t0.get(r['uri'])
    pickle.dump(R,open(fn,'wb')); return R
