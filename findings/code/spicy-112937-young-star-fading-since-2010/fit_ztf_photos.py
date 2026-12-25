"""Fit SPICY 112937 and its close neighbours in single ZTF photos with ZTF's own star shape for each photo (local plane for the sky glow)."""
import sys,os,io,time,requests,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import map_coordinates
ra,de=308.526373,41.62531; Z='.cache/zc26/'; os.makedirs(Z,exist_ok=True)
G=[(308.526357,41.625290),(308.528747,41.626243),(308.526814,41.623329),(308.524734,41.622089),(308.523601,41.627695),(308.524622,41.628243),(308.529680,41.626157)]
TR=np.array([0]+list(range(1,len(G)))); EMP=[(308.526373-8/3600/np.cos(np.radians(de)),41.62531+1/3600)]
def get(u,p):
    if os.path.exists(p): return open(p,'rb').read()
    for k in range(4):
        try:
            r=requests.get(u,timeout=(8,20))
            if r.status_code==200 and len(r.content)>500: open(p,'wb').write(r.content); return r.content
            if r.status_code==404: return None
        except Exception: pass
        time.sleep(1+k)
def base(r):
    f=r.filefracday; return f'https://irsa.ipac.caltech.edu/ibe/data/ztf/products/sci/{f[:4]}/{f[4:8]}/{f[8:]}/ztf_{f}_{int(r.field):06d}_{r.filtercode}_c{int(r.ccdid):02d}_{r.imgtypecode}_q{int(r.qid)}_'
def one(r):
    try:
        k=Z+f'{r.filefracday}_{int(r.field)}_{int(r.ccdid)}'; a=get(base(r)+f'sciimg.fits?center={ra},{de}&size=60arcsec&gzip=false',k+'.fits'); p=get(base(r)+'sciimgdaopsfcent.fits',k+'_p.fits')
        if a is None or p is None: return
        h=fits.open(io.BytesIO(a))[0]; im=h.data.astype(float); P=fits.open(io.BytesIO(p))[0].data.astype(float); P/=P.sum(); n=(P.shape[0]-1)/2; w=WCS(h.header); ny,nx=im.shape
        S0=np.array(G+EMP); x,y=w.all_world2pix(S0[:,0],S0[:,1],0); yy,xx=np.mgrid[:ny,:nx]; ok=np.isfinite(im)&(np.hypot(xx-x[0],yy-y[0])<12)
        if ok.sum()<380: return
        g=h.header.get('GAIN',6.2); med=np.nanmedian(im[ok]); sd=1.4826*np.nanmedian(abs(im[ok]-med)); S=np.sqrt(sd**2+np.clip(im-med,0,None)/g)
        def solve(dx,dy):
            T=[map_coordinates(P,[yy-q-dy+n,xx-p_-dx+n],order=3,cval=0) for p_,q in zip(x,y)]; M=(np.array(T+[np.ones_like(im),(xx-x[0])/10,(yy-y[0])/10])[:,ok]/S[ok]).T; Y=(im/S)[ok]; c,*_=np.linalg.lstsq(M,Y,rcond=None); return ((Y-M@c)**2).mean(),c,M
        d=[0,0]
        for st in (.4,.15,.05):
            z=[(solve(d[0]+i*st,d[1]+j*st)[0],d[0]+i*st,d[1]+j*st) for i in (-1,0,1) for j in (-1,0,1)]; m=min(z); d=[m[1],m[2]]
        chi,c,M=solve(*d); cv=np.sqrt(np.diag(np.linalg.pinv(M.T@M))*max(chi,1)); s=10**(-.4*(h.header['MAGZP']-23.9)); k=len(G)+1
        return dict(jd=r.obsjd,filt=r.filtercode,field=int(r.field),ccd=int(r.ccdid),seeing=r.seeing,lim=r.maglimit,chi=chi,dx=d[0],dy=d[1],**{f'f{i}':c[i]*s for i in range(k)},**{f'e{i}':cv[i]*s for i in range(k)})
    except Exception as ex: return None
if __name__=='__main__':
    c='filefracday,field,ccdid,qid,filtercode,imgtypecode,seeing,maglimit,obsjd,infobits'
    b=get(f'https://irsa.ipac.caltech.edu/ibe/search/ztf/products/sci?POS={ra},{de}&ct=csv&COLUMNS={c}',Z+'list.csv'); L=pd.read_csv(io.BytesIO(b),dtype={'filefracday':str}); L=L[(L.imgtypecode=='o')&(L.seeing<2.3)&(L.infobits<33554432)]; L['y']=(2000+(L.obsjd-2451545)/365.25); L['yi']=L.y.astype(int); L['s']=L.maglimit-.8*L.seeing
    S=pd.concat([L[L.filtercode=='zr'].sort_values('s',ascending=False).groupby('yi').head(36),L[L.filtercode=='zi'].sort_values('s',ascending=False).groupby('yi').head(60)]); print(len(L),len(S),flush=True); t=time.time()
    with ThreadPoolExecutor(6) as ex:
        R=[]
        for i,x in enumerate(ex.map(one,list(S.itertuples()))):
            if x: R.append(x)
            if i%40==39: pd.DataFrame(R).to_csv('.cache/ztf26.csv',index=False); print(i+1,len(R),round(time.time()-t),flush=True)
    pd.DataFrame(R).to_csv('.cache/ztf26.csv',index=False); print('DONE',len(R),flush=True)
