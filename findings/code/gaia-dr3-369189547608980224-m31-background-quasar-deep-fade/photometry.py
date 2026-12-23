"""Fixed-place brightness of one source and its neighbours on ZTF cut-outs (tphot), and the Las Cumbres stacking steps.
The first part runs with search.py saved as v10lib.py. The second part is the code as run in the session (NA = Pan-STARRS neighbours, S2 = frame list)."""
exec(open('v10lib.py').read())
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
CB={'g':'gMeanPSFMag','r':'rMeanPSFMag','i':'iMeanPSFMag'}
def pth(tag,r): return CACHE+f'/m_{tag}_{r.filefracday}_{r.filtercode}_{int(r.field)}_{int(r.ccdid)}_{int(r.qid)}.fits'
def lc1(a):
    tag,r,d,k0=a; p=pth(tag,r)
    if not os.path.exists(p): return None
    try: q=tphot(d,open(p,'rb').read(),CB[r.b],k0)
    except Exception as e: return None
    return q and dict(b=r.b,date=r.obsdate[:10],yr=r.yr,mjd=r.obsjd-2400000.5,f=q[0],e=q[1],scat=q[2],n=q[3],seeing=r.seeing,lim=r.maglimit,field=r.field,ccdid=r.ccdid,qid=r.qid,frac=r.filefracday)


