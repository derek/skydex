"""Eclipse timing of a short-period pair against a Gaia orbit (light-travel delay)."""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
import numpy as np, glob
from scipy.interpolate import BSpline
def kepler(t,P,e,w,tp):
    """Sky-plane depth of the visible star on its orbit, in units of a1 sin i (positive = farther away)."""
    M=2*np.pi*((np.asarray(t,float)-tp)/P%1); E=M+e*np.sin(M)
    for _ in range(80): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2))
    return (1-e*np.cos(E))*np.sin(nu+w)
def segments(fn,wb=None):
    t,f,q=np.load(fn); ok=np.isfinite(t)&np.isfinite(f)&((q.astype(int)&~4096)==0)&(f>0)
    if ok.sum()<300: return []
    t,f=t[ok],f[ok]; f=f/np.median(f); ex=np.median(np.diff(t))
    if ex<0.006: # bin 200 s / 600 s data to <=10 min
        k=np.floor(t/0.0070).astype(int); u,i=np.unique(k,return_inverse=True); n=np.bincount(i); t,f=np.bincount(i,t)/n,np.bincount(i,f)/n
    o=[]
    for s in np.split(np.arange(len(t)),np.where(np.diff(t)>.9)[0]+1):
        s=s[(t[s]>t[s[0]]+.25)&(t[s]<t[s[-1]]-.15)] if len(s)>50 else s[:0]
        if len(s)>100 and t[s[-1]]-t[s[0]]>4: o.append((t[s],f[s]/np.median(f[s])))
    return o
def spl(t,dk):
    n=max(1,int(round((t[-1]-t[0])/dk))); k=np.r_[[t[0]]*3,np.linspace(t[0],t[-1],n+1),[t[-1]+1e-6]*3]; return BSpline.design_matrix(t,k,3).toarray()
class Tpl:
    """Periodic piecewise-linear template on nb phase bins, smoothed by 3-point average."""
    def __init__(s,y): s.y=y-np.mean(y); s.n=len(y)
    def __call__(s,ph): return np.interp(ph%1*s.n,np.arange(s.n+1),np.r_[s.y,s.y[0]])
    def d(s,ph,h=None): h=h or 1.5/s.n; return (s(ph+h)-s(ph-h))/(2*h)
def fitseg(t,f,P,T0,tpl,scan,dk):
    B=spl(t,dk); best=None; ph=(t-T0)/P
    Q,_=np.linalg.qr(B); r0=f-Q@(Q.T@f)
    for d in scan:
        m=tpl(ph-d); m=m-Q@(Q.T@m); mm=m@m; a=(m@r0)/mm if mm>0 else 0
        c=((r0-max(a,0)*m)**2).sum()
        if best is None or c<best[0]: best=(c,d,a)
    _,d,a=best
    for _ in range(4):
        m=tpl(ph-d); dm=-tpl.d(ph-d); M=np.c_[B,m,dm*max(a,1e-9)]; x,*_=np.linalg.lstsq(M,f,rcond=None); a=x[-2]; st=x[-1]; d+=np.clip(st,-.02,.02)
        if abs(st)<1e-5: break
    res=f-M@x; w=abs(res-np.median(res)); keep=w<5*1.4826*np.median(w)+1e-9
    x,*_=np.linalg.lstsq(M[keep],f[keep],rcond=None); res=f-M@x; k=max(1,int(round(.08/np.median(np.diff(t))))); n=len(t)//k*k
    rk=res.copy(); rk[~keep]=0; s1=rk[keep].std(); sb=rk[:n].reshape(-1,k).mean(1).std()*np.sqrt(k); s=max(s1,sb)
    C=np.linalg.inv(M[keep].T@M[keep]+1e-12*np.eye(M.shape[1])); return d,np.sqrt(C[-1,-1])*s,x[-2],f-(B@x[:-2]),s1,B@x[:-2]
