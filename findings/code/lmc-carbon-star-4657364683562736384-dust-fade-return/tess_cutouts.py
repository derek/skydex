# usage: mkdir tess; python3 tess_cutouts.py 1 2 4 5 7 ... (sector numbers)
import requests,sys,os,time
from concurrent.futures import ThreadPoolExecutor
def g(s):
    p=f'tess/s{s}.zip'
    if os.path.exists(p) and os.path.getsize(p)>1e4: return
    for k in range(3):
        try:
            r=requests.get(f'https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=88.30458&dec=-70.29585&y=21&x=21&units=px&sector={s}',timeout=100)
            if r.ok and len(r.content)>1e4: open(p,'wb').write(r.content); print(s,len(r.content),flush=True); return
            print(s,r.status_code,r.text[:80],flush=True)
        except Exception as e: print(s,repr(e)[:80],flush=True)
        time.sleep(3)
with ThreadPoolExecutor(4) as ex: list(ex.map(g,map(int,sys.argv[1:])))
