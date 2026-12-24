# Cells of the closer look, in the order they ran. They expect downloaded files in .cache/ and are here to show the method;
# recheck.py recomputes the numbers from the tables without any download.

# --- Check the 2024 Be list, Gaia star parameters and the host cluster
for q in ['J/A+A/682/A59']:
    for o in O:
        if q in o[0]: print(o[:2])
    t=requests.get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv',params={'-source':q,'-out.max':'3','-out':'*'},timeout=60).text; print(t[:3500])
    t=requests.get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/A%2BA/682/A59&-c=279.0587-8.6591&-c.rs=5&-out=*',timeout=60).text; print(len([l for l in t.splitlines() if l and l[0]!='#']))
# Gaia DR3 parameters of the star
q="SELECT teff_gspphot,teff_esphs,logg_esphs,ag_esphs,spectraltype_esphs,teff_esphs_uncertainty,classlabel_espels,ew_espels_halpha FROM gaiadr3.astrophysical_parameters WHERE source_id=4156421787156742912"
for u in ['https://gea.esac.esa.int/tap-server/tap/sync','https://gaia.ari.uni-heidelberg.de/tap/sync']:
    try: print(u, requests.get(u,params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q),timeout=30).text[:600])
    except Exception as e: print(u,repr(e)[:100])
# cluster
def vz(src,out='*',**k):
    tt=requests.get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv',params={'-source':src,'-out.max':'unlimited','-out':out,**k},timeout=80).text; l=[q for q in tt.split('\n') if q and q[0]!='#']
    return pd.DataFrame([x.split('\t') for x in l[3:]],columns=l[0].split('\t'))
c=vz('J/A+A/686/A42/clusters',out='**',Name='CWNU_1388'); print({k:v for k,v in c.iloc[0].items() if v.strip()} if len(c) else 'none')
m=vz('J/A+A/686/A42/members',out='Name,GaiaDR3,RA_ICRS,DE_ICRS,Plx,Gmag,BP-RP,Prob,Mass50',Name='CWNU_1388'); print(len(m)); m.to_csv('.cache/members.csv',index=False); print(m.sort_values('Gmag',key=lambda s:pd.to_numeric(s,errors='coerce')).head(15).to_string())

# --- Load the 2026 all-sky list of 3,300 disc-changing stars as a comparison sample
C=['1597602']
b=pd.read_csv('.cache/bet_table.csv'); 
import zipfile,io
zf=zipfile.ZipFile('.cache/wise_lc.zip'); N=[n for n in zf.namelist() if n.endswith('.csv')]; d0=pd.read_csv(io.BytesIO(zf.read(N[0]))); print(len(N),d0.head(3).to_string())
cd=[c for c in d0.columns]; res=[]
for n in N:
    d=pd.read_csv(io.BytesIO(zf.read(n))); res.append((n.split('/')[-1][:-4],d))
print(len(res)); LCB=dict(res)

# --- Fetch neighbour stars as a control, newer ZTF data and sky photos
def job(a):
    n,u,pp=a; er=''
    for k in range(4):
        try:
            r=requests.get(u,params=pp,timeout=80); 
            if r.status_code==200 and len(r.content)>300: open('.cache/look/'+n,'wb').write(r.content); return n,len(r.content),r.text[:90]
            er=(r.status_code,r.text[:100])
        except Exception as e: er=repr(e)[:90]
        time.sleep(2)
    return n,er
