"""Part 1 downloads NEOWISE pictures and puts them on one grid. Part 2 fits the star in the stack of each visit.
frames.pkl is the list of NEOWISE frames at the position, from the public frame index."""
import sys,io,requests,gzip,pickle,threading,numpy as np,pandas as pd,warnings
from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import map_coordinates; from concurrent.futures import ThreadPoolExecutor as TP
warnings.filterwarnings('ignore'); RA,DE=308.526373,41.62531; LK=threading.Lock()
F=pd.read_pickle('frames.pkl'); B='https://nasa-irsa-wise.s3.us-west-2.amazonaws.com/wise/neowiser/images/p1bm_frm/'
J=[]
for e,g in F.groupby('ep'):
    
    n=14
    for q in g.sort_values('mjd').sample(min(n,len(g)),random_state=1).itertuples(): J+=[(str(q.scan_id),int(q.frame_num),q.mjd,e,b) for b in (1,2)]
off=(np.arange(81)-40)*1.5/3600; DD=DE+off[:,None]*np.ones(81); RR=RA-off[None,:]*np.ones((81,1))/np.cos(np.radians(DD))
def one(j):
    s,n,m,e,b=j
    for k in range(3):
        for x in ('','.gz'):
            try:
                r=requests.get(f'{B}{s[-2:]}/{s}/{n:03d}/{s}{n:03d}-w{b}-int-1b.fits{x}',timeout=60); r.raise_for_status(); c=r.content; c=gzip.decompress(c) if c[:2]==b'\x1f\x8b' else c
                with LK:
                    h=fits.open(io.BytesIO(c)); d=h[0].data.astype('f4')*10**(-.4*(h[0].header['MAGZP']-22.5)); X,Y=WCS(h[0].header).all_world2pix(RR,DD,0)
                bad=~np.isfinite(d); d[bad]=np.nanmedian(d); q=map_coordinates(d,[Y,X],order=1,cval=np.nan); q[map_coordinates(bad.astype('f4'),[Y,X],order=1,cval=1)>.3]=np.nan
                return dict(mjd=m,ep=e,b=b,d=(q-np.nanmedian(q)).astype('f4'))
            except Exception as ex: er=repr(ex)[:100]
    return dict(ep=e,b=b,err=er)
with TP(10) as ex: R=list(ex.map(one,J))
pickle.dump(R,open('wst.pkl','wb')); print(len(R),sum('err' in r for r in R),[r['err'] for r in R if 'err' in r][:2])


