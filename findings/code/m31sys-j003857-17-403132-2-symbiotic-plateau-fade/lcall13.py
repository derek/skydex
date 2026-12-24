"""The pick and its comparison stars measured the same way on every blue plate and photo."""
from cfht13 import *; import tau13,glob
from astropy.io import fits
LL=comps(.1)
c=LL[(LL.B>19.45)&(LL.B<20.05)&(LL['B-V']<1.0)].copy()
T=cKDTree(np.c_[(LL['_RAJ2000']-RA)*np.cos(np.radians(DE)),LL['_DEJ2000']-DE]*np.array(3600.)); 
def iso(r):
    j=T.query_ball_point([(r['_RAJ2000']-RA)*np.cos(np.radians(DE))*3600,(r['_DEJ2000']-DE)*3600],7); return (LL.B.values[j]<r.B+2).sum()==1
c=c[c.apply(iso,axis=1)]; c['d']=np.hypot((c['_RAJ2000']-RA)*np.cos(np.radians(DE)),c['_DEJ2000']-DE)*3600; c=c[(c.d>20)&(c.d<240)].sort_values('d').head(14)
TG=[(RA,DE)]+list(zip(c['_RAJ2000'],c['_DEJ2000']))
PL=sorted(glob.glob(W+'.cache/tau/*.fits')); BL=[W+'.cache/dss/big/poss1_blue.fits',W+'.cache/dss/big/poss2ukstu_blue.fits']
def plate(a):
    k,t,f=a
    try: r=tau13.meas(f,'B',ra=t[0],de=t[1],L=LL)
    except Exception as e: return k,f.split('/')[-1],None
    return k,f.split('/')[-1],r
CF=[(W+'.cache/lggs/sym_M31F9Bm.fits','B',2000.759),(W+'.cache/lggs/sym_M31F9Um.fits','U',2000.757)]+[(W+f'.cache/cf/{o}.fits',b,y) for o,b,y in [(730086,'U',2003.969),(730088,'U',2003.969),(730095,'B',2003.969),(730097,'B',2003.969),(1031296,'B',2008.75),(1031298,'B',2008.75),(2007403,'B',2016.777),(2007405,'B',2016.777),(1235618,'U',2010.686),(1235768,'U',2010.688),(3254085,'U',2025.954)]]+[(W+'.cache/oth/mp_g2010.fits','B',2010.767),(W+'.cache/oth/mp_u2012.fits','U',2012.64)]
def ccd(a):
    f,b,y=a; O=[]
    for h in fits.open(f):
        if h.data is None or h.data.ndim!=2: continue
        w=WCS(h.header); x,yy=w.all_world2pix(RA,DE,0)
        if not(20<x<h.data.shape[1]-20 and 20<yy<h.data.shape[0]-20): continue
        q=phot(h.data.astype(float),w,LL,b,targets=TG)
        if q is None: continue
        bv=[None]+list(c['B-V'])
        for k,(F,E,P,s,n) in enumerate(q[0]):
            for col in ([.3,.8] if k==0 else [bv[k]]): O.append((k,f.split('/')[-1],b,y,col)+tuple(round(float(v),3) for v in mag(F,E,P,col))+(n,round(float(s),3)))
    return O
