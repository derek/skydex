"""Las Cumbres photos of one galaxy: forced photometry of chosen stars, each photo scaled to DECam (DR10) magnitudes."""
import sys,os,io,time,math,warnings; warnings.filterwarnings('ignore')
import numpy as np,pandas as pd,requests
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits; from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
from scipy.spatial import cKDTree
L='.cache/lco/'; os.makedirs(L,exist_ok=True)
BF={'rp':'r','gp':'g','ip':'i','V':'V','B':'B','R':'R'}
def listing(n,ra,de):
    p=L+f'list_{n}.pkl'
    if os.path.exists(p) and time.time()-os.path.getmtime(p)<86400: return pd.read_pickle(p)
    o=[];off=0
    while True:
        r=requests.get('https://archive-api.lco.global/frames/',params=dict(covers=f'POINT({ra} {de})',reduction_level=91,public='true',limit=100,offset=off),timeout=60).json()['results']; o+=r; off+=100
        if len(r)<100: break
    d=pd.DataFrame([dict(id=x['id'],base=x['basename'],date=x['observation_date'],exp=float(x['exposure_time'] or 0),tel=x['telescope_id'][:3],site=x['site_id'],flt=x['primary_optical_element'],url=x['url']) for x in o]); d.to_pickle(p); return d
def fetch(r):
    p=L+r.base+'.fz'
    if os.path.exists(p): return p
    for k in range(3):
        try:
            b=requests.get(r.url,timeout=120).content; fits.open(io.BytesIO(b)); open(p+'.t','wb').write(b); os.replace(p+'.t',p); return p
        except Exception as e: err=repr(e)[:100]; time.sleep(2)
    print('fail',r.base,err,flush=True)
ISO=19.0
def psfphot(im,w,cat,T,mag,rfit=1.25):
    """cat: every star in the DR10 list (ra, dec, r-like mag for this band); T: rows to measure. star shape from the photo itself; neighbours fitted with it"""
    ny,nx=im.shape; x,y=w.all_world2pix(cat.ra.values,cat.dec.values,0); m=cat[mag].values; ins=(x>25)&(y>25)&(x<nx-26)&(y<ny-26)&np.isfinite(m)
    px=np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3600; tr=cKDTree(np.c_[x,y]); sky=np.nanmedian(im);
    iso=[i for i in np.where(ins&(m>15)&(m<ISO))[0] if not any(j!=i and m[j]<m[i]+2.5 for j in tr.query_ball_point([x[i],y[i]],7/px))]
    iso=sorted(iso,key=lambda i:m[i])[:150]
    if len(iso)<6: return None
    # pointing correction from star centres
    dx=[];h=max(4,int(3/px))
    for i in iso:
        a,b=int(round(x[i])),int(round(y[i])); c=im[b-h:b+h+1,a-h:a+h+1]
        if not np.isfinite(c).all() or c.max()>5e4: continue
        c=np.clip(c-np.median(c),0,None); c[c<.15*c.max()]=0; yy,xx=np.mgrid[-h:h+1,-h:h+1]; dx.append((a+(c*xx).sum()/c.sum()-x[i],b+(c*yy).sum()/c.sum()-y[i],i))
    if len(dx)<6: return None
    q=np.array(dx); s=np.median(q[:,:2],0); x=x+s[0]; y=y+s[1]
    # star shape on a half-pixel grid
    hw=int(math.ceil(6/px)); g=np.arange(-hw,hw+.01,.5); GY,GX=np.meshgrid(g,g,indexing='ij'); rr=np.hypot(GX,GY)*px; st=[]; k=hw+2
    for i in q[:,2].astype(int):
        a,b=int(x[i]),int(y[i]);
        if a-k<0 or b-k<0 or a+k+2>nx or b+k+2>ny: continue
        c=im[b-k:b+k+2,a-k:a+k+2]
        if not np.isfinite(c).all() or c.max()>5e4: continue
        p=map_coordinates(c,[GY+y[i]-b+k,GX+x[i]-a+k],order=3); p=p-np.median(p[rr>5]); f=p[rr<2.5].sum()
        if f>0: st.append(p/f)
    if len(st)<5: return None
    P=np.nanmedian(st,0); P[rr>5.8]=0; pk=P.max(); fwhm=2*np.sqrt((P>pk/2).sum()*.25/np.pi)*px
    def fit(i):
        R=max(rfit*fwhm,2.2)/px; kk=int(R)+2; a,b=int(round(x[i])),int(round(y[i]));
        if a-kk<0 or b-kk<0 or a+kk>=nx or b+kk>=ny: return np.nan,np.nan
        yy,xx=np.mgrid[b-kk:b+kk+1,a-kk:a+kk+1]; c=im[yy,xx].astype(float); nb=[i]+[j for j in tr.query_ball_point([x[i]-s[0],y[i]-s[1]],R+fwhm*1.2/px) if j!=i and np.hypot(x[j]-x[i],y[j]-y[i])*px>.45*fwhm and m[j]<23]
        W=(np.hypot(xx-x[i],yy-y[i])<=R)&np.isfinite(c)
        if W.sum()<.9*np.pi*R*R: return np.nan,np.nan
        A=np.array([map_coordinates(P,[(yy-y[j]+hw)*2,(xx-x[j]+hw)*2],order=1).ravel() for j in nb]+[np.ones(c.size)]).T[W.ravel()]; z=c[W]
        if len(z)<=len(nb)+3: return np.nan,np.nan
        # ring sky as an extra constraint on the background
        q_,*_=np.linalg.lstsq(A,z,rcond=None); s2=max(((z-A@q_)**2).sum()/(len(z)-A.shape[1]),0); return q_[0],math.sqrt(s2*np.linalg.pinv(A.T@A)[0,0])
    cal=[i for i in np.where(ins&(m>16.5)&(m<20.5))[0] if not any(j!=i and m[j]<m[i]+2 for j in tr.query_ball_point([x[i]-s[0],y[i]-s[1]],5/px))][:200]
    F=np.array([fit(i) for i in cal]); ok=(F[:,0]>0)&(F[:,0]/F[:,1]>8);
    if ok.sum()<6: return None
    zp=m[cal][ok]+2.5*np.log10(F[ok,0]); col=cat.gr.values[cal][ok]; Z=np.median(zp); g2=abs(zp-Z)<.4; cf=np.polyfit(np.clip(col[g2],-.5,2),zp[g2],1) if g2.sum()>12 else [0,Z]; res=zp-np.polyval(cf,np.clip(col,-.5,2)); sc=1.4826*np.median(abs(res-np.median(res)))
    out=[]
    for t in T.itertuples():
        i=t.row
        if not ins[i]: continue
        f,e=fit(i); z=np.polyval(cf,min(max(t.gr,-.5),2)); u=10**(-.4*(z-22.5)); out.append((t.name,f*u,e*u))
    return out,dict(n=int(ok.sum()),scat=float(sc),fwhm=float(fwhm),dx=float(s[0]*px),dy=float(s[1]*px),slope=float(cf[0]))
