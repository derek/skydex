# TESS scene fit: get cut-outs first with tess_cutouts.py, then run this in the same folder
import zipfile,io,glob,re,numpy as np,pandas as pd,requests,os
from astropy.io import fits; from astropy.wcs import WCS; from scipy.optimize import least_squares
ra0,de0=88.30458,-70.29585
g=pd.read_csv('gaia_field_stars.csv'); g['T']=np.where(g.phot_rp_mean_mag>0,g.phot_rp_mean_mag,g.phot_g_mean_mag-.5); print(len(g))
import sys
from multiprocessing import Pool
R=[]
def job(f):
    R=[]
    s=int(re.findall(r's(\d+)',f)[-1])
    try:
        z=zipfile.ZipFile(f); h=fits.open(io.BytesIO(z.read(z.namelist()[0]))); d=h[1].data; q=d['QUALITY']==0; F=d['FLUX'][q]; t=d['TIME'][q]; bk=np.nanmedian(F,axis=(1,2)); k=bk<np.nanpercentile(bk,40)
        im=np.nanmedian(F[k],0); W=WCS(h[2].header); x,y=W.all_world2pix(g.ra,g.dec,0); yy,xx=np.mgrid[:21,:21]; me=np.argmin(np.hypot((g.ra-ra0)*np.cos(np.radians(de0)),g.dec-de0))
        fl=10**(-.4*(g['T'].values-20.44))
        from scipy.special import erf
        ax=np.arange(21)
        def E(c,sg): return .5*(erf((ax[None]+.5-c[:,None])/(sg*2**.5))-erf((ax[None]-.5-c[:,None])/(sg*2**.5)))
        def model(p):
            dx,dy,sg=p; ex,ey=E(x+dx,sg),E(y+dy,sg); f2=fl.copy(); f2[me]=0; return (f2[:,None]*ey).T@ex, np.outer(ey[me],ex[me])
        ok=np.isfinite(im)&(np.hypot(xx-x[me],yy-y[me])<8)
        def solve(p):
            M,S=model(p); A=np.c_[M[ok],S[ok],np.ones(ok.sum()),(xx-10)[ok],(yy-10)[ok]]; sc=1/np.sqrt(np.clip(im[ok]-np.nanmin(im[ok]),0,None)+30); c,*_=np.linalg.lstsq(A*sc[:,None],im[ok]*sc,rcond=None); return c,(im[ok]-A@c)*sc,A,sc
        o=least_squares(lambda p:solve(p)[1],[0,0,.75],bounds=([-1,-1,.5],[1,1,1.3]),diff_step=.02); c,r,A,sc=solve(o.x); cov=np.linalg.inv((A*sc[:,None]).T@(A*sc[:,None]))*(r**2).mean()
        R.append(dict(sector=s,year=2000+(np.median(t)+2457000-2451544.5)/365.25,scale=c[0],star=c[1],e=cov[1,1]**.5,ratio=c[1]/c[0]/10**(-.4*(14.10-20.44)),dx=o.x[0],dy=o.x[1],sg=o.x[2])); print({k:round(v,3) for k,v in R[-1].items()},flush=True)
        for k,ci in enumerate(CT):
            m2=np.where(g.source_id.values==ci)[0][0]; dx,dy,sg=o.x; ex,ey=E(x+dx,sg),E(y+dy,sg); f2=fl.copy(); f2[me]=0; f2[m2]=0
            ok2=np.isfinite(im)&(np.hypot(xx-(x[me]+x[m2])/2,yy-(y[me]+y[m2])/2)<8.5)
            M=(f2[:,None]*ey).T@ex; S=np.outer(ey[me],ex[me]); C=np.outer(ey[m2],ex[m2]); A=np.c_[M[ok2],S[ok2],C[ok2],np.ones(ok2.sum()),(xx-10)[ok2],(yy-10)[ok2]]; sc=1/np.sqrt(np.clip(im[ok2]-np.nanmin(im[ok2]),0,None)+30); c,*_=np.linalg.lstsq(A*sc[:,None],im[ok2]*sc,rcond=None)
            R[-1][f'c{k}']=c[2]/c[0]/fl[m2]
    except Exception as e: print(s,repr(e)[:150])
    return R
fs=glob.glob('tess/s*.zip'); CT=[4657364305605616768,4657317748156192768,4657364889721158272,4657364443044544512,4657317365898469120]
with Pool(3) as P_: R=sum(P_.map(job,fs,chunksize=1),[])
pd.DataFrame(R).sort_values('sector').to_csv('tess2.csv',index=False)
