"""Functions of the vanished-star search that led to this star (patch drawing, old star list, ZTF photos),
of the deeper picture-to-picture search that found it (PSC, deeplist, fit2, gather, cands2), and of the
fixed-place measurement behind brightness_history.csv (tphot). Library only: import it and call the functions."""

import os, io, math, random, time, json, warnings
import numpy as np, pandas as pd, requests
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote
from astropy.io import fits
from astropy.wcs import WCS
from scipy.spatial import cKDTree
warnings.filterwarnings('ignore')
CACHE=os.path.join(os.getcwd(),'.cache','vanish7'); os.makedirs(CACHE,exist_ok=True)
SEED=366475746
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

FULL=CACHE+'/full/'; os.makedirs(FULL,exist_ok=True)
from scipy.ndimage import gaussian_filter
AS=1/3600
q3=lambda v:np.round(np.nanpercentile(v,[2.5,16,50,84]),2)
def pts(ra,dec,d=0.085):
    c=math.cos(math.radians(dec)); return [(ra+sx*d/c,dec+sy*d) for sx in(-1,1) for sy in(-1,1)]
def getbig(u,name):
    p=FULL+name
    if os.path.exists(p): return p
    for k in range(3):
        try:
            with requests.get(u,timeout=180,stream=True) as r:
                if r.status_code!=200: err=r.status_code; time.sleep(2); continue
                with open(p+'.t','wb') as fh:
                    for c in r.iter_content(1<<20): fh.write(c)
            with fits.open(p+'.t') as h: _=[x.shape for x in h]
            os.replace(p+'.t',p); return p
        except Exception as e: err=repr(e)[:150]; time.sleep(2)
    print('FAILED',name,err); return None
class Fr:
    def __init__(s,name):
        with fits.open(FULL+name) as h:
            x=[k for k in h if k.data is not None][0]; s.im=np.array(x.data,np.float32); s.w=WCS(x.header); s.h=x.header
        s.name=name; s.ny,s.nx=s.im.shape
def sname(r): return os.path.basename(base(r)+'sciimg.fits')
def rname(r): return f'ztf_{int(r.field):06d}_zr_c{int(r.ccdid):02d}_q{int(r.qid)}_refimg.fits'
def fitall(o,F,hw=9):
    """fit every old star together with its listed neighbours, using the photo's own star shape; returns now/old brightness ratio"""
    ra,de,m=o.raMean.values,o.decMean.values,o.rMeanPSFMag.values; cr=o.crowded.values
    x,y=F.w.all_world2pix(ra,de,0); ins=(x>12)&(y>12)&(x<F.nx-13)&(y<F.ny-13)
    P_=xy(ra,de,ra.mean(),de.mean()); T=cKDTree(P_)
    iso=[i for i in np.where(ins&~cr&(m>15.5)&(m<18))[0] if len(T.query_ball_point(P_[i],10*AS))==1][:60]
    g=np.arange(-hw,hw+.01,.5); GY,GX=np.meshgrid(g,g,indexing='ij'); rr=np.hypot(GX,GY); st=[]
    for i in iso:
        x0,y0=int(x[i])-11,int(y[i])-11; c=F.im[max(y0,0):y0+24,max(x0,0):x0+24]
        if c.shape!=(24,24) or not np.isfinite(c).all(): continue
        p=map_coordinates(c,[GY+y[i]-y0,GX+x[i]-x0],order=3); p=p-np.median(p[rr>7]); f=p[rr<3].sum()
        if f>0: st.append(p/f)
    P=np.nanmedian(st,0); P[rr>8.5]=0; fl=np.full(len(o),np.nan); k=7
    for i in np.where(ins&(m>14))[0]:
        x0,y0=int(round(x[i])),int(round(y[i])); yy,xx=np.mgrid[y0-k:y0+k+1,x0-k:x0+k+1]; d=F.im[yy,xx].astype(float)
        nb=[i]+[j for j in np.where(np.hypot(x-x[i],y-y[i])<14)[0] if j!=i]
        A=np.array([map_coordinates(P,[(yy-y[j]+hw)*2,(xx-x[j]+hw)*2],order=1).ravel() for j in nb]+[np.ones(d.size),(xx-x[i]).ravel(),(yy-y[i]).ravel()]).T
        wt=(np.hypot(xx-x[i],yy-y[i]).ravel()<6.5)&np.isfinite(d.ravel())
        if wt.sum()<100: continue
        fl[i]=np.linalg.lstsq(A[wt],d.ravel()[wt],rcond=None)[0][0]
    good=ins&~cr&(m>15.5)&(m<19)&(fl>0); zp=np.median(m[good]+2.5*np.log10(fl[good]))
    return fl/10**(-.4*(m-zp)), len(st)
