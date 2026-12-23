from phot11 import *
from scipy.ndimage import gaussian_filter
N=361; PX=0.6
def tgt(RA,DE):
    w=WCS(naxis=2); w.wcs.ctype=['RA---TAN','DEC--TAN']; w.wcs.crval=[RA,DE]; w.wcs.crpix=[N//2+1]*2; w.wcs.cdelt=[-PX/3600,PX/3600]; return w
def warp1(a):
    p,RA,DE,D,b=a
    try:
        h=fits.open(p)[0]; im=np.array(h.data,float); w=WCS(h.header); T=tgt(RA,DE); pix=np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3600
        bad=~np.isfinite(im)|(im==0); im[bad]=np.nanmedian(im[~bad]); yy,xx=np.mgrid[0:N,0:N]; ra,de=T.all_pix2world(xx,yy,0); x,y=w.all_world2pix(ra,de,0)
        if pix<.5: im=gaussian_filter(im,.35/pix)
        o=map_coordinates(im,[y,x],order=1,cval=np.nan)*(PX/pix)**2
        m={'rp':D.rMeanPSFMag,'gp':D.gMeanPSFMag,'V':D.rMeanPSFMag+.42*(D.gMeanPSFMag-D.rMeanPSFMag)}[b].values
        X,Y=T.all_world2pix(D.raMean.values,D.decMean.values,0); s=np.where((m>13.5)&(m<18.3)&(D.gMeanPSFMag>0)&(X>12)&(Y>12)&(X<N-13)&(Y<N-13))[0]
        # tiny pointing fix from bright stars
        gx,gy=[],[]; g=gaussian_filter(np.where(np.isfinite(o),o,np.nanmedian(o)),1.2)
        for i in s:
            x0,y0=int(round(X[i])),int(round(Y[i])); c=g[y0-4:y0+5,x0-4:x0+5]; j=np.unravel_index(c.argmax(),c.shape)
            if 0<j[0]<8 and 0<j[1]<8: gx.append(x0-4+j[1]-X[i]); gy.append(y0-4+j[0]-Y[i])
        dx,dy=np.median(gx),np.median(gy)
        if np.hypot(dx,dy)>.4: o=map_coordinates(np.where(np.isfinite(o),o,np.nanmedian(o)),[yy+dy,xx+dx],order=1,cval=np.nan)
        F=[];W=[]
        for i in s:
            f,e=aper(o,X[i],Y[i],3.5/PX)
            if f>0 and f/e>15:
                F.append(m[i]+2.5*np.log10(f)); c=o[int(round(Y[i]))-8:int(round(Y[i]))+9,int(round(X[i]))-8:int(round(X[i]))+9]; c=c-np.nanmedian(c); W.append(2.355*np.sqrt(f/(2*np.pi*max(np.nanmax(c),1e-9)))*PX)
        if len(F)<4: return None
        zp=np.median(F); sc=1.4826*np.median(abs(np.array(F)-zp)); fw=np.median(W)
        o=(o-np.nanmedian(o))*10**(-.4*(zp-25)); h_=o-gaussian_filter(np.where(np.isfinite(o),o,0),6); sd=1.4826*np.nanmedian(abs(h_-np.nanmedian(h_)))
        return o.astype(np.float32),fw,sd,sc,len(F)
    except Exception as e: return repr(e)[:100]
def fitst(im,D,b,ks,RA,DE):
    F=type('F',(),{})(); F.im=im.astype(np.float32); F.w=tgt(RA,DE); F.ny,F.nx=im.shape
    d=D.copy(); d['v']={'rp':D.rMeanPSFMag,'gp':D.gMeanPSFMag,'V':D.rMeanPSFMag+.42*(D.gMeanPSFMag-D.rMeanPSFMag)}[b]
    return [tphot(d,None,'v',k,F) for k in ks], d.v.values
