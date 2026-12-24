"""The steps that stacked the Tautenburg plates and predicted what the star should look like on them, in the order they ran in a notebook.
Needs the cut-outs made by plates12.py and the CFH12K photos. Kept as a record of the method; not a polished tool.
"""
import subprocess
r=subprocess.run([sys.executable,'cfh12k.py'],capture_output=True,text=True,timeout=300); print(r.stdout[-4500:],r.stderr[-800:])

# ----
import tau12; importlib.reload(tau12)
with ProcessPoolExecutor(4,mp_context=mp.get_context('spawn')) as ex: TA=pd.DataFrame(ex.map(tau12.one,sorted(glob.glob(V+'tau/*.fits'))))
A2=pd.read_csv(V+'app2.csv',dtype={'plate_num':str}); A2['plate']=A2.plate_num.str.strip(); TA=TA.merge(A2[A2.archive_id==401][['plate','year_start','exptime','filter']].drop_duplicates('plate'),on='plate'); TA.to_pickle(CA+'dig_tau.pkl')
s0=tau12.LL.assign(r=np.hypot((tau12.LL['_RAJ2000']-RA)*np.cos(np.radians(DEC)),tau12.LL['_DEJ2000']-DEC)*3600); print(s0[s0.r<7][['LGGS','Vmag','B-V','B','r']].to_string())
print(TA.sort_values('year_start').drop(columns=[c for c in('v','emax') if c in TA]).round(2).to_string())

# ----
def cutfull(p,half=380):
    out=[]
    for h in fits.open(p)[1:]:
        w=WCS(h.header); x,y=w.all_world2pix(RA,DEC,0); n2,n1=h.shape
        if -20<x<n1+20 and -20<y<n2+20: out.append((h.name,round(float(x)),round(float(y)),n1,n2)); 
        if 15<x<n1-15 and 15<y<n2-15:
            x0,y0=max(0,int(x)-half),max(0,int(y)-half); d=np.asarray(h.data[y0:int(y)+half,x0:int(x)+half],np.float32); hh=h.header.copy(); hh['CRPIX1']-=x0; hh['CRPIX2']-=y0
            q=V+'old2/'+os.path.basename(p).replace('.fz',''); os.makedirs(V+'old2',exist_ok=True); fits.PrimaryHDU(d,WCS(hh).to_header(relax=True)).writeto(q,overwrite=True)
    return os.path.basename(p),out
J3=[]
for p in sorted(glob.glob(V+'full/*.fz')):
    r=cutfull(p); print(r); q=V+'old2/'+os.path.basename(p).replace('.fz','')
    if os.path.exists(q): J3.append((q,'g',dict(center=False,lo=16.5,hi=20.6,mg0=5)))
for q,b in(('SCLA.041.241.W-J-B.fits','g'),('SCLA.041.241.W-J-V.fits','g'),('SCLA.041.241.W-C-RC.fits','r'),('SCLA.041.241.W-C-IC.fits','r'),('SCLA.041.241.I-A-L651.fits','r')):
    for lo in(17.5,19): J3.append((V+'old/'+q,b,dict(lo=lo,hi=21.5,mg0=4,minn=4)))
J3.append((V+'old/N20080925S0161.fits','g',dict(center=True,lo=16.5,hi=21,mg0=5,minn=4)))
R3=pd.DataFrame([dig12.work(a) for a in J3]); print(R3.round(3).to_string()); R3.to_pickle(CA+'dig_old3.pkl')
g0=10**(-.4*(19.572-25)); r0=10**(-.4*(19.973-25)); print('usual blend flux',g0,r0,len(ph12.D))

# ----
# ZTF photos fetched so far
Jz=[(p,'g' if '_zg_' in p else 'r') for p in sorted(glob.glob(V+'zc/*.fits')) if '_zi_' not in p]
importlib.reload(dig12)
with ProcessPoolExecutor(4,mp_context=mp.get_context('spawn')) as ex: Z=pd.DataFrame(ex.map(dig12.work,Jz))
Z['day']=Z.p.str[4:12]; Z['rel']=np.where(Z.band=='g',Z.flux/148.32,Z.flux/102.52); Z['erel']=np.where(Z.band=='g',Z.err/148.32,Z.err/102.52); Z['rc']=Z.rel/Z.cmed
print(Z[['p','band','rel','erel','fwhm','nzp','cmed','cmad']].round(2).to_string() if 'why' not in Z else Z[['p','band','rel','erel','fwhm','nzp','cmed','cmad','why']].round(2).to_string())

