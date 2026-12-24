
import numpy as np,pandas as pd,math,os
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates,gaussian_filter
from scipy.spatial import cKDTree
import warnings; warnings.filterwarnings('ignore')
CACHE='.cache/vanish12'
D=pd.read_pickle(CACHE+'/m33st.pkl'); H=pd.read_pickle(CACHE+'/hst_near.pkl'); D['gg']=D.gMeanPSFMag; P_=D[['X','Y']].values; T=cKDTree(P_)
c0=math.cos(math.radians(30.575842))
def job(a):
    o,flt=a
    try:
        hh=[h for h in fits.open(f'{CACHE}/cfht/{o}.fits') if h.data is not None and np.ndim(h.data)==2]; out=None
        for h in hh:
            w=WCS(h.header); im=np.array(h.data,float); pix=.187; ny,nx=im.shape; x0,y0=[float(v) for v in w.all_world2pix(23.565429,30.575842,0)]
            if 45<x0<nx-45 and 45<y0<ny-45: break
        else: return dict(o=o,why='edge')
        m=D['gMeanPSFMag' if flt[0] in 'gO' else 'rMeanPSFMag'].values if flt[0]!='u' else D.gMeanPSFMag.values; x,y=w.all_world2pix(D.raMean.values,D.decMean.values,0); ins=(x>50)&(y>50)&(x<nx-50)&(y<ny-50)
        iso=[i for i in np.where(ins&(m>17.0)&(m<20.3))[0] if not any(k!=i and m[k]<m[i]+2 for k in T.query_ball_point(P_[i],3.5))]
        sm=gaussian_filter(im,1.5)
        sh=np.zeros(2)
        for R in (12,6,4):
            q=[]
            for i in iso:
                xi,yi=int(round(x[i]+sh[0])),int(round(y[i]+sh[1])); s=sm[yi-R:yi+R+1,xi-R:xi+R+1]; s=s-np.median(s); k=np.unravel_index(s.argmax(),s.shape)
                if not(0<k[0]<2*R and 0<k[1]<2*R): continue
                z=np.clip(s[k[0]-1:k[0]+2,k[1]-1:k[1]+2],0,None); yy,xx=np.mgrid[-1:2,-1:2]; q.append((xi+k[1]-R+(z*xx).sum()/z.sum()-x[i],yi+k[0]-R+(z*yy).sum()/z.sum()-y[i]))
            sh=np.median(q,0)
        # solution from Pan-STARRS stars; local star map
        st=.05; hw=6.; g=np.arange(-hw,hw+.01,st); GY,GX=np.meshgrid(g,g,indexing='ij'); rr=np.hypot(GX,GY); S=[];CX=[]
        for i in iso:
            X,Y=x[i]+sh[0],y[i]+sh[1]; bx=im[int(Y)-20:int(Y)+21,int(X)-20:int(X)+21]
            if bx.max()>55000: continue
            # centre each star on itself
            s=gaussian_filter(bx,1.5); s=s-np.median(s); k=np.unravel_index(s[14:27,14:27].argmax(),(13,13)); k=(k[0]+14,k[1]+14); z=np.clip(s[k[0]-1:k[0]+2,k[1]-1:k[1]+2],0,None); yy,xx=np.mgrid[-1:2,-1:2]; Xc=int(X)-20+k[1]+(z*xx).sum()/z.sum(); Yc=int(Y)-20+k[0]+(z*yy).sum()/z.sum()
            if math.hypot(Xc-X,Yc-Y)*pix>.4: continue
            c=map_coordinates(im,[GY/pix+Yc,GX/pix+Xc],order=3,mode='nearest'); c=c-np.median(c[rr>4]); f=c[rr<2].sum()
            if f>0: S.append(c/f); CX.append(i)
        if len(S)<4: return dict(o=o,why='psf',n=len(S),iso=len(iso))
        P=np.nanmedian(S,0); P[rr>5]=0; P/=P[rr<2].sum(); fw=2*math.sqrt((P>P.max()/2).sum()*st*st/math.pi)
        # neighbours from Hubble
        h2=H[(H.r<4.6)&(H.F475W<24.6)].sort_values('F475W'); hx,hy=w.all_world2pix(h2.ra.values,h2.dec.values,0); hx=hx+sh[0]; hy=hy+sh[1]
        dx=0;dy=0; k=int(3.6/pix)+1; X0,Y0=int(round(x0+sh[0])),int(round(y0+sh[1])); yy,xx=np.mgrid[Y0-k:Y0+k+1,X0-k:X0+k+1]; ww=np.hypot(xx-x0-sh[0],yy-y0-sh[1])*pix<3.6; z=im[yy,xx][ww]
        f8=10**(-.4*(h2.F475W.values-25)); r=h2.r.values; tgt=int(np.argmin(r)); pn=int(np.argmin(abs(r-.676)+10*(h2.F475W.values>21.5))); red=int(np.argmin(abs(r-1.329)+10*(h2.F814W.values>20.5)))
        free=[tgt,pn,red]+[i for i in range(len(h2)) if i not in(tgt,pn,red) and h2.F475W.values[i]<23.3]
        def model(dx,dy):
            c=[map_coordinates(P,[((yy[ww]-hy[i]-dy)*pix+hw)/st,((xx[ww]-hx[i]-dx)*pix+hw)/st],order=1,cval=0) for i in range(len(h2))]
            A=np.array([c[i] for i in free]+[sum(f8[i]*c[i] for i in range(len(h2)) if i not in free),np.ones(len(z))]).T
            v,*_=np.linalg.lstsq(A,z,rcond=None); return ((z-A@v)**2).sum(),v,A
        best=min(((model(a,b)[0],a,b) for a in np.arange(-1.6,1.7,.4) for b in np.arange(-1.6,1.7,.4))); _,a0,b0=best
        best=min(((model(a,b)[0],a,b) for a in np.arange(a0-.3,a0+.31,.1) for b in np.arange(b0-.3,b0+.31,.1))); c2,dx,dy=best; _,v,A=model(dx,dy); cov=c2/(len(z)-len(v))*np.linalg.pinv(A.T@A)
        # zero point: same shape on isolated stars
        zz=[]
        for i in CX:
            X,Y=x[i]+sh[0],y[i]+sh[1]; kk=8; X1,Y1=int(round(X)),int(round(Y)); y2,x2=np.mgrid[Y1-kk:Y1+kk+1,X1-kk:X1+kk+1]; m1=np.hypot(x2-X,y2-Y)*pix<1.3; B=np.array([map_coordinates(P,[((y2[m1]-Y)*pix+hw)/st,((x2[m1]-X)*pix+hw)/st],order=1),np.ones(m1.sum())]).T; u,*_=np.linalg.lstsq(B,im[y2,x2][m1],rcond=None)
            if u[0]>0: zz.append(m[i]+2.5*math.log10(u[0]))
        zp=np.median(zz); s=10**(-.4*(zp-25)); e=np.sqrt(np.diag(cov))*s; hd=h.header
        return dict(o=o,flt=flt,mjd=hd.get('MJD-OBS'),fwhm=fw,npsf=len(S),zps=1.4826*np.median(abs(np.array(zz)-zp)),star=v[0]*s,star_e=e[0],pn=v[1]*s,pn_e=e[1],red=v[2]*s,red_e=e[2],dx=dx,dy=dy)
    except Exception as x: return dict(o=o,why=repr(x)[:100])
