"""Magnitudes of the star on plate cut-outs, from LGGS stars of known blue magnitude on the same plate."""
from cfht15 import *
import glob
from scipy.ndimage import median_filter,gaussian_filter,zoom
def meas(f,band='B',ra=RA,de=DE,sig=1.1,seed=1,iso=6.,L=None):
    h=fits.open(f)[0]; im=h.data.astype('f4'); w=WCS(h.header); L=comps(.095,ra,de) if L is None else L
    pix=np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3600; st=8; lo=zoom(median_filter(im[::st,::st],9),st,order=1); lo=np.pad(lo,((0,max(0,im.shape[0]-lo.shape[0])),(0,max(0,im.shape[1]-lo.shape[1]))),'edge')[:im.shape[0],:im.shape[1]]
    d=im-lo; sm=gaussian_filter(d,sig/pix)
    if np.percentile(sm,99.8)-np.median(sm)<-(np.percentile(sm,.2)-np.median(sm)): d=-d; sm=-sm
    m=L[band].values; x,y=w.all_world2pix(L['_RAJ2000'].values,L['_DEJ2000'].values,0); In=(x>25)&(y>25)&(x<im.shape[1]-25)&(y<im.shape[0]-25)
    V=vote(d,x,y,np.where(m<19.3,m,99),In,pix,rad=70)
    if V is None: return None
    X,Y=x+V[0],y+V[1]; a,b=w.all_world2pix(ra,de,0); a,b=float(a+V[0]),float(b+V[1]); r=max(1,int(round(1.0/pix)))
    pk=lambda p,q: sm[int(round(q))-r:int(round(q))+r+1,int(round(p))-r:int(round(p))+r+1].max()
    if not(25<a<im.shape[1]-25 and 25<b<im.shape[0]-25): return None
    P=np.c_[X,Y]; T=cKDTree(P); me=np.hypot(X-a,Y-b)*pix<2
    use=[i for i in np.where(In&np.isfinite(m)&(m>15.5)&(m<21.8)&~me)[0] if all(j==i or not(m[j]<m[i]+1.2) for j in T.query_ball_point(P[i],iso/pix))]
    M=m[use]; F=np.array([pk(X[i],Y[i]) for i in use]); br=cKDTree(P[(m<21.3)]); rg=np.random.default_rng(seed); E=[]
    for _ in range(20000):
        if len(E)>=800: break
        p,q=rg.uniform(30,im.shape[1]-30),rg.uniform(30,im.shape[0]-30)
        if br.query([p,q])[0]*pix>4.5: E.append(pk(p,q))
    E=np.array(E); th=np.percentile(E,97.5); g=np.arange(16,21.8,.2); G=[];C=[]
    for k in g:
        s=abs(M-k)<.3
        if s.sum()>=5: G.append(k); C.append(np.median(F[s]))
    if len(G)<6: return None
    C=np.minimum.accumulate(C); v=pk(a,b); inv=lambda q: float(np.interp(-q,-C,G)); mg=inv(v); lim=inv(th)
    nb=abs(M-mg)<.35; back=np.array([inv(q) for q in F[nb]]); sc=1.4826*np.median(abs(back-M[nb]-np.median(back-M[nb]))) if nb.sum()>4 else np.nan
    return dict(mag=mg,err=sc,lim=lim,v=v,th=th,emax=E.max(),p_empty=float((E>=v).mean()),n=int(nb.sum()),dx=V[0]*pix,dy=V[1]*pix,pix=pix)
