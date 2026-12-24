
import numpy as np,pandas as pd,math,os,glob
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates,gaussian_filter
from scipy.spatial import cKDTree
import warnings; warnings.filterwarnings('ignore')
CACHE='.cache/vanish12'
D=pd.read_pickle(CACHE+'/m33st.pkl'); k0=int(D.rr.idxmin()); P_=D[['X','Y']].values; T=cKDTree(P_)
def vote(im,X,Y,m,pix,rng=75.):
    # find where the known star pattern sits on a photo whose sky coordinates are wrong
    from scipy.ndimage import maximum_filter
    s=gaussian_filter(im,.35/pix); s=s-gaussian_filter(im,3/pix); ny,nx=im.shape; pk=(s==maximum_filter(s,int(2/pix)|1)); j,i=np.where(pk); v=s[j,i]; o=np.argsort(-v)[:120]; px,py=i[o],j[o]
    c=np.where((np.hypot(X,Y)*pix<120))[0]; c=c[np.argsort(m[c])][:160]; dx=(px[:,None]-X[c][None]).ravel(); dy=(py[:,None]-Y[c][None]).ravel(); b=.8/pix; R=max(nx,ny)
    ok=(abs(dx-nx/2)<rng/pix)&(abs(dy-ny/2)<rng/pix); T2=cKDTree(np.c_[dx[ok],dy[ok]]); n=np.array([len(q) for q in T2.query_ball_point(T2.data,b)]); k=n.argmax(); q=T2.query_ball_point(T2.data[k],b); far=np.hypot(*(T2.data-T2.data[k]).T)>4*b
    vote.last=(int(n[k]),int(n[far].max()))
    if n[k]<1.6*n[far].max(): return None,None
    d=np.median(T2.data[q],0); return X+d[0],Y+d[1]
