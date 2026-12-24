import sys,pickle,os,numpy as np,pandas as pd,hunt3 as h3,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import map_coordinates; from scipy.interpolate import RegularGridInterpolator as RGI; from multiprocessing import Pool
SX=os.environ['CS_WORKDIR']+'/.cache/spx/'; DT=pickle.load(open(SX+'detector_tables.pkl','rb')); II={k:RGI((d['Y'],d['X']),d['V'],bounds_error=False,fill_value=None) for k,d in DT.items()}
T=dict(g24ceh=(16.38402,-72.02820),g24bsx=(18.88877,-71.43309),g23dos=(5.20115,-74.16866),g23bqg=(74.30560,-67.99766),g20aqb=(7.81986,-73.94682),g20anj=(73.30615,-70.63823),g22cxs=(73.80375,-68.59512),g24bst=(89.18157,-71.91963),g20cpt=(75.25164,-69.06198),g20fay=(13.97896,-72.58660),g18cht=(12.35428,-73.01344),g20aaq=(77.87468,-71.19723),g19car=(88.30458,-70.29585))
def job(a):
    q,P,ra,de=a
    try:
        ox,oy=q['oxy']; lam=float(II[q['det']]([(oy+1,ox+1)])[0][0]); w=WCS(fits.Header.fromstring(q['hdr'])); im=q['img']-q['zodi']; ny,nx=im.shape; yy,xx=np.mgrid[:ny,:nx]; p=DT[q['det']]['psf'][q['j']]; p=p/p.sum()*25; n=(p.shape[0]-1)/2; c=np.cos(np.radians(de))
        X,Y=w.all_world2pix([z[0] for z in P],[z[1] for z in P],0); A=[map_coordinates(p,[(yy-y)*5+n,(xx-x)*5+n],order=1,cval=0) for x,y in zip(X,Y)]
        e=.5/3600; s=w.all_world2pix(ra+e/c,de,0); m=w.all_world2pix(ra,de+e,0); om=e*e*3600**2/abs((s[0]-X[0])*(m[1]-Y[0])-(s[1]-Y[0])*(m[0]-X[0]))*2.350443e-11*1e9
        ok=~(((q['fl']&h3.BADB)!=0)|~np.isfinite(im)|~(q['var']>0))
        if (A[0]*~ok).sum()>.1*A[0].sum() or A[0].sum()<.9: return
        A=[A[0]]+[t for t in A[1:] if t[ok].sum()>.8]; A=np.array(A+[np.ones_like(im),(xx-X[0])/8,(yy-Y[0])/8]); S=np.sqrt(q['var'])[ok]; co,*_=np.linalg.lstsq((A[:,ok]/S).T,im[ok]/S,rcond=None); return lam,float(q['t0']),co[0]*om
    except Exception: return
if __name__=='__main__':
    for t in sys.argv[1:]:
        if not os.path.exists(SX+f'cut_{t}.pkl'): print(t,'no data'); continue
        ra,de=T[t]; f=h3.field(ra,de,62); r=np.hypot((f.ra-ra)*np.cos(np.radians(de)),f.dec-de)*3600; me=f[r<3]; P=[(ra,de)]+list(zip(f.ra[r>=3],f.dec[r>=3])); R=[q for q in pickle.load(open(SX+f'cut_{t}.pkl','rb')) if 'err' not in q and 'img' in q]
        with Pool(3) as po: D=[x for x in po.map(job,[(q,P,ra,de) for q in R],chunksize=20) if x]
        d=pd.DataFrame(D,columns=['lam','mjd','f']); d.to_csv(f'cmp_{t}.csv',index=False); b=lambda a,z:d.f[d.lam.between(a,z)].median()
        v=[b(*q) for q in ((2.75,2.95),(3.03,3.15),(3.4,3.7),(4.0,4.25),(4.55,4.75),(4.85,5.02))]; print(t,len(d),'nearest neigh',round(r[r>=3].min(),1),np.round(v,2),'3.1/sides',round(2*v[1]/(v[0]+v[2]),2),'catwise',me[[c for c in me.columns if c.startswith('w')]].round(2).values.tolist()[:1],flush=True)
