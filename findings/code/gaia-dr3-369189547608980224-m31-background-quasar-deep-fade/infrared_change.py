"""NEOWISE before-and-after test for the quasar, 2014 to 2024: frame list, cut-outs from the public AWS copy, AllWISE neighbours, stacks, difference photometry. Run in order."""
import glob

import requests,io,os,time,math,numpy as np,pandas as pd,pyarrow.parquet as pq
from concurrent.futures import ThreadPoolExecutor as TP
from astropy.io import fits
from astropy.wcs import WCS
os.chdir('.'); RA,DE=11.24,40.98718; O='https://nasa-irsa-wise.s3.us-west-2.amazonaws.com/wise/neowiser/'
def rg(u,a,b):
    for i in range(4):
        try: r=requests.get(u,headers={'Range':f'bytes={a}-{b}'},timeout=40); r.raise_for_status(); return r
        except Exception as e: err=e; time.sleep(1+i)
    raise err
class Web(io.RawIOBase):
    def __init__(s,u): s.u,s.p=u,0; s.n=int(rg(u,0,0).headers['Content-Range'].split('/')[-1])
    def seekable(s): return True
    def readable(s): return True
    def tell(s): return s.p
    def seek(s,o,w=0): s.p=o+(0,s.p,s.n)[w]; return s.p
    def readinto(s,b):
        k=min(len(b),s.n-s.p)
        if k<=0: return 0
        b[:k]=rg(s.u,s.p,s.p+k-1).content; s.p+=k; return k
def nest(ra,de,order):
    ns=2**order; z=math.sin(math.radians(de)); tt=(ra/90)%4; za=abs(z)
    if za<=2/3:
        t1=ns*(.5+tt); t2=ns*z*.75; jp=int(t1-t2); jm=int(t1+t2); fp,fm=jp//ns,jm//ns; f=(fp%4)+4 if fp==fm else (fp%4 if fp<fm else (fm%4)+8); ix=jm&(ns-1); iy=ns-(jp&(ns-1))-1
    else:
        n=min(3,int(tt)); tp=tt-n; tm=ns*math.sqrt(3*(1-za)); jp=min(int(tp*tm),ns-1); jm=min(int((1-tp)*tm),ns-1)
        f,ix,iy=(n,ns-jm-1,ns-jp-1) if z>=0 else (n+8,jp,jm)
    s=lambda v:sum(((v>>i)&1)<<(2*i) for i in range(order)); return f*ns*ns+s(ix)+2*s(iy)
px=nest(RA,DE,5); print('pix',px); t0=time.time()
def fr(y):
    try:
        f=pq.ParquetFile(Web(O+f'catalogs/p1bs_psd/healpix_k5/year{y}/neowiser-healpix_k5-year{y}.parquet/healpix_k0={px>>10}/healpix_k5={px}/part0.snappy.parquet')); out=[]
        d=f.read(columns=['ra','dec','mjd','scan_id','frame_num','qual_frame','saa_sep','moon_masked'],use_threads=False).to_pandas()
        n0=len(d); d=d[(abs(d.dec-DE)<.12)&(abs(d.ra-RA)<.16)]; return y,n0,d.drop_duplicates(['scan_id','frame_num'])
    except Exception as e: return y,repr(e)[:150],None