box=f"contains(point('ICRS',ra,dec),circle('ICRS',{RA},{DE},0.13))=1"
J=[('nb_neo.csv','https://irsa.ipac.caltech.edu/TAP/sync',dict(FORMAT='csv',QUERY=f"select ra,dec,mjd,w1mpro,w2mpro,cc_flags,allwise_cntr from neowiser_p1bs_psd where {box} and w1mpro<10.3 and w1mpro>6.5 and qual_frame>0")),
   ('nb_all.csv','https://irsa.ipac.caltech.edu/TAP/sync',dict(FORMAT='csv',QUERY=f"select ra,dec,mjd,w1mpro,w2mpro,cc_flags from allsky_4band_p1bs_psd where {box} and w1mpro<10.3 and w1mpro>6.5")),
   ('ztf_nb.txt',f'https://db.ztf.snad.space/api/v3/data/latest/circle/full/json',dict(ra=RA,dec=DE,radius_arcsec=150)),
   ('ztf_irsa.csv','https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves',dict(POS=f'CIRCLE {RA} {DE} 0.0006',FORMAT='csv')),
   ('dss.jpg',f'https://alasky.cds.unistra.fr/hips-image-services/hips2fits?hips=CDS%2FP%2FDSS2%2Fcolor&ra={RA}&dec={DE}&fov=0.3&width=900&height=900&projection=TAN&format=jpg',{}),
   ('glimpse.jpg',f'https://alasky.cds.unistra.fr/hips-image-services/hips2fits?hips=CDS%2FP%2FSPITZER%2Fcolor&ra={RA}&dec={DE}&fov=0.15&width=900&height=900&projection=TAN&format=jpg',{}),
   ('ps1.jpg',f'https://alasky.cds.unistra.fr/hips-image-services/hips2fits?hips=CDS%2FP%2FPanSTARRS%2FDR1%2Fcolor-i-r-g&ra={RA}&dec={DE}&fov=0.05&width=900&height=900&projection=TAN&format=jpg',{})]
with ThreadPoolExecutor(7) as ex:
    for x in ex.map(job,J): print(x)

# --- WISE history, comparison with the 3,300-star list, and neighbour control
import warnings; warnings.filterwarnings('ignore')
# ---- WISE by visit for star
def gat(c):
    import importlib; sys.path.insert(0,'.cache'); import hunt3 as h
    return h.gator(c,RA,DE,'ra,dec,mjd,w1mpro,w1sigmpro,w2mpro,w2sigmpro,cc_flags',3)
with ThreadPoolExecutor(3) as ex: wd=pd.concat([d for d in ex.map(gat,['allsky_4band_p1bs_psd','neowiser_p1bs_psd']) if len(d)])
yr=lambda m:2000+(m-51544.5)/365.25
wd['ep']=((yr(wd.mjd)-2010)*2)//1; W_=wd.groupby('ep').agg(mjd=('mjd','median'),n=('ra','size'),w1=('w1mpro','median'),s1=('w1mpro','std'),w2=('w2mpro','median'),s2=('w2mpro','std')).reset_index(); W_['yr']=yr(W_.mjd); W_.to_csv('star_wise_by_visit.csv',index=False)
print(wd.cc_flags.str[:2].value_counts().to_dict(), 'ptp', W_.w1.max()-W_.w1.min(), W_.w2.max()-W_.w2.min(), 'colour ptp',(W_.w1-W_.w2).max()-(W_.w1-W_.w2).min())
print('corr', np.corrcoef(W_.w1,W_.w1-W_.w2)[0,1])
# compare with 3300
P=[]
for n,d in LCB.items():
    d=d.dropna(subset=['w1mpro_ep']); P.append((n,d.w1mpro_ep.max()-d.w1mpro_ep.min(), d.w2mpro_ep.max()-d.w2mpro_ep.min(), (d.w1mpro_ep.iloc[-1]-d.w1mpro_ep.min())))
P=pd.DataFrame(P,columns=['name','w1','w2','end']); print(P.sort_values('w1').tail(5).to_string(), (P.w1>2.3).sum(), (P.w2>2.7).sum(), P.w2.max(), P[['w1','w2']].median().tolist())
P.to_csv('.cache/bet_ptp.csv',index=False)
# ---- neighbours
for f in ['nb_neo.csv','nb_all.csv','ztf_nb.txt','ztf_irsa.csv']: print(f, os.path.exists('.cache/look/'+f) and os.path.getsize('.cache/look/'+f))
d=pd.read_csv('.cache/look/nb_neo.csv'); a=pd.read_csv('.cache/look/nb_all.csv'); d=d[~d.cc_flags.astype(str).str[:2].str.contains('[DPHO]')]
from scipy.spatial import cKDTree
d['x']=(d.ra-RA)*np.cos(np.radians(DE))*3600; d['y']=(d.dec-DE)*3600; d['yr']=yr(d.mjd)
k=np.round(d.x/2).astype(int)*100000+np.round(d.y/2).astype(int); 
from scipy.cluster.hierarchy import fcluster
q=d[(d.yr<2015)].sort_values('mjd'); cen=[]
T=None
for x,y in zip(q.x,q.y):
    if not cen or min((x-u)**2+(y-v)**2 for u,v in cen)>16: cen.append((x,y))
