"""The steps that measured the star on Swift UVOT pictures, in the order they ran in a notebook.
Pictures (sk_uvot files from the HEASARC archive) are expected in data/sw/. Kept as a record of the method; not a polished tool.
"""
import os,glob,gzip,numpy as np,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS
from datetime import datetime
D=os.path.expanduser('~/v12/d/sw/'); print(os.getcwd(), os.environ.get('CS_WORKDIR'), len(glob.glob(D+'*')))
RA,DEC=23.565429,30.575842
ZP={'V':17.89,'B':19.11,'U':18.34,'UVW1':17.44,'UVM2':16.85,'UVW2':17.38}
rows=[]; stk={}
def cut(f,h,ra=RA,de=DEC,n=40):
    w=WCS(h.header); x,y=w.all_world2pix(ra,de,0); H,W=h.data.shape
    if not(5<x<W-5 and 5<y<H-5): return None
    return float(x),float(y)
for f in sorted(glob.glob(D+'*.gz')):
    hd=fits.open(f)
    for h in hd[1:]:
        p=cut(f,h)
        if p is None: continue
        x,y=p; d=h.data.astype(float); s=abs(h.header.get('CDELT1',0))*3600
        yy,xx=np.ogrid[:d.shape[0],:d.shape[1]]; r=np.hypot(xx-x,yy-y)*s
        big=d[(r<30)]
        if (big==0).mean()>.5: 
            continue
        src=r<3; bg=(r>8)&(r<25); b=np.median(d[bg]) if np.median(d[bg])>3 else d[bg].mean()
        c=d[src].sum(); n=src.sum(); net=c-b*n; e=np.sqrt(max(c,1)+n*b*n/bg.sum())
        t=h.header['EXPOSURE']; mjd=h.header.get('TSTART',0)/86400+51910
        rows.append(dict(f=os.path.basename(f)[2:16],flt=h.header['FILTER'],mjd=mjd,exp=t,s=s,rate=net/t,erate=e/t,b=b/t/s**2))
import pandas as pd
U=pd.DataFrame(rows); print(U.round(4).to_string())

# ----
D=[p for p in ('data/sw/','data/sw/') if os.path.isdir(p)][0]; print(D,len(os.listdir(D)))
rows=[]
for f in sorted(glob.glob(D+'*.gz')):
    hd=fits.open(f)
    for h in hd[1:]:
        p=cut(f,h)
        if p is None: continue
        x,y=p; s=abs(h.header.get('CDELT1',0))*3600; m=int(35/s); xi,yi=int(round(x)),int(round(y))
        d=h.data[max(0,yi-m):yi+m+1,max(0,xi-m):xi+m+1].astype(float)
        x-=max(0,xi-m); y-=max(0,yi-m)
        yy,xx=np.mgrid[:d.shape[0],:d.shape[1]]; r=np.hypot(xx-x,yy-y)*s
        if d.sum()==0 or (d[r<25]==0).mean()>.97: continue
        src=r<3; bg=(r>8)&(r<25); v=d[bg]; b=v.mean() if v.mean()<5 else np.median(v)
        c=d[src].sum(); n=src.sum(); net=c-b*n; e=np.sqrt(max(c,1)+n*b*n/bg.sum())
        t=h.header['EXPOSURE']; mjd=h.header.get('TSTART',0)/86400+51910
        rows.append(dict(f=os.path.basename(f)[2:16],flt=h.header['FILTER'],mjd=mjd,exp=t,rate=net/t,erate=e/t,bg=b/t/s**2,z=(d[r<25]==0).mean()))
U=pd.DataFrame(rows); print(U.round(4).to_string())

# ----
from scipy.ndimage import shift as ndshift, gaussian_filter
from concurrent.futures import ThreadPoolExecutor
import pickle
os.makedirs('.cache/vanish12',exist_ok=True); CA='.cache/vanish12/'
HS=240
def load(f):
    out=[]; hd=fits.open(f)
    for h in hd[1:]:
        p=cut(f,h)
        if p is None: continue
        x,y=p; s=abs(h.header.get('CDELT1',0))*3600; k=1 if s>0.8 else 2
        # rebin to ~1 arcsec
        xi,yi=int(round(x)),int(round(y)); R=HS//2*2  # +-240 arcsec
        m=HS*k//2 if False else 150*k
        big=np.zeros((2*m,2*m),np.float32); y0,x0=yi-m,xi-m; H,W=h.data.shape
        ya,yb,xa,xb=max(0,y0),min(H,y0+2*m),max(0,x0),min(W,x0+2*m)
        big[ya-y0:yb-y0,xa-x0:xb-x0]=h.data[ya:yb,xa:xb]
        out.append(dict(f=os.path.basename(f)[2:13],flt=h.header['FILTER'],mjd=h.header.get('TSTART',0)/86400+51910,exp=h.header['EXPOSURE'],s=s,im=big,cx=x-x0,cy=y-y0,asp=h.header.get('ASPCORR','?')))
    return out