def fcut(F_,ra,dec,n=120,fov=30.):
    s=(np.arange(n)+.5)/n*fov-fov/2; X,Y=np.meshgrid(-s,s)
    x,y=F_.w.all_world2pix(ra+X/3600/math.cos(math.radians(dec)),dec+Y/3600,0)
    x0,x1,y0,y1=int(x.min())-3,int(x.max())+4,int(y.min())-3,int(y.max())+4; 
    if x0<0 or y0<0 or x1>F_.nx or y1>F_.ny: 
        c=np.full((y1-y0,x1-x0),np.nan); a0,b0=max(y0,0),max(x0,0); s_=F_.im[a0:min(y1,F_.ny),b0:min(x1,F_.nx)]; c[a0-y0:a0-y0+s_.shape[0],b0-x0:b0-x0+s_.shape[1]]=s_
    else: c=F_.im[y0:y1,x0:x1].astype(float)
    bad=~np.isfinite(c); c=np.where(bad,np.nanmedian(c),c)
    g=map_coordinates(c,[y-y0,x-x0],order=1); g[map_coordinates(bad.astype(float),[y-y0,x-x0],order=0)>.5]=np.nan; return g
def cell(p,flt='r'):
    b=get(f'https://ps1images.stsci.edu/cgi-bin/ps1filenames.py?ra={p[0]}&dec={p[1]}&filters={flt}',f'psfn_{flt}_{p[0]:.5f}_{p[1]:.5f}.txt',timeout=60,check=lambda b:b'filename' in b)
    L=[l.split() for l in b.decode().strip().split('\n')]; return L[1][L[0].index('filename')]
