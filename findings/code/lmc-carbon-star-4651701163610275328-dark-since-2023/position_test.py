# position test: move the "star" template on a grid, sum chi2 improvement for 3.0-3.2um and 4.6-5um images
import sp4,numpy as np; from sp4 import *
c=np.cos(np.radians(de)); g0=np.arange(-6,6.1,1.5)
def job(q):
    try:
        ox,oy=q['oxy']; lam=float(II[q['det']]([(oy+1,ox+1)])[0][0])
        b=0 if 3.0<lam<3.2 else 1 if lam>4.6 else None
        if b is None: return
        w=WCS(fits.Header.fromstring(q['hdr'])); im=q['img']-q['zodi']; ny,nx=im.shape; yy,xx=np.mgrid[:ny,:nx]; p=DT[q['det']]['psf'][q['j']]; p=p/p.sum()*25; n=(p.shape[0]-1)/2
        X,Y=w.all_world2pix([a for a,_ in P],[d for _,d in P],0); f=lambda x,y: map_coordinates(p,[(yy-y)*5+n,(xx-x)*5+n],order=1,cval=0)
        T=[f(x,y) for x,y in zip(X,Y)]; ok=~(((q['fl']&h3.BADB)!=0)|~np.isfinite(im)|~(q['var']>0))
        if (T[0]*~ok).sum()>.1*T[0].sum() or T[0].sum()<.9: return
        e=.5/3600; s=w.all_world2pix(ra+e/c,de,0); m=w.all_world2pix(ra,de+e,0); om=e*e*3600**2/abs((s[0]-X[0])*(m[1]-Y[0])-(s[1]-Y[0])*(m[0]-X[0]))*2.350443e-11*1e9
        S=np.sqrt(q['var'])[ok]; k=[i for i in range(2,len(P)) if T[i][ok].sum()>.8]; B=[T[i] for i in k]+[np.ones_like(im),(xx-X[0])/8,(yy-Y[0])/8]; y0=(im[ok]-T[1][ok]*nbf(lam)/om)/S
        BB=np.array([t[ok]/S for t in B]).T; Q,_=np.linalg.qr(BB); r=y0-Q@(Q.T@y0); out=np.zeros((len(g0),len(g0),2))
        for i,dy in enumerate(g0):
            for j,dx in enumerate(g0):
                x,y=w.all_world2pix(ra+dx/3600/c,de+dy/3600,0); t=f(x,y)[ok]/S; t=t-Q@(Q.T@t); out[i,j]=(t@r,t@t)
        return b,out
    except Exception as ex: return
if __name__=='__main__':
    with Pool(3) as po: F=[x for x in po.map(job,[r for r in R if 'err' not in r],chunksize=20) if x]
    np.savez('pos.npz',**{f'b{b}':np.sum([x for k,x in F if k==b],0) for b in (0,1)},g0=g0)
    for b in (0,1):
        o=[x for k,x in F if k==b]; s=np.sum(o,0); z=s[...,0]/np.sqrt(s[...,1]); i,j=np.unravel_index(z.argmax(),z.shape); print(['3.1um','4.6-5um'][b],len(o),'best offset E,N arcsec',g0[j],g0[i],'z',round(z.max(),1)); print(np.round(z,0).astype(int))
