from look11 import *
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
cols_='filefracday,field,ccdid,qid,filtercode,imgtypecode,seeing,maglimit,obsdate,obsjd,infobits'
def zmeta(ra,dec,wh='obsjd>2458100 AND seeing<3.0 AND maglimit>19.8'):
    b=get(f"https://irsa.ipac.caltech.edu/ibe/search/ztf/products/sci?POS={ra:.6f},{dec:.6f}&WHERE={quote(wh)}&ct=csv&COLUMNS={cols_}",f'zm_{ra:.5f}_{dec:.5f}.csv',check=lambda b:b'filefracday' in b[:300],timeout=240)
    z=pd.read_csv(io.BytesIO(b),dtype={'filefracday':str}); z=z[z.infobits<33554432].copy(); z['b']=z.filtercode.str[1]; z['yr']=yr(z.obsjd-2400000.5); z['score']=z.maglimit-.8*z.seeing; return z.sort_values('obsjd').reset_index(drop=True)
def mcut(ra,dec,r):
    n=f'm_{ra:.5f}_{dec:.5f}_{r.filefracday}_{r.filtercode}_{int(r.field)}_{int(r.ccdid)}_{int(r.qid)}.fits'
    return get(base(r)+f'sciimg.fits?center={ra:.6f},{dec:.6f}&size=4.5arcmin&gzip=false',n,check=isfits,timeout=60)
def stars(ra,dec):
    u=f'https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/mean.csv?ra={ra:.6f}&dec={dec:.6f}&radius=0.055&rMeanPSFMag.lt=21.2&rMeanPSFMag.gt=5&nr.gte=3&pagesize=50000&columns=[objID,raMean,decMean,nr,gMeanPSFMag,rMeanPSFMag,iMeanPSFMag]'
    d=pd.read_csv(io.BytesIO(get(u,f'st_{ra:.5f}_{dec:.5f}.csv',check=lambda b:b[:5]==b'objID'))).drop_duplicates('objID').reset_index(drop=True)
    return d
