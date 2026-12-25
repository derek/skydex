# test the sources hunt #1 listed but never looked at (rows "scored")
import sys,os,json,time; sys.path.insert(0,'/root/cold/code'); import warnings; warnings.filterwarnings('ignore')
import mover,pandas as pd
from concurrent.futures import ThreadPoolExecutor
src,out,W=sys.argv[1],sys.argv[2],int(sys.argv[3])
done={json.loads(l)['n'] for l in open(out)} if os.path.exists(out) else set()
t=pd.read_csv(src); t=t[t.result=='scored'] if 'result' in t else t
t=t[~t.object.isin(done)].pipe(lambda x: x if 'rank' in src or 'new' in src else x.sort_values('motion_sigma',ascending=False)); print(len(t),flush=True); T0=time.time()
def f(r):
    try: v=mover.vet(r.ra,r.dec,r.pmra,r.pmdec,mjd=57170.)
    except Exception as e: return dict(n=r.object,err=str(e)[:100])
    v['nep']=v.pop('n'); return dict(n=r.object,ra=r.ra,dec=r.dec,w1=r.w1,w2=r.w2,pmra=r.pmra,pmdec=r.pmdec,sn=r.motion_sigma,**{k:round(float(x),3) for k,x in v.items()})
with ThreadPoolExecutor(W) as ex, open(out,'a') as o:
    for i,x in enumerate(ex.map(f,t.itertuples())):
        if 'err' in x: print(x,flush=True)
        else: o.write(json.dumps(x)+'\n'); o.flush()
        if i%10==0: print(i,round(time.time()-T0),flush=True)
print('done',flush=True)