def phot(p,flt,D=D,rfit=5.,ncmp=60,stamp=False,lo=14.5,hi=18.3,center=False,mg0=14,minn=5):
    h=fits.open(p)[0]; im=np.array(h.data,float); w=WCS(h.header); pix=math.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3600; ny,nx=im.shape
    m=D['gMeanPSFMag' if flt[0] in 'gB' else 'rMeanPSFMag'].values; ref=D.rMeanPSFMag.values
    x,y=w.all_world2pix(D.raMean.values,D.decMean.values,0); mg=mg0/pix
    if center:
        x,y=vote(im,x-x[k0],y-y[k0],m,pix)
        if x is None: return None
    ins=(x>mg)&(y>mg)&(x<nx-mg)&(y<ny-mg)
    if not ins[k0]: return None
    iso=[i for i in np.where(ins&(m>lo)&(m<hi))[0] if not any(k!=i and m[k]<m[i]+2.5 for k in T.query_ball_point(P_[i],8))]
    sm=gaussian_filter(im,1.2); 
    for it in range(2):
        dx=[];dy=[]; R=int((6 if it==0 else 2.5)/pix)+1
        for i in sorted(iso,key=lambda i:m[i])[:40]:
            xi,yi=int(round(x[i])),int(round(y[i]))
            if not(R<xi<nx-R-1 and R<yi<ny-R-1): continue
            s=sm[yi-R:yi+R+1,xi-R:xi+R+1]; s=s-np.median(s); 
            if s.max()<=0: continue
            q=np.unravel_index(s.argmax(),s.shape); a,b_=q
            if not(0<a<2*R and 0<b_<2*R): continue
            z=np.clip(s[a-1:a+2,b_-1:b_+2],0,None); yy,xx=np.mgrid[-1:2,-1:2]; dx.append(b_-R+xi-x[i]+(z*xx).sum()/z.sum()); dy.append(a-R+yi-y[i]+(z*yy).sum()/z.sum())
        if len(dx)<minn: return None
        x=x+np.median(dx); y=y+np.median(dy)
    # sampled star shape in arcsec, pixel axes
    st=.25; hw=10.; g=np.arange(-hw,hw+.01,st); GY,GX=np.meshgrid(g,g,indexing='ij'); rr=np.hypot(GX,GY); S=[]
    for i in iso:
        c=map_coordinates(im,[GY/pix+y[i],GX/pix+x[i]],order=1,mode='nearest'); c=c-np.median(c[rr>8]); f=c[rr<4].sum()
        if f>0: S.append(c/f)
    if len(S)<minn: return None
    P=np.nanmedian(S,0); P[rr>9]=0; P/=P[rr<4].sum(); hm=np.sqrt((P>P.max()/2).sum()*st*st/math.pi)*2
    def one(i):
        k=int(rfit/pix)+1; x0,y0=int(round(x[i])),int(round(y[i])); yy,xx=np.mgrid[y0-k:y0+k+1,x0-k:x0+k+1]; ii=im[yy,xx]; wt=np.hypot(xx-x[i],yy-y[i])*pix<rfit; z=ii[wt]
        nb=[i]
        for j in sorted(T.query_ball_point(P_[i],rfit+3),key=lambda j:m[j]):
            if j!=i and all(np.hypot(*(P_[j]-P_[q]))>max(1.2,.55*hm) for q in nb): nb.append(j)
        A=np.array([map_coordinates(P,[((yy[wt]-y[j])*pix+hw)/st,((xx[wt]-x[j])*pix+hw)/st],order=1,cval=0) for j in nb]+[np.ones(len(z))]).T
        if len(z)<len(nb)+6: return np.nan,np.nan
        c,*_=np.linalg.lstsq(A,z,rcond=None); s2=((z-A@c)**2).sum()/max(len(z)-len(c),1); return c[0],math.sqrt(s2*np.linalg.pinv(A.T@A)[0,0])
    br=[(m[i],)+one(i) for i in iso]; z=np.array([a+2.5*np.log10(f) for a,f,e in br if f>0]); 
    if len(z)<minn: return None
    zp=np.median(z); f,e=one(k0); s=10**(-.4*(zp-25))
    cm=[i for i in np.where(ins&(abs(m-m[k0])<.45)&(D.rr<170))[0] if i!=k0 and not any(k!=i and m[k]<m[i]+1 for k in T.query_ball_point(P_[i],2.2))][:ncmp]
    if stamp:
        n=240; q=(np.arange(n)+.5)/n*60-30; XX,YY=np.meshgrid(-q,q)
        cx=D.raMean.values; tx=[]
        # pixel place of any sky offset: linear map from the fitted star places
        B=np.c_[D.X.values[ins],D.Y.values[ins],np.ones(ins.sum())]; ax,_,_,_=np.linalg.lstsq(B,x[ins],rcond=None); ay,_,_,_=np.linalg.lstsq(B,y[ins],rcond=None)
        px=ax[0]*XX+ax[1]*YY+ax[2]; py=ay[0]*XX+ay[1]*YY+ay[2]; im2=map_coordinates(im,[py,px],order=1,cval=np.nan)*s/pix**2
        return im2-np.nanmedian(im2),hm
    CF=np.array([one(i)[0]*s/10**(-.4*(m[i]-25)) for i in cm]); CF=CF[np.isfinite(CF)]
    return dict(flux=f*s,err=e*s,fwhm=hm,pix=pix,nzp=len(z),zps=1.4826*np.median(abs(z-zp)),ncmp=len(CF),cmed=np.median(CF),cmad=1.4826*np.median(abs(CF-np.median(CF))))
def job(a):
    bn,flt=a
    p=CACHE+'/lco/'+bn+'.fits'
    if not os.path.exists(p): return None
    try: r=phot(p,flt)
    except Exception as e: return dict(basename=bn,why=repr(e)[:80])
    return None if r is None else dict(basename=bn,flt=flt,**r)

def stampjob(a):
    try: return phot(CACHE+'/lco/'+a[0]+'.fits',a[1],stamp=True)
    except Exception as e: return None
