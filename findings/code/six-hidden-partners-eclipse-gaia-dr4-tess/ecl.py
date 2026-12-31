import numpy as np, sys; sys.path.insert(0,'work'); import det
def load(i,s,d='work/cut4'):
    z=np.load(f'{d}/{i}_{s}.npz'); return {k:z[k] for k in z.files}
def ecl(i,s,tc,hw=1.2):
    """PRF photometry around an eclipse, straight baseline removed; difference-image position"""
    z=load(i,s); f=z['f'].astype(float); t=z['t']; H=f.shape[1]//2; g=np.arange(-H,H+1); X,Y=np.meshgrid(g,g); k=(abs(t-tc)<hw); f,t=f[k],t[k]
    b=np.array([np.percentile(a,20) for a in f]); f=f-b[:,None,None]; x0,y0=float(z['x']),float(z['y'])
    out=abs(t-tc)>.45; m=np.median(f[out],0)
    # sigma of the PRF from the stack itself
    best=None
    r=np.hypot(X-x0,Y-y0); box=r<2.2
    for sg in np.arange(.55,1.1,.05):
        P=det.prf(x0,y0,s=sg,H=H); A=np.stack([P[box],np.ones(box.sum())]).T; q,res,*_=np.linalg.lstsq(A,m[box],rcond=None); e=((A@q-m[box])**2).sum()
        if best is None or e<best[0]: best=(e,sg,q[0])
    sg,F0=best[1],best[2]; P=det.prf(x0,y0,s=sg,H=H); gy,gx=np.gradient(m); w=(r<3.5)
    T=np.stack([P,np.ones_like(P),gx,gy]).reshape(4,-1).T[w.ravel()]; d=(f-m).reshape(len(f),-1).T[w.ravel()]; c=np.linalg.lstsq(T,d,rcond=None)[0][0]
    ap=(r<1.8); ya=(f*ap).sum((1,2)); A=np.stack([np.ones(out.sum()),t[out]-tc]).T
    y=1+c/F0; q=np.linalg.lstsq(A,y[out],rcond=None)[0]; y=y/(q[0]+q[1]*(t-tc)); q=np.linalg.lstsq(A,ya[out],rcond=None)[0]; ya=ya/(q[0]+q[1]*(t-tc))
    inn=abs(t-tc)<.08; D=m-np.median(f[inn],0)
    # fit position of the lost light
    from scipy.optimize import least_squares
    bx=np.hypot(X-x0,Y-y0)<2.6
    fr=lambda p:(p[2]*det.prf(p[0],p[1],s=sg,H=H)+p[3]-D)[bx]
    sol=least_squares(fr,[x0,y0,D.max()*4,0]); fr2=lambda p:(p[2]*det.prf(p[0],p[1],s=sg,H=H)+p[3]-m)[bx]; s2=least_squares(fr2,[x0,y0,m.max()*4,0])
    n=lambda v:1.48*np.median(abs(np.diff(v[out])))/1.414
    return dict(t=t,y=y,ya=ya,sg=sg,F0=F0,m=m,D=D,x0=x0,y0=y0,dx=sol.x[0]-s2.x[0],dy=sol.x[1]-s2.x[1],offgaia=np.hypot(sol.x[0]-x0,sol.x[1]-y0),noise=n(y),noisea=n(ya),frac=float((det.prf(x0,y0,s=sg,H=H)*F0)[ap].sum()/m[ap].sum()))
