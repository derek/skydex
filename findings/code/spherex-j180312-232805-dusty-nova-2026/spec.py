# wavelength and light-loss correction for each look; spectra per visit
from scipy.interpolate import RegularGridInterpolator as RGI
import scan,requests,io,re,numpy as np,pandas as pd,pickle,os,sys
from astropy.io import fits; from scipy.ndimage import map_coordinates
from concurrent.futures import ThreadPoolExecutor
def tables(urls):
    if os.path.exists('det.pkl'): return pickle.load(open('det.pkl','rb'))
    T={}
    def f(a):
        b,u=a; h=fits.open(io.BytesIO(requests.get(scan.B+scan.key(u),timeout=90).content)); e=h['EPSF'].data; w=h['WCS-WAVE'].data
        return b,dict(E=np.array(e['EPSF'],float).reshape(-1,33,33),X=np.array(w['X'][0]),Y=np.array(w['Y'][0]),V=np.array(w['VALUES'][0]).reshape(len(w['Y'][0]),len(w['X'][0]),2)[:,:,0])
    with ThreadPoolExecutor(6) as ex: T=dict(ex.map(f,urls.items()))
    pickle.dump(T,open('det.pkl','wb')); return T
def add(o,T):   # o: dataframe with band,x,y,f
    lam=[];frac=[]
    for r in o.itertuples():
        t=T[r.band]; lam.append(float(RGI((t['Y'],t['X']),t['V'],bounds_error=False,fill_value=None)((r.y+1,r.x+1)))); z=int(np.clip(r.y//97.1429,0,20))*21+int(np.clip(r.x//97.1429,0,20)); ix,iy=round(r.x),round(r.y); s=0
        for dx in(-1,0,1):
            for dy in (-1,0,1): s+=25*map_coordinates(t['E'][z],[[(iy+dy-r.y)*5+16],[(ix+dx-r.x)*5+16]],order=1)[0]
        frac.append(s)
    o=o.copy(); o['lam']=lam;o['frac']=frac;o['F']=o.f/o.frac; return o
if __name__=='__main__':
    tag=sys.argv[1]; o=pd.DataFrame([{k:v for k,v in x.items() if k!='img'} for x in pd.read_pickle(f'sx/lk_{tag}.pkl')]); T=tables({b:g.u.iloc[0] for b,g in o.groupby('band')}); o=add(o,T); o.to_pickle(f'sx/sp_{tag}.pkl'); o['b']=(o.lam/.15).round()*.15; o['v']=(o.t/60).round()
    print(o.groupby(['b','v']).F.median().unstack().round(1).to_string()); print(o.groupby('v').t.agg(['min','max','size']), o.frac.describe())
