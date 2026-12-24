
"""Fit the star, its neighbour 2.1 arcsec away and every Gaia star around them in single ZTF photos, with ZTF's own star shape for each photo."""
import sys,os,io,time,requests,numpy as np,pandas as pd
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import map_coordinates
from urllib.parse import quote
import warnings; warnings.filterwarnings('ignore')
ra,de=71.4324633,42.0738255; os.makedirs('zc',exist_ok=True)
def get(u,p,t=60):
    if os.path.exists(p): return open(p,'rb').read()
    for k in range(7):
        try:
            r=requests.get(u,timeout=(8,25))
            if r.status_code==200 and len(r.content)>500: open(p,'wb').write(r.content); return r.content
            if r.status_code==404: return None
        except Exception: pass
        time.sleep(1.5*(k+1))
def lst():
    c='filefracday,field,ccdid,qid,filtercode,imgtypecode,seeing,maglimit,obsjd,obsdate,infobits'
    b=get(f'https://irsa.ipac.caltech.edu/ibe/search/ztf/products/sci?POS={ra},{de}&ct=csv&COLUMNS={c}','zc/list.csv',150); return pd.read_csv(io.BytesIO(b),dtype={'filefracday':str})
def base(r):
    f=r.filefracday; return f'https://irsa.ipac.caltech.edu/ibe/data/ztf/products/sci/{f[:4]}/{f[4:8]}/{f[8:]}/ztf_{f}_{int(r.field):06d}_{r.filtercode}_c{int(r.ccdid):02d}_{r.imgtypecode}_q{int(r.qid)}_'
G=pd.read_csv('gn.csv')
def one(r):
    try:
        k=f'zc/{r.filefracday}_{int(r.field)}_{int(r.ccdid)}'; a=get(base(r)+f'sciimg.fits?center={ra},{de}&size=80arcsec&gzip=false',k+'.fits'); p=get(base(r)+'sciimgdaopsfcent.fits',k+'_p.fits')
        if a is None or p is None: return
        h=fits.open(io.BytesIO(a))[0]; im=h.data.astype(float); P=fits.open(io.BytesIO(p))[0].data.astype(float); P=P/P.sum(); n=(P.shape[0]-1)/2; w=WCS(h.header); ny,nx=im.shape
        x,y=w.all_world2pix(G.ra.values,G.dec.values,0); yy,xx=np.mgrid[:ny,:nx]; best=None
        x0,y0=x[0],y[0]
        ok=np.isfinite(im); ok&=np.hypot(xx-x0,yy-y0)<36
        if ok.mean()<.5: return
        g=h.header.get('GAIN',6.2); sd=1.4826*np.nanmedian(abs(im-np.nanmedian(im))); S=np.sqrt(sd**2+np.clip(im-np.nanmedian(im),0,None)/g)
        def solve(dx,dy):
            T=[map_coordinates(P,[yy-q-dy+n,xx-p_-dx+n],order=3,cval=0) for p_,q in zip(x,y)]; A=np.array(T+[np.ones_like(im)]); kk=np.array([t[ok].sum()>.7 for t in A]); M=(A[kk][:,ok]/S[ok]).T; Y=(im/S)[ok]; c,*_=np.linalg.lstsq(M,Y,rcond=None); return ((Y-M@c)**2).mean(),kk,c,M
        d=[0,0]
        for st in (.5,.2,.07):
            z=[(solve(d[0]+i*st,d[1]+j*st)[0],d[0]+i*st,d[1]+j*st) for i in (-1,0,1) for j in (-1,0,1)]; m=min(z); d=[m[1],m[2]]
        chi,kk,c,M=solve(*d); cv=np.sqrt(np.diag(np.linalg.pinv(M.T@M))*max(chi,1)); f=np.full(len(kk),np.nan); f[kk]=c; e=np.full(len(kk),np.nan); e[kk]=cv; zp=h.header['MAGZP']
        s=10**(-.4*(zp-25)); return dict(jd=r.obsjd,filt=r.filtercode,field=int(r.field),ccd=int(r.ccdid),seeing=r.seeing,lim=r.maglimit,chi=chi,dx=d[0],dy=d[1],**{f'f{i}':f[i]*s for i in range(len(G))},**{f'e{i}':e[i]*s for i in range(len(G))})
    except Exception as ex: print(r.filefracday,repr(ex)[:120],flush=True)
if __name__=='__main__':
    L=lst(); L=L[(L.imgtypecode=='o')&(L.seeing<2.6)]; L['y']=2000+(L.obsjd-2451545)/365.25; L['s']=L.maglimit-.8*L.seeing; print(len(L),L.groupby('filtercode').y.agg(['min','max','size']).to_string(),flush=True)
    S=[]
    for f,n in (('zr',2),('zg',1),('zi',1)):
        q=L[L.filtercode==f].copy(); q['b']=(q.y*8).astype(int); a=q[(q.y<2022.4)].copy(); a['b']=(a.y*2).astype(int); S+=[a.sort_values('s',ascending=False).groupby('b').head(1),q[q.y>=2022.4].sort_values('s',ascending=False).groupby('b').head(n)]
    S=pd.concat(S).drop_duplicates('filefracday'); print(len(S),flush=True)
    with ThreadPoolExecutor(3) as ex: R=[x for x in ex.map(one,[r for r in S.itertuples()]) if x]
    pd.DataFrame(R).to_csv('ztf_fit.csv',index=False); print('DONE',len(R))