R=list(TP(4).map(fr,range(1,12))); print([(y,n,None if d is None else len(d)) for y,n,d in R],time.time()-t0)
F=pd.concat([d for _,_,d in R if d is not None]); F['yr']=2000+(F.mjd-51544.5)/365.25; F['v']=(F.yr*2).round()/2; print(F.groupby('v').size().to_dict(),F.scan_id.iloc[0],F.yr.max()); F.to_csv('.cache/vanish10/neo_frames.csv',index=False)
os.makedirs('.cache/vanish10/neo',exist_ok=True)
def im(a):
    s,n,b=a; p=f'.cache/vanish10/neo/{s}{n:03d}-w{b}.npz'
    if os.path.exists(p): return 1
    u=O+f'images/p1bm_frm/{s[-2:]}/{s}/{n:03d}/{s}{n:03d}-w{b}-int-1b.fits'
    try:
        c=rg(u,0,34559).content; k=0
        while c[k:k+80][:8]!=b'END     ': k+=80
        off=(k//2880+1)*2880; h=fits.Header.fromstring(c[:k+80].decode('latin1')); nx,ny=h['NAXIS1'],h['NAXIS2']; w=WCS(h); x,y=w.all_world2pix(RA,DE,0)
        if not(35<x<nx-35 and 35<y<ny-35): return 0
        y0=max(0,int(y)-75); y1=min(ny,int(y)+76); q=np.frombuffer(rg(u,off+4*nx*y0,off+4*nx*y1-1).content,'>f4').reshape(-1,nx); x0=max(0,int(x)-75); x1=min(nx,int(x)+76)
        yy,xx=np.mgrid[y0:y1,x0:x1]; r,d=w.all_pix2world(xx,yy,0); np.savez_compressed(p,im=q[:,x0:x1].astype('f4'),r=r.astype('f8'),d=d.astype('f8'),zp=h['MAGZP'],mjd=h.get('MJD_OBS',np.nan)); return 1
    except Exception as e: return repr(e)[:80]
J=[(str(r.scan_id).strip().zfill(6),int(r.frame_num),b) for r in F[F.qual_frame>0].itertuples() for b in (1,2)]
with TP(8) as ex: o=list(ex.map(im,J))
import collections; print(len(J),collections.Counter(map(str,o)).most_common(5),time.time()-t0)



import requests,io,os,time,numpy as np,pandas as pd,collections,gzip,warnings; warnings.filterwarnings('ignore')
from concurrent.futures import ThreadPoolExecutor as TP
from astropy.io import fits
from astropy.wcs import WCS
os.chdir('.'); RA,DE=11.24,40.98718; O='https://nasa-irsa-wise.s3.us-west-2.amazonaws.com/wise/neowiser/'
F=pd.read_csv('.cache/vanish10/neo_frames.csv',dtype={'scan_id':str}); os.makedirs('.cache/vanish10/neo',exist_ok=True); t0=time.time()
SS=requests.Session(); SS.mount('https://',requests.adapters.HTTPAdapter(pool_maxsize=10))
def rg(u,a,b):
    for i in range(3):
        r=SS.get(u,headers={'Range':f'bytes={a}-{b}'},timeout=30)
        if r.status_code in(200,206): return r.content
        if r.status_code in(403,404): raise IOError(r.status_code)
        time.sleep(1)
    raise IOError(r.status_code)
def im(a):
    s,n,b=a; p=f'.cache/vanish10/neo/{s}{n:03d}-w{b}.npz'
    if os.path.exists(p): return 1
    u=O+f'images/p1bm_frm/{s[-2:]}/{s}/{n:03d}/{s}{n:03d}-w{b}-int-1b.fits'
    try:
        c=rg(u,0,143999); k=0
        while k<len(c) and c[k:k+8]!=b'END     ': k+=80
        if k>=len(c): return 'noend'
        off=(k//2880+1)*2880; h=fits.Header.fromstring(c[:k+80].decode('latin1')); nx,ny=h['NAXIS1'],h['NAXIS2']; w=WCS(h); x,y=w.all_world2pix(RA,DE,0)
        if not(35<x<nx-35 and 35<y<ny-35): return 0
        y0=max(0,int(y)-75); y1=min(ny,int(y)+76); q=np.frombuffer(rg(u,off+4*nx*y0,off+4*nx*y1-1),'>f4').reshape(-1,nx); x0=max(0,int(x)-75); x1=min(nx,int(x)+76)
        yy,xx=np.mgrid[y0:y1,x0:x1]; r,d=w.all_pix2world(xx,yy,0); np.savez_compressed(p,im=q[:,x0:x1].astype('f4'),r=r,d=d,zp=h['MAGZP'],bp=h['BITPIX']); return 1
    except Exception as e: return repr(e)[:80]
J=[(str(r.scan_id).strip().zfill(6),int(r.frame_num),b) for r in F[F.qual_frame>0].itertuples() for b in (1,2)]
print(im(J[0]),time.time()-t0,[k for k in os.listdir('.cache/vanish10/neo')][:2],flush=True)
with TP(8) as ex: o=list(ex.map(im,J))
print(len(J),collections.Counter(map(str,o)).most_common(5),time.time()-t0)



r=None
for h in ('vizier.cfa.harvard.edu','vizier.idia.ac.za'):
    try:
        r=requests.get(f'https://{h}/viz-bin/asu-tsv?-source=II/328/allwise&-c=11.24000%2B40.98718&-c.rm=3.2&-out=AllWISE,RAJ2000,DEJ2000,W1mag,e_W1mag,W2mag,e_W2mag,ccf&-out.max=5000',timeout=60)
        L_=[l.split('\t') for l in r.text.splitlines() if l and not l.startswith('#')]
        if len(L_)>5: break
    except Exception as e: print(repr(e)[:80])
AWc=pd.DataFrame(L_[3:],columns=L_[0]); 
for c in AWc.columns[1:7]: AWc[c]=pd.to_numeric(AWc[c],errors='coerce')
AWc['x']=-(AWc.RAJ2000-RA)*np.cos(np.radians(DE))*3600; AWc['y']=(AWc.DEJ2000-DE)*3600; AWc['sep']=np.hypot(AWc.x,AWc.y); print(len(AWc)); print(AWc.sort_values('sep').head(6)[['W1mag','W2mag','x','y','ccf']].to_string()); AWc.to_pickle('.cache/vanish10/allwise.pkl')
import glob; print(len(glob.glob('.cache/vanish10/neo/*.npz')))



from scipy.interpolate import griddata
from scipy.ndimage import map_coordinates,gaussian_filter
while len(glob.glob('.cache/vanish10/neo/*.npz'))<560 and time.time()%1e9>0:
    n_=len(glob.glob('.cache/vanish10/neo/*.npz')); time.sleep(6)
    if len(glob.glob('.cache/vanish10/neo/*.npz'))==n_: break
NF=pd.read_csv('.cache/vanish10/neo_frames.csv',dtype={'scan_id':str}); st_=1.375; ax_=np.arange(-150,150.1,st_); GX,GY=np.meshgrid(ax_,ax_)
def res(r,b):
    p=f'.cache/vanish10/neo/{r.scan_id.strip().zfill(6)}{int(r.frame_num):03d}-w{b}.npz'
    if not os.path.exists(p): return None
    z_=np.load(p); im=z_['im'].astype(float); X=-(z_['r']-RA)*np.cos(np.radians(DE))*3600; Yq=(z_['d']-DE)*3600; ny,nx=im.shape
    # linear map sky->pixel (tiny field)
    yy,xx=np.mgrid[:ny,:nx]; A=np.c_[X.ravel(),Yq.ravel(),np.ones(X.size)]; cx=np.linalg.lstsq(A,xx.ravel(),rcond=None)[0]; cy=np.linalg.lstsq(A,yy.ravel(),rcond=None)[0]
    bad=~np.isfinite(im); im[bad]=np.nanmedian(im); o=map_coordinates(im,[cy[0]*GX+cy[1]*GY+cy[2],cx[0]*GX+cx[1]*GY+cx[2]],order=1,cval=np.nan); o-=np.nanmedian(o); o*=10**(-.4*(float(z_['zp'])-20.5)); return o
STK={}
for b in (1,2):
    for v,g_ in NF[NF.qual_frame>0].groupby('v'):
        fr=[res(r,b) for r in g_.itertuples()]; fr=[f for f in fr if f is not None and np.isfinite(f).mean()>.75]
        if len(fr)<5: continue
        C_=np.array(fr); md=np.nanmedian(C_,0); sd=1.48*np.nanmedian(abs(C_-md),0); C_=np.where(abs(C_-md)<3.5*sd+1e-9,C_,np.nan); STK[b,v]=(np.nanmean(C_,0),len(fr),g_.yr.mean())
print({k:v[1] for k,v in STK.items()})
np.savez_compressed('.cache/vanish10/neo_stacks.npz',**{f'w{b}_{v}':s[0] for (b,v),s in STK.items()})
AWc=AWc[(abs(AWc.x)<140)&(abs(AWc.y)<140)].reset_index(drop=True)
def psf(ref,mag):
    # empirical from isolated bright stars
    P=[]
    for i,s in AWc.iterrows():
        if not(10<s[mag]<14.3) or max(abs(s.x),abs(s.y))>118: continue
        o=AWc[(np.hypot(AWc.x-s.x,AWc.y-s.y)<20)&(AWc.index!=i)]
        if len(o) and o[mag].min()<s[mag]+2.5: continue
        c=map_coordinates(ref,[(s.y+GG[0]+150)/st_,(s.x+GG[1]+150)/st_],order=1); c=c-np.median(c[RR>17]); P.append(c/10**(-.4*(s[mag]-20.5)))
    return np.median(P,0),len(P)
g1=np.arange(-20.625,20.7,st_); GG=np.meshgrid(g1,g1,indexing='ij'); RR=np.hypot(*GG)
def forced(D,P,x,y):
    m=RR<8; c=map_coordinates(D,[(y+GG[0]+150)/st_,(x+GG[1]+150)/st_],order=1); a=np.c_[P[m],np.ones(m.sum())]; bk=(RR>11)&(RR<19); 
    c=c-np.median(c[bk]); p=P[m]; return (p*c[m]).sum()/(p*p).sum()
F0={1:309.54,2:171.787}; out=[]
for b in (1,2):
    mag=f'W{b}mag'
    for h_ in (0.0,.5):
        vs=[v for (bb,v) in STK if bb==b and v%1==h_]; ref=np.nanmean([STK[b,v][0] for v in vs if v<2020.9],0); P_,nP=psf(ref,mag); print('W',b,h_,'psf stars',nP,'sum/peak',P_.sum()/P_.max())
        t0_=forced(ref,P_,0,0)*F0[b]*1e6*10**(-.4*20.5)
        ct=AWc[AWc[mag].between(15.2 if b==1 else 14.6,16.9 if b==1 else 16.3)&(AWc.sep>12)&(AWc[['x','y']].abs().max(axis=1)<125)]
        rng=np.random.default_rng(1); 
        for v in vs:
            D=STK[b,v][0]-ref; D=np.nan_to_num(D-np.nanmedian(D)); U=F0[b]*1e6*10**(-.4*20.5)
            t_=forced(D,P_,0,0)*U; c_=np.array([forced(D,P_,s.x,s.y)*U for s in ct.itertuples()]); 
            e_=np.array([forced(D,P_,*q)*U for q in rng.uniform(-120,120,(400,2)) if np.hypot(q[0],q[1])>12 and (np.hypot(AWc.x-q[0],AWc.y-q[1])[AWc[mag]<14.5]>15).all()])
            sc=1.48*np.median(abs(e_-np.median(e_))); out.append((b,v,STK[b,v][2],STK[b,v][1],t0_,t_,np.median(e_),sc,np.percentile(abs(e_),84),len(ct),np.std(c_)))
W=pd.DataFrame(out,columns='band v yr n ref_uJy diff med_empty sc p84 nctl sd_ctl'.split()).sort_values(['band','yr']); print(W.round(2).to_string())



rng=np.random.default_rng(7); res_=[]; keep={}
eras={'2014-15':(2014,2015.9),'2016-17':(2016,2017.9),'2018-20':(2018,2020.7),'2021-22.0':(2020.9,2022.1),'2022.5-24.6':(2022.4,2024.7)}
for b in (1,2):
    mag=f'W{b}mag'; U=F0[b]*1e6*10**(-.4*20.5); REF={h:np.nanmean([STK[b,v][0] for (bb,v) in STK if bb==b and v%1==h and v<2020.9],0) for h in (0.,.5)}
    PS={h:psf(REF[h],mag)[0] for h in REF}; Pm=(PS[0.]+PS[.5])/2
    pts=np.array([q for q in rng.uniform(-122,122,(900,2)) if np.hypot(*q)>14 and (np.hypot(AWc.x-q[0],AWc.y-q[1])[AWc[mag]<14.5]>15).all()])
    ct=AWc[AWc[mag].between(*( (15.4,16.9) if b==1 else (14.6,16.0)))&(AWc.sep>12)&(AWc[['x','y']].abs().max(axis=1)<125)]
    for nm,(a,z) in eras.items():
        Ds=[]
        for (bb,v),s in STK.items():
            if bb==b and a<=v<=z: Ds.append((s[0]-REF[v%1],s[1]))
        D=np.nan_to_num(np.average([d[0] for d in Ds],axis=0,weights=[d[1] for d in Ds])); D-=np.median(D); keep[b,nm]=D
        t=forced(D,Pm,0,0)*U; c=np.array([forced(D,Pm,s.x,s.y)*U for s in ct.itertuples()]); e=np.array([forced(D,Pm,*q)*U for q in pts])
        frac=c/(F0[b]*1e6*10**(-.4*ct[mag].values)); tot=F0[b]*1e6*10**(-.4*AWc.sort_values('sep').iloc[0][mag])
        res_.append(dict(band=f'W{b}',era=nm,visits=len(Ds),diff_uJy=t,base_uJy=tot,empty_med=np.median(e),empty_sd=np.std(e),empty_frac_below=(e<=t).mean(),ctl_n=len(c),ctl_med=np.median(c),ctl_sd=np.std(c),ctl_mad=1.48*np.median(abs(c-np.median(c))),ctl_frac_below=(c<=t).mean()))
        # peak offset of negative near target
        if nm.startswith('2022'):
            sm=gaussian_filter(D,1.5); g=(np.hypot(GX,GY)<9); i=np.argmin(np.where(g,sm,9e9)); print('W',b,'deepest within 9as at',GX.ravel()[i],GY.ravel()[i],'depth/sd',sm.ravel()[i]/np.std(sm[abs(GX)<120]))
IR=pd.DataFrame(res_); print(IR.round(3).to_string()); IR.to_csv('vanish10/out/infrared_change_by_period.csv',index=False)
W.to_csv('vanish10/out/infrared_change_by_visit.csv',index=False)
fig,ax=plt.subplots(2,5,figsize=(12,5))
for i,((b,nm),D) in enumerate(keep.items()): 
    A=ax.flat[i]; A.imshow(gaussian_filter(D,1),origin='lower',extent=[-150,150,-150,150],vmin=-3*np.std(D),vmax=3*np.std(D),cmap='RdBu_r'); A.plot(0,0,'o',mfc='none',mec='k',ms=12); A.set_xlim(-60,60); A.set_ylim(-60,60); A.set_title(f'W{b} {nm}',fontsize=8)
fig.savefig('.cache/ir.png',dpi=90); plt.close(fig)
