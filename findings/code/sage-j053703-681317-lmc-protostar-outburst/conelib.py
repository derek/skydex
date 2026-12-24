
import os,sys,glob,time,pickle,requests,numpy as np,pandas as pd,warnings
warnings.filterwarnings('ignore')
from concurrent.futures import ThreadPoolExecutor
def cone(ra,de,cat="neowiser_p1bs_psd",cols="mjd,w1mpro,w2mpro,ra,dec,cc_flags,qual_frame,w1rchi2",rad=2.5):
    for i in range(6):
        try:
            t=requests.get("https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query",params=dict(catalog=cat,spatial="cone",radius=rad,radunits="arcsec",objstr=f"{ra:.6f} {de:.6f}",outfmt=1,selcols=cols),timeout=40).text; h=None;R=[]
            for l in t.splitlines():
                if l.startswith("|"): h=h or [c.strip() for c in l.strip("|").split("|")]
                elif l and l[0]!="\\": R.append(l.split())
            if h is None: raise RuntimeError(t[:80])
            d=pd.DataFrame([r[:len(h)] for r in R],columns=h)
            for c in d.columns:
                if c!='cc_flags': d[c]=pd.to_numeric(d[c],errors='coerce')
            return d
        except Exception as e: er=e; time.sleep(1+i)
    return None

