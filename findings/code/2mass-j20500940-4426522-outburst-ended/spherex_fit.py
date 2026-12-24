
import pickle,sys,os,numpy as np,pandas as pd; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import hunt3 as h
from multiprocessing import Pool; from scipy.interpolate import RegularGridInterpolator as RGI
Sx=os.path.dirname(os.path.abspath(__file__))+'/../spx/'; DT=pickle.load(open(Sx+'detector_tables.pkl','rb')); II={k:RGI((d['Y'],d['X']),d['V'],bounds_error=False,fill_value=None) for k,d in DT.items()}
nb=pd.read_csv('nb22.csv')
def job(a):
    r,ra,de=a
    try:
        ox,oy=r['oxy']; r=dict(r,lam=float(II[r['det']]([(oy+1,ox+1)])[0][0]),psf=DT[r['det']]['psf'][r['j']]); n=nb[(np.hypot((nb.ra-ra)*.714,nb.dec-de)*3600>4)]; x=h.fit(r,ra,de,n)
        return None if x is None else dict(lam=x['lam'],mjd=float(x['t0']),star=x['f'][0],e=x['e'][0],**{f'n{k}':v for k,v in zip(n.index,x['f'][1:])})
    except Exception as ex: return repr(ex)
if __name__=='__main__':
    R=[r for r in pickle.load(open(Sx+'cut_star22.pkl','rb')) if 'err' not in r]; out=[]
    pos=dict(star=(312.5392,44.44795),e1=(312.5392+20/3600/.714,44.44795+8/3600),e2=(312.5392-22/3600/.714,44.44795-14/3600),e3=(312.5392-4/3600/.714,44.44795+24/3600))
    with Pool(4) as po:
        for k,(a,b) in pos.items():
            X=po.map(job,[(r,a,b) for r in R],chunksize=20); G=[x for x in X if isinstance(x,dict)]; print(k,len(G),[x for x in X if isinstance(x,str)][:2]); out.append(pd.DataFrame(G).assign(pos=k))
    pd.concat(out).to_csv('spherex22.csv',index=False)
