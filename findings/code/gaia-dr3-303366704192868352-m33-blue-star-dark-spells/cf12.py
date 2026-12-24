
import requests,os,time,sys,pandas as pd
from concurrent.futures import ThreadPoolExecutor
C='.cache/vanish12/cfht'; os.makedirs(C,exist_ok=True)
def one(o):
    p=f'{C}/{o}.fits'
    if os.path.exists(p): return o,1
    for k in range(3):
        try:
            r=requests.get(f'https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/caom2ops/sync?ID=cadc:CFHT/{o}.fits.fz&CIRCLE=23.565429%2030.575842%200.018',timeout=80)
            if r.content[:6]==b'SIMPLE': open(p,'wb').write(r.content); return o,1
            e=(r.status_code,r.content[:80])
        except Exception as x: e=repr(x)[:80]
        time.sleep(1)
    return o,e
if __name__=='__main__':
    L=open(C+'/../cfht_todo.txt').read().split()
    with ThreadPoolExecutor(6) as ex:
        for r in ex.map(one,L): print(*r,flush=True)
