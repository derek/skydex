"""SPHEREx brightness of the star with its 4.5-arcsec neighbour handled two ways:
fixed = neighbour's light (from VMC, 2MASS-scale and Spitzer magnitudes) subtracted; free = both fitted."""
import pickle,numpy as np,pandas as pd,hunt3 as h3
from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import map_coordinates
from scipy.interpolate import RegularGridInterpolator as RGI; from multiprocessing import Pool
SX='.cache/spx/'; ra,de=82.48956,-71.71951; NB=(82.49234,-71.72039)
DT=pickle.load(open(SX+'detector_tables.pkl','rb')); II={k:RGI((d['Y'],d['X']),d['V'],bounds_error=False,fill_value=None) for k,d in DT.items()}
R=pickle.load(open(SX+'cut_lmc20.pkl','rb'))
g=pd.read_csv('gn.csv'); r=np.hypot((g.ra-ra)*np.cos(np.radians(de)),g.dec-de)*3600; cw=g[(r>5)&(r<62)&(g.phot_rp_mean_mag<17.6)][['ra','dec']]
try:
    c=h3.field(ra,de,62); k=[(np.hypot((cw.ra-a)*np.cos(np.radians(de)),cw.dec-b)*3600).min()>3 for a,b in zip(c.ra,c.dec)]; cw=pd.concat([cw,c[k][['ra','dec']]])
except Exception as e: print('catwise',e)
P=[(ra,de),NB]+list(zip(cw.ra,cw.dec)); print(len(P))
# neighbour: Gaia RP 17.62 -> 0.78 um AB about 17.97; VMC Y 17.05 J 16.70 Ks 15.95; Spitzer 15.78, 15.70 (Vega)
nl=np.array([.62,.78,1.02,1.25,2.15,3.55,4.49]); nf=np.array([3631*10**(-.4*18.4),2550*10**(-.4*17.62),2076*10**(-.4*17.05),1550*10**(-.4*16.70),667*10**(-.4*15.95),281*10**(-.4*15.78),180*10**(-.4*15.70)])*1e3
nbf=lambda l:np.exp(np.interp(np.log(l),np.log(nl),np.log(nf)))
def f(q):
    try:
        ox,oy=q['oxy']; lam=float(II[q['det']]([(oy+1,ox+1)])[0][0]); w=WCS(fits.Header.fromstring(q['hdr'])); im=q['img']-q['zodi']; ny,nx=im.shape; yy,xx=np.mgrid[:ny,:nx]; p=DT[q['det']]['psf'][q['j']]; p=p/p.sum()*25; n=(p.shape[0]-1)/2; T=[];pp=[]
        for a,b in P:
            x,y=[float(v) for v in w.all_world2pix(a,b,0)]; pp.append((x,y)); T.append(map_coordinates(p,[(yy-y)*5+n,(xx-x)*5+n],order=1,cval=0))
        e=.5/3600; h=pp[0]; s=w.all_world2pix(ra+e/np.cos(np.radians(de)),de,0); m=w.all_world2pix(ra,de+e,0); om=e*e*3600**2/abs((s[0]-h[0])*(m[1]-h[1])-(s[1]-h[1])*(m[0]-h[0]))*2.350443e-11*1e9
        bad=((q['fl']&h3.BADB)!=0)|~np.isfinite(im)|~(q['var']>0)
        if (T[0]*bad).sum()>.1*T[0].sum() or T[0].sum()<.9: return
        A=np.array(T+[np.ones_like(im),(xx-h[0])/8,(yy-h[1])/8]); ok=~bad; S=np.sqrt(q['var'])[ok]; o={}
        for nm in ('fixed','free'):
            keep=np.array([True,nm=='free']+[t[ok].sum()>.5 for t in T[2:]]+[True]*3); Y=im[ok]-(T[1][ok]*nbf(lam)/om if nm=='fixed' else 0); M=(A[keep][:,ok]/S).T; co,*_=np.linalg.lstsq(M,Y/S,rcond=None); ch=((Y/S-M@co)**2).mean(); cv=np.linalg.inv(M.T@M)*max(ch,1); o[nm]=co[0]*om; o[nm+'_e']=cv[0,0]**.5*om
            if nm=='free': o['nb']=co[1]*om; o['nb_e']=cv[1,1]**.5*om
        return dict(mjd=float(q['t0']),lam=lam,nb_model=nbf(lam),**o)
    except Exception as e: return
if __name__=='__main__':
    with Pool(4) as po: F=[x for x in po.map(f,[r for r in R if 'err' not in r],chunksize=30) if x]
    d=pd.DataFrame(F).sort_values('mjd'); d['year']=2000+(d.mjd-51544.5)/365.25; d.to_csv('spherex_star.csv',index=False); print(len(d),d.year.min(),d.year.max())
    old={'0.80':3631*0+10**(-.4*14.83)*2499,'x':0}
    B=[(.75,.9),(.9,1.1),(1.17,1.33),(1.5,1.8),(2.0,2.35),(2.45,2.8),(2.8,3.1),(3.1,3.4),(3.4,3.8),(3.85,4.1),(4.1,4.4),(4.4,4.7),(4.7,5.0)]
    def st(v,e): 
        k=np.isfinite(v)&(abs(v-np.median(v))<5*1.48*np.median(abs(v-np.median(v)))+1e-9); w=1/(e[k]**2+np.var(v[k])); return (v[k]*w).sum()/w.sum(),1.25*np.std(v[k])/k.sum()**.5,k.sum()
    for lab,q in (('all',d),('2025',d[d.year<2026.1]),('2026',d[d.year>=2026.1])):
        print(lab)
        for a,b in B:
            s=q[q.lam.between(a,b)]
            if len(s)>5: x=st(s.fixed.values,s.fixed_e.values); y=st(s.free.values,s.free_e.values); z=st(s.nb.values,s.nb_e.values); print(f'{(a+b)/2:.2f} n{x[2]} fixed {x[0]:.4f}+-{x[1]:.4f}  free {y[0]:.4f}+-{y[1]:.4f} nb {z[0]:.4f}+-{z[1]:.4f} model {s.nb_model.median():.4f}')
