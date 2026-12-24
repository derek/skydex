
import sys; sys.path.insert(0,'.cache'); import lco16; from lco16 import *; import glob,gzip,pickle; from multiprocessing import Pool; from astropy.nddata import Cutout2D
lco16.ISO=20.0
RA,DE=49.449283,-66.496438; cd=np.cos(np.radians(DE))
cat=pd.read_pickle('.cache/AL_NGC1313.pkl')[['ra','dec','mr','mg']].copy(); cat['gr']=(cat.mg-cat.mr).clip(-1,3); cat.loc[~np.isfinite(cat.gr),'gr']=.6; cat['r']=cat.mr; cat['g']=cat.mg.where(cat.mg<27); cat['i']=cat.mr-(.1+.45*cat.gr); cat['z']=cat.mr-(.1+.65*cat.gr)
h=pd.read_pickle('.cache/hsc1313.pkl'); h['d']=np.hypot((h.MatchRA-RA)*cd,h.MatchDec-DE)*3600; V=h.A_F555W.fillna(27); I=h.A_F814W.fillna(27); h['rr']=I+.35*(V-I).clip(-.3,3); h=h[(h.d<9)&((h.rr<24.2)|(h.d<.3))]
N=pd.DataFrame(dict(ra=h.MatchRA,dec=h.MatchDec,gr=((V-I)*.8)[h.index].clip(-.5,2.6)))
for b in 'griz': N[b]=22.95
N['hst']=h.A_F814W; cat=cat[np.hypot((cat.ra-RA)*cd,cat.dec-DE)*3600>9]; cat=pd.concat([cat,N],ignore_index=True)
d=np.hypot((cat.ra-RA)*cd,cat.dec-DE)*3600; T=[dict(name='star',row=int(d.idxmin()))]; T+=[dict(name='nbr',row=int(k)) for k in cat[(d>.8)&(d<1.0)].index]
c=cat[(cat.mr>20)&(cat.mr<21.8)&(cat.gr>1.1)&(d<240)&(d>9)]; T+=[dict(name=f'ctl{k}',row=int(k)) for k in c.index[:40]]; T=pd.DataFrame(T); T['gr']=cat.gr.values[T.row]
def job(a):
    kind,p,f,yr,lab=a
    try:
        if kind=='dec': H=[q for q in fits.open(io.BytesIO(gzip.decompress(open(p,'rb').read()))) if q.data is not None and q.data.ndim==2][0]; im=np.array(H.data,float); w=WCS(H.header)
        elif kind=='lco': H=[k for k in fits.open(p) if k.data is not None and k.data.ndim==2][0]; im=np.array(H.data,float); w=WCS(H.header); im[im<-1e3]=np.nan
        else:
            H=[k for k in fits.open(p,memmap=True) if k.data is not None and k.data.ndim==2][0]; w=WCS(H.header); x,y=w.all_world2pix(RA,DE,0); q=Cutout2D(H.data,(float(x),float(y)),(2800,2800),wcs=w,mode='partial',fill_value=np.nan); im=np.array(q.data,float); w=q.wcs; bad=im==0; im=im*(3e4/np.nanpercentile(im,99.99)); im[bad]=np.nan
        o=psfphot(im,w,cat,T,f)
        if o is None: return lab,f,yr,None
        return lab,f,yr,o
    except Exception as x: return lab,f,yr,repr(x)[:200]
J=[]
R=pickle.load(open('.cache/dec_n1313.pkl','rb'))
for q in R: e=q[0]; J.append(('dec',f".cache/ccd/{e['ex']}_{e['ccd']}.fits.gz",e['f'],2000+(e['mjd']-51544.5)/365.25,'DECam'))
L=pd.read_pickle('.cache/lco/list_NGC1313.pkl'); L=L[((L.tel=='2m0')|(L.tel=='1m0'))&L.flt.isin(['rp','ip','gp'])]; 
for r in L.itertuples():
    p='.cache/lco/'+r.base+'.fz'
    if not os.path.exists(p): fetch(r)
    t=pd.Timestamp(r.date); J.append(('lco',p,BF[r.flt],t.year+(t.dayofyear-1)/365.25,'LCO '+r.tel))
J+=[('vst','.cache/vst/NGC1313_r.fits','r',2023.95,'VST'),('vst','.cache/vst/NGC1313_g.fits','g',2023.95,'VST')]
if __name__=='__main__':
    with Pool(4) as P: O=P.map(job,J,chunksize=1)
    pickle.dump(O,open('.cache/scene1313.pkl','wb')); base={}
    for lab,f,yr,o in O:
        if o is None or isinstance(o,str): print(lab,f,round(yr,2),o); continue
        v={a:(x,s) for a,x,s in o[0]}; 
        for k,(x,s) in v.items():
            if k[:3]=='ctl' and lab=='DECam': base.setdefault((f,k),[]).append(x)
    base={k:np.median(v) for k,v in base.items()}
    for lab,f,yr,o in sorted([q for q in O if q[3] is not None and not isinstance(q[3],str)],key=lambda q:(q[1],q[2])):
        v={a:(x,s) for a,x,s in o[0]}; rat=[v[k][0]/base[(f,k)] for k in v if k[:3]=='ctl' and base.get((f,k),0)>1]; m=o[1]
        print(f,round(yr,3),lab,'star %.2f+-%.2f nbr %.2f+-%.2f'%(*v.get('star',(9e9,0)),*v.get('nbr',(9e9,0))),'ctl %.2f sd %.2f n%d'%(np.nanmedian(rat) if rat else -1,1.4826*np.nanmedian(abs(np.array(rat)-np.nanmedian(rat))) if rat else -1,len(rat)),'fw %.2f sc %.2f'%(m['fwhm'],m['scat']))
