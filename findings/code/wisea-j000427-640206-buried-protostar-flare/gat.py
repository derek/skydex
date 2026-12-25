
# NEOWISE and 2010 readings for a list of stars through IRSA's Gator table upload
import requests,io,numpy as np,pandas as pd,time
from concurrent.futures import ThreadPoolExecutor
def up(t,cat,cols,rad=3):
    s="|   id   |     ra      |    dec      |\n|  int   |   double    |   double    |\n"+"".join(f" {i:7d}  {r:11.6f}   {d:11.6f} \n" for i,r,d in t)
    for k in range(4):
        try:
            r=requests.post("https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query",data=dict(spatial="Upload",uradius=rad,uradunits="arcsec",catalog=cat,outfmt=1,selcols=cols),files=dict(filename=("t.tbl",s)),timeout=300); r.raise_for_status()
            h=[l for l in r.text.splitlines() if l.startswith("|")]
            if not h: raise RuntimeError(r.text[:200])
            b=[i for i,c in enumerate(h[0]) if c=="|"]; n=[h[0][a+1:e].strip() for a,e in zip(b,b[1:])]
            R=[[l[a:e+1].strip() for a,e in zip(b,b[1:])] for l in r.text.splitlines() if l and l[0] not in "|\\"]
            d=pd.DataFrame(R,columns=n)
            for c in d.columns:
                if c not in("scan_id","cc_flags","ph_qual"): d[c]=pd.to_numeric(d[c],errors="coerce")
            return d
        except Exception as e: er=e; time.sleep(2+3*k)
    raise er
def many(p,cat="neowiser_p1bs_psd",cols="mjd,w1mpro,w2mpro,w1sigmpro,w2sigmpro,cc_flags,qual_frame",n=15,rad=3):
    t=list(zip(p.index,p.ra,p.dec)); 
    with ThreadPoolExecutor(4) as ex: return pd.concat(ex.map(lambda c:up(c,cat,cols,rad),[t[i:i+n] for i in range(0,len(t),n)]),ignore_index=True)
