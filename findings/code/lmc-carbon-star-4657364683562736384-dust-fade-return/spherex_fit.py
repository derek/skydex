# reads SPHEREx cut-outs (.cache/spx/cut_lmc19.pkl) and fits the star with its neighbours; hunt3.fit is the least-squares point-spread fit in fit_spherex.py
# SPHEREx brightness of the star, image by image
import sys,pickle,numpy as np,pandas as pd; sys.path.insert(0,'.')
import fit_spherex as h3; from scipy.interpolate import RegularGridInterpolator as RGI
SX='.cache/spx/'; ra,de=88.30458,-70.29585
DT=pickle.load(open(SX+'detector_tables.pkl','rb')); II={k:RGI((d['Y'],d['X']),d['V'],bounds_error=False,fill_value=None) for k,d in DT.items()}
R=pickle.load(open(SX+'cut_lmc19.pkl','rb'))
g=pd.read_csv('gaia_field_stars.csv'); g['T']=g.phot_rp_mean_mag; r=np.hypot((g.ra-ra)*np.cos(np.radians(de)),g.dec-de)*3600; cw=g[(r>5)&(r<62)&(g['T']<17.6)][['ra','dec']]
try:
    c=h3.field(ra,de,62); k=[(np.hypot((cw.ra-a)*np.cos(np.radians(de)),cw.dec-b)*3600).min()>3 for a,b in zip(c.ra,c.dec)]; cw=pd.concat([cw,c[k][['ra','dec']]])
except Exception as e: print('catwise failed',e)
cw=cw.reset_index(drop=True); print(len(cw),'neighbours')
ctl=int(np.argmin(abs(np.hypot((cw.ra-ra)*np.cos(np.radians(de)),cw.dec-de)*3600-49)))
F=[]
from multiprocessing import Pool
def f(r):
    try:
        ox,oy=r['oxy']; r['lam'],r['bw']=[float(v) for v in II[r['det']]([(oy+1,ox+1)])[0]]; r['psf']=DT[r['det']]['psf'][r['j']]; q=h3.fit(r,ra,de,cw)
        return None if q is None else dict(mjd=q['t0'],lam_um=q['lam'],flux_mJy=q['f'][0],err_mJy=q['e'][0],control_mJy=q['f'][ctl+1])
    except Exception as e: return None
if __name__=='__main__':
    with Pool(4) as p: F=[x for x in p.map(f,[r for r in R if 'err' not in r],chunksize=30) if x]
    d=pd.DataFrame(F).sort_values('mjd'); d.to_csv('spherex_star.csv',index=False); print(len(d))
    d['yr']=(2000+(d.mjd-51544.5)/365.25); d['half']=(d.yr*4).round()/4
    for n,a,b,z in (('0.75-0.82',.75,.82,3631),('0.85-0.95',.85,.95,3631),('J',1.17,1.33,1594),('H',1.55,1.75,1024),('K',2.05,2.3,666.8),('3.4',3.1,3.7,309.5),('4.6',4.3,4.95,171.8)):
        s=d[d.lam_um.between(a,b)].groupby('half').agg(f=('flux_mJy','median'),sd=('flux_mJy',lambda v:1.48*np.median(abs(v-v.median()))),c=('control_mJy','median'),n=('flux_mJy','size')); s['mag']=-2.5*np.log10(s.f/1000/z); print(n); print(s.round(3).to_string())
