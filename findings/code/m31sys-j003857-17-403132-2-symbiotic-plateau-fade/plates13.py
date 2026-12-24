"""Reads the part of each Tautenburg Schmidt plate (APPLAUSE DR4) that holds one star, and saves a small cut-out."""
import os,sys,time,warnings; warnings.filterwarnings('ignore')
import numpy as np,pandas as pd,requests,concurrent.futures as cf
from astropy.io import fits
from astropy.wcs import WCS
RA,DE=9.738250,40.525583; BASE='https://www.plate-archive.org/files/DR4/scans/Tautenburg/'; OUT='./work/.cache/tau/'; HALF=620
S=requests.Session(); S.mount('https://',requests.adapters.HTTPAdapter(pool_maxsize=16))
def part(u,a,b):
    for k in range(6):
        try:
            r=S.get(u,headers={'Range':f'bytes={a}-{b}'},timeout=60)
            if r.status_code==206 and len(r.content)==b-a+1: return r.content
            if r.status_code==404: return None
        except requests.RequestException: pass
        time.sleep(1+k)
def head(u):
    c=part(u,0,28799)
    if c is None: return None,0
    for i in range(0,28800,80):
        if c[i:i+8]==b'END     ': n=(i//2880+1)*2880; return fits.Header.fromstring(c[:n].decode('latin1')),n
    return None,0
def cut(num):
    f=OUT+f'TAU{num}.fits'
    if os.path.exists(f): return num,'have'
    best=None
    for s in (3,2,4,1,5):
        u=f'{BASE}TAU{num}_{s:02d}.fits'; h,n=head(u)
        if h is None or 'CRVAL1' not in h: continue
        x,y=[float(q) for q in WCS(h).all_world2pix(RA,DE,0)]; e=min(x,h['NAXIS1']-x)
        if e>150 and 150<y<h['NAXIS2']-150 and (best is None or e>best[0]): best=(e,u,h,n,x,y)
        if best and best[0]>700: break
    if best is None: return num,'no strip'
    e,u,h,n,x,y=best; nx=h['NAXIS1']; r0=max(0,int(y)-HALF); r1=min(h['NAXIS2'],int(y)+HALF); c=[]
    st=200
    for a in range(r0,r1,st):
        b=min(a+st,r1); q=part(u,n+a*nx*2,n+b*nx*2-1)
        if q is None: return num,'read failed'
        c.append(np.frombuffer(q,'>i2').reshape(b-a,nx))
    im=np.vstack(c); x0=max(0,int(x)-HALF); x1=min(nx,int(x)+HALF); im=im[:,x0:x1]; h2=h.copy(); h2['CRPIX2']-=r0; h2['CRPIX1']-=x0
    fits.PrimaryHDU(im,h2).writeto(f,overwrite=True); return num,(u.split('/')[-1],im.shape)
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True); m=pd.read_csv('./work/.cache/tau.csv',dtype={'plate_num':str})
    m=m[(m['filter'].isin(['GG13'])|((m['filter']=='without filter')&m.emulsion.str.contains('blue',na=False)))&(m.exptime>=1200)&(m.exptime<=6000)].copy(); m['b']=(m.year_start//2*2).astype(int)
    m=m.sort_values('exptime',ascending=False).groupby('b').head(int(sys.argv[1])).sort_values('year_start'); m.to_csv('./work/.cache/tau_sel.csv',index=False); print(len(m),m.b.value_counts().sort_index().to_dict(),flush=True)
    with cf.ThreadPoolExecutor(10) as ex:
        for r in ex.map(cut,m.plate_num.str.strip()): print(*r,flush=True)
