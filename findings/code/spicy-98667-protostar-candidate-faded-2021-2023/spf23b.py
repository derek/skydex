import pickle,sys,os,io,numpy as np,pandas as pd; sys.path.insert(0,'.cache'); import hunt3 as h
from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import map_coordinates; from multiprocessing import Pool; from scipy.interpolate import RegularGridInterpolator as RGI
Sx='.cache/spx/'; DT=pickle.load(open(Sx+'detector_tables.pkl','rb')); II={k:RGI((d['Y'],d['X']),d['V'],bounds_error=False,fill_value=None) for k,d in DT.items()}
RA,DE=287.1502,8.7670; C=np.cos(np.radians(DE)); N=pd.read_csv('.cache/nbsed.csv'); LB=np.log(np.array([1.235,1.66,2.16,3.55,4.49])); SED=np.log(N[['fJ','fH','fK','f1','f2']].values)
P=dict(star=(0,0),e1=(-20,-22),e2=(14,-25),e3=(3,33),e4=(-34,14),e5=(25,12))
def job(r):   # every known neighbour held at its catalogue brightness (one common scale), the star or an empty spot left free
    try:
        ox,oy=r['oxy']; lam=float(II[r['det']]([(oy+1,ox+1)])[0][0]); L=np.log(lam); psf=DT[r['det']]['psf'][r['j']]; p=psf/psf.sum()*25; n=(p.shape[0]-1)/2
        w=WCS(fits.Header.fromstring(r['hdr'])); im=r['img']-r['zodi']; ny,nx=im.shape; yy,xx=np.mgrid[:ny,:nx]
        k=np.clip(np.searchsorted(LB,L)-1,0,3); fl=np.exp(SED[:,k]+(SED[:,k+1]-SED[:,k])*(L-LB[k])/(LB[k+1]-LB[k]))
        T=lambda x,y:map_coordinates(p,[(yy-y)*5+n,(xx-x)*5+n],order=1,cval=0)
        X,Y=w.all_world2pix(N.ra.values,N.dec.values,0); F=sum(f*T(a,b) for f,a,b in zip(fl,X,Y) if -4<a<nx+4 and -4<b<ny+4)
        e=.5/3600; q=[np.array(w.all_world2pix(a,b,0)) for a,b in((RA,DE),(RA+e/C,DE),(RA,DE+e))]; u,v=q[1]-q[0],q[2]-q[0]; om=.25/abs(u[0]*v[1]-u[1]*v[0])*2.350443e-11*1e9
        bad=((r['fl']&h.BADB)!=0)|~np.isfinite(im)|~(r['var']>0); g=~bad; rr=np.hypot(xx-q[0][0],yy-q[0][1])<8.5; g&=rr; o={}
        for nm,(a,b) in P.items():
            sx,sy=w.all_world2pix(RA+a/3600/C,DE+b/3600,0); S=[T(sx,sy)]+([T(*q[0])] if nm!='star' else [])
            if (S[0]*bad).sum()>.1*S[0].sum() or S[0].sum()<.9: continue
            A=np.array(S+[F/om,np.ones_like(im),(xx-q[0][0])/8,(yy-q[0][1])/8]); s=np.hypot(np.sqrt(r['var']),.08*F/om)[g]; M=(A[:,g]/s).T; co,*_=np.linalg.lstsq(M,im[g]/s,rcond=None); ch=((im[g]/s-M@co)**2).mean(); o[nm]=co[0]*om; o[nm+'_e']=np.sqrt(np.linalg.inv(M.T@M)[0,0]*max(ch,1))*om; o[nm+'_scale']=co[len(S)]
        return dict(lam=lam,mjd=float(r['t0']),det=r['det'],**o)
    except Exception as ex: return repr(ex)
if __name__=='__main__':
    R=[r for r in pickle.load(open(Sx+'cut_star23.pkl','rb')) if 'err' not in r]
    with Pool(4) as po: X=po.map(job,R,chunksize=20)
    print([x for x in X if isinstance(x,str)][:3]); pd.DataFrame([x for x in X if isinstance(x,dict)]).to_csv('.cache/spherex23b.csv',index=False)
