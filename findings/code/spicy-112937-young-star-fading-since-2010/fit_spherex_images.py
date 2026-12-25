import sys,os,pickle,numpy as np,pandas as pd,requests; sys.path.insert(0,'.cache'); import hunt3 as h; from multiprocessing import Pool; from scipy.interpolate import RegularGridInterpolator as RGI
Sx='.cache/spx/'; DT=pickle.load(open(Sx+'detector_tables.pkl','rb')); II={k:RGI((d['Y'],d['X']),d['V'],bounds_error=False,fill_value=None) for k,d in DT.items()}
RA,DE=308.526373,41.62531; cd=np.cos(np.radians(DE))
if not os.path.exists('.cache/nb2m.csv'):
    t=requests.get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv',params={'-source':'II/246/out','-c':f'{RA}{DE:+}','-c.rs':'75','-out':'RAJ2000,DEJ2000,Kmag','-out.max':'300'},timeout=40).text
    L=[l.split('\t') for l in t.splitlines() if l and l[0]!='#'][3:]; nb=pd.DataFrame(L,columns=['ra','dec','K']).apply(pd.to_numeric,errors='coerce'); nb['r']=np.hypot((nb.ra-RA)*cd,nb.dec-DE)*3600; nb[(nb.r>3)&(nb.r<62)&(nb.K<15)].sort_values('r').reset_index(drop=True).to_csv('.cache/nb2m.csv',index=False)
nb=pd.read_csv('.cache/nb2m.csv')
def job(a):
    r,ra,de=a
    try:
        ox,oy=r['oxy']; r=dict(r,lam=float(II[r['det']]([(oy+1,ox+1)])[0][0]),psf=DT[r['det']]['psf'][r['j']]); ex=[] if abs(ra-RA)<1e-7 else [dict(ra=RA,dec=DE,K=14,r=0)]; n=pd.concat([pd.DataFrame(ex),nb]) if ex else nb
        x=h.fit(r,ra,de,n)
        return None if x is None else dict(lam=x['lam'],mjd=float(x['t0']),f=x['f'][0],e=x['e'][0],n0=x['f'][1+len(ex)],n1=x['f'][2+len(ex)],n2=x['f'][3+len(ex)],n6=x['f'][7+len(ex)])
    except Exception as ex: return repr(ex)
if __name__=='__main__':
    R=[r for r in pickle.load(open(Sx+'cut_s308.pkl','rb')) if 'err' not in r]; off=lambda dx,dy:(RA+dx/3600/cd,DE+dy/3600)
    pos=dict(star=(RA,DE),e1=off(-12,-6),e2=off(4,14),e3=off(-9,13)); out=[]
    with Pool(4) as po:
        for k,(a,b) in pos.items():
            G=po.map(job,[(r,a,b) for r in R],chunksize=20); q=[x for x in G if isinstance(x,dict)]; print(k,len(q),[x for x in G if isinstance(x,str)][:1]); out.append(pd.DataFrame(q).assign(pos=k))
    O=pd.concat(out); O.to_csv('.cache/spherex26.csv',index=False)