T=cKDTree(cen); dd,ii=T.query(d[['x','y']].values); d['id']=np.where(dd<4,ii,-1); d=d[d.id>=0]
rows=[]
for i,g in d.groupby('id'):
    A=g[g.yr<2021]; B=g[g.yr>2023]
    if len(A)>40 and len(B)>15: rows.append((i,cen[i][0],cen[i][1],A.w1mpro.median(),A.w2mpro.median(),B.w1mpro.median()-A.w1mpro.median(),B.w2mpro.median()-A.w2mpro.median(),len(A),len(B)))
NB=pd.DataFrame(rows,columns=['id','dx_arcsec','dy_arcsec','w1','w2','dw1','dw2','n_before','n_after']); NB['sep']=np.hypot(NB.dx_arcsec,NB.dy_arcsec); st=NB[NB.sep<4]; o=NB[NB.sep>=4]; print(st.to_string()); print(len(o),o[['dw1','dw2']].describe().round(3).to_string()); print(o.sort_values('dw1').tail(4).to_string()); NB.to_csv('neighbour_stars_wise.csv',index=False)

# --- Light lost by colour: hot gas against dust, and timing of the fade in each colour

import numpy as np, pandas as pd, os
os.makedirs('.cache',exist_ok=True)
C=os.environ['CS_WORKDIR']+'/.cache/'
v=pd.read_csv('star_wise_by_visit.csv') if os.path.exists('star_wise_by_visit.csv') else None
print(v[['yr','n','w1','w2']].round(3).to_string())
zi=pd.read_csv(C+'look/ztf_irsa.csv'); zi=zi[(zi.catflags<32768)]
zi['yr']=2018+(zi.mjd-58119)/365.25
for f in 'zg','zr','zi':
    q=zi[zi.filtercode==f]; print(f,len(q)); print(q.groupby((q.yr*2).astype(int)/2).mag.agg(['median','std','size']).round(3).T.to_string())
sx=pd.read_csv(C+'spherex_star.csv'); print(sx.describe().round(3).to_string())
b=[.74,.85,1,1.15,1.35,1.55,1.75,2,2.3,2.7,3.1,3.5,3.9,4.3,4.7,5.0]
g=sx.groupby(pd.cut(sx.lam_um,b)); print(pd.DataFrame(dict(l=g.lam_um.median(),f=g.flux_mJy.median(),s=g.flux_mJy.std(),n=g.size(),c=g.control_mJy.median())).round(3))


# --- Light lost by colour, corrected for dust; bare star fit; half-fade times

from scipy.optimize import least_squares
h,k,c=6.626e-34,1.381e-23,2.998e8
def B(l,T): x=h*c/(l*1e-6*k*T); return (1/l**3)/(np.expm1(x))
# extinction A(l)/A_V, Wang & Chen 2019 (optical polynomial, IR power law, then flat mid-IR values)
def kext(l,law='WC'):
    l=np.atleast_1d(np.asarray(l,float)); Y=1/l-1.82
    opt=1+.7499*Y-.1086*Y**2-.08909*Y**3+.02905*Y**4+.01069*Y**5+.001707*Y**6-.001002*Y**7
    ir=.3722*l**-2.07; a=np.where(l<1,opt,ir)
    aK=.3722*2.16**-2.07; mid=np.interp(l,[2.9,3.35,3.55,4.49,4.6,5.0],[max(.3722*2.9**-2.07,.05),.039,.037,.026,.026,.025]); return np.where(l>2.9,mid,a)
