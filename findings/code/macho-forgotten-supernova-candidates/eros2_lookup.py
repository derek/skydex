
import requests,io,time,numpy as np
V='https://vizier.idia.ac.za/viz-bin/asu-tsv?-source=II/390/'
def tsv(q,to=60,tries=3):
    for k in range(tries):
        try:
            r=requests.get(V+q,timeout=to)
            if r.status_code==200 and '#RESOURCE' in r.text:
                L=[l for l in r.text.split('\n') if l and l[0]!='#'];break
        except Exception as e:pass
        time.sleep(2)
    else:raise RuntimeError('no answer '+q)
    if len(L)<4:return [],[]
    return [h.strip() for h in L[0].split('\t')],[[v.strip() for v in l.split('\t')] for l in L[3:]]
def near(ra,de,rs=2.5):
    h,r=tsv(f'xcat&-c={ra:.5f}{"%2B" if de>=0 else "-"}{abs(de):.5f}&-c.rs={rs}&-out.all&-out.max=20');return [dict(zip(h,x)) for x in r]
def lc(i):
    h,r=tsv(f'xtime&EROS={i}&-out.all&-out.max=5000');f=lambda s:float(s) if s not in('','nan','NaN') else np.nan
    return h,r
