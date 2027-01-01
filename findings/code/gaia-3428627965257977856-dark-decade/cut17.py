# all SPHEREx cut-outs of one spot, straight from the public Amazon copy (IRSA's list service was down)
import os,sys,pickle,re,io,time,requests,numpy as np,pandas as pd
os.environ['CS_WORKDIR']='.'; C='.cache/spx/'; S3='https://nasa-irsa-spherex.s3.us-east-1.amazonaws.com/'
from astropy.io import fits; from concurrent.futures import ThreadPoolExecutor as TP
def tables(ks):
    def f(a):
        d,k=a; h=fits.open(io.BytesIO(requests.get(S3+k,timeout=90).content)); t=h['EPSF'].data; w=h['WCS-WAVE'].data
        return d,dict(xc=np.array(t['XCENTER']),yc=np.array(t['YCENTER']),psf=np.array(t['EPSF']).astype('f4'),X=np.array(w['X'][0]),Y=np.array(w['Y'][0]),V=np.array(w['VALUES'][0]))
    with TP(6) as ex: pickle.dump(dict(ex.map(f,ks.items())),open(C+'detector_tables.pkl','wb'))
def keys():
    L=[]
    for d,o in ((5,2),(6,3),(4,1)):
        a=pd.concat([pd.read_pickle(f"pos_{q}{'' if d==5 else '_%d'%d}.pkl") for q in ('qr2','qr3')],ignore_index=True); a[['ra','dec','mjd']]=a[['ra','dec','mjd']].astype(float); a['wp']=a.k.str.extract(r'level2_(\w+?_\d{4})_')[0]; a=a.drop_duplicates('wp',keep='last'); a['d']=d; a['o']=o; L.append(a)
    return pd.concat(L,ignore_index=True)
def allkeys():
    import s3list
    K=[]
    for f in ('keys.pkl','keys6.pkl','keys4.pkl'): K.append(pd.read_pickle(f))
    return K
if __name__=='__main__':
    tag,ra,de=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); A=keys(); s=np.sin(np.radians(A.dec))*np.sin(np.radians(de))+np.cos(np.radians(A.dec))*np.cos(np.radians(de))*np.cos(np.radians(A.ra-ra)); A=A[s>np.cos(np.radians(2.65))]; print(len(A),A.groupby('d').size().to_dict())
    # every exposure of those pointings, in both detectors that share the field
    U=[]; T={}
    for f,d in (('keys.pkl',5),('keys6.pkl',6),('keys4.pkl',4)):
        k=pd.read_pickle(f); k=pd.DataFrame(dict(k=k)); x=k.k.str.extract(r'level2_(\w+?_\d{4})_(\d)D'); k['wp']=x[0]; k['sub']=x[1]; k=k[k.wp.isin(A.wp[A.d==d])].sort_values('k').drop_duplicates(['wp','sub'],keep='last').merge(A[A.d==d][['wp','mjd']],on='wp')
        for z in k.itertuples():
            U.append((z.k,z.mjd)); m=re.sub(r'/%d/level2'%d,'/%d/level2'%(d-3),z.k).replace(f'D{d}_spx',f'D{d-3}_spx'); U.append((m,z.mjd))
        T[str(d)]=U[-2][0]; T[str(d-3)]=U[-1][0]
    if not os.path.exists(C+'detector_tables.pkl'): tables(T)
    ns={}; exec(open('s3cut.py').read(),ns); t=time.time(); u=['x/ibe/data/spherex/'+a for a,_ in U]; print(len(u),flush=True)
    with TP(28) as po: R=ns['galaxy'](po,tag,ra,de,u,9)
    t0=dict(zip(u,[b for _,b in U]))
    for r in R:
        r['t0']=t0[r['uri']]+0.
        if 'hdr' in r: m=re.search(r"MJD-AVG *= *([\d.]+)",r['hdr']); r['t0']=float(m[1]) if m else r['t0']
    pickle.dump(R,open(C+f'cut_{tag}.pkl','wb')); g=[r for r in R if 'err' not in r]; print(tag,len(g),len(R)-len(g),pd.Series([r['det'] for r in g]).value_counts().to_dict(),time.time()-t,[r['err'] for r in R if 'err' in r][:3])