fs=sorted(glob.glob(D+'*.gz'))
with ThreadPoolExecutor(3) as ex: FR=[a for L in ex.map(load,fs) for a in L]
pickle.dump(FR,open(CA+'swift_cut.pkl','wb')); print(len(FR), set(round(a['s'],3) for a in FR), set(a['asp'] for a in FR), sum(a['asp']!='DIRECT' for a in FR), FR[0]['im'].shape)

# ----
print(len(FR), set(round(a['s'],3) for a in FR), sum(a['asp']!='DIRECT' for a in FR), FR[0]['im'].shape)
# common 1 arcsec grid centred on the star, 300x300 -> sum 2x2 where 0.5 arcsec
from scipy.ndimage import map_coordinates
N=280; g=np.arange(N)-N/2+.5
YY,XX=np.meshgrid(g,g,indexing='ij')
def togrid(a,dx=0,dy=0):
    im=a['im']; s=a['s']; k=1 if s>.8 else 2
    if k==1: return map_coordinates(im,[YY/s+a['cy']+dy/s,XX/s+a['cx']+dx/s],order=1)
    t=0
    for oy in(-.25,.25):
        for ox in(-.25,.25): t=t+map_coordinates(im,[(YY+oy)/s+a['cy']+dy/s,(XX+ox)/s+a['cx']+dx/s],order=1)
    return t/4/s**2 if False else t*(1/s**2)/4
for a in FR: a['g']=togrid(a); a['cov']=(gaussian_filter(a['g'],8)>1e-6*a['exp']).mean()
good=[a for a in FR if a['cov']>.6]
print(len(good)); T=[a for a in good if a['f'].startswith('00031042001')]; ref=sum(a['g'] for a in T)/sum(a['exp'] for a in T)
hp=lambda z:gaussian_filter(z,1.5)-gaussian_filter(z,10)
def reg(a,ref,m=14):
    A=hp(np.clip(a['g']/a['exp'],0,np.percentile(a['g']/a['exp'],99.7))); B=hp(np.clip(ref,0,np.percentile(ref,99.7)))
    c=np.fft.fftshift(np.fft.irfft2(np.fft.rfft2(A)*np.conj(np.fft.rfft2(B)),s=A.shape)); q=N//2; w=c[q-m:q+m+1,q-m:q+m+1]; j=np.unravel_index(w.argmax(),w.shape)
    def par(l): return .5*(l[0]-l[2])/(l[0]-2*l[1]+l[2])
    y,x=j; sy=par(w[y-1:y+2,x]) if 0<y<2*m else 0; sx=par(w[y,x-1:x+2]) if 0<x<2*m else 0
    return x-m+sx,y-m+sy,w.max()/c.std()
for it in range(2):
    for a in good: a['dx'],a['dy'],a['q']=reg(a,ref)
    use=[a for a in good if a['q']>8 and a['flt'] in('UVW2','UVM2','UVW1') and a['cov']>.95]
    ref=sum(togrid(a,a['dx'],a['dy']) for a in use)/sum(a['exp'] for a in use)
print(pd.DataFrame([{k:a[k] for k in('f','flt','mjd','exp','cov','dx','dy','q')} for a in good]).round(2).to_string())

# ----
from scipy.ndimage import maximum_filter
for a in good: 
    a['G']=togrid(a,a['dx'],a['dy']); c=N//2; a['loc']=(gaussian_filter(a['G'],3)[c-26:c+26,c-26:c+26]>1e-3).mean()
# LSS holes: use only frames where the star's 25" surroundings are exposed
okk=[a for a in good if a['loc']>.99 and a['q']>20]; print(len(okk))
def ep(m): return '2007-08' if m<55000 else '2012-13' if m<56500 else '2016' if m<58000 else '2019' if m<59000 else 'Jun 2024' if m<60600 else 'Oct-Nov 2025'
R2=np.hypot(XX,YY)
refs=gaussian_filter(sum(a['G'] for a in okk if a['flt']!='U' and a['mjd']<60000)/sum(a['exp'] for a in okk if a['flt']!='U' and a['mjd']<60000),1)
pk=(refs==maximum_filter(refs,11))&(R2>12)&(R2<125)
cand=[(refs[i,j],XX[i,j],YY[i,j]) for i,j in zip(*np.where(pk))]; cand.sort(reverse=True); cand=cand[:80]
def ap(G,x=0,y=0,ra=3.,r1=8,r2=20):
    r=np.hypot(XX-x,YY-y); fs=5
    # soft-edged aperture
    w=np.clip(ra+.5-r,0,1); bg=(r>r1)&(r<r2); b=np.median(gaussian_filter(G,1)[bg]); C=(G*w).sum(); n=w.sum(); return C-b*n, np.sqrt(max(C,1)+n*max(b,1e-3)*n*1.5/bg.sum()), b