def run(files,P,orb=None,nb=None,verbose=False):
    SG=[(int(os.path.basename(f).split('_')[1][:-4]),)+s for f in files for s in segments(f)]
    if len(SG)<3: return None
    nb=nb or int(np.clip(P/ (10/1440.),30,240)); dk=max(1.3,1.6*P) ; T0=np.median(np.concatenate([s[1] for s in SG])); T0=T0
    # start template: segment with most points per noise
    tp=None; off=np.zeros(len(SG)); cen=np.array([s[1].mean() for s in SG])
    i0=int(np.argmax([len(s[1])/ (np.std(np.diff(s[2]))+1e-6) for s in SG])); T0=cen[i0]
    use=[i0]
    def build(use,off,sh):
        num=np.zeros(nb);den=np.zeros(nb)
        for i in use:
            _,t,f=SG[i]; y=f-sh[i] if sh[i] is not None else f-np.median(f); ph=((t-T0)/P-off[i])%1*nb; k=np.floor(ph).astype(int)%nb
            w=1/np.var(np.diff(f)); num+=np.bincount(k,y*w,nb); den+=np.bincount(k,minlength=nb)*w
        g=den>0; y=np.interp(np.arange(nb)+.5,np.arange(nb)[g]+.5,num[g]/den[g],period=nb); y=np.roll(y,0)
        return Tpl(np.interp(np.arange(nb),np.arange(nb)+.5,y,period=nb))
    sh=[None]*len(SG)
    # detrend start segment alone with harmonic fit
    _,t,f=SG[i0]; nh=min(12,nb//4); H=np.c_[[g(2*np.pi*k*(t-T0)/P) for k in range(1,nh+1) for g in(np.cos,np.sin)]].T; B=spl(t,dk); x,*_=np.linalg.lstsq(np.c_[B,H],f,rcond=None); sh[i0]=B@x[:B.shape[1]]
    tpl=build([i0],off,sh); scan=np.linspace(-.24,.24,97); E=np.zeros(len(SG)); A=np.zeros(len(SG)); R=np.zeros(len(SG))
    Pc=P
    for it in range(4):
        sc=scan if it==0 else None
        for i,(_,t,f) in enumerate(SG):
            s=sc if it==0 else off[i]+np.linspace(-.03,.03,13)
            off[i],E[i],A[i],_,R[i],sh[i]=fitseg(t,f,P,T0,tpl,s,dk)
        good=np.where((A>.3)&(A<3)&(E<.03))[0]
        if len(good)<3: return None
        # only add segments whose offset is trustworthy
        tpl=build(good,off,sh)
    return dict(sector=np.array([s[0] for s in SG]),t=cen,off=off*P*1440,err=E*P*1440,amp=A,rms=R,T0=T0,P=P,tpl=tpl,SG=SG,sh=sh,nb=nb,npt=np.array([len(s[1]) for s in SG]),good=np.isin(np.arange(len(SG)),good))
def line(t,y,e,cols,jit=0):
    w=1/(e**2+jit**2); M=np.c_[tuple(cols)]; C=np.linalg.inv((M*w[:,None]).T@M); x=C@((M*w[:,None]).T@y); r=y-M@x; return x,np.sqrt(np.diag(C)),(r*r*w).sum(),r
def jitfit(t,y,e,cols):
    dof=len(t)-len(cols)
    if dof<1: return line(t,y,e,cols)+(0,)
    lo,hi=0,60.
    if line(t,y,e,cols)[2]<=dof: return line(t,y,e,cols)+(0,)
    for _ in range(40):
        m=(lo+hi)/2
        if line(t,y,e,cols,m)[2]>dof: lo=m
        else: hi=m
    return line(t,y,e,cols,hi)+(hi,)
def solve(r,z,P,maxdp=6e-5,nalias=True):
    """Linear clock + amp*z(t); cycle slips handled by scanning the pair's period. Returns amp in minutes."""
    g=r['good']; t,y,e=r['t'][g],r['off'][g],np.hypot(r['err'][g],.03); x0=t-t.mean(); Pm=P*1440; best=[]
    span=np.ptp(t)/P; step=.08/span
    for dp in np.arange(-maxdp,maxdp+step,step):
        yy=y-dp*x0/P*Pm; 
        ref=np.median(yy); yy=(yy-ref+Pm/2)%Pm-Pm/2
        for cols,k in(([np.ones_like(t),x0],0),([np.ones_like(t),x0,z(t)],1)):
            pass
        x,s,c,res,j=jitfit(t,yy,e,[np.ones_like(t),x0,z(t)]); x2,s2,c2,res2,j2=jitfit(t,yy,e,[np.ones_like(t),x0])
        like=lambda j,c,n:-.5*(c+np.log(e**2+j**2).sum())
        best.append((like(j,c,3),dp,x[2],s[2],j,like(j2,c2,2),j2,yy,x,res))
    best.sort(key=lambda b:-b[0]); L0=max(b[5] for b in best); b=best[0]
    return dict(dP=b[1],amp=b[2],amp_err=b[3],jit=b[4],jit0=min(best,key=lambda q:-q[5])[6],dlnL=b[0]-L0,y=b[7],x=b[8],res=b[9],t=t,e=e,n=len(t),alts=[(round(q[1]*1e5,2),round(q[2],2),round(q[3],2),round(q[0]-b[0],1)) for q in best[1:200] if abs(q[2]-b[2])>2*b[3]][:3])
