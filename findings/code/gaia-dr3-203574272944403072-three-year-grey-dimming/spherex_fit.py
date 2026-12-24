
"""SPHEREx: star at its Gaia place; three close neighbours (2.0, 2.8 and 4.6 arcsec) subtracted from Pan-STARRS/UKIDSS brightness; others fitted; five empty spots as control."""
import pickle,os,numpy as np,pandas as pd,sys; sys.path.insert(0,os.getcwd()); import hunt3 as h3
from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import map_coordinates
from scipy.interpolate import RegularGridInterpolator as RGI; from multiprocessing import Pool
SX='../spx/'; ra,de=71.4324633,42.0738255; c=np.cos(np.radians(de)); N1=(71.43225,42.073297); N2=(71.433196,42.073257); N3=(71.431600,42.074900)
DT=pickle.load(open(SX+'detector_tables.pkl','rb')); II={k:RGI((d['Y'],d['X']),d['V'],bounds_error=False,fill_value=None) for k,d in DT.items()}
L=np.array([.752,.866,.962,1.248,1.631,2.201,3.4,4.6])
f1=np.array([3631*10**(-.4*18.42),3631*10**(-.4*17.955),3631*10**(-.4*17.641),1530*10**(-.4*16.353),1019*10**(-.4*15.715),631*10**(-.4*15.423),309*10**(-.4*15.35),172*10**(-.4*15.35)])*1e3
f2=np.array([.02,.03,.04,1530*10**(-.4*17.681)*1e3,1019*10**(-.4*17.038)*1e3,631*10**(-.4*16.517)*1e3,309*10**(-.4*16.4)*1e3,172*10**(-.4*16.4)*1e3])
f3=np.array([3631*10**(-.4*19.170),3631*10**(-.4*18.401),3631*10**(-.4*17.967),1530*10**(-.4*16.522),1019*10**(-.4*15.951),631*10**(-.4*15.598),309*10**(-.4*15.45),172*10**(-.4*15.45)])*1e3
mod=lambda l,f:np.exp(np.interp(np.log(l),np.log(L),np.log(f)))
cw=pd.read_csv('nb21.csv'); P=[(ra,de),N1,N2,N3]+list(zip(cw.ra,cw.dec)); SP=[(ra+x/3600/c,de+y/3600) for x,y in pickle.load(open('empty.pkl','rb'))]; PP=P+SP
def job(q):
    try:
        ox,oy=q['oxy']; lam,bw=[float(v) for v in II[q['det']]([(oy+1,ox+1)])[0]]; w=WCS(fits.Header.fromstring(q['hdr'])); im=q['img']-q['zodi']; ny,nx=im.shape; yy,xx=np.mgrid[:ny,:nx]; p=DT[q['det']]['psf'][q['j']]; p=p/p.sum()*25; n=(p.shape[0]-1)/2
        X,Y=w.all_world2pix([a for a,b in PP],[b for a,b in PP],0); T=[map_coordinates(p,[(yy-y)*5+n,(xx-x)*5+n],order=1,cval=0) for x,y in zip(X,Y)]
        e=.5/3600; s=w.all_world2pix(ra+e/c,de,0); m=w.all_world2pix(ra,de+e,0); om=e*e*3600**2/abs((s[0]-X[0])*(m[1]-Y[0])-(s[1]-Y[0])*(m[0]-X[0]))*2.350443e-11*1e9
        ok=~(((q['fl']&h3.BADB)!=0)|~np.isfinite(im)|~(q['var']>0))
        if (T[0]*~ok).sum()>.1*T[0].sum() or T[0].sum()<.9: return
        A=np.array(T+[np.ones_like(im),(xx-X[0])/8,(yy-Y[0])/8]); k=[0]+[i for i in range(4,len(A)) if i>=len(PP) or T[i][ok].sum()>.6]; S=np.sqrt(q['var'])[ok]; M=(A[k][:,ok]/S).T; Yv=(im[ok]-(T[1][ok]*mod(lam,f1)+T[2][ok]*mod(lam,f2)+T[3][ok]*mod(lam,f3))/om)/S
        co,*_=np.linalg.lstsq(M,Yv,rcond=None); ch=((Yv-M@co)**2).mean(); cv=np.sqrt(np.diag(np.linalg.pinv(M.T@M))*max(ch,1)); d=dict(zip(k,co*om)); 
        return dict(lam=lam,mjd=float(q['t0']),star=d[0],err=cv[0]*om,nbsub=mod(lam,f1)+mod(lam,f2)+mod(lam,f3),**{f'nb{i}':d.get(i,np.nan) for i in range(4,len(P))},**{f'blank{i}':d.get(len(P)+i,np.nan) for i in range(5)})
    except Exception as ex: return
if __name__=='__main__':
    R=pickle.load(open(SX+'cut_aur21.pkl','rb'))
    with Pool(4) as po: F=[x for x in po.map(job,[r for r in R if 'err' not in r],chunksize=20) if x]
    d=pd.DataFrame(F); d['year']=2000+(d.mjd-51544.5)/365.25; d.to_csv('spherex21.csv',index=False); print(len(R),len(d),d.year.min(),d.year.max())
