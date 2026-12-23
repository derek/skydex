
import os, io, math, random, time, json, warnings
import numpy as np, pandas as pd, requests
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote
from astropy.io import fits
from astropy.wcs import WCS
from scipy.spatial import cKDTree
warnings.filterwarnings('ignore')
CACHE=os.path.join(os.getcwd(),'.cache','vanish2'); os.makedirs(CACHE,exist_ok=True)
SEED=730264
def get(url,name,timeout=120,check=None):
    p=os.path.join(CACHE,name)
    if os.path.exists(p): return open(p,'rb').read()
    err=None
    for k in range(3):
        try:
            r=requests.get(url,timeout=timeout)
            if r.status_code==200 and (check is None or check(r.content)):
                open(p+'.tmp','wb').write(r.content); os.replace(p+'.tmp',p); return r.content
            err=(r.status_code,r.content[:150])
        except Exception as e: err=repr(e)[:200]
        time.sleep(2*(k+1))
    print('FAILED',name,err); return None
isfits=lambda b:b[:6]==b'SIMPLE'
GAL={'M31':(10.6847,41.2687,1.4,0.45,38.),'M33':(23.4621,30.6602,0.45,0.30,23.)}
def patches(g):
    while True:
        n='M31' if g.random()<0.75 else 'M33'
        ra0,de0,a,b,t0=GAL[n]; t0=math.radians(t0)
        r=math.sqrt(g.random()); t=2*math.pi*g.random(); x=a*r*math.cos(t); y=b*r*math.sin(t)
        north=x*math.cos(t0)-y*math.sin(t0); east=x*math.sin(t0)+y*math.cos(t0)
        yield n, ra0+east/math.cos(math.radians(de0)), de0+north
def oldlist(ra,dec,rad=0.12):
    u=f'https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/mean.csv?ra={ra:.6f}&dec={dec:.6f}&radius={rad}&rMeanPSFMag.lt=19.5&nr.gte=5&pagesize=50000&columns=[objID,raMean,decMean,nr,gMeanPSFMag,rMeanPSFMag,iMeanPSFMag]'
    b=get(u,f'ps1_{ra:.5f}_{dec:.5f}.csv',check=lambda b:b[:5]==b'objID')
    d=pd.read_csv(io.BytesIO(b)); d=d[d.rMeanPSFMag>0].drop_duplicates('objID').reset_index(drop=True)
    return d
def ztflist(ra,dec):
    q=quote('obsjd>2460850 AND fid=2 AND seeing<2.3 AND maglimit>20')
    cols='filefracday,field,ccdid,qid,filtercode,imgtypecode,seeing,maglimit,obsdate,ra1,dec1,ra2,dec2,ra3,dec3,ra4,dec4'
    b=get(f'https://irsa.ipac.caltech.edu/ibe/search/ztf/products/sci?POS={ra:.6f},{dec:.6f}&WHERE={q}&ct=csv&COLUMNS={cols}',f'ztf_{ra:.5f}_{dec:.5f}.csv',check=lambda b:b'filefracday' in b[:300])
    d=pd.read_csv(io.BytesIO(b),dtype={'filefracday':str}); d['score']=d.maglimit-0.8*d.seeing
    return d.sort_values('score',ascending=False).reset_index(drop=True)
def choose(d,n=5):
    c={}; out=[]
    for i,r in d.iterrows():
        k=(r.field,r.ccdid,r.qid)
        if c.get(k,0)<3: c[k]=c.get(k,0)+1; out.append(i)
        if len(out)==n: break
    return d.loc[out].reset_index(drop=True)
def base(r):
    f=r.filefracday
    return f'https://irsa.ipac.caltech.edu/ibe/data/ztf/products/sci/{f[:4]}/{f[4:8]}/{f[8:]}/ztf_{f}_{int(r.field):06d}_{r.filtercode}_c{int(r.ccdid):02d}_{r.imgtypecode}_q{int(r.qid)}_'
def cat(r):
    u=base(r)+'psfcat.fits'; b=get(u,os.path.basename(u),check=isfits)
    if b is None: return None
    h=fits.open(io.BytesIO(b)); t=[x for x in h if getattr(x,'columns',None) is not None][0].data
    return np.array(t['ra'],float),np.array(t['dec'],float),np.array(t['mag'],float)+h[0].header['MAGZP']
def xy(ra,dec,ra0,dec0): return np.c_[(np.asarray(ra)-ra0)*math.cos(math.radians(dec0)),np.asarray(dec)-dec0]
def inside(P,r,ra0,dec0,m=0.01):
    q=xy([r.ra1,r.ra2,r.ra3,r.ra4],[r.dec1,r.dec2,r.dec3,r.dec4],ra0,dec0); c=q.mean(0)
    ok=np.ones(len(P),bool)
    for i in range(4):
        a,b=q[i],q[(i+1)%4]; n=np.array([-(b-a)[1],(b-a)[0]]); n/=np.hypot(*n)
        if (c-a)@n<0: n=-n
        ok&=((P-a)@n)>m
    return ok
