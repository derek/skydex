# forced look at a spot in other SPHEREx pictures (range requests to the public S3 copy)
import scan,requests,io,re,time,threading,glob,numpy as np,pandas as pd
from astropy.io import fits; from astropy.wcs import WCS
from concurrent.futures import ThreadPoolExecutor
loc=threading.local(); LK=threading.Lock(); HD={}; KEY={}
def ses():
    if not hasattr(loc,'s'): loc.s=requests.Session()
    return loc.s
def rng(k,a,b):
    for i in range(5):
        try:
            r=ses().get(scan.B+k,headers={'Range':f'bytes={a}-{b-1}'},timeout=20); assert r.status_code==206; return r.content
        except Exception as e: er=e; time.sleep(.3+i)
    raise er
def look(a,hw=9):
    u,ra,de=a[:3]
    try:
        if u not in KEY: KEY[u]=scan.key(u)
        k=KEY[u]
        if u not in HD:
            b=rng(k,0,40320); i=2880
            while b[i:i+2880].find(b'END'+b' '*77)<0: i+=2880
            with LK: hd=fits.Header.fromstring(b[2880:i+2880].decode('ascii')); HD[u]=(hd,WCS(hd),i+2880)
        hd,w,off=HD[u]
        with LK: x,y=[float(v) for v in w.all_world2pix(ra,de,0)]
        if not(4<x<2035 and 4<y<2035): return None
        ix,iy=int(round(x)),int(round(y)); y0,y1=max(0,iy-hw),min(2040,iy+hw+1); x0,x1=max(0,ix-hw),min(2040,ix+hw+1)
        z=np.frombuffer(rng(k,off+y0*8160,off+y1*8160),'>f4').reshape(-1,2040)[:,x0:x1].astype(float)*(6.15/206265)**2*1e9
        yy,xx=np.mgrid[y0:y1,x0:x1]; r=np.hypot(xx-x,yy-y); s=z-np.nanpercentile(z[r>4],40); b=np.abs(xx-ix).clip(0)<=1; b&=np.abs(yy-iy)<=1; f=np.nansum(s[b]); q=s.clip(0)*b
        cx,cy=(q*xx).sum()/q.sum(),(q*yy).sum()/q.sum()
        with LK: c=w.all_pix2world(cx,cy,0)
        return dict(u=u,f=f,pk=np.nanmax(s[b])/f if f>0 else np.nan,cra=float(c[0]),cde=float(c[1]),x=x,y=y,t=hd.get('MJD-AVG') or hd.get('MJD-OBS'),img=s,nan=int((~np.isfinite(z[b])).sum()))
    except Exception as e: return dict(u=u,err=repr(e)[:100])