# ----
R4=pd.DataFrame([dig12.work((V+'old2/607170p.fits','g',dict(center=False,lo=16.5,hi=20.6,mg0=9)))]); print(R4.T)
# plate stacks
N2=360; pxs=.5; gg=(np.arange(N2)-N2/2+.5)*pxs; GY,GX=np.meshgrid(gg,gg,indexing='ij')  # x: +east-left => use -RA
LG=tau12.LL.copy(); LG['x']=-(LG['_RAJ2000']-RA)*3600*cosd; LG['y']=(LG['_DEJ2000']-DEC)*3600
PL={}
for r in TA[TA.mag.notna()].itertuples():
    h=fits.open(V+f'tau/TAU{r.plate}.fits')[0]; im=h.data.astype('f4'); w=WCS(h.header); lo=median_filter if 0 else None
    from scipy.ndimage import median_filter as mf, zoom
    lo=zoom(mf(im[::8,::8],9),8,order=1)[:im.shape[0],:im.shape[1]]; d=im-lo
    ra=RA-GX/3600/cosd; de=DEC+GY/3600; px,py=w.all_world2pix(ra,de,0); q=map_coordinates(d,[py+r.dy/r.pix,px+r.dx/r.pix],order=1)
    if np.percentile(q,99.8)-np.median(q)<-(np.percentile(q,.2)-np.median(q)): q=-q
    PL[r.plate]=(r.year_start,q)
print(len(PL)); pickle.dump(PL,open(CA+'plates.pkl','wb'))
allp=np.array([q for _,q in PL.values()]); refp=np.median([q/np.percentile(q,99.5) for q in allp],0)
def fitscale(q): 
    m=refp>np.percentile(refp,90); return (q[m]*refp[m]).sum()/(refp[m]**2).sum()
sc={k:fitscale(q) for k,(y,q) in PL.items()}; noise={k:np.std(q/sc[k]-refp) for k,(y,q) in PL.items()}
seas=lambda y: '1963' if y<1965 else '1969' if y<1971 else '1985' if y<1986 else 'Aug-Nov 1986' if y<1987 else '1989' if y<1990 else '1992' if y<1993 else '1994-96'
G={}
for k,(y,q) in PL.items(): G.setdefault(seas(y),[]).append(k)
apw=lambda x,y,ra=2.: np.clip((ra-np.hypot(GX-x,GY-y))/pxs+.5,0,1)
def pf(S,x,y):
    r=np.hypot(GX-x,GY-y); return (S*apw(x,y)).sum()-np.median(S[(r>5)&(r<10)])*apw(x,y).sum()
# controls: LGGS entries with combined B like the target's, away from edges
Bm=LG.B.values; P=np.c_[LG.x,LG.y]; Tt=cKDTree(P) if 'cKDTree' in globals() else __import__('scipy.spatial',fromlist=['x']).cKDTree(P)
f=np.where(np.isfinite(Bm),10**(-.4*(np.nan_to_num(Bm,nan=30)-20)),0); tot=lambda x,y: f[Tt.query_ball_point([x,y],1.6)].sum()
t0=10**(-.4*(19.57-20)); C=[(a,b) for a,b,m in zip(LG.x,LG.y,Bm) if abs(a)<78 and abs(b)<78 and np.hypot(a,b)>5 and m<20.3 and .7<tot(a,b)/t0<1.4 and m==min(Bm[Tt.query_ball_point([a,b],1.6)])]; print('controls',len(C),'target total B',round(20-2.5*np.log10(tot(0,0)),2))
for s,ks in G.items():
    wt=np.array([1/noise[k]**2 for k in ks]); S=sum(w_*PL[k][1]/sc[k] for w_,k in zip(wt,ks))/wt.sum(); rest=[k for k in PL if k not in ks]; wr=np.array([1/noise[k]**2 for k in rest]); Rr=sum(w_*PL[k][1]/sc[k] for w_,k in zip(wr,rest))/wr.sum()
    a,b=pf(S,0,0),pf(Rr,0,0); c=np.array([[pf(S,*z),pf(Rr,*z)] for z in C]); ok=c[:,1]>0.3*np.median(c[:,1]); rt=c[ok,0]/c[ok,1]
    print(s,len(ks),'target season',round(a,2),'rest',round(b,2),'ratio %.2f'%(a/b),'| controls ratio med %.2f, sd %.2f, 5-95%% %.2f-%.2f, n=%d'%(np.median(rt),1.48*np.median(abs(rt-np.median(rt))),*np.percentile(rt,[5,95]),ok.sum()),'| control brightness med %.2f 16-84%% %.2f-%.2f'%(np.median(c[:,0]),*np.percentile(c[:,0],[16,84])))

