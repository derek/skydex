import json,os,numpy as np,pandas as pd
from weigh import C
def night(t,f,e,floor,mn=1):
    x=pd.DataFrame(dict(t=t,f=f,e=e)).dropna(); k=np.floor(x.t+.2).astype(int); o=[]
    for _,g in x.groupby(k):
        W=1/g.e**2; s=1/np.sqrt(W.sum()); sd=g.f.std()/np.sqrt(len(g)) if len(g)>2 else 0
        o.append((g.t.mean(),g.f.median(),np.sqrt(max(s,sd)**2+(floor*g.f.median())**2)))
    return pd.DataFrame(o,columns=['t','f','e'])
def vista(sid):
    p=f'{C}/vv/{sid}.csv'
    if not os.path.exists(p): return []
    d=pd.read_csv(p)
    if len(d)<20: return []
    d=d[(d.amb==0)|d.amb.isna()] if (d.amb==0).sum()>20 else d
    f=10**(-.4*(d.ks-14)); return [('VISTA Ks',night(d.t,f,d.e*f/1.0857,.006))]
def ztf(sid):
    p=f'{C}/ztf/{sid}.json'; o={}
    if not os.path.exists(p): return []
    for oid,v in json.load(open(p)).items():
        l=v['lc']
        if len(l)<15: continue
        t=np.array([x['mjd'] for x in l])+.5-50000; mg=np.array([x['mag'] for x in l]); e=np.array([x['magerr'] for x in l]); f=10**(-.4*(mg-18))
        b=night(t,f,e*f/1.0857,.008)
        if len(b)>10: o[f"ZTF {v['meta']['filter']} {oid}"]=b
    return list(o.items())
def both(sid): return vista(sid)+ztf(sid)
