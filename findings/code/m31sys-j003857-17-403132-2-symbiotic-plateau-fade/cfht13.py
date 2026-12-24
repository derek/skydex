"""Aperture photometry of one star on any set of image cut-outs, tied to LGGS stars in the same picture."""
import os,sys,warnings; warnings.filterwarnings('ignore')
import numpy as np,pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from scipy.spatial import cKDTree
W='./work/'
RA,DE=9.738250,40.525583
def comps(rad=.09,ra=RA,de=DE):
    L=pd.read_pickle(W+'.cache/vanish13/lggs.pkl'); L=L[(abs(L['_RAJ2000']-ra)*np.cos(np.radians(de))<rad)&(abs(L['_DEJ2000']-de)<rad)].copy()
    for c in ['Vmag','B-V','U-B','V-R','R-I']: L[c]=pd.to_numeric(L[c],errors='coerce')
    L['V']=L.Vmag; L['B']=L.V+L['B-V']; L['U']=L.B+L['U-B']; L['R']=L.V-L['V-R']; L['I']=L.R-L['R-I']; return L
def ap(a,x,y,r):
    x0,y0=int(round(x)),int(round(y)); h=int(5*r)+2
    if x0-h<0 or y0-h<0 or x0+h>=a.shape[1] or y0+h>=a.shape[0]: return np.nan,np.nan
    s=a[y0-h:y0+h+1,x0-h:x0+h+1]; yy,xx=np.mgrid[-h:h+1,-h:h+1]; q=np.hypot(xx-(x-x0),yy-(y-y0)); an=s[(q>2.5*r)&(q<4.8*r)]; bg=np.median(an); sd=1.4826*np.median(abs(an-bg)); w=np.clip(r-q+.5,0,1)
    return ((s-bg)*w).sum(), sd*np.sqrt(w.sum())
def vote(im,x,y,m,In,pix,rad=18.):
    """offset between catalogue and picture: brightest peaks against bright catalogue stars, most common shift"""
    from scipy.ndimage import gaussian_filter,maximum_filter
    g=np.where(np.isfinite(im),im,np.nanmedian(im)).astype(float); s=gaussian_filter(g,.35/pix)-gaussian_filter(g[::1],4/pix)
    k=int(1.5/pix)*2+1; sd=1.48*np.median(abs(s-np.median(s))); pk=np.argwhere((s==maximum_filter(s,k))&(s>8*sd)); v=s[pk[:,0],pk[:,1]]; pk=pk[np.argsort(-v)[:700]][:,::-1].astype(float)
    c=np.where((x>-60)&(y>-60)&(x<im.shape[1]+60)&(y<im.shape[0]+60)&(m>16.5)&(m<20.3))[0]
    if len(pk)<8 or len(c)<8: return None
    D=(pk[None]-np.c_[x[c],y[c]][:,None]).reshape(-1,2); D=D[(abs(D)<rad/pix).all(1)]
    T=cKDTree(D); n=np.array([len(q) for q in T.query_ball_point(D,.5/pix)]); b=D[n.argmax()]
    for _ in range(3): b=np.median(D[np.hypot(*(D-b).T)<.5/pix],axis=0)
    # centroid refinement
    q=[]
    for i in c:
        a,e=int(round(x[i]+b[0])),int(round(y[i]+b[1])); h=int(1.2/pix)
        if a-h<0 or e-h<0 or a+h>=im.shape[1] or e+h>=im.shape[0]: continue
        t=g[e-h:e+h+1,a-h:a+h+1]; t=np.clip(t-np.median(t),0,None); t=np.where(t>.35*t.max(),t,0); S=t.sum()
        if S>0: yy,xx=np.mgrid[-h:h+1,-h:h+1]; q.append((a+(t*xx).sum()/S-x[i],e+(t*yy).sum()/S-y[i]))
    return np.median(q,axis=0) if len(q)>4 else b
def phot(im,w,L,band,rap=1.0,lo=16.5,hi=20.8,targets=((RA,DE),)):
    """returns magnitude of each target in the LGGS band, its error, comparison count and scatter"""
    pix=np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3600; r=rap/pix; m=L[band].values; col=L['B-V'].values
    x,y=w.all_world2pix(L['_RAJ2000'].values,L['_DEJ2000'].values,0); In=(x>30)&(y>30)&(x<im.shape[1]-30)&(y<im.shape[0]-30)
    b=np.where(In&(m>16.5)&(m<19.8))[0]; h=max(3,int(2.2/pix)); off=[]
    for i in b:
        a,c=int(round(x[i])),int(round(y[i])); q=im[c-h:c+h+1,a-h:a+h+1]; q=np.clip(q-np.median(q),0,None); q=np.where(q>q.max()*.3,q,0); s=q.sum()
        if s>0: yy,xx=np.mgrid[-h:h+1,-h:h+1]; off.append((a+(q*xx).sum()/s-x[i],c+(q*yy).sum()/s-y[i]))
    V=vote(im,x,y,m,In,pix)
    if V is None: return None
    dx,dy=V; X,Y=x+dx,y+dy; T=cKDTree(np.c_[X,Y])
    use=[i for i in np.where(In&(m>lo)&(m<hi)&np.isfinite(col))[0] if all(j==i or not(m[j]<m[i]+2) for j in T.query_ball_point((X[i],Y[i]),3.0/pix))]
    f=np.array([ap(im,X[i],Y[i],r)[0] for i in use]); u=np.array(use); g=f>0; u,f=u[g],f[g]
    if len(u)<8: return None
    z=m[u]+2.5*np.log10(f); c=col[u]-.8; ok=np.ones(len(u),bool)
    for _ in range(6):
        P=np.polyfit(c[ok],z[ok],1) if ok.sum()>12 else [0,np.median(z[ok])]; e=z-np.polyval(P,c); s=1.4826*np.median(abs(e[ok]-np.median(e[ok]))); ok=abs(e)<3*max(s,.02)
    out=[]
    for ra,de in targets:
        a,c=w.all_world2pix(ra,de,0); F,E=ap(im,a+dx,c+dy,r); out.append((F,E,P,s,int(ok.sum())))
    return out,(dx*pix,dy*pix),P,s,int(ok.sum())
def mag(F,E,P,bv): 
    z=np.polyval(P,bv-.8); return (z-2.5*np.log10(F) if F>0 else np.nan), 1.0857*E/F if F>0 else np.nan, z-2.5*np.log10(3*E)
