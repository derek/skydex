"""Functions of the search that found this star: star lists, ZTF photos, stacking and the fit of every star with its
neighbours (fitg), then the choice of faded stars (load, cand). Library only: import it and call galaxy(name)."""

import os, io, math, random, time, json, warnings
import numpy as np, pandas as pd, requests
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote
from astropy.io import fits
from astropy.wcs import WCS
from scipy.spatial import cKDTree
warnings.filterwarnings('ignore')
CACHE=os.path.join(os.getcwd(),'.cache','vanish9'); os.makedirs(CACHE,exist_ok=True)
SEED=624881450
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



import sys
GALS={ # centre, half-size of the box (deg), distance Mpc
'IC1613':(16.199,2.118,.15,.73),'NGC6822':(296.24,-14.80,.17,.48),'IC10':(5.072,59.304,.10,.75),'WLM':(0.492,-15.461,.11,.93),
'SextansA':(152.753,-4.693,.08,1.4),'SextansB':(150.0,5.332,.08,1.4),'LeoA':(149.86,30.746,.07,.8),'Pegasus':(352.151,14.743,.07,.92),
'NGC2403':(114.214,65.603,.19,3.2),'M81':(148.888,69.065,.20,3.6),'M82':(148.968,69.680,.10,3.5),'NGC2366':(112.228,69.205,.09,3.2),
'HolmbergII':(124.767,70.720,.09,3.4),'IC2574':(157.098,68.412,.12,4.0),'NGC4236':(184.180,69.463,.17,4.4),'NGC4214':(183.913,36.327,.09,3.0),
'NGC4449':(187.046,44.094,.08,4.2),'IC342':(56.702,68.096,.19,3.3),'NGC253':(11.888,-25.288,.19,3.5),'NGC4395':(186.454,33.547,.11,4.3),
'NGC1569':(67.705,64.848,.06,3.2),'NGC404':(17.363,35.718,.07,3.1),'NGC3109':(150.78,-26.16,.15,1.3),'NGC4244':(184.373,37.807,.14,4.3)}
class S_: pass
def glist(n,ra,de,h):
    u=f'https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/mean.csv?ra={ra}&dec={de}&radius={h*1.42:.4f}&rMeanPSFMag.lt=21.7&rMeanPSFMag.gt=5&nr.gte=2&pagesize=50000&columns=[objID,raMean,decMean,nr,ni,gMeanPSFMag,rMeanPSFMag,iMeanPSFMag,rMeanKronMag]'
    d=pd.read_csv(io.BytesIO(get(u,f'g_{n}.csv',check=lambda b:b[:5]==b'objID',timeout=180))).drop_duplicates('objID')
    c=math.cos(math.radians(de)); return d[(abs(d.raMean-ra)*c<h)&(abs(d.decMean-de)<h)].reset_index(drop=True)
def tgt(ra,de,h):
    N=int(h*7200); w=WCS(naxis=2); w.wcs.ctype=['RA---TAN','DEC--TAN']; w.wcs.crval=[ra,de]; w.wcs.crpix=[(N+1)/2]*2; w.wcs.cdelt=[-1/3600,1/3600]; return w,N
def regrid(im,w0,w,N,order=1):
    yy,xx=np.mgrid[0:N,0:N]; s=20; g=np.arange(0,N+s,s); gx,gy=np.meshgrid(g,g)   # exact on a coarse mesh, linear between
    r,d=w.all_pix2world(gx.ravel(),gy.ravel(),0); a,b=w0.all_world2pix(r,d,0); a=a.reshape(gx.shape); b=b.reshape(gx.shape)
    X=map_coordinates(a,[yy/s,xx/s],order=1); Y=map_coordinates(b,[yy/s,xx/s],order=1)
    bad=~np.isfinite(im); z=np.where(bad,0,im).astype(np.float32); o=map_coordinates(z,[Y,X],order=order,cval=np.nan)
    if bad.any(): o[map_coordinates(bad.astype(np.float32),[Y,X],order=1,cval=1)>.2]=np.nan
    return o.astype(np.float32)