AS=1/3600
def run(ra,dec,vanish=False):
    old=oldlist(ra,dec); Z=ztflist(ra,dec); S=choose(Z)
    with ThreadPoolExecutor(4) as ex: C=list(ex.map(cat,[r for _,r in S.iterrows()]))
    keep=[i for i,c in enumerate(C) if c is not None]; S=S.loc[keep].reset_index(drop=True); C=[C[i] for i in keep]
    if len(S)<2: return old,S,None
    P=xy(old.raMean,old.decMean,ra,dec); m=old.rMeanPSFMag.values; T=cKDTree(P)
    crowd=np.zeros(len(old),bool)
    for i,j in enumerate(T.query_ball_point(P,5*AS)):
        crowd[i]=any(k!=i and m[k]<m[i]+0.7 for k in j)
    D=np.full((len(S),len(old)),np.nan); V=D.copy(); ncal=[]
    for k,(c,(_,r)) in enumerate(zip(C,S.iterrows())):
        Q=xy(c[0],c[1],ra,dec); s=np.hypot(Q[:,0],Q[:,1])<0.14; Q=Q[s]; mg=c[2][s]; TQ=cKDTree(Q)
        d,i=TQ.query(P); ok=(d<1*AS)&(m>15.5)&(m<19); off=np.median(mg[i[ok]]-m[ok]); ncal.append((int(ok.sum()),round(float(off),3)))
        mg=mg-off; ins=inside(P,r,ra,dec)
        for a,j in enumerate(TQ.query_ball_point(P,3*AS)):
            if not ins[a]: continue
            D[k,a]=mg[j].min()-m[a] if j else 99
            jj=[q for q in j if np.hypot(*(Q[q]-P[a]))>1*AS]      # what would be left if this star were gone
            V[k,a]=mg[jj].min()-m[a] if jj else 99
    n=np.isfinite(D).sum(0); med=np.nanmedian(np.where(np.isfinite(D),D,np.nan),axis=0); vmed=np.nanmedian(V,axis=0)
    old['crowded']=crowd; old['n_new']=n; old['dmag']=med
    old['checked']=(m>14)&~crowd&(n>=2)
    old['flag']=old.checked&(med>1.2); old['would_flag_if_gone']=old.checked&(vmed>1.2)
    S['ncal']=[x[0] for x in ncal]; S['offset']=[x[1] for x in ncal]
    return old,S,D
def summ(name,o,S):
    print(f"{name}: old {len(o)}, brighter than 14: {(o.rMeanPSFMag<=14).sum()}, crowded {((o.rMeanPSFMag>14)&o.crowded).sum()}, <2 photos {((o.rMeanPSFMag>14)&~o.crowded&(o.n_new<2)).sum()}, checked {o.checked.sum()}, flagged {o.flag.sum()}, would be caught {o.would_flag_if_gone.sum()}")
    print(S[['obsdate','field','ccdid','qid','seeing','maglimit','ncal','offset']].to_string())
    print(o[o.flag][['objID','raMean','decMean','nr','gMeanPSFMag','rMeanPSFMag','iMeanPSFMag','n_new','dmag']].sort_values('rMeanPSFMag').to_string())

from scipy.ndimage import map_coordinates
def ps1cut(ra,dec,band='r'):
    return get(f'https://alasky.cds.unistra.fr/hips-image-services/hips2fits?hips=CDS/P/PanSTARRS/DR1/{band}&ra={ra}&dec={dec}&fov=0.00833&width=120&height=120&projection=TAN&format=fits',f'cut_ps1{band}_{ra:.5f}_{dec:.5f}.fits',check=isfits)
def refrow(ra,dec):
    b=get(f'https://irsa.ipac.caltech.edu/ibe/search/ztf/products/ref?POS={ra},{dec}&WHERE=fid=2&ct=csv',f'ref_{ra:.5f}_{dec:.5f}.csv',check=lambda b:b'nframes' in b[:3000])
    d=pd.read_csv(io.BytesIO(b)); return d.sort_values('nframes',ascending=False).iloc[0]
def refcut(ra,dec):
    r=refrow(ra,dec); f=f'{int(r.field):06d}'
    u=f'https://irsa.ipac.caltech.edu/ibe/data/ztf/products/ref/{f[:3]}/field{f}/{r.filtercode}/ccd{int(r.ccdid):02d}/q{int(r.qid)}/ztf_{f}_{r.filtercode}_c{int(r.ccdid):02d}_q{int(r.qid)}_refimg.fits?center={ra},{dec}&size=40arcsec&gzip=false'
    return get(u,f'cut_ref_{ra:.5f}_{dec:.5f}.fits',check=isfits)
