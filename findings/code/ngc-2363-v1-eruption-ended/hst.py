
import numpy as np,pandas as pd,requests,os,time,warnings,sys,pickle
from astropy.io import fits; from astropy.wcs import WCS
from concurrent.futures import ThreadPoolExecutor
from scipy.ndimage import maximum_filter,median_filter,zoom,gaussian_filter,map_coordinates,uniform_filter
from scipy.spatial import cKDTree
warnings.filterwarnings('ignore')
U='https://mast.stsci.edu/api/v0.1/Download/file'; IM='.cache/im/'; os.makedirs(IM,exist_ok=True)
def rb(o,a,b,suf):
    for k in range(6):
        try:
            r=requests.get(U,params={'uri':f'mast:HST/product/{o}_{suf}.fits'},headers={'Range':f'bytes={a}-{b}'},timeout=200)
            if r.status_code in (200,206): return r.content
            if r.status_code==404: return None
        except Exception: pass
        time.sleep(3)
    return None
def heads(o,suf,nx=2):
    pos=0; out=[]
    for ext in range(nx):
        buf=rb(o,pos,pos+2880*80-1,suf); e=0
        if buf is None: return None
        while True:
            blk=buf[e:e+2880]; e+=2880
            if b'END'+b' '*77 in blk or not blk: break
        hd=fits.Header.fromstring(buf[:e].decode('latin1')); n=1
        for i in range(hd['NAXIS']): n*=hd[f'NAXIS{i+1}']
        sz=n*abs(hd['BITPIX'])//8 if hd['NAXIS'] else 0; out.append((hd,pos+e,sz)); pos+=e+(sz+2879)//2880*2880
    return out
KEEP=['CRPIX1','CRPIX2','CRVAL1','CRVAL2','CD1_1','CD1_2','CD2_1','CD2_2','CTYPE1','CTYPE2']
def getim(o):
    """science layer of a Hubble picture in microjansky per pixel"""
    p=IM+o+'.npy'; q=IM+o+'.pkl'
    if not os.path.exists(q):
        H=None
        for suf in (['drz'] if 'wfpc2' in o else ['drc','drz']):
            H=heads(o,suf)
            if H: break
        if not H: return None
        h0,h=H[0][0],H[1][0]; a,s=H[1][1],H[1][2]; L=np.linspace(a,a+s,5).astype(int)
        with ThreadPoolExecutor(4) as ex: B=list(ex.map(lambda i:rb(o,L[i],L[i+1]-1,suf),range(4)))
        if any(b is None for b in B): return None
        im=np.frombuffer(b''.join(B),'>f4').astype(np.float32).reshape(h['NAXIS2'],h['NAXIS1'])
        pf=h.get('PHOTFLAM') or h0.get('PHOTFLAM'); pp=h.get('PHOTPLAM') or h0.get('PHOTPLAM'); te=h0.get('EXPTIME') or h.get('EXPTIME') or 1
        f=pf*pp**2/2.99792458e18*1e29
        im=np.nan_to_num(im*f); np.save(p+'.t.npy',im); os.replace(p+'.t.npy',p)
        pickle.dump(({k:h[k] for k in KEEP if k in h},te,h0.get('DATE-OBS')),open(q,'wb'))
    hd,te,do=pickle.load(open(q,'rb')); w=WCS(fits.Header(hd)); return np.load(p),w,float(np.sqrt(abs(np.linalg.det(w.wcs.cd)))*3600)