def zsearch(n,ra,de,wh,tag,off):
    out=[]
    for i,(a,b) in enumerate(off):
        cols='filefracday,field,ccdid,qid,filtercode,imgtypecode,seeing,maglimit,obsdate,infobits,ra1,dec1,ra2,dec2,ra3,dec3,ra4,dec4'
        x=get(f'https://irsa.ipac.caltech.edu/ibe/search/ztf/products/sci?POS={ra+a:.5f},{de+b:.5f}&SIZE={SZ}&WHERE={quote(wh)}&ct=csv&COLUMNS={cols}',f'gzs_{n}_{tag}_{i}.csv',check=lambda b:b'filefracday' in b[:400],timeout=120)
        if x: out.append(pd.read_csv(io.BytesIO(x),dtype={'filefracday':str}))
    d=pd.concat(out).drop_duplicates(['filefracday','field','ccdid','qid']); d=d[d.infobits<33554432]; d['score']=d.maglimit-.8*d.seeing
    return d.sort_values('score',ascending=False).reset_index(drop=True)
def cutfull(u,name,ra,de,h):
    b=get(u+f'?center={ra},{de}&size={2*h+.004:.4f}deg&gzip=false',name,check=isfits,timeout=180)
    if b is None: return None
    try: x=[k for k in fits.open(io.BytesIO(b)) if k.data is not None][0]
    except Exception: return None
    return np.array(x.data,np.float32),x.header
def stack(L):
    A=np.stack(L); 
    with warnings.catch_warnings():
        warnings.simplefilter('ignore'); m=np.nanmedian(A,0); s=1.4826*np.nanmedian(abs(A-m),0)+1e-6
        A=np.where(abs(A-m)>4*s,np.nan,A) if len(A)>=5 else A
        return np.nanmean(A,0),np.isfinite(A).sum(0)
def bgsub(im,b=64):
    from scipy.ndimage import median_filter
    n=im.shape[0]//b+1; g=np.full((n,n),np.nan)
    for i in range(n):
        for j in range(n):
            c=im[i*b:(i+1)*b,j*b:(j+1)*b]
            if np.isfinite(c).sum()>100: g[i,j]=np.nanpercentile(c,30)
    return im-np.nanmedian(g)
def ps1img(n,ra,de,h,w,N,band='r'):
    M=[]; off=[(0,0)]+[(a*h*.95/math.cos(math.radians(de)),b*h*.95) for a in(-1,1) for b in(-1,1)]; C=[]
    for a,b in off:
        try:
            c=cell((ra+a,de+b),band)
            if c not in C: C.append(c)
        except Exception as e: print(n,'cell',repr(e)[:100])
    out=np.full((N,N),np.nan,np.float32)
    for c in C:
        nm=os.path.basename(c)
        if getbig('https://ps1images.stsci.edu'+c,nm) is None: continue
        s=PSC(nm); o=regrid(s.im,s.w,w,N); os.remove(FULL+nm); out=np.where(np.isfinite(out),out,o)
    return out
