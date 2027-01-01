import sys,pickle,numpy as np,pandas as pd,requests,os,io; sys.path.insert(0,'.cache')
import hunt3 as h3; from scipy.interpolate import RegularGridInterpolator as RGI; from multiprocessing import Pool
SX='.cache/spx/'; tag,ra,de=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); cd=np.cos(np.radians(de))
DT=pickle.load(open(SX+'detector_tables.pkl','rb')); II={k:RGI((d['Y'],d['X']),d['V'],bounds_error=False,fill_value=None) for k,d in DT.items()}
R=pickle.load(open(SX+f'cut_{tag}.pkl','rb')); cw=pd.read_csv(f'.cache/nb_{tag}.csv')
P=[(ra,de)]+[(ra+dx/3600/cd,de+dy/3600) for dx,dy in eval(sys.argv[4])]
def f(a):
    r,k=a
    try:
        ox,oy=r['oxy']; r=dict(r,lam=float(II[r['det']]([(oy+1,ox+1)])[0][0]),psf=DT[r['det']]['psf'][r['j']]); a,b=P[k]; n=cw if k==0 else pd.concat([pd.DataFrame([dict(ra=ra,dec=de)]),cw])
        q=h3.fit(r,a,b,n); return None if q is None else dict(k=k,mjd=float(q['t0']),lam=q['lam'],f=q['f'][0],e=q['e'][0],n0=q['f'][1+(k>0)],n1=q['f'][2+(k>0)],n2=q['f'][3+(k>0)])
    except Exception as e: return repr(e)
if __name__=='__main__':
    J=[(r,k) for k in range(len(P)) for r in R if 'err' not in r]
    with Pool(4) as p: F=p.map(f,J,chunksize=20)
    print([x for x in F if isinstance(x,str)][:2]); d=pd.DataFrame([x for x in F if isinstance(x,dict)]); d.to_csv(f'.cache/spx_{tag}.csv',index=False); print(len(J),len(d))
