# same TESS full-frame search on other stars (controls): faint ordinary white dwarfs, known debris stars, listed dimmers
import requests,zipfile,io,os,sys,glob,json,pickle,importlib.util,warnings
import numpy as np
from concurrent.futures import ThreadPoolExecutor
warnings.filterwarnings('ignore')
spec=importlib.util.spec_from_file_location('tf',sys.argv[1]); tf=importlib.util.module_from_spec(spec); spec.loader.exec_module(tf)
TG=json.load(open('data/targets.json')); out={}
def g(a):
    k,ra,de,s=a; f=f'data/mc/{k}/s{s}.fits'
    if not os.path.exists(f):
        for _ in range(2):
            try:
                r=requests.get('https://mast.stsci.edu/tesscut/api/v0.1/astrocut',params=dict(ra=ra,dec=de,y=13,x=13,sector=s),timeout=200)
                z=zipfile.ZipFile(io.BytesIO(r.content)); n=[q for q in z.namelist() if q.endswith('.fits')][0]; open(f,'wb').write(z.read(n)); break
            except Exception as e: err=repr(e)[:60]
        else: return k,s,None
    try: return k,s,tf.one(s,ra,de,f'data/mc/{k}/')
    except Exception as e: return k,s,None
J=[]
for k,(ra,de) in TG.items():
    os.makedirs(f'data/mc/{k}',exist_ok=True)
    try: S=sorted({int(x['sector']) for x in requests.get('https://mast.stsci.edu/tesscut/api/v0.1/sector',params=dict(ra=ra,dec=de),timeout=60).json()['results']})
    except Exception: print('nosec',k); continue
    S=[s for s in S if s<70][:10]; print(k,S,flush=True); J+=[(k,ra,de,s) for s in S]
with ThreadPoolExecutor(6) as ex:
    for k,s,r in ex.map(g,J): out.setdefault(k,[]).append(r)
pickle.dump(out,open('data/mc.pkl','wb')); print('DONE')