def fitg(d,im,w,hw=9):
    """fit every listed star with its neighbours and the picture's own star shape; flux in units where 25 mag = 1"""
    F=S_(); F.im=im; ra,de,m=d.raMean.values,d.decMean.values,d.rMeanPSFMag.values; x,y=w.all_world2pix(ra,de,0); ny,nx=im.shape
    ins=(x>12)&(y>12)&(x<nx-13)&(y<ny-13); T=cKDTree(np.c_[x,y])
    iso=[i for i in np.where(ins&(m>15.3)&(m<19))[0] if not any(k!=i and m[k]<m[i]+2.5 for k in T.query_ball_point([x[i],y[i]],9))][:120]
    g=np.arange(-hw,hw+.01,.5); GY,GX=np.meshgrid(g,g,indexing='ij'); rr=np.hypot(GX,GY); st=[]
    for i in iso:
        x0,y0=int(x[i])-11,int(y[i])-11; c=im[max(y0,0):y0+24,max(x0,0):x0+24]
        if c.shape!=(24,24) or not np.isfinite(c).all(): continue
        p=map_coordinates(c,[GY+y[i]-y0,GX+x[i]-x0],order=3); p=p-np.median(p[rr>7]); f=p[rr<3].sum()
        if f>0: st.append(p/f)
    if len(st)<4: return None
    P=np.nanmedian(st,0); P[rr>8.5]=0; fl=np.full(len(d),np.nan); er=fl.copy(); k=7
    for i in np.where(ins&(m>14))[0]:
        x0,y0=int(round(x[i])),int(round(y[i])); yy,xx=np.mgrid[y0-k:y0+k+1,x0-k:x0+k+1]; c=im[yy,xx].astype(float)
        nb=[i]+[j for j in T.query_ball_point([x[i],y[i]],12) if j!=i and np.hypot(x[j]-x[i],y[j]-y[i])>1.3]
        A=np.array([map_coordinates(P,[(yy-y[j]+hw)*2,(xx-x[j]+hw)*2],order=1).ravel() for j in nb]+[np.ones(c.size),(xx-x[i]).ravel(),(yy-y[i]).ravel()]).T
        wt=(np.hypot(xx-x[i],yy-y[i]).ravel()<6)&np.isfinite(c.ravel())
        if wt.sum()<95: continue
        a=A[wt]; z=c.ravel()[wt]; q,*_=np.linalg.lstsq(a,z,rcond=None); s2=((z-a@q)**2).sum()/max(len(z)-len(q),1)
        fl[i]=q[0]; er[i]=math.sqrt(s2*np.linalg.pinv(a.T@a)[0,0])
    good=ins&(m>15.5)&(m<19.3)&(fl>0); zp=np.median(m[good]+2.5*np.log10(fl[good])); s=10**(-.4*(zp-25))
    return fl*s,er*s,zp