# zero points (Jy) and wavelengths
Z=dict(g=(.472,3631),r=(.634,3631),J=(1.235,1594),H=(1.662,1024),K=(2.159,666.7),W1=(3.35,309.54),W2=(4.60,171.787))
bef=dict(g=15.007,r=12.886,J=9.621,H=9.023,K=8.541,W1=7.65,W2=7.31)
aft_z=dict(g=15.586,r=13.777,W1=9.95,W2=9.99)
F=lambda m,b:Z[b][1]*10**(-.4*m)*1e3
g_=sx.groupby(pd.cut(sx.lam_um,[1.17,1.31,1.52,1.78,2.0,2.32,3.18,3.55,4.35,4.85]),observed=True); 
aj=np.median(sx[(sx.lam_um>1.17)&(sx.lam_um<1.31)].flux_mJy); ah=np.median(sx[(sx.lam_um>1.52)&(sx.lam_um<1.78)].flux_mJy); ak=np.median(sx[(sx.lam_um>2.03)&(sx.lam_um<2.30)].flux_mJy)
aft={b:F(m,b) for b,m in aft_z.items()}; aft.update(J=aj,H=ah,K=ak)
print({b:round(v,2) for b,v in aft.items()}); print('drop mag',{b:round(2.5*np.log10(F(bef[b],b)/aft[b]),2) for b in Z})
bands=list(Z); L=np.array([Z[b][0] for b in bands]); fa=np.array([aft[b] for b in bands]); fb=np.array([F(bef[b],b) for b in bands])
for T in (10000,13000,16000,20000,25000):
    f=lambda p:(np.log(fa)-p[0]-np.log(B(L,T)/B(2.16,T))+.921*p[1]*kext(L))/.05
    s=least_squares(f,[3,5]); print(T,'A_V',round(s.x[1],2),'chi2',round(2*s.cost,1),'resid mag',np.round(s.fun*.05*1.0857,2))
AV=5.0
for T,A in ((10000,4.6),(16000,4.9),(20000,5.0)):
    pass
f=lambda p:(np.log(fa)-p[0]-np.log(B(L,16000)/B(2.16,16000))+.921*p[1]*kext(L))/.05
s=least_squares(f,[3,5]); AV=s.x[1]
ex=(fb-fa)*10**(.4*AV*kext(L)); st=fa*10**(.4*AV*kext(L)); st0=np.exp(s.x[0])*B(L,16000)/B(2.16,16000)
print(pd.DataFrame(dict(band=bands,lam=L,before=fb,after=fa,lost=fb-fa,lost_dered=ex,star_dered=st,ratio=(fb-fa)/fa)).round(3).to_string())
sl=np.polyfit(np.log10(L),np.log10(ex),1); print('slope lost light Fnu~lam^',sl[0]); sl2=np.polyfit(np.log10(L[2:]),np.log10(ex[2:]),1); print('IR slope',sl2[0], 'star',np.polyfit(np.log10(L[2:]),np.log10(st0[2:]),1)[0])
# single-temperature source for lost light
def fitT(sel,err=.10):
    f=lambda p:(np.log(ex[sel])-p[0]-np.log(B(L[sel],np.exp(p[1]))))/err
    best=min((least_squares(f,[5,np.log(t)]) for t in (1500,4000,9000)),key=lambda s:s.cost); return np.exp(best.x[1]),2*best.cost,best.fun*err*1.0857
for n,sel in(('all',np.arange(7)),('IR',np.arange(2,7)),('KW',np.arange(4,7))): print(n,fitT(sel))
print('dust 1500 K scaled to K gives r flux lost',ex[4]*B(.634,1500)/B(2.159,1500),'seen',ex[1], ' 2000K',ex[4]*B(.634,2000)/B(2.159,2000))
# dust veil test: dimming ratios
d=2.5*np.log10(fb/fa); print('fade/AV-law', (d/kext(L)).round(1))
# half fade times
def half(t,m,a,b): 
    fl=10**(-.4*np.array(m)); lo,hi=10**(-.4*b),10**(-.4*a); fr=(fl-lo)/(hi-lo); out=[]
    for th in(.9,.5,.1):
        i=[j for j in range(len(fr)-1) if fr[j]>=th>fr[j+1]][-1]; out.append(round(t[i]+(fr[i]-th)/(fr[i]-fr[i+1])*(t[i+1]-t[i]),2))
    return out
