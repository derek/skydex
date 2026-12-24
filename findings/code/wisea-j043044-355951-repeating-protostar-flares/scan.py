# compare one SPHEREx detector-5 picture (3.8-4.4 um) with what NEOWISE's last year (2023-24) predicts
import sys,os,re,io,time,glob,requests,numpy as np,pandas as pd,healpy as hp,warnings
from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import uniform_filter,median_filter,maximum_filter,map_coordinates,zoom
warnings.filterwarnings('ignore'); B='https://nasa-irsa-spherex.s3.us-east-1.amazonaws.com/'; DIRS={}
def key(u):
    if u.startswith('qr'): return u
    rel,wk,pt,ob=re.search(r'spherex_(\w+)\?(\w+_\w+)_(\d+_\d)/(D\d)',u).groups() if False else re.search(r'spherex_(\w+)\?(\d+W\d+_\w+?)_(\d{4}_\d)/(D\d)',u).groups()
    if (rel,wk) not in DIRS:
        t=requests.get(B,params={'list-type':2,'delimiter':'/','prefix':f'{rel}/level2/{wk}/'},timeout=30).text; DIRS[rel,wk]=[p for p in re.findall('<Prefix>([^<]*)',t) if 'l2b' in p]
    for p in DIRS[rel,wk]:
        v=p.split('/')[-2]; k=f'{p}{ob[1]}/level2_{wk}_{pt}{ob}_spx_{v}.fits'
        if requests.head(B+k,timeout=30).status_code==200: return k
def get(u):
    for i in range(4):
        try:
            k=key(u); return fits.open(io.BytesIO(requests.get(B+k,timeout=90).content),memmap=False)
        except Exception as e: er=e; time.sleep(1+i)
    raise er
F1,F2=309.54e3,171.79e3
def stars(ra,de,rad=2.6):
    p=hp.query_disc(32,hp.ang2vec(ra,de,lonlat=True),np.radians(rad),inclusive=True,nest=True); fs=[f'./base/11_{i}.pkl' for i in p]
    ok=[i for i,f in zip(p,fs) if os.path.exists(f)]; return ok,pd.concat([pd.read_pickle(f'./base/11_{i}.pkl') for i in ok],ignore_index=True) if ok else None
def model(h,s,lam_of,w,shape=(2040,2040)):
    x,y=w.all_world2pix(s.ra.values,s.dec.values,0,quiet=True) if True else 0
    m=(x>-4)&(y>-4)&(x<2043)&(y<2043); x,y,s=x[m],y[m],s[m]; lam=lam_of(x,y)
    f1=F1*10**(-.4*np.where(np.isfinite(s.w1),s.w1,s.w2+1)); f2=F2*10**(-.4*s.w2.values); a=np.log(f2/f1)/np.log(4.6/3.35); f=f2*(lam/4.6)**np.clip(a,-3,6)
    e=h['EPSF'].data; E=np.array(e['EPSF'],float).reshape(-1,33,33); xc,yc=e['XCENTER'],e['YCENTER']; zx=np.clip((x/97.142857).astype(int),0,20); zy=np.clip((y/97.142857).astype(int),0,20); z=zy//4*4*21+zx//4*4   # nearest of 6x6 zones
    ix,iy=np.round(x).astype(int),np.round(y).astype(int); P=np.zeros(shape); 
    for dy in range(-3,4):
        for dx in range(-3,4):
            u=(ix+dx-x)*5+16; v=(iy+dy-y)*5+16; val=np.zeros(len(x))
            iu,iv=np.floor(u).astype(int),np.floor(v).astype(int); fu,fv=u-iu,v-iv
            for (a1,b1,wt) in ((0,0,(1-fu)*(1-fv)),(1,0,fu*(1-fv)),(0,1,(1-fu)*fv),(1,1,fu*fv)):
                q=(iu+a1>=0)&(iu+a1<33)&(iv+b1>=0)&(iv+b1<33); val[q]+=wt[q]*E[z[q],iv[q]+b1,iu[q]+a1]
            px,py=ix+dx,iy+dy; q=(px>=0)&(py>=0)&(px<shape[1])&(py<shape[0]); np.add.at(P,(py[q],px[q]),(25*val*f)[q])
    return P,x,y,s,f
