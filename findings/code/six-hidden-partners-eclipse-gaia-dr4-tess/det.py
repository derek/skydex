
import numpy as np
yy,xx=np.mgrid[-5:6,-5:6]
def prf(x,y,s=.78,H=5):
    from scipy.special import erf
    g=np.arange(-H,H+1); f=lambda c:.5*(erf((g+.5-c)/s/1.4142)-erf((g-.5-c)/s/1.4142)); return np.outer(f(y),f(x))
def lc(z,clip=True,dx=0,dy=0):
    f=z['f'].astype(float); t=z['t']; H=f.shape[1]//2; g=np.arange(-H,H+1); X,Y=np.meshgrid(g,g); b=np.array([np.percentile(i,25) for i in f]); 
    ok=(z['n']>.4)&(b<np.median(b)+8*1.48*np.median(abs(b-np.median(b)))+30); f,t,b=f[ok],t[ok],b[ok]
    m=np.median(f-b[:,None,None],0); P=prf(float(z['x'])+dx,float(z['y'])+dy,H=H); gy,gx=np.gradient(m)
    r=np.hypot(X-float(z['x']),Y-float(z['y'])); w=np.exp(-(r/3.2)**4)/np.sqrt(np.clip(m,0,None)+60); w[m>5e4]=0
    T=np.stack([P,np.ones_like(P),X*1.,Y*1.,gx,gy]).reshape(6,-1).T*w.ravel()[:,None]
    d=((f-b[:,None,None]-m)*w).reshape(len(f),-1).T; c,*_=np.linalg.lstsq(T,d,rcond=None)
    # brightness of the star itself: PRF + flat level + free neighbours already in m -> simple PRF fit in a small box
    k=r<1.6; A=np.stack([P[k],np.ones(k.sum())]).T; F0=np.linalg.lstsq(A,m[k],rcond=None)[0][0]
    return t,c[0],b,F0
def bump(t,y,D,step=.08,npoly=2,half=2.2):
    """box of width D (days) on a smooth background, at a grid of centres; returns centre, height, coverage"""
    O=[]
    for c in np.arange(t[0]+D*.6,t[-1]-D*.6,step):
        k=abs(t-c)<half*D; u=(t[k]-c)/D
        i=abs(u)<.5
        if k.sum()<8 or np.diff(t[k]).max()>.45: continue
        if i.sum()<.6*D*48 or (u<-.5).sum()<.45*D*48 or (u>.5).sum()<.45*D*48: continue
        s=np.clip((.5-abs(u))/.10+.5,0,1); A=np.stack([s]+[u**n for n in range(npoly+1)]).T; q=np.linalg.lstsq(A,y[k],rcond=None)[0]; O.append((c,q[0],i.sum()))
    return np.array(O).reshape(-1,3)

def lc2(z,npc=5,ret=False,s=.78):
    """light curve cleaned with the main shared trends of the outer pixels, one half-sector at a time"""
    f=z['f'].astype(float); t=z['t']; H=f.shape[1]//2; g=np.arange(-H,H+1); X,Y=np.meshgrid(g,g); b=np.array([np.percentile(i,25) for i in f])
    ok=(z['n']>.4)&(b<np.median(b)+12*1.48*np.median(abs(b-np.median(b)))+60); f,t,b=f[ok],t[ok],b[ok]
    m=np.median(f-b[:,None,None],0); x0,y0=float(z['x']),float(z['y']); P=prf(x0,y0,s=s,H=H); gy,gx=np.gradient(m); r=np.hypot(X-x0,Y-y0)
    w=np.exp(-(r/3.)**4)/np.sqrt(np.clip(m,0,None)+60); w[m>5e4]=0
    T=np.stack([P,np.ones_like(P),X*1.,Y*1.,gx,gy]).reshape(6,-1).T*w.ravel()[:,None]
    d=((f-b[:,None,None]-m)*w).reshape(len(f),-1).T; c=np.linalg.lstsq(T,d,rcond=None)[0]
    k=r<1.6; A=np.stack([P[k],np.ones(k.sum())]).T; F0=np.linalg.lstsq(A,m[k],rcond=None)[0][0]
    y=c[0]/F0; out=np.full(len(t),np.nan); o=(r>3.6)&(m<5e4); pix=(f[:,o]-np.median(f[:,o],0))/np.sqrt(np.clip(np.median(f[:,o],0),60,None))
    br=np.r_[0,np.where(np.diff(t)>.6)[0]+1,len(t)]
    for a,e in zip(br[:-1],br[1:]):
        if e-a<100: continue
        q=pix[a:e]-np.median(pix[a:e],0); sc=1.48*np.median(abs(q))+1e-9; q=np.clip(q,-50*sc,50*sc); U,S,V=np.linalg.svd(q,full_matrices=False)
        tt=(t[a:e]-t[a:e].mean())/7; M=np.column_stack([U[:,:npc]*np.sqrt(e-a),(b[a:e]-b[a:e].mean())/(b[a:e].std()+1e-9),np.ones(e-a),tt,tt**2])
        yy=y[a:e]; g_=np.isfinite(yy)
        for _ in range(4):
            co=np.linalg.lstsq(M[g_],yy[g_],rcond=None)[0]; rs=yy-M@co; g_=abs(rs-np.median(rs[g_]))<3.5*1.48*np.median(abs(rs[g_]-np.median(rs[g_])))
        co[-3:]=0; z_=yy-M@co
        i=(t[a:e]-t[a]>.35)&(t[a+0:e][-1]-t[a:e]>.1); z_[~i]=np.nan; out[a:e]=z_
    g_=np.isfinite(out); return (t[g_],out[g_]-np.median(out[g_]),b[g_],F0)+((y[g_],m) if ret else ())