def scicut(r,ra,dec):
    return get(base(r)+f'sciimg.fits?center={ra},{dec}&size=40arcsec&gzip=false',f'cut_sci_{r.filefracday}_{ra:.5f}_{dec:.5f}.fits',check=isfits)
def grid(b,ra,dec,n=120,fov=30.):
    """resample to north up, east left"""
    if b is None: return None
    h=[x for x in fits.open(io.BytesIO(b)) if x.data is not None][0]; w=WCS(h.header).celestial; a=np.squeeze(h.data).astype(float)
    s=(np.arange(n)+.5)/n*fov-fov/2; X,Y=np.meshgrid(-s,s)
    px=w.wcs_world2pix if False else w.all_world2pix
    x,y=px(ra+X/3600/math.cos(math.radians(dec)),dec+Y/3600,0)
    bad=~np.isfinite(a); a2=np.where(bad,np.nanmedian(a),a)
    o=map_coordinates(a2,[y,x],order=1,mode='constant',cval=np.nan); o[map_coordinates(bad.astype(float),[y,x],order=0,mode='constant',cval=1)>.5]=np.nan
    return o
def allcuts(o,S):
    """PS1, ZTF 2018, then every new photo"""
    ra,dec=o.raMean,o.decMean
    L=[lambda:ps1cut(ra,dec),lambda:refcut(ra,dec)]+[(lambda r=r:scicut(r,ra,dec)) for _,r in S.iterrows()]
    return [grid(f(),ra,dec) for f in L]

def cf_cut(obs,ra=11.1466488,dec=42.0164563,rad=0.02):
    u=f'https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/caom2ops/cutout?ID=cadc:CFHT/{obs}p.fits.fz&CIRCLE={ra}%20{dec}%20{rad}'
    return get(u,f'cfht_{obs}.fits',timeout=60,check=isfits)
def ps1all():
    b=get('https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/mean.csv?ra=11.14665&dec=42.01646&radius=0.035&nr.gte=3&pagesize=50000&columns=[objID,raMean,decMean,nr,gMeanPSFMag,rMeanPSFMag,iMeanPSFMag,rMeanKronMag]','ps1_72_all.csv',check=lambda b:b[:5]==b'objID')
    d=pd.read_csv(io.BytesIO(b)); return d[(d.rMeanPSFMag>0)]
def aper(a,x,y,r):
    yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]]
    x0,y0=int(round(x)),int(round(y)); h=int(5*r)+2
    if x0-h<0 or y0-h<0 or x0+h>=a.shape[1] or y0+h>=a.shape[0]: return np.nan,np.nan
    s=a[y0-h:y0+h+1,x0-h:x0+h+1]; q=np.hypot(xx[y0-h:y0+h+1,x0-h:x0+h+1]-x,yy[y0-h:y0+h+1,x0-h:x0+h+1]-y)
    an=s[(q>2.5*r)&(q<4.5*r)]; bg=np.median(an); sd=1.4826*np.median(abs(an-bg)); w=q<r
    return (s[w]-bg).sum(), sd*np.sqrt(w.sum())
def phot(b,band,ra=11.1466488,dec=42.0164563,rap=1.0,cat_=None):
    """aperture photometry on any extension that holds the target, tied to Pan-STARRS stars in the same cut-out"""
    c=ps1all() if cat_ is None else cat_; M={'g':'gMeanPSFMag','r':'rMeanPSFMag','i':'iMeanPSFMag'}[band]
    c=c[(c[M]>16.5)&(c[M]<21.3)&(c.rMeanPSFMag<21)&(c.nr>=5)]
    for h in fits.open(io.BytesIO(b)):
        if h.data is None or h.data.ndim!=2: continue
        w=WCS(h.header); a=h.data.astype(float); a=np.where(np.isfinite(a),a,np.nanmedian(a)); x,y=[float(v) for v in w.all_world2pix(ra,dec,0)]
        if not(10<x<a.shape[1]-10 and 10<y<a.shape[0]-10): continue
        pix=np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3600; r=rap/pix
        # small pointing correction from the brightest comparison stars
        X,Y=w.all_world2pix(c.raMean.values,c.decMean.values,0); D=[]
        F=[]
        for xx_,yy_,m in zip(X,Y,c[M]):
            if np.hypot(xx_-x,yy_-y)*pix<3: continue
            f,e=aper(a,xx_,yy_,r)
            if f>0 and f/e>8 and np.nanmax(a[int(yy_)-4:int(yy_)+5,int(xx_)-4:int(xx_)+5])<55000: F.append(m+2.5*np.log10(f))
        if len(F)<4: return None
        z=np.median(F); s=1.4826*np.median(abs(np.array(F)-z)); f,e=aper(a,x,y,r)
        return dict(mag=z-2.5*np.log10(max(f,e)),err=1.0857*e/max(f,e),snr=f/e,limit3=z-2.5*np.log10(3*e),nstars=len(F),scatter=s,pix=pix)