def scan(u,tag):
    h=get(u); I=h['IMAGE'].data.astype('f8'); H=h['IMAGE'].header; w=WCS(H); fl=h['FLAGS'].data; c=w.all_pix2world(1020,1020,0); ok,s=stars(float(c[0]),float(c[1]))
    if s is None: return None
    sr=(6.15/206265)**2; I=I*sr*1e9     # mJy per pixel (MJy/sr * sr * 1e9)
    V=np.array(h['WCS-WAVE'].data['VALUES'][0]).reshape(11,11,2)[:,:,0]; g=h['WCS-WAVE'].data['X'][0]; lam_of=lambda x,y: map_coordinates(V,[np.clip(np.asarray(y)/204,0,10),np.clip(np.asarray(x)/204,0,10)],order=1)
    P,x,y,s,f=model(h,s,lam_of,w); mask=sum(1<<q for q in (0,1,2,4,5,6,9,10,11,14,19)); bad=~np.isfinite(I)|((fl&mask)!=0); I=np.where(np.isfinite(I),I,0)
    # background: coarse median of the residual
    R=np.where(bad,np.nan,I-P); b=np.nanmedian(R[:2040,:2040].reshape(68,30,68,30).transpose(0,2,1,3).reshape(68,68,900),axis=2); b=np.nan_to_num(b,nan=np.nanmedian(b)); b=median_filter(b,3); bg=zoom(b,30,order=1,mode='nearest',grid_mode=True)
    G=~bad; D=np.where(G,I-bg,0); ng=uniform_filter(G.astype(float),3)*9; M3=uniform_filter(D,3)*9; P3=uniform_filter(np.where(G,P,0),3)*9
    # scale check on catalogue stars
    xi,yi=np.clip(np.round(x).astype(int),2,2037),np.clip(np.round(y).astype(int),2,2037); br=(ng[yi,xi]>8.5)&(s.w2.values>7.5)&(s.w2.values<9.5); rr=M3[yi[br],xi[br]]/P3[yi[br],xi[br]]; cal=np.nanmedian(rr); sc=np.nanpercentile(rr,[16,84])
    ex=M3/cal-P3; pk=(ex==maximum_filter(ex,5))&(ex>2.5)&(M3/cal>2.3*P3)&(ng>5.5)&G&(D==maximum_filter(D,3)); pk[:4]=0;pk[-4:]=0;pk[:,:4]=0;pk[:,-4:]=0
    py,px=np.where(pk); core=D[py,px]/M3[py,px]; ra,de=w.all_pix2world(px,py,0); T=fits.getval if 0 else None
    # inside a baseline patch?
    pp=hp.ang2pix(32,ra,de,nest=True,lonlat=True) if len(ra) else np.array([],int)
    o=pd.DataFrame(dict(ra=ra,dec=de,x=px,y=py,meas=M3[py,px]/cal,pred=P3[py,px],core=core,flag=[int(np.bitwise_or.reduce(fl[max(0,b-1):b+2,a-1:a+2].ravel())) for a,b in zip(px,py)],flagc=fl[py,px],lam=lam_of(px,py),inbase=np.isin(pp,ok)))
    o['url']=u; o.to_pickle(f'./sc/{tag}.pkl'); area=int(np.isin(hp.ang2pix(32,*w.all_pix2world(*np.meshgrid(np.arange(20,2040,40),np.arange(20,2040,40)),0),nest=True,lonlat=True),ok).sum())/2601
    return dict(tag=tag,n=len(s),cal=round(cal,3),lo=round(sc[0],2),hi=round(sc[1],2),cand=len(o),inb=int(o.inbase.sum()),good=int((o.inbase&(o.core<.6)).sum()),area=round(area,2))
