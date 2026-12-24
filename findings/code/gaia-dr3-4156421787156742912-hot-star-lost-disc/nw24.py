# small WISE cut-outs at several dates, both colours, saved with their headers
import sys,os,io,pickle; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import hunt3 as h; from astropy.io import fits; from concurrent.futures import ThreadPoolExecutor as TP; import pandas as pd
RA,DE=279.0587375,-8.6590782
def L(c,r): return h.gator(c,RA,DE,"scan_id,frame_num,mjd,qual_frame" if 'neo' in c else "scan_id,frame_num,mjd",r).drop_duplicates(['scan_id','frame_num'])
n=L('neowiser_p1bs_psd',4); a=L('allsky_4band_p1bs_psd',4).assign(qual_frame=10); n=pd.concat([a.assign(s='allsky/4band_p1bm_frm'),n.assign(s='neowiser/p1bm_frm')]); n['yr']=2000+(n.mjd-51544.5)/365.25; n['ep']=(n.yr*2)//1/2
J=[]
for e,g in n[n.qual_frame>0].groupby('ep'): J+=[(q.s,q.scan_id,int(q.frame_num),q.mjd,e,b) for q in g.sample(min(5,len(g)),random_state=1).itertuples() for b in(1,2)]
print(n.groupby('ep').size().to_dict(),len(J),flush=True)
from astropy.wcs import WCS; from astropy.nddata import Cutout2D; import requests,gzip
S3='https://nasa-irsa-wise.s3.us-west-2.amazonaws.com/wise/'
def one(j):
    s,sc,fr,m,e,b=j; s=s.replace('neowiser/','neowiser/images/').replace('allsky/','allsky/images/'); er=None
    for u in [S3+f"{s}/{sc[-2:]}/{sc}/{fr:03d}/{sc}{fr:03d}-w{b}-int-1b.fits"+x for x in('','.gz')]*2:
        try:
            r=requests.get(u,timeout=60); r.raise_for_status(); c=r.content; c=gzip.decompress(c) if c[:2]==b'\x1f\x8b' else c
            with h.LK: f=fits.open(io.BytesIO(c)); w=WCS(f[0].header); x,y=w.all_world2pix(RA,DE,0); q=Cutout2D(f[0].data,(float(x),float(y)),91,wcs=w,mode='partial'); hd=q.wcs.to_header(relax=True)
            return dict(mjd=m,ep=e,b=b,d=q.data.astype('f4'),h=hd.tostring(),zp=f[0].header['MAGZP'])
        except Exception as x: er=repr(x)[:120]
    return dict(ep=e,b=b,err=er)
with TP(8) as ex: R=list(ex.map(one,J))
pickle.dump(R,open('.cache/nw24.pkl','wb')); print(len(R),sum('err' in r for r in R),[r['err'] for r in R if 'err' in r][:2])