for f,a,b in(('zg',15.007,15.587),('zr',12.888,13.782)):
    q=zi[zi.filtercode==f]; e=q.groupby((q.yr*4).astype(int)/4).agg(yr=('yr','median'),mag=('mag','median')); print(f,'90/50/10% left:',half(e.yr.values,e.mag.values,a,b))
w=v[v.yr>2018]
for b,hi in(('w1',7.64),('w2',7.31)): print(b,half(w.yr.values,w[b].values,hi,v[b].iloc[-1]))


# --- Neighbour stars as a control in ZTF-free data: WISE control near the star, and same fade test on the largest list stars

nb=pd.read_csv('neighbour_stars_wise.csv'); q=nb[(nb['sep']>3)&(nb.w1>6.8)&(nb.w1<10.5)]
print(len(q),'neighbours', q.dw1.abs().max(), q.dw2.abs().max(), (q.dw1.abs()>.2).sum(), q[['dw1','dw2']].quantile([.05,.5,.95]).round(3).to_string())
cl=nb[(nb['sep']>3)&(nb['sep']<150)]; print('within 150 arcsec',len(cl),cl.dw1.abs().max(),cl.dw2.abs().max(), cl['sep'].min())
b=pd.read_csv(C+'bet_ptp.csv'); print(len(b),b.columns.tolist()); print(b.describe().round(2).to_string())
bb=b[b.w1>1.7]; print(bb)
import json
# ptp of star the same way
print('star ptp',v.w1.max()-v.w1.min(),v.w2.max()-v.w2.min(), 'rank W1',(b.w1>=v.w1.max()-v.w1.min()).sum(),'W2',(b.w2>=v.w2.max()-v.w2.min()).sum())
tel=v[v.yr<2018]; print('W1 scatter 2014-17',tel.w1[1:].std(),'range',tel.w1.min(),tel.w1.max())


# --- ZTF neighbours as a control, and the state of saved WISE and sky pictures

import requests, pickle, io
def snad(ra,dec,r=55,dr='dr23'):
    for d in ('latest','dr23'):
        try:
            x=requests.get(f'https://db.ztf.snad.space/api/v3/data/{d}/circle/full/json',params=dict(ra=ra,dec=dec,radius_arcsec=r),timeout=40)
            if x.ok: return x.json()
        except Exception as e: print(e)
J=snad(279.0587375,-8.6590782)
rows=[]
for oid,o in (J or {}).items():
    m=o['meta']; l=pd.DataFrame(o['lc']); 
    if m['filter'] not in('zg','zr') or len(l)<60 : continue
    l['yr']=2018+(l.mjd-58119)/365.25; b4=l[l.yr<2019.5].mag; af=l[l.yr>2023.0].mag
    if len(b4)>8 and len(af)>8: rows.append(dict(oid=oid,filter=m['filter'],ra=m['coord']['ra'],dec=m['coord']['dec'],before=b4.median(),after=af.median(),change=af.median()-b4.median(),n_before=len(b4),n_after=len(af)))
nz=pd.DataFrame(rows); print(len(J or {}),len(nz)); 
if len(nz):
    nz['sep']=np.hypot((nz.ra-279.05874)*.9886,nz.dec+8.65908)*3600; nz.to_csv('neighbour_stars_ztf.csv',index=False); print(nz.sort_values('sep').round(3).head(6).to_string()); q=nz[(nz['sep']>3)&(nz.before<18)]; print(len(q),q.groupby('filter').change.describe().round(3).to_string())
n=pickle.load(open(C+'nw24.pkl','rb')); print(type(n),len(n)); k=list(n)[:4] if isinstance(n,dict) else n[:1]; print(k); 
v0=n[k[0]] if isinstance(n,dict) else n[0]; print(type(v0), getattr(v0,'shape',None) or [type(x) for x in v0] if not isinstance(v0,np.ndarray) else v0.shape)

