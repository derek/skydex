# forced brightness of one position on ZTF photos, tied to Pan-STARRS stars in the same cut-out. usage: force8.py name ra dec
exec(open('v8lib.py').read()); import sys
yr=lambda m:2000+(m-51544.5)/365.25
CB={'g':'gMeanPSFMag','r':'rMeanPSFMag','i':'iMeanPSFMag'}
def tphot(d,b,col,k0):
    F=type('F',(),{})(); h=[x for x in fits.open(io.BytesIO(b)) if x.data is not None][0]
    F.im=np.array(h.data,np.float32); F.w=WCS(h.header); F.ny,F.nx=F.im.shape
    m=d[col].values; ra,de=d.raMean.values,d.decMean.values; x,y=F.w.all_world2pix(ra,de,0); ins=(x>11)&(y>11)&(x<F.nx-12)&(y<F.ny-12)
    if not ins[k0]: return None
    P_=np.c_[x,y]; T=cKDTree(P_); hw=9; ref=d.rMeanPSFMag.values
    iso=[i for i in np.where(ins&(m>15)&(m<19))[0] if not any(k!=i and ref[k]<ref[i]+2 for k in T.query_ball_point(P_[i],8))]
    g=np.arange(-hw,hw+.01,.5); GY,GX=np.meshgrid(g,g,indexing='ij'); rr=np.hypot(GX,GY); st=[]
    for i in iso:
        x0,y0=int(x[i])-10,int(y[i])-10; c=F.im[max(y0,0):y0+22,max(x0,0):x0+22]
        if c.shape!=(22,22) or not np.isfinite(c).all(): continue
        p=map_coordinates(c,[GY+y[i]-y0,GX+x[i]-x0],order=3,mode='nearest'); p=p-np.median(p[rr>7]); f=p[rr<3].sum()
        if f>0: st.append(p/f)
    if len(st)<4: return None
    P=np.nanmedian(st,0); P[rr>8]=0
    def one(i):
        k=6; x0,y0=int(round(x[i])),int(round(y[i])); yy,xx=np.mgrid[y0-k:y0+k+1,x0-k:x0+k+1]; im=F.im[yy,xx].astype(float)
        nb=[i]+[j for j in T.query_ball_point(P_[i],12) if j!=i and np.hypot(*(P_[j]-P_[i]))>1.6 and ref[j]<21.3]
        A=np.array([map_coordinates(P,[(yy-y[j]+hw)*2,(xx-x[j]+hw)*2],order=1).ravel() for j in nb]+[np.ones(im.size)]).T; wt=(np.hypot(xx-x[i],yy-y[i]).ravel()<5.5)&np.isfinite(im.ravel())
        if wt.sum()<85: return np.nan,np.nan
        a=A[wt]; z=im.ravel()[wt]; c,*_=np.linalg.lstsq(a,z,rcond=None); s2=((z-a@c)**2).sum()/max(len(z)-len(c),1); return c[0],math.sqrt(s2*np.linalg.pinv(a.T@a)[0,0])
    z=np.array([m[i]+2.5*np.log10(max(one(i)[0],1e-9)) for i in iso]); z=z[z>10]
    if len(z)<3: return None
    zp=np.median(z); s=10**(-.4*(zp-25)); f,e=one(k0)
    # control stars of like brightness in the same photo
    ctl=[(j,)+tuple(np.array(one(j))*s) for j in CT if ins[j]]
    return f*s,e*s,1.4826*np.median(abs(z-zp)),len(z),ctl
if __name__=='__main__':
    nm,ra,de=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); every=float(sys.argv[4]) if len(sys.argv)>4 else 45; per=int(sys.argv[5]) if len(sys.argv)>5 else 2
    b=get(f'https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/mean.csv?ra={ra}&dec={de}&radius=0.055&nr.gte=2&rMeanPSFMag.gt=5&pagesize=50000&columns=[objID,raMean,decMean,nr,gMeanPSFMag,rMeanPSFMag,iMeanPSFMag]',f'fl_{nm}.csv',check=lambda b:b[:5]==b'objID')
    d=pd.read_csv(io.BytesIO(b)).drop_duplicates('objID').reset_index(drop=True); s=np.hypot((d.raMean-ra)*math.cos(math.radians(de)),d.decMean-de)*3600; k0=int(s.idxmin()); print(nm,'match',round(s[k0],2),len(d))
    T0=cKDTree(xy(d.raMean,d.decMean,ra,de)); mm=d.rMeanPSFMag.values
    CT=[j for j in range(len(d)) if j!=k0 and abs(mm[j]-mm[k0])<.35 and not any(q!=j and mm[q]<21.3 for q in T0.query_ball_point(xy(d.raMean,d.decMean,ra,de)[j],4*AS)) and d.gMeanPSFMag[j]>0 and d.iMeanPSFMag[j]>0][:12]
    cols='filefracday,field,ccdid,qid,filtercode,imgtypecode,seeing,maglimit,obsdate,obsjd,infobits'
    z=pd.read_csv(io.BytesIO(get(f"https://irsa.ipac.caltech.edu/ibe/search/ztf/products/sci?POS={ra},{de}&WHERE={quote('obsjd>2458100 AND seeing<3 AND maglimit>20')}&ct=csv&COLUMNS={cols}",f'meta_{nm}.csv',check=lambda b:b'filefracday' in b[:300],timeout=100)),dtype={'filefracday':str})
    z=z[z.infobits<33554432].copy(); z['b']=z.filtercode.str[1]; z['score']=z.maglimit-.8*z.seeing; z['bin']=(z.obsjd//every); z=z.sort_values('score',ascending=False).groupby(['b','bin']).head(per).sort_values('obsjd')
    def one(r):
        b=get(base(r)+f'sciimg.fits?center={ra:.6f},{de:.6f}&size=4.5arcmin&gzip=false',f'm_{nm}_{r.filefracday}_{r.filtercode}_{int(r.field)}_{int(r.ccdid)}_{int(r.qid)}.fits',check=isfits,timeout=40)
        if b is None: return None
        try: v=tphot(d,b,CB[r.b],k0)
        except Exception as e: return None
        if v is None: return None
        return [dict(obj=nm,ctl=-1,b=r.b,mjd=r.obsjd-2400000.5,yr=yr(r.obsjd-2400000.5),f=v[0],e=v[1],zs=v[2],n=v[3],field=r.field,ccd=r.ccdid,seeing=r.seeing)]+[dict(obj=nm,ctl=int(c[0]),b=r.b,mjd=r.obsjd-2400000.5,yr=yr(r.obsjd-2400000.5),f=c[1],e=c[2],zs=v[2],n=v[3],field=r.field,ccd=r.ccdid,seeing=r.seeing) for c in v[4]]
    with ThreadPoolExecutor(4) as ex: V=[x for v in ex.map(one,[r for _,r in z.iterrows()]) if v for x in v]
    V=pd.DataFrame(V); V.to_csv(CACHE+f'/force_{nm}.csv',index=False); d.to_csv(CACHE+f'/fstars_{nm}.csv',index=False); t=V[V.ctl==-1]
    print(nm,'photos',len(z),'measured',len(t),'controls',len(CT))
    for b in 'gri':
        q=t[t.b==b]; r0=10**(.4*(25-d[CB[b]][k0])) if d[CB[b]][k0]>0 else np.nan
        print(b,'PS1 flux %.1f'%r0,' '.join(f"{a:.2f}:{np.average(g.f,weights=1/g.e**2):.0f}±{1/np.sqrt((1/g.e**2).sum()):.0f}({len(g)})" for a,g in q.groupby((q.yr*4).round()/4)))
