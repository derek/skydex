"""SPHEREx brightness of one spot: star, blended neighbours (fixed light removed), field stars fitted, 5 empty spots as control.
usage: sp15.py TAG RA DEC"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import pickle,numpy as np,pandas as pd,hunt3 as h3
from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import map_coordinates
from scipy.interpolate import RegularGridInterpolator as RGI; from multiprocessing import Pool
SX='.cache/spx/'; TAG,ra,de=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); c=np.cos(np.radians(de))
DT=pickle.load(open(SX+'detector_tables.pkl','rb')); II={k:RGI((d['Y'],d['X']),d['V'],bounds_error=False,fill_value=None) for k,d in DT.items()}
R=pickle.load(open(SX+f'cut_{TAG}.pkl','rb'))
# blended neighbours: position, Vega Y J Ks [3.6] [4.5]
NBR={'A84':[(84.265421,-68.220914,18.35,17.84,16.40,15.45,15.03),(84.266978,-68.222181,18.39,17.90,17.06,16.95,16.95)]}.get(TAG,[])
nl=np.array([1.02,1.25,2.15,3.55,4.49]); z0=np.array([2076,1550,667,281,180.])*1e3
nbf=lambda m,l:np.exp(np.interp(np.log(l),np.log(nl),np.log(z0*10**(-.4*np.array(m)))))
t=h3.field(ra,de,62); s=np.hypot((t.ra-ra)*c,t.dec-de)*3600; t=t[s>4.5]
rng=np.random.default_rng(1); BL=[]
while len(BL)<5:
    x,y=rng.uniform(-32,32,2); 
    if np.hypot(x,y)<16: continue
    a,b=ra+x/3600/c,de+y/3600
    if (np.hypot((t.ra-a)*c,t.dec-b)*3600).min()>7.5 and all(np.hypot((q[0]-a)*c,q[1]-b)*3600>9 for q in BL): BL.append((a,b))
    if rng.random()<2e-4: break
P=[(ra,de)]+[n[:2] for n in NBR]+list(zip(t.ra,t.dec))+BL; k1=1+len(NBR); n0=len(P)-len(BL)
def job(q):
    try:
        ox,oy=q['oxy']; lam=float(II[q['det']]([(oy+1,ox+1)])[0][0]); w=WCS(fits.Header.fromstring(q['hdr'])); im=q['img']-q['zodi']; ny,nx=im.shape; yy,xx=np.mgrid[:ny,:nx]; p=DT[q['det']]['psf'][q['j']]; p=p/p.sum()*25; n=(p.shape[0]-1)/2
        X,Y=w.all_world2pix([a for a,b in P],[b for a,b in P],0); T=[map_coordinates(p,[(yy-y)*5+n,(xx-x)*5+n],order=1,cval=0) for x,y in zip(X,Y)]
        e=.5/3600; s=w.all_world2pix(ra+e/c,de,0); m=w.all_world2pix(ra,de+e,0); om=e*e*3600**2/abs((s[0]-X[0])*(m[1]-Y[0])-(s[1]-Y[0])*(m[0]-X[0]))*2.350443e-11*1e9
        ok=~(((q['fl']&h3.BADB)!=0)|~np.isfinite(im)|~(q['var']>0))
        if (T[0]*~ok).sum()>.1*T[0].sum() or T[0].sum()<.9: return
        A=np.array(T+[np.ones_like(im),(xx-X[0])/8,(yy-Y[0])/8]); k=[0]+[i for i in range(k1,len(A)) if i>=len(P) or T[i][ok].sum()>.8]; S=np.sqrt(q['var'])[ok]
        im2=im-sum((T[1+i]*nbf(N[2:],lam)/om for i,N in enumerate(NBR)),np.zeros_like(im))
        co,*_=np.linalg.lstsq((A[k][:,ok]/S).T,im2[ok]/S,rcond=None); d=dict(zip(k,co*om)); return dict(lam=lam,mjd=float(q['t0']),star=d[0],**{f'blank{i}':d.get(n0+i,np.nan) for i in range(len(BL))},**{f'f{i}':d.get(i,np.nan) for i in range(k1,n0)})
    except Exception as x: return
if __name__=='__main__':
    print(TAG,'fitted',len(P),'blanks',len(BL))
    with Pool(4) as po: F=[x for x in po.map(job,[r for r in R if 'err' not in r],chunksize=20) if x]
    d=pd.DataFrame(F); d['year']=2000+(d.mjd-51544.5)/365.25; d.to_pickle(f'spx_{TAG}.pkl'); pd.DataFrame(P).to_csv(f'spx_{TAG}_pos.csv',index=False); print(len(d))
    q=lambda v:(round(v.median(),3),round(1.25*1.48*(v-v.median()).abs().median()/max(v.notna().sum(),1)**.5,3))
    for a,b in [(.75,.9),(.9,1.1),(1.1,1.3),(1.3,1.5),(1.5,1.7),(1.7,1.9),(1.9,2.1),(2.1,2.2),(2.2,2.35),(2.35,2.5),(2.5,2.7),(2.7,2.85),(2.85,2.95),(2.95,3.05),(3.05,3.15),(3.15,3.25),(3.25,3.35),(3.35,3.5),(3.5,3.7),(3.7,3.9),(3.9,4.),(4,4.08),(4.08,4.2),(4.2,4.24),(4.24,4.3),(4.3,4.38),(4.38,4.5),(4.5,4.6),(4.6,4.7),(4.7,4.8),(4.8,4.9),(4.9,5.02)]:
        s=d[d.lam.between(a,b)]; print(f'{(a+b)/2:.2f} n{len(s)}',q(s.star),'blank',[q(s[f'blank{i}'])[0] for i in range(len(BL))])
