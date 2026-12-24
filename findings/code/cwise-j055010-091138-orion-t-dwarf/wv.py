# WiseView's public time-resolved unWISE pictures (byw.tools): one linear picture per time window
import json,io,urllib.request,urllib.parse,numpy as np,time
from PIL import Image
API="https://moo23y1au0.execute-api.us-west-2.amazonaws.com/default/png-animation?"
S3="https://amnh-citsci-public.s3-us-west-2.amazonaws.com/"
def get(u,n=4):
    for k in range(n):
        try: return urllib.request.urlopen(u,timeout=60).read()
        except Exception as e: err=e; time.sleep(6*(k+1))
    raise err
def meta(ra,dec,size=90,band=2,window=1.0,lo=-100,hi=1000,**kw):
    p=dict(ra=ra,dec=dec,band=band,size=size,max_dyr=0,minbright=lo,maxbright=hi,invert=0,stretch=1,diff=0,scandir=0,outer=0,neowise=0,window=window,diff_window=1,unique=1,smooth_scan=0,shift=0,pmx=0,pmy=0)
    for s in 'ab':
        for k in ['','_sub','_ra','_dec','_w1','_w2','_pmra','_pmdec','_mjd']: p['synth_'+s+k]=0
    p.update(kw); return json.loads(get(API+urllib.parse.urlencode(p)))
def frames(m):
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(4) as ex: ims=list(ex.map(lambda k: np.asarray(Image.open(io.BytesIO(get(S3+k))).convert('F'),float),m['ims']))
    return np.array(ims)