# ----
BH=pd.read_csv(CA+'brightness_history.csv'); print(BH.columns.tolist(),len(BH)); print(BH.head(3).to_string())
bp=pd.read_csv('/mnt/project-files/vanish-hunt-12/brightness_by_period.csv'); print(bp.to_string())
L_=pd.read_pickle(CA+'lco_phot.pkl'); print(type(L_)); print(pd.read_csv('/mnt/project-files/vanish-hunt-12/las_cumbres_photos.csv').tail(45).to_string())
zn=pd.read_csv('/mnt/project-files/vanish-hunt-12/ztf_nights.csv'); print(zn.columns.tolist(), len(zn)); print(zn.tail(40).to_string())

# ----
from scipy.spatial import cKDTree
print(BH[(BH.year>2023.6)].to_string())
LC=pd.read_csv('/mnt/project-files/vanish-hunt-12/las_cumbres_photos.csv'); print(LC.columns.tolist())
yc=[c for c in LC.columns if LC[c].dtype==float and LC[c].between(2005,2027).all()][0]; q=LC[(LC[yc]>2025.6)&(LC[yc]<2026.5)].sort_values(yc); print(q[[yc]+list(LC.columns[:5])+[LC.columns[-1]]].round(2).to_string())

# ----
far=cKDTree(P[(np.nan_to_num(Bm,nan=99)<21.5)|(LG.Vmag.values<21)])
S=sum(PL[k][1]/sc[k]/noise[k]**2 for k in PL)/sum(1/noise[k]**2 for k in PL); Bv=LG.B.values; rng=np.random.default_rng(2)
E=[]
while len(E)<400:
    a,b=rng.uniform(-75,75,2)
    if far.query([a,b])[0]>3.0: E.append(pf(S,a,b))
print('all-plate stack: target %.2f; empty places med %.2f sd %.2f p97.5 %.2f'%(pf(S,0,0),np.median(E),np.std(E),np.percentile(E,97.5)))
for lo,hi in((18.8,19.2),(19.2,19.6),(19.6,20),(20,20.5),(20.5,21),(21,21.5)):
    c=[]
    for i in range(len(LG)):
        a,b=P[i]
        if abs(a)>78 or abs(b)>78 or not(lo<Bv[i]<hi) or abs(LG['B-V'].values[i])>2: continue
        if any(j!=i and not(Bv[j]>Bv[i]+1) for j in Tt.query_ball_point(P[i],4)): continue
        c.append(pf(S,a,b))
    print(lo,hi,len(c),np.round(np.percentile(c,[16,50,84]),2) if c else '')
rows=[]
for s,ks in sorted(G.items()):
    wt=np.array([1/noise[k]**2 for k in ks]); S1=sum(w_*PL[k][1]/sc[k] for w_,k in zip(wt,ks))/wt.sum(); e=[]; r2=np.random.default_rng(3)
    while len(e)<300:
        a,b=r2.uniform(-75,75,2)
        if far.query([a,b])[0]>3.0: e.append(pf(S1,a,b))
    rows.append((s,len(ks),pf(S1,0,0),np.median(e),np.percentile(e,97.5),np.mean(np.array(e)>=pf(S1,0,0))))
print(pd.DataFrame(rows,columns='season plates target empty_med empty_975 p'.split()).round(3).to_string())

# ----
def grab(o):
    for h in fits.open(V+f'full/{o}p.fits.fz')[1:]:
        w=WCS(h.header); x,y=w.all_world2pix(RA,DEC,0); n2,n1=h.shape
        if 30<x<n1-30 and 30<y<n2-30: d=np.asarray(h.data,np.float32); return d,w
