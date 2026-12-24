"""SPHEREx cut-outs: fit the star at its Gaia place with every bright Gaia neighbour free and the faint ones as one shared layer.
Usage: spf_dhm.py <cut pickle> <gaia neighbours csv> <detector tables pickle> <out csv>"""
import pickle,sys,numpy as np,pandas as pd
from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import map_coordinates
from scipy.interpolate import RegularGridInterpolator as RGI; from multiprocessing import Pool
RA,DE,ID=256.2049454,-53.3885238,5923890272191591680
cut,nb,dt,out=sys.argv[1:5]
DT=pickle.load(open(dt,'rb')); II={k:RGI((d['Y'],d['X']),d['V'],bounds_error=False,fill_value=None) for k,d in DT.items()}
g=pd.read_csv(nb); g['T']=np.where(g.rp>0,g.rp,g.g-.5); c=np.cos(np.radians(DE)); g['s']=np.hypot((g.ra-RA)*c,g.dec-DE)*3600
g=g[(g.s<95)&(g['T']<18.5)].sort_values('s').reset_index(drop=True); assert g.source_id[0]==ID
FREE=[i for i in range(len(g)) if g['T'][i]<15.9 or i==0]; REST=[i for i in range(len(g)) if i not in FREE]; W0=10**(-.4*(g['T'].values-16))
BAD=sum(1<<b for b in (0,1,2,6,7,9,10,11,14,15,17,19,20,22,25,26,27,28,29))
def job(q):
    try:
        ox,oy=q['oxy']; lam=float(II[q['det']]([(oy+1,ox+1)])[0][0]); w=WCS(fits.Header.fromstring(q['hdr'])); im=q['img']-q['zodi']; ny,nx=im.shape; yy,xx=np.mgrid[:ny,:nx]
        p=DT[q['det']]['psf'][q['j']]; p=p/p.sum()*25; n=(p.shape[0]-1)/2; X,Y=w.all_world2pix(g.ra.values,g.dec.values,0)
        t=lambda i:map_coordinates(p,[(yy-Y[i])*5+n,(xx-X[i])*5+n],order=1,cval=0)
        T=[t(i) for i in FREE]; L=sum(W0[i]*t(i) for i in REST); e=.5/3600; a=w.all_world2pix(RA+e/c,DE,0); m=w.all_world2pix(RA,DE+e,0)
        om=e*e*3600**2/abs((a[0]-X[0])*(m[1]-Y[0])-(a[1]-Y[0])*(m[0]-X[0]))*2.350443e-11*1e9
        ok=~(((q['fl']&BAD)!=0)|~np.isfinite(im)|~(q['var']>0))
        if T[0].sum()<.9 or (T[0]*~ok).sum()>.1*T[0].sum(): return
        k=[i for i in range(len(FREE)) if T[i][ok].sum()>.6]; A=np.array([T[i] for i in k]+[L,np.ones_like(im),(xx-X[0])/8,(yy-Y[0])/8]); S=np.sqrt(q['var'])[ok]
        M=(A[:,ok]/S).T; V=im[ok]/S; co,*_=np.linalg.lstsq(M,V,rcond=None); ch=((V-M@co)**2).sum()/max(1,ok.sum()-len(co)); cv=np.sqrt(np.diag(np.linalg.pinv(M.T@M))*max(ch,1))
        r=dict(lam=lam,mjd=float(q['t0']),star=co[0]*om,err=cv[0]*om,chi2=ch)
        for z,i in enumerate(k[1:],1):
            if g.s[FREE[i]]<62: r[f'n{FREE[i]}']=co[z]*om
        return r
    except Exception as ex: return dict(err_=repr(ex)[:120])
if __name__=='__main__':
    R=pickle.load(open(cut,'rb'))
    with Pool(4) as po: F=[x for x in po.map(job,[r for r in R if 'err' not in r and not r.get('off')],chunksize=20) if x]
    d=pd.DataFrame(F); print(d.err_.value_counts().head() if 'err_' in d else 'no errors'); d.to_csv(out,index=False); print(len(R),len(d)); print(g.loc[[i for i in FREE if g.s[i]<62],['source_id','T','s']].to_string())