def bkgsub(im,pix,box=1.0):
    n=max(int(round(box/pix/3)),1); s=im[:im.shape[0]//n*n,:im.shape[1]//n*n]; b=np.median(s.reshape(s.shape[0]//n,n,s.shape[1]//n,n).transpose(0,2,1,3).reshape(s.shape[0]//n,s.shape[1]//n,-1),-1)
    b=median_filter(b,3); yy,xx=np.arange(im.shape[0]),np.arange(im.shape[1])
    from scipy.ndimage import map_coordinates as mc
    g=np.meshgrid((yy-(n-1)/2)/n,(xx-(n-1)/2)/n,indexing='ij'); return im-mc(b,g,order=1,mode='nearest').astype(np.float32)
def peaks(im,pix,fmin):
    """local maxima of the smoothed, background-subtracted picture"""
    s=gaussian_filter(im,0.035/pix*1.0); s=s-gaussian_filter(im,0.12/pix); ok=(s==maximum_filter(s,size=2*int(round(.08/pix))+1))&(im!=0)&np.isfinite(im)
    y,x=np.where(ok&(s>fmin)); return x,y,s[y,x]
def cen(im,x,y,h=2):
    dy,dx=np.mgrid[-h:h+1,-h:h+1]; xi,yi=np.round(x).astype(int),np.round(y).astype(int); k=(xi>h)&(yi>h)&(xi<im.shape[1]-h-1)&(yi<im.shape[0]-h-1)
    X,Y=x.astype(float).copy(),y.astype(float).copy()
    S=im[yi[k][:,None,None]+dy,xi[k][:,None,None]+dx]; S=np.clip(S-S.min((1,2))[:,None,None],0,None); t=S.sum((1,2))+1e-30
    X[k]=xi[k]+(S*dx).sum((1,2))/t; Y[k]=yi[k]+(S*dy).sum((1,2))/t; return X,Y
def phot(im,x,y,pix,r=.12,r1=.25,r2=.55):
    """aperture light, local background, noise, share of bad pixels"""
    R=int(np.ceil(r2/pix))+1; dy,dx=np.mgrid[-R:R+1,-R:R+1]; n=len(x); F=np.full(n,np.nan); E=F.copy(); B=np.ones(n); C=F.copy(); xi,yi=np.round(x).astype(int),np.round(y).astype(int)
    k=np.where((xi>R)&(yi>R)&(xi<im.shape[1]-R-1)&(yi<im.shape[0]-R-1))[0]
    for c in np.array_split(k,max(1,len(k)//4000+1)):
        if not len(c): continue
        S=im[yi[c][:,None,None]+dy,xi[c][:,None,None]+dx].astype(float); d=np.hypot(dx-(x[c]-xi[c])[:,None,None],dy-(y[c]-yi[c])[:,None,None])
        w=np.clip(r/pix-d+.5,0,1); an=(d>r1/pix)&(d<r2/pix); A=np.where(an,S,np.nan).reshape(len(c),-1); b=np.nanmedian(A,1); sd=1.4826*np.nanmedian(abs(A-b[:,None]),1)
        F[c]=((S-b[:,None,None])*w).sum((1,2)); na=w.sum((1,2)); E[c]=sd*np.sqrt(na)*1.4; w5=np.clip(.05/pix-d+.5,0,1); C[c]=((S-b[:,None,None])*w5).sum((1,2))/F[c]
        z=(S==0)|~np.isfinite(S); B[c]=(z&(d<.3/pix)).sum((1,2))/(d<.3/pix).sum((1,2))
    return F,E,B,C
def stamp(im,w,ra,de,sh=(0,0),fov=3.,n=61):
    s=(np.arange(n)+.5)/n*fov-fov/2; X,Y=np.meshgrid(-s,s); x,y=w.all_world2pix(ra+(X+sh[0])/3600/np.cos(np.radians(de)),de+(Y+sh[1])/3600,0); return map_coordinates(im,[y,x],order=1,cval=np.nan).astype(np.float32)

def shape(im,x,y,pix):
    """largest light in the 8 directions at 0.15 arcsec, and at 0.08, over the centre (background taken off)"""
    th=np.arange(16)*np.pi/8; g=lambda r:map_coordinates(im,[y[:,None]+r/pix*np.sin(th),x[:,None]+r/pix*np.cos(th)],order=1,cval=np.nan)
    c=map_coordinates(im,[y,x],order=1); b=np.nanmedian(g(.32),1); p=c-b; q=g(.15)-b[:,None]; q=(q+np.roll(q,8,1))/2; q8=g(.08)-b[:,None]
    return np.nanmax(q,1)/p, np.nanmedian(q8,1)/p