def onsky(d,w,ddx=0,ddy=0,fw=1.0):
    ra=RA-GX/3600/cosd; de=DEC+GY/3600; px,py=w.all_world2pix(ra,de,0); s=np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3600
    g=gaussian_filter(d,fw/2.355/s); return map_coordinates(g,[py+ddy/s,px+ddx/s],order=1,cval=np.nan)
def align(q,ref):
    A=hp2(np.nan_to_num(q)); B=hp2(ref); c=np.fft.fftshift(np.fft.irfft2(np.fft.rfft2(A)*np.conj(np.fft.rfft2(B)),s=A.shape)); j=np.unravel_index(c.argmax(),c.shape); return (j[1]-N2//2)*pxs,(j[0]-N2//2)*pxs,c.max()/c.std()
hp2=lambda z:(lambda y:gaussian_filter(y,2)-gaussian_filter(y,8))(np.clip(z,None,np.percentile(z,99)))
SY={}
for o in('649899','572848'):
    d,w=grab(o); q=onsky(d,w); med=np.nanmedian(q); q=np.where(np.isfinite(q),q,med); ax_,ay_,sn=align(q-med,S); print(o,'offset',ax_,ay_,round(sn,1),'missing',np.isnan(onsky(d,w)).mean().round(3))
    ra=RA-(GX+ax_)/3600/cosd; de=DEC+(GY+ay_)/3600
    px,py=w.all_world2pix(ra,de,0); q=map_coordinates(gaussian_filter(d,2),[py,px],order=1,cval=np.nan); SY[o]=np.where(np.isfinite(q),q,np.nanmedian(q))-np.nanmedian(q)
bestf=None
from scipy.stats import spearmanr
rest_pts=[(a,b) for a,b,m,c in zip(LG.x,LG.y,Bv,LG['B-V'].values) if abs(a)<78 and abs(b)<78 and m<21 and abs(c)<2 and np.hypot(a,b)>8]
pvS=np.array([pf(S,a,b) for a,b in rest_pts])
for o in SY:
    for fw in(2,2.5,3,3.5,4):
        y=gaussian_filter(SY[o],fw/2.355/pxs); v=np.array([pf(y,a,b) for a,b in rest_pts]); r=spearmanr(v,pvS)[0]
        if bestf is None or r>bestf[0]: bestf=(r,o,fw)
        print(o,fw,round(r,3),end=' ; ')
print(bestf)

# ----
def season_test(S1,o='649899',fw=3.0):
    y=gaussian_filter(SY[o],fw/2.355/pxs); v=np.array([pf(y,a,b) for a,b in rest_pts]); p=np.array([pf(S1,a,b) for a,b in rest_pts])
    r=np.hypot(GX,GY); y0=SY[o]; tot_=(y0*apw(0,0,3.)).sum()-np.median(y0[(r>4)&(r<7)])*apw(0,0,3.).sum()  # blend light in 3"
    g=np.exp(-.5*(r/(1.0/2.355*1.0))**2) if 0 else np.exp(-.5*(np.hypot(GX,GY)/(1.35/2.355))**2); g/=g.sum()
    out={}
    for nm,left in(('bright',1.),('half',.5),('dark',.1)):
        yy=gaussian_filter(y0-(1-left)*.66*tot_*g,fw/2.355/pxs); vt=pf(yy,0,0); k=np.argsort(abs(v-vt))[:31]; 
        # local straight line
        A=np.c_[v[k]-vt,np.ones(len(k))]; c,*_=np.linalg.lstsq(A,p[k],rcond=None); res=p[k]-A@c; out[nm]=(vt,c[1],1.4826*np.median(abs(res-np.median(res))))
    return pf(S1,0,0),out
rows=[]
def mk(ks): wt=np.array([1/noise[k]**2 for k in ks]); return sum(w_*PL[k][1]/sc[k] for w_,k in zip(wt,ks))/wt.sum()
GG=dict(sorted(G.items())); GG['all plates']=list(PL)
for o in SY:
  for s,ks in GG.items():
    m,out=season_test(mk(ks),o); b,dk,h_=out['bright'],out['dark'],out['half']; rows.append((o,s,len(ks),m,b[1],b[2],h_[1],dk[1],dk[2],(m-b[1])/b[2],(m-dk[1])/dk[2]))
print(pd.DataFrame(rows,columns='ref season n measured pred_bright sd pred_half pred_dark sd_dark sig_from_bright sig_from_dark'.split()).round(2).to_string())
