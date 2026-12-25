
import sys,os; sys.path.insert(0,'.'); import vet18,gat,pandas as pd,numpy as np,time,pickle
from concurrent.futures import ThreadPoolExecutor
H=pickle.load(open('hist.pkl','rb')) if os.path.exists('hist.pkl') else {}
d,n,k,p,f=vet18.cands(1.0); f=f[(f.seen=='')|f.seen.str.contains('erupt:11/checked.csv$|erupt:1[34]/checked.csv$')]; f=f[~f.jkas]; f=f[~(f.new1&(f.n1>0))]; f=f[(f[['n6','n11']].max(axis=1)>=9)]; f['o']=f.new1.astype(int); f=f.sort_values(['o','rise'],ascending=[True,False])
f['key']=[f'{a:.4f}_{b:.4f}' for a,b in zip(f.ra,f.dec)]; f=f[~f.key.isin(H)].reset_index(drop=True); t=time.time(); print(k,len(f),flush=True)

import requests,erupt
COL="mjd,w1mpro,w2mpro,w1sigmpro,w2sigmpro,cc_flags,qual_frame"
def one(a):
    k,ra,de=a
    for i in range(3):
        try:
            g=requests.get("https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query",params=dict(catalog="neowiser_p1bs_psd",spatial="cone",radius=3,radunits="arcsec",objstr=f"{ra:.6f} {de:+.6f}",outfmt=1,selcols=COL),timeout=60).text
            h=[l for l in g.splitlines() if l.startswith("|")]; b=[i for i,c in enumerate(h[0]) if c=="|"]; n=[h[0][s+1:e].strip() for s,e in zip(b,b[1:])]
            d=pd.DataFrame([[l[s:e+1].strip() for s,e in zip(b,b[1:])] for l in g.splitlines() if l and l[0] not in "|\\"],columns=n)
            for c in d:
                if c!="cc_flags": d[c]=pd.to_numeric(d[c],errors="coerce")
            return k,vet18.visits(d)
        except Exception as e: er=e; time.sleep(2)
    return k,repr(er)[:80]
with ThreadPoolExecutor(4) as ex:
    for j,(k,v) in enumerate(ex.map(one,list(zip(f.key,f.ra,f.dec)))):
        if isinstance(v,str): print(k,v,flush=True); continue
        H[k]=v
        if j%20==0: pickle.dump(H,open('hist.pkl','wb')); print(len(H),round(time.time()-t),flush=True)
pickle.dump(H,open('hist.pkl','wb')); print('END',len(H))
