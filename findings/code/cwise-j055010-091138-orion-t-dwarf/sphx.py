# Forced photometry of one spot on every public SPHEREx picture (0.75 to 5 microns), neighbours fitted at the same time
import sys,os,io,time,pickle,json; sys.path.insert(0,'work/code')
import numpy as np,pandas as pd,urllib.request,urllib.parse,warnings; warnings.filterwarnings('ignore')
import h3base as h3
from concurrent.futures import ThreadPoolExecutor
def near(ra,dec,rad=45,skip=5,exclude=()):
    q=f"SELECT source_name,ra,dec,w1mpro as w1,w2mpro as w2 FROM catwise2020.main WHERE q3c_radial_query(ra,dec,{ra},{dec},{rad/3600}) AND (w1mpro<16.6 OR w2mpro<16.2)"
    u='https://datalab.noirlab.edu/query/query?'+urllib.parse.urlencode({'sql':q,'ofmt':'csv','out':'','async':'False','drop':'False','profile':'default'})
    for k in range(6):
        try: c=pd.read_csv(io.StringIO(urllib.request.urlopen(urllib.request.Request(u,headers={'X-DL-AuthToken':'anonymous.0.0.anon_access','X-DL-TimeoutRequest':'60'}),timeout=70).read().decode())); break
        except Exception as e: err=e; time.sleep(3)
    else: raise err
    c['sep']=np.hypot((c.ra-ra)*np.cos(np.radians(dec)),c.dec-dec)*3600
    return c[(c.sep>skip)&~c.source_name.isin(exclude)].sort_values('sep').reset_index(drop=True)
def run(tag,ra,dec,exclude=(),mx=9999,workers=10,nb=None):   # ra,dec: where the object should be in 2025.8
    f=f'work/sx/{tag}.pkl'; os.makedirs('work/sx',exist_ok=True)
    if os.path.exists(f): return pickle.load(open(f,'rb'))
    im=h3.spherex_list(ra,dec); 
    if len(im)>mx: im=im.iloc[np.linspace(0,len(im)-1,mx).astype(int)].reset_index(drop=True)
    c=near(ra,dec,exclude=exclude) if nb is None else nb
    with ThreadPoolExecutor(workers) as ex: S=list(ex.map(h3.spx,[(u,ra,dec) for u in im.uri]))
    F=[]
    for r,t0 in zip(S,im.t0):
        if 'err' in r: continue
        r['t0']=t0
        try: q=h3.fit(r,ra,dec,c)
        except Exception: q=None
        if q: F.append(q)
    o=dict(n=len(im),err=sum('err' in r for r in S),used=len(F),near=c,F=F,raw=S); pickle.dump(o,open(f,'wb')); return o
def spectrum(o,k=0,edges=None):
    L=np.array([q['lam'] for q in o['F']]);A=np.array([q['f'][k] for q in o['F']]);E=np.array([q['e'][k] for q in o['F']])
    if edges is None: edges=np.r_[np.arange(.75,2.45,.1),np.arange(2.45,3.8,.15),np.arange(3.8,5.05,.1)]
    R=[]
    for a,b in zip(edges[:-1],edges[1:]):
        m=(L>=a)&(L<b)&np.isfinite(A)&(E>0)
        if m.sum()<1: continue
        v=A[m];w=1/E[m]**2; med=np.median(v); g=abs(v-med)<4*np.maximum(E[m],1.48*np.median(abs(v-med))); s=(v[g]*w[g]).sum()/w[g].sum(); e=1/np.sqrt(w[g].sum())
        R.append(((a+b)/2,s*1000,e*1000*max(1,np.sqrt(((v[g]-s)**2*w[g]).sum()/max(1,g.sum()-1))),int(g.sum())))
    return pd.DataFrame(R,columns=['lam','f_uJy','e_uJy','n'])
def index(o,k=0):
    L=np.array([q['lam'] for q in o['F']]);A=np.array([q['f'][k] for q in o['F']])*1000;E=np.array([q['e'][k] for q in o['F']])*1000
    def b(x,y):
        m=(L>=x)&(L<y)&np.isfinite(A); v=A[m];e=E[m]
        if len(v)<3: return np.nan,np.nan
        c=np.median(v); g=abs(v-c)<4*np.maximum(e,1.48*np.median(abs(v-c))); w=1/e[g]**2; s=(v[g]*w).sum()/w.sum(); return s,max(1/np.sqrt(w.sum()),np.std(v[g])/np.sqrt(g.sum()))
    d=dict(z=b(.75,.95),J=b(1.24,1.32),H=b(1.53,1.62),H2=b(1.62,1.75),K=b(2.0,2.2),ch4=b(3.1,3.6),L=b(3.8,4.0),M=b(3.95,4.2),CO=b(4.5,4.9))
    return d
if __name__=='__main__':
    t=time.time(); o=run(sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),mx=int(sys.argv[4]) if len(sys.argv)>4 else 9999)
    print(o['n'],o['err'],o['used'],len(o['near']),round(time.time()-t)); print(o['near'].head(8).to_string()); print(spectrum(o).round(1).to_string()); print({k:tuple(np.round(v,1)) for k,v in index(o).items()})
