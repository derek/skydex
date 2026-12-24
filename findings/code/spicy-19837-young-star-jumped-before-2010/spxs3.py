"""SPHEREx cut-outs from the public S3 copy: spxs3.py tag ra dec [tag ra dec ...]; saves .cache/spx/cut_<tag>.pkl"""
import os,sys,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import sphx_get as g
a=sys.argv[1:]
for tag,ra,de in zip(a[::3],a[1::3],a[2::3]):
    t=time.time()
    try: R=g.grab(tag,float(ra),float(de),hw=9); print(tag,len(R),'failed',sum('err' in r for r in R),round(time.time()-t),flush=True)
    except Exception as e: print(tag,repr(e)[:200],flush=True)