# --- Las Cumbres frames: position fix with bright stars, zero point, stack by period, same measurement ---
LAS_CUMBRES_STEPS = r"""
PS_=.7; n_=int(2*110/PS_)|1; gw=WCS(naxis=2); gw.wcs.ctype=['RA---TAN','DEC--TAN']; gw.wcs.crval=[RA2,DE2]; gw.wcs.crpix=[n_//2+1]*2; gw.wcs.cdelt=[-PS_/3600,PS_/3600]
YY,XX=np.mgrid[0:n_,0:n_]; GR,GD=gw.all_pix2world(XX,YY,0); NX,NY=gw.all_world2pix(NA.raMean.values,NA.decMean.values,0)
def apf(im,x,y,rad=3.6):
    o=[]
    for a,b in zip(x,y):
        i,j=int(round(a)),int(round(b))
        if i<14 or j<14 or i>n_-15 or j>n_-15: o.append(np.nan); continue
        s=im[j-13:j+14,i-13:i+14]; yy,xx=np.mgrid[j-13:j+14,i-13:i+14]; r=np.hypot(xx-a,yy-b); bg=np.nanmedian(s[(r>8)&(r<13)]); o.append(np.nansum((s-bg)[r<rad]))
    return np.array(o)
def lframe(fn,col):
    h=fits.open(fn)[0]; w=WCS(h.header); x,y=w.all_world2pix(GR,GD,0); im=map_coordinates(np.nan_to_num(h.data.astype(float)),[y,x],order=1,cval=np.nan)
    if np.isfinite(im).mean()<.9: return None
    m=NA[col].values; s=(m>14.8)&(m<17.8)&(NA.d<100); ap=apf(im,NX[s],NY[s]); q=25-2.5*np.log10(np.where(ap>0,ap,np.nan)); z=m[s]-q; k=np.isfinite(z)
    if k.sum()<5: return None
    zp=np.median(z[k]); sc=1.48*np.median(abs(z[k]-zp)); f=10**(-.4*zp); im=(im-np.nanmedian(im))*f; bg=im[np.isfinite(im)]; no=1.48*np.median(abs(bg-np.median(bg)))
    return im,no,sc,h.header.get('L1FWHM'),h.header['DATE-OBS'][:10],k.sum()
S2['fn']=[f'{LCA}/{b}.fits' for b in S2.basename]; H2=S2[[os.path.exists(f) for f in S2.fn]]
FR={}
for _,r in H2.iterrows():
    if r.basename not in FR:
        try: FR[r.basename]=lframe(r.fn,'rMeanPSFMag' if r.primary_optical_element=='rp' else 'gMeanPSFMag')
        except Exception as e: FR[r.basename]=None; print(repr(e)[:100])
print(len(H2),sum(v is not None for v in FR.values())); 
for _,r in H2.head(60).iterrows():
    v=FR[r.basename]; 
    if v: print(r.day,r.primary_optical_element,round(r.exposure_time),'noise %.2f scat %.3f fwhm %s n%d'%(v[1],v[2],v[3],v[5]))
print(prog,collections.Counter(str(w)[:7] for w in aprog.values()))

from scipy.ndimage import maximum_filter
def peaks_(im,ns=8,sg=1.8):
    im=np.nan_to_num(im-np.nanmedian(im)); s=gaussian_filter(im,sg); s=s-gaussian_filter(im,12); no=1.48*np.median(abs(s-np.median(s))); p=(s==maximum_filter(s,7))&(s>ns*no); y,x=np.where(p); o=np.argsort(-s[p]); return np.c_[x,y][o][:80]
CX=np.c_[NX,NY]; bright=(NA.rMeanPSFMag<18.6).values
def offs(fn,mx=60):
    h=fits.open(fn)[0]; w=WCS(h.header); p=peaks_(h.data)
    if len(p)<5: return None
    r,d=w.all_pix2world(p[:,0],p[:,1],0); q=np.c_[gw.all_world2pix(r,d,0)]; q=np.array(gw.all_world2pix(r,d,0)).T; D=(CX[bright][:,None]-q[None]).reshape(-1,2); D=D[np.hypot(*D.T)<mx/PS_]
    t=cKDTree(D); c=np.array([len(a) for a in t.query_ball_point(D,2.0)]); i=c.argmax(); m=np.median(D[t.query_ball_point(D[i],2.0)],0); return m*PS_,c.max(),len(p),bright.sum()
seen=0
for _,r in H2[H2.yr.isin(['2022','2023'])].iterrows():
    print(r.day,r.primary_optical_element,offs(r.fn)); seen+=1
    if seen>7: break
print(offs(H2[(H2.yr=='2024')].iloc[0].fn)); h=fits.open(H2[H2.yr=='2022'].iloc[0].fn)[0]; print(h.data.shape,h.header['CTYPE1'],[k for k in h.header if k.startswith(('A_','PV'))][:4],h.header.get('L1MEAN'),np.nanpercentile(h.data,[5,50,95,99.9]))

def lframe2(fn,col):
    h=fits.open(fn)[0]; o=offs(fn)
    if o is None or o[1]<15: return None
    w=WCS(h.header); dx,dy=o[0]/PS_
    r,d=gw.all_pix2world(XX-dx,YY-dy,0); x,y=w.all_world2pix(r,d,0); im=map_coordinates(np.nan_to_num(h.data.astype(float)),[y,x],order=1,cval=np.nan)
    if np.isfinite(im).mean()<.9: return None
    m=NA[col].values; s=(m>14.8)&(m<18.2)&(NA.d<100); ap=apf(im,NX[s],NY[s]); q=25-2.5*np.log10(np.where(ap>0,ap,np.nan)); z=m[s]-q; k=np.isfinite(z)
    if k.sum()<5: return None
    zp=np.median(z[k]); sc=1.48*np.median(abs(z[k]-zp)); im=(im-np.nanmedian(im))*10**(-.4*zp); b=im[np.isfinite(im)]; return im,1.48*np.median(abs(b-np.median(b))),sc,h.header.get('L1FWHM'),h.header['DATE-OBS'][:10],k.sum()
def build():
    for _,r in S2.iterrows():
        if os.path.exists(r.fn) and r.basename not in FR2:
            try: FR2[r.basename]=lframe2(r.fn,'rMeanPSFMag' if r.primary_optical_element=='rp' else 'gMeanPSFMag')
            except Exception as e: FR2[r.basename]=None
def lstack(b,a,z,mx=.12):
    L_=[(FR2[r.basename],r) for _,r in S2[(S2.primary_optical_element==b)&(S2.day>=a)&(S2.day<z)].iterrows() if FR2.get(r.basename)]
    L_=[x for x in L_ if x[0][2]<mx and x[0][1]<12 and (x[0][3] or 3)<4.2]
    if not L_: return None
    W=np.array([1/x[0][1]**2 for x in L_]); C=np.array([x[0][0] for x in L_]); md=np.nanmedian(C,0); no=np.array([x[0][1] for x in L_])[:,None,None]
    C=np.where(abs(C-md)<5*no+.25*abs(md),C,np.nan) if len(L_)>4 else C; w=W[:,None,None]*np.isfinite(C); im=np.nansum(np.nan_to_num(C)*w,0)/w.sum(0); return im,len(L_),sum(x[1].exposure_time for x in L_),len({x[1].day for x in L_}),min(x[1].day for x in L_),max(x[1].day for x in L_)
def lmeas(im,col,k): 
    F=type('F',(),{})(); F.im=im.astype('f4'); F.w=gw; F.ny,F.nx=im.shape; return v10lc.tphot(NA,None,col,k,F)
FR2={}; build()
def per(b,PP):
    col='rMeanPSFMag' if b=='rp' else 'gMeanPSFMag'
    for a,z in PP:
        s=lstack(b,a,z)
        if s is None: print(b,a,z,'none'); continue
        m=lmeas(s[0],col,kA); ctl=[]
        for k in np.where((NA.d<100)&NA[col].between(19,21)&(NA.d>5))[0]:
"""