class PSC:
    """linear-light Pan-STARRS stack, blurred to ZTF's sharpness and binned to 1 arcsecond"""
    def __init__(s,name):
        with fits.open(FULL+name) as h:
            hd=h[1].header; v=h[1].data.astype(np.float32); s.w0=WCS(hd)
            a=hd['BOFFSET']+hd['BSOFTEN']*2*np.sinh(v*np.float32(math.log(10)/2.5))
        ny,nx=(a.shape[0]//4)*4,(a.shape[1]//4)*4; a=a[:ny,:nx]; bad=~np.isfinite(a); a[bad]=0
        g=lambda z:gaussian_filter(z,2.0).reshape(ny//4,4,nx//4,4).mean((1,3))
        wt=g((~bad).astype(np.float32)); im=g(a)/np.maximum(wt,.01); im[wt<.7]=np.nan; s.im=im
        w=s.w0.deepcopy(); w.wcs.crpix=(s.w0.wcs.crpix-.5)/4+.5; w.wcs.cdelt=w.wcs.cdelt*4; s.w=w; s.ny,s.nx=im.shape; s.name=name
def deeplist(ra,dec):
    u=f'https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/mean.csv?ra={ra:.6f}&dec={dec:.6f}&radius=0.122&rMeanPSFMag.lt=20.8&rMeanPSFMag.gt=5&nr.gte=3&pagesize=50000&columns=[objID,raMean,decMean,nr,ni,gMeanPSFMag,rMeanPSFMag,iMeanPSFMag]'
    d=pd.read_csv(io.BytesIO(get(u,f'deep_{ra:.5f}_{dec:.5f}.csv',check=lambda b:b[:5]==b'objID'))); return d.drop_duplicates('objID').reset_index(drop=True)
def fit2(d,F,hw=9):
    ra,de,m=d.raMean.values,d.decMean.values,d.rMeanPSFMag.values; x,y=F.w.all_world2pix(ra,de,0); ins=(x>12)&(y>12)&(x<F.nx-13)&(y<F.ny-13)
    P_=xy(ra,de,ra.mean(),de.mean()); T=cKDTree(P_)
    iso=[i for i in np.where(ins&(m>15.5)&(m<18))[0] if not any(k!=i and m[k]<m[i]+2.5 for k in T.query_ball_point(P_[i],9*AS))][:80]
    g=np.arange(-hw,hw+.01,.5); GY,GX=np.meshgrid(g,g,indexing='ij'); rr=np.hypot(GX,GY); st=[]
    for i in iso:
        x0,y0=int(x[i])-11,int(y[i])-11; c=F.im[max(y0,0):y0+24,max(x0,0):x0+24]
        if c.shape!=(24,24) or not np.isfinite(c).all(): continue
        p=map_coordinates(c,[GY+y[i]-y0,GX+x[i]-x0],order=3); p=p-np.median(p[rr>7]); f=p[rr<3].sum()
        if f>0: st.append(p/f)
    P=np.nanmedian(st,0); P[rr>8.5]=0; fl=np.full(len(d),np.nan); er=fl.copy(); k=7; TP=cKDTree(np.c_[x,y])
    for i in np.where(ins&(m>14))[0]:
        x0,y0=int(round(x[i])),int(round(y[i])); yy,xx=np.mgrid[y0-k:y0+k+1,x0-k:x0+k+1]; im=F.im[yy,xx].astype(float)
        nb=[i]+[j for j in TP.query_ball_point([x[i],y[i]],13) if j!=i and np.hypot(x[j]-x[i],y[j]-y[i])>1.2]
        A=np.array([map_coordinates(P,[(yy-y[j]+hw)*2,(xx-x[j]+hw)*2],order=1).ravel() for j in nb]+[np.ones(im.size),(xx-x[i]).ravel(),(yy-y[i]).ravel()]).T
        wt=(np.hypot(xx-x[i],yy-y[i]).ravel()<6)&np.isfinite(im.ravel())
        if wt.sum()<95: continue
        a=A[wt]; z=im.ravel()[wt]; c,*_=np.linalg.lstsq(a,z,rcond=None); s2=((z-a@c)**2).sum()/max(len(z)-len(c),1)
        fl[i]=c[0]; er[i]=math.sqrt(s2*np.linalg.pinv(a.T@a)[0,0])
    good=ins&(m>15.5)&(m<18.5)&(fl>0); zp=np.median(m[good]+2.5*np.log10(fl[good])); k_=10**(-.4*(25-zp)) 
    return fl*10**(-.4*(zp-25)), er*10**(-.4*(zp-25))
def cands(d,thr=0.45):
    f=(d.rMeanPSFMag>14)&(d.ps>10**(.4*(25-20.6)))&(d.now_n>=2)
    s=(d.ps-d.now)/np.hypot(np.hypot(d.ps_e,d.now_e),0.05*d.ps); return d[f&(d.now/d.ps<thr)&(s>4)].assign(sig=s,r_ps=25-2.5*np.log10(d.ps),now_f=d.now/d.ps,z18_f=d.z18/d.ps,max_f=d.now_max/d.ps).sort_values('now_f'), int(f.sum())

import pickle
G={}
def mkps(c):
    n=os.path.basename(c); p=CACHE+'/'+n+'.npz'
    x=PSC(n); return x
def jobf(a):
    typ,i,n=a
    o=G[(typ,i)]
    try: return a,(fitall(o,G[n])[0] if typ=='a' else fit2(o,G[n]))
    except Exception as e: return a,repr(e)
def frq(a):
    """bonus: one frame against one star list; kind ps = skycell"""
    k,kind,n=a; d=G[('q',k)]
    try:
        F=PSC(n) if kind=='ps' else Fr(n); return a,fit2(d,F)
    except Exception as e: return a,repr(e)

def gather(d,V):
    for k in ('now','z18','ps'):
        L=[v for a,v in V.items() if a[1]==k and not isinstance(v,str)]; a=np.array([q[0] for q in L]); e=np.array([q[1] for q in L])
        d[k]=np.nanmedian(a,0); d[k+'_e']=np.nanmedian(e,0); d[k+'_n']=np.isfinite(a).sum(0); d[k+'_max']=np.nanmax(a,0)
def cands2(d,thr=.5,lim=20.6):
    x=d.assign(sig=(d.ps-d.now)/np.hypot(np.hypot(d.ps_e,d.now_e),0.05*d.ps),r_ps=25-2.5*np.log10(d.ps.clip(1e-3)),now_f=d.now/d.ps,z18_f=d.z18/d.ps,max_f=d.now_max/d.ps)
    f=(d.rMeanPSFMag>14)&(d.ps>10**(.4*(25-lim)))&(d.now_n>=2)
    return x[f&(x.now_f<thr)&(x.sig>4)].sort_values('now_f'),f
def tphot(d,b,col,k0,F=None):
    if F is None:
        F=type('F',(),{})()
        try: h=[x for x in fits.open(io.BytesIO(b)) if x.data is not None][0]
        except Exception: return None
        F.im=np.array(h.data,np.float32); F.w=WCS(h.header); F.ny,F.nx=F.im.shape
    m=d[col].values; ra,de=d.raMean.values,d.decMean.values; x,y=F.w.all_world2pix(ra,de,0); ins=(x>11)&(y>11)&(x<F.nx-12)&(y<F.ny-12)
    if not ins[k0]: return None
    P_=np.c_[x,y]; T=cKDTree(P_); hw=9; ref=d.rMeanPSFMag.values
    iso=[i for i in np.where(ins&(m>15)&(m<18.8))[0] if not any(k!=i and ref[k]<ref[i]+2 for k in T.query_ball_point(P_[i],8))]
    g=np.arange(-hw,hw+.01,.5); GY,GX=np.meshgrid(g,g,indexing='ij'); rr=np.hypot(GX,GY); st=[]
    for i in iso:
        x0,y0=int(x[i])-10,int(y[i])-10; c=F.im[max(y0,0):y0+22,max(x0,0):x0+22]
        if c.shape!=(22,22) or not np.isfinite(c).all(): continue
        p=map_coordinates(c,[GY+y[i]-y0,GX+x[i]-x0],order=3,mode='nearest'); p=p-np.median(p[rr>7]); f=p[rr<3].sum()
        if f>0: st.append(p/f)
    if len(st)<3: return None
    P=np.nanmedian(st,0); P[rr>8]=0
    def one(i):
        k=6; x0,y0=int(round(x[i])),int(round(y[i])); yy,xx=np.mgrid[y0-k:y0+k+1,x0-k:x0+k+1]; im=F.im[yy,xx].astype(float)
        nb=[i]+[j for j in T.query_ball_point(P_[i],12) if j!=i and np.hypot(*(P_[j]-P_[i]))>1.6]
        A=np.array([map_coordinates(P,[(yy-y[j]+hw)*2,(xx-x[j]+hw)*2],order=1).ravel() for j in nb]+[np.ones(im.size)]).T; wt=(np.hypot(xx-x[i],yy-y[i]).ravel()<5.5)&np.isfinite(im.ravel())
        if wt.sum()<85: return np.nan,np.nan
        a=A[wt]; z=im.ravel()[wt]; c,*_=np.linalg.lstsq(a,z,rcond=None); s2=((z-a@c)**2).sum()/max(len(z)-len(c),1); return c[0],math.sqrt(s2*np.linalg.pinv(a.T@a)[0,0])
    fl=[(m[i],one(i)[0]) for i in iso]; z=np.array([a+2.5*np.log10(b) for a,b in fl if b>0]); 
    if len(z)<3: return None
    zp=np.median(z); f,e=one(k0); s=10**(-.4*(zp-25)); return f*s,e*s,1.4826*np.median(abs(z-zp)),len(z)