# Part 2
import os,pickle,numpy as np,pandas as pd,requests,warnings; warnings.filterwarnings('ignore')
from scipy.optimize import least_squares
C=''; RA,DE=308.526373,41.62531; cd=np.cos(np.radians(DE))
t=requests.get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv',params={'-source':'II/328/allwise','-c':f'{RA}{DE:+}','-c.rs':'85','-out':'RAJ2000,DEJ2000,W1mag,W2mag','-out.max':'300'},timeout=60).text
L=[l.split('\t') for l in t.splitlines() if l and l[0]!='#'][3:]; nb=pd.DataFrame(L,columns=['ra','dec','w1','w2']).apply(pd.to_numeric,errors='coerce')
nb['x']=-(nb.ra-RA)*cd*3600; nb['y']=(nb.dec-DE)*3600; nb['r']=np.hypot(nb.x,nb.y); nb=nb.sort_values('r').reset_index(drop=True); nb.loc[0,['x','y']]=0; nb.to_csv(C+'nb26.csv',index=False)
S=[s for s in pickle.load(open(C+'wst.pkl','rb')) if 'err' not in s]; ax=(np.arange(81)-40)*1.5; X,Y=np.meshgrid(ax,ax)
def psf(p,x,y): r2=(X-x)**2+(Y-y)**2; a=(1+r2/p[0]**2)**-p[1]; return a/a.sum()
rows=[];D={}
for b in (1,2):
    st={e:np.nanmedian([s['d'] for s in S if s['ep']==e and s['b']==b],0) for e in range(7,28)}; yr={e:2000+(np.median([s['mjd'] for s in S if s['ep']==e])-51544.5)/365.25 for e in st}; k={e:sum(s['ep']==e and s['b']==b for s in S) for e in st}
    ref=np.nanmean([st[e] for e in st],0); q=nb.loc[4]; m=np.hypot(X-q.x,Y-q.y)<13
    def res(p):
        A=np.array([psf(p,q.x+p[2],q.y+p[3])[m],np.ones(m.sum()),X[m]/20,Y[m]/20]).T; c=np.linalg.lstsq(A,ref[m],rcond=None)[0]; return (ref[m]-A@c)/abs(c[0])*1e3
    P=least_squares(res,[6,3,0,0],bounds=([2,1.3,-2,-2],[20,12,2,2])).x; fwhm=2*P[0]*np.sqrt(2**(1/P[1])-1); print(b,P.round(2),'fwhm',round(fwhm,1))
    def fitim(im,pts,rad=11,bg=1):
        m=(np.hypot(X,Y)<rad)&np.isfinite(im); A=np.array([psf(P,x,y)[m] for x,y in pts]+[np.ones(m.sum()),X[m]/20,Y[m]/20]).T; c=np.linalg.lstsq(A,im[m],rcond=None)[0]; r=im[m]-A@c; return c,1.48*np.median(abs(r)),np.linalg.inv(A.T@A)
    zpt=[]; 
    for j in (4,):
        q=nb.loc[j]; m=np.hypot(X-q.x,Y-q.y)<13; A=np.array([psf(P,q.x+P[2],q.y+P[3])[m],np.ones(m.sum()),X[m]/20,Y[m]/20]).T; f4={e:np.linalg.lstsq(A,st[e][m],rcond=None)[0][0] for e in st}
    zp=nb.loc[4,f'w{b}']+2.5*np.log10(np.mean(list(f4.values()))); print('zero point',round(zp,2),'star4 scatter',np.std([-2.5*np.log10(v) for v in f4.values()]).round(3))
    # absolute, all visits: star + the 8" neighbour + others within 26"
    near=nb[(nb.r<27)]; pts=[(0+P[2],0+P[3]),(nb.x[1]+P[2],nb.y[1]+P[3])]+[(a+P[2],c+P[3]) for a,c in zip(near.x[2:],near.y[2:])]
    for par in (0,1):
        es=[e for e in st if e%2==par]; late=es[-3:]; base=np.nanmean([st[e] for e in late],0); c0,s0,V=fitim(base,pts,18)
        for e in es:
            d=st[e]-base if e not in late else st[e]-np.nanmean([st[x] for x in late if x!=e],0)
            c,s,V2=fitim(d,pts[:1]); 
            # empty-place control on the difference image: same fit at 12 spots 15-30" away without bright stars
            ctl=[]
            for th in np.arange(0,360,30):
                for rr in (17,26):
                    x0,y0=rr*np.cos(np.radians(th)),rr*np.sin(np.radians(th)); mm=np.hypot(X-x0,Y-y0)<11; A=np.array([psf(P,x0,y0)[mm],np.ones(mm.sum()),X[mm]/20,Y[mm]/20]).T
                    if y0<-18 and x0<0: continue
                    ctl.append(np.linalg.lstsq(A,np.nan_to_num(d[mm]),rcond=None)[0][0])
            er=1.48*np.median(abs(np.array(ctl)-np.median(ctl))); ca,sa,_=fitim(st[e],pts,18)
            rows.append(dict(b=b,ep=e,yr=yr[e],k=k[e],diff=c[0],err=er,abs_=ca[0],nb8=ca[1],late=c0[0],zp=zp))
W=pd.DataFrame(rows).sort_values(['b','yr']); mg=lambda f,z:np.where(f>0,z-2.5*np.log10(np.maximum(f,1)),np.nan)
W['m_abs']=mg(W.abs_,W.zp); W['m_nb8']=mg(W.nb8,W.zp); W['m_diff']=mg(W['diff']+W.late,W.zp); W['e_mag']=1.086*W.err/np.maximum(W['diff']+W.late,1); W['late_m']=mg(W.late,W.zp)
print(W.round(2).to_string()); W.to_pickle(C+'wfit.pkl')