def galaxy(n,nnew=8):
    t=time.time(); ra,de,h,D=GALS[n]; w,N=tgt(ra,de,h); d=glist(n,ra,de,h); c=math.cos(math.radians(de)); off=[(0,0)]; global SZ; SZ=round(2*h*.9,3)
    Z=zsearch(n,ra,de,'obsjd>2460850 AND fid=2 AND seeing<2.6 AND maglimit>19.8','new',off); Z=Z[Z.groupby(['field','ccdid','qid']).cumcount()<nnew]
    # keep the best nnew photos of every quadrant that covers much of the box
    grid_=np.array([(ra+a*h*.85/c,de+b*h*.85) for a in np.linspace(-1,1,7) for b in np.linspace(-1,1,7)]); 
    q=Z.groupby(['field','ccdid','qid']).first().reset_index(); q['cov']=[inside(xy(grid_[:,0],grid_[:,1],ra,de),r,ra,de).mean() for _,r in q.iterrows()]; q['n']=Z.groupby(['field','ccdid','qid']).size().values
    q=q.sort_values('cov',ascending=False); q=q[q['cov']>.12]; q=q.head(2) if (q['cov']>.95).sum()>=2 else q.head(5); Z=Z.merge(q[['field','ccdid','qid']],on=['field','ccdid','qid'])
    def one(r):
        x=cutfull(base(r)+'sciimg.fits',f'gc_{n}_{r.filefracday}_{r.field}_{r.ccdid}_{r.qid}.fits',ra,de,h)
        if x is None: return None
        im,hd=x; o=regrid(im,WCS(hd),w,N); o-=np.nanmedian(o); return (r.obsdate,o*10**(-.4*(hd.get('MAGZP',26)-25)))
    def ref(r):
        f=f'{int(r.field):06d}'; x=cutfull(f'https://irsa.ipac.caltech.edu/ibe/data/ztf/products/ref/{f[:3]}/field{f}/zr/ccd{int(r.ccdid):02d}/q{int(r.qid)}/ztf_{f}_zr_c{int(r.ccdid):02d}_q{int(r.qid)}_refimg.fits',f'gr_{n}_{f}_{r.ccdid}_{r.qid}.fits',ra,de,h)
        if x is None: return None
        im,hd=x; o=regrid(im,WCS(hd),w,N); o-=np.nanmedian(o); return o*10**(-.4*(hd.get('MAGZP',26)-25))
    with ThreadPoolExecutor(2) as ex: A=[x for x in ex.map(one,[r for _,r in Z.iterrows()]) if x]; B=[x for x in ex.map(ref,[r for _,r in q.iterrows()]) if x is not None]
    A.sort(key=lambda x:x[0]); im={'ps':ps1img(n,ra,de,h,w,N)}
    im['new'],nn=stack([a[1] for a in A]); im['newA'],_=stack([a[1] for a in A[::2]]); im['newB'],_=stack([a[1] for a in A[1::2]])
    if B: im['ref'],_=stack(B)
    for k,v in im.items():
        f=fitg(d,v,w)
        if f is None: print(n,k,'no star shape'); d[k]=np.nan; d[k+'_e']=np.nan; continue
        d[k],d[k+'_e']=f[0],f[1]
    x,y=w.all_world2pix(d.raMean.values,d.decMean.values,0); d['nphot']=nn[np.clip(y.round().astype(int),0,N-1),np.clip(x.round().astype(int),0,N-1)]
    d['galaxy']=n; dt=[a[0][:10] for a in A]
    np.savez_compressed(CACHE+f'/G_{n}.npz',**{k:v.astype(np.float32) for k,v in im.items()}); d.to_pickle(CACHE+f'/G_{n}.pkl')
    for f in glob.glob(CACHE+f'/gc_{n}_*'): os.remove(f)
    g=np.isfinite(d.ps)&np.isfinite(d.new); L=(25-2.5*np.log10(d.ps.clip(1e-3))); lim=(L[g&(d.ps>0)&(d.new/d.new_e>5)]).quantile(.95) if g.any() else np.nan
    print(f'{n}: stars {len(d)}, measured {g.sum()}, new photos {len(A)} ({dt[0] if dt else None}..{dt[-1] if dt else None}), quadrants {len(q)}, refs {len(B)}, 95% of 5-sigma stars brighter than r {lim:.2f}, {time.time()-t:.0f}s',flush=True)

import pickle

def load(n):
    d=pd.read_pickle(CACHE+f'/G_{n}.pkl'); m=lambda f:25-2.5*np.log10(np.clip(f,1e-3,None))
    d['r_ps']=m(d.ps); 
    if 'ref' not in d: d['ref']=np.nan; d['ref_e']=np.nan
    d['r_ref']=m(d.ref); d['r_new']=m(d.new)
    for a in ('ps','ref'): d['f_'+a]=d.new/d[a]; d['s_'+a]=(d[a]-d.new)/np.sqrt(d[a+'_e']**2+d.new_e**2+(.06*d[a])**2)
    d['ab']=np.maximum(d.newA,d.newB)
    return d
def cand(d,thr=.5,sig=5,lim=21.6):
    a=(d.nr>=5)&(d.r_ps<lim)&(d.f_ps<thr)&(d.s_ps>sig)&(d.ab/d.ps<thr+.1)
    b=(d.r_ref<lim)&(d.f_ref<thr)&(d.s_ref>sig)&(d.ab/d.ref<thr+.1)
    return d[(a|b)&(d.rMeanPSFMag>14)].assign(both=lambda x:a[x.index]&b[x.index])
CO=['galaxy','objID','raMean','decMean','nr','rMeanPSFMag','iMeanPSFMag','gMeanPSFMag','r_ps','r_ref','r_new','s_ps','s_ref','nphot']