res=[]; IM={}
for fl in('UVW2','UVM2','UVW1','U'):
    A=[a for a in okk if a['flt']==fl]; base=[a for a in A if a['mjd']<60000]; eps=sorted(set(ep(a['mjd']) for a in A))
    def st(L): 
        return sum(a['G'] for a in L),sum(a['exp'] for a in L),np.mean([a['mjd'] for a in L])
    Gb,tb,_=st(base); IM[fl,'base']=Gb/tb; f0,e0,b0=ap(Gb); f0/=tb; e0/=tb
    cb=np.array([[v/tb for v in ap(Gb,x,y)[:2]] for _,x,y in cand]); 
    for e in ['base']+eps:
        L=base if e=='base' else [a for a in A if ep(a['mjd'])==e]; G,t,m=st(L); IM[fl,e]=G/t
        cv=[]
        for i,(_,x,y) in enumerate(cand):
            near=(np.hypot(XX-x,YY-y)<22); 
            if (gaussian_filter(G,3)[near]<1e-3).any(): continue
            v,s,_b=ap(G,x,y); v/=t; s/=t
            if cb[i,0]>8*cb[i,1] and cb[i,0]>.15: cv.append((v/cb[i,0], s/cb[i,0], cb[i,0]))
        cv=np.array(cv); sc=np.median(cv[:,0]) if len(cv)>4 else np.nan; sp=1.4826*np.median(abs(cv[:,0]-sc)) if len(cv)>4 else np.nan
        dimmest=np.sort(cv[:,0]/sc)[:3] if len(cv)>4 else []
        f,s,b=ap(G); f/=t; s/=t
        res.append(dict(filter=fl,epoch=e,mjd=round(m,1),exp=round(t),rate=f,err=s,ncmp=len(cv),scale=sc,scatter=sp,frac=100*f/f0/sc,efrac=100*np.hypot(s/f0/sc,sp*f/f0/sc),low3=np.round(dimmest,2)))
SW=pd.DataFrame(res); print(SW.round(3).to_string())
pickle.dump((SW,IM),open(CA+'swift_res.pkl','wb'))

# ----
from scipy.optimize import nnls
c0=N//2
def psf(fl):
    P=IM[fl,'base']; L=[(v,x,y) for v,x,y in cand if x*x+y*y<120**2]
    best=[]
    for v,x,y in L[:40]:
        o=[u for u in L if u!=(v,x,y) and np.hypot(u[1]-x,u[2]-y)<14 and u[0]>.12*v]
        if o: continue
        c=map_coordinates(P,[np.arange(-12,13)[:,None]*np.ones(25)+y+c0-.5,np.ones(25)[:,None]*np.arange(-12,13)+x+c0-.5],order=1); r=np.hypot(*np.mgrid[-12:13,-12:13]); c=c-np.median(c[(r>9)]); s=c[r<5].sum(); 
        if s>.5: best.append(c/s)
    q=np.median(best,0); q[r>10]=0; return q/q.sum(),len(best)
cosd=np.cos(np.radians(DEC)); H['x']=-(H.ra-RA)*3600*cosd; H['y']=(H.dec-DEC)*3600
print(H.sort_values('F275W')[['x','y','F275W','F336W','F475W','F814W']].head(12).round(2).to_string())
def place(P,x,y):
    return map_coordinates(P,[YY-y+12,XX-x+12],order=1,cval=0)
out=[]
fitr=R2<7.5
for fl,hb in(('UVW2','F275W'),('UVM2','F275W'),('UVW1','F275W'),('U','F336W')):
    P,n=psf(fl); fw=2*np.sqrt((P>P.max()/2).sum()/np.pi); m=H[(H[hb]<23.5)]; star=(np.hypot(m.x,m.y)<.35); s=m[star].nsmallest(1,hb).iloc[0]
    oth=sum(10**(-.4*(q[hb]-s[hb]))*place(P,q.x,q.y) for _,q in m[~star].iterrows()); me=place(P,s.x,s.y)
    B=IM[fl,'base']; A=np.c_[me[fitr],oth[fitr],np.ones(fitr.sum())]; cB,_=nnls(A,B[fitr]); 
    zp=ZP[fl]; rowb=(fl,n,round(fw,2),'base star rate',round(cB[0],3),'others',round(cB[1],3),'pred5"',round(10**(-.4*(s[hb]-zp)),3)); print(rowb)
    for e in('2007-08','2012-13','2016','2019','Jun 2024','Oct-Nov 2025'):
        if (fl,e) not in IM: continue
        r_=SW[(SW['filter']==fl)&(SW.epoch==e)].iloc[0]; Dm=(B-IM[fl,e]/r_.scale); t=r_.exp; A2=np.c_[me[fitr],np.ones(fitr.sum())]; sg=np.sqrt(B[fitr]/r_.exp/r_.scale+B[fitr]/SW[(SW['filter']==fl)&(SW.epoch=='base')].exp.iloc[0]) # poisson
        W=1/sg; c,*_=np.linalg.lstsq(A2*W[:,None],Dm[fitr]*W,rcond=None); cov=np.linalg.inv((A2*W[:,None]).T@(A2*W[:,None])); el=np.sqrt(cov[0,0])
        a5=.88 # 
        out.append((fl,e,round(r_.mjd,1),r_.exp,round(c[0],3),round(el,3),round(100*(1-c[0]/cB[0]),1),round(100*el/cB[0],1)))
print(pd.DataFrame(out,columns='flt epoch mjd exp lost elost left_pct e_pct'.split()).to_string())
