import os; os.environ['OMP_NUM_THREADS']='1'; os.environ['OPENBLAS_NUM_THREADS']='1'
import sys; import tess_ffi_light as ffi,numpy as np,pandas as pd,pickle,time
from scipy.ndimage import median_filter,uniform_filter1d
BAD={27}
FR=np.arange(.45,23.5,.01)   # cycles/day: 1.02 h to 53 h
NF=4096
def prep(o,bm=15,win=2.5):
    t,c=o['t'],o['c']; 
    if len(t)<400: return None
    b=np.floor((t-t[0])/(bm/1440)).astype(int) if np.median(np.diff(t))*1440<bm*.8 else np.arange(len(t)); u,i=np.unique(b,return_inverse=True); n=np.bincount(i)
    f=lambda a:np.bincount(i,a)/n
    T,Y,bg,res=f(t),f(c),f(o['bg']),f(o['res']); dt=np.median(np.diff(T)); 
    ok=(res<np.median(res)*1.8)&(abs(bg-np.median(bg))<5*1.48*np.median(abs(bg-np.median(bg)))+10)
    idx=np.where(ok)[0]; T,Y=T[ok],Y[ok]; 
    if len(T)<250: return None
    seg=np.cumsum(np.r_[0,np.diff(T)>.4]); w=int(win/dt)|1; out=np.zeros_like(Y); keep=np.ones(len(Y),bool); e=int(.3/dt)
    for j in np.unique(seg):
        m=np.where(seg==j)[0]
        if len(m)<4*e: keep[m]=False; continue
        out[m]=Y[m]-uniform_filter1d(median_filter(Y[m],min(w,len(m)//2*2-1),mode='nearest'),max(3,w//4),mode='nearest'); keep[m[:e]]=False; keep[m[-e:]]=False
    T,Y=T[keep],out[keep]
    if len(T)<200: return None
    s=1.48*np.median(abs(Y)); Y=np.clip(Y,-5*s,4*s); return T,Y/s,s
def spec(T,Y):
    # fast gridded transform on FR
    dt=np.median(np.diff(T)); n=int(round(1/(.01*dt))); i=np.round((T-T[0])/dt).astype(int); g=np.zeros(n); np.add.at(g,i%n,Y); p=abs(np.fft.rfft(g))**2/len(Y)/max(Y.var(),.5); fr=np.fft.rfftfreq(n,dt); q=np.interp(FR,fr,p,right=np.nan)
    med=median_filter(np.nan_to_num(q,nan=1.0),401,mode='nearest')/np.log(2); return q/np.maximum(med,.35)
def search(ra,de,mx=14,early=True):
    L=[a for a in ffi.where(ra,de) if a[0][0] not in BAD]
    if early=='fast':
        pk=lambda A,n:[A[i] for i in np.unique(np.linspace(0,len(A)-1,n).astype(int))] if len(A)>n else A
        a=pk([x for x in L if x[0][0]<27],5); b=pk([x for x in L if 27<x[0][0]<56],3); c=[x for x in L if x[0][0]>=56]; L=a+b+pk(c,max(0,3-len(a)-len(b))) if len(a)+len(b)<3 else a+b
    elif len(L)>mx: L=[L[i] for i in np.unique(np.linspace(0,len(L)-1,mx).astype(int))]
    O=[]
    for a in L:
        try: o=ffi.light(*a); p=prep(o)
        except Exception: continue
        if p is None: continue
        o.update(T=p[0],Y=p[1],s=p[2],P=spec(p[0],p[1])); O.append(o)
    return O
def best(O):
    S=np.array([o['P'] for o in O]); n=np.isfinite(S).sum(0); H=np.nansum(S,0); ok=n>=max(1,.6*len(O)); r=[]
    art=np.zeros(len(FR),bool)
    for f0 in(1,2,3,4,.5,24/24.0): art|=abs(FR-f0)<.05
    for h in(1,2,3,4):
        m=len(FR); c=np.zeros(m); v=np.ones(m,bool)
        for k in range(1,h+1):
            j=np.round((FR*k-FR[0])/.01).astype(int); g=j<m; v&=g; c[g]+=H[j[g]]; v[g]&=ok[j[g]]
        from scipy.stats import gamma
        v&=~art; lp=np.where(v,gamma.logsf(c,len(O)*h)/np.log(10),0); a=lp.argmin(); r.append((lp[a]+np.log10(v.sum()),24/FR[a],h,c[a]/len(O)/h))
    return min(r)
def locate(O,P,K,ra,de,G=np.arange(-66,67,6.0)):
    X=np.zeros((len(G),len(G))); tot=0; f=24/P; cd=np.cos(np.radians(de)); amps=[]
    for o in O:
        t=o['t'];F=o['F']; i=np.searchsorted(t,o['T']); i=np.clip(i,0,len(t)-1)
        M=np.stack([fn(2*np.pi*k*f*o['T']) for k in range(1,K+1) for fn in(np.sin,np.cos)],-1); co=np.linalg.lstsq(M,o['Y'],rcond=None)[0]; tm=M@co; amps.append((np.hypot(co[0],co[1])*o['s'],o['s']*np.sqrt(2/len(o['T']))))
        dt=np.median(np.diff(o['T'])); nb=max(1,int(round(dt/np.median(np.diff(t))))); b=uniform_filter1d(F,nb,axis=0)[i] if nb>1 else F[i]
        sg=np.cumsum(np.r_[0,np.diff(o['T'])>.4]); Z=b.copy(); w=max(3,int(min(2.0,2*P/24)/dt)|1)
        for j in np.unique(sg): m=sg==j; Z[m]-=uniform_filter1d(b[m],w,axis=0,mode='nearest')
        e=1.48*np.median(abs(Z),0)+1e-6; Z=np.clip(Z,-5*e,5*e); tm=tm-tm.mean(); tm/=np.sqrt((tm**2).sum()); a=np.tensordot(tm,Z,(0,0)); z=(a/e).ravel(); tot+=(z**2).sum()
        x0=ffi.WC[o['k']]; rr=ra+np.repeat(G[None],len(G),0)/3600/cd; dd=de+np.repeat(G[:,None],len(G),1)/3600; x,y=x0.all_world2pix(rr.ravel(),dd.ravel(),0,quiet=True); xs,ys=x0.all_world2pix(ra,de,0); x=x-xs+o['x'];y=y-ys+o['y']
        yy,xx=np.mgrid[:a.shape[0],:a.shape[1]]; Q=np.exp(-((xx.ravel()[None]-x[:,None])**2+(yy.ravel()[None]-y[:,None])**2)/2/.85**2)/e.ravel(); u=1/e.ravel(); uu=u@u; z1=z-u*(u@z)/uu; Q1=Q-np.outer(Q@u/uu,u); g=(Q1@z1)**2/(Q1**2).sum(1); X+=g.reshape(len(G),len(G))
    c=len(G)//2; j=np.unravel_index(X.argmax(),X.shape); return dict(at=X[c,c],mx=X.max(),dx=G[j[1]],dy=G[j[0]]),amps,X
def job(r):
    i,ra,de,G=r
    try:
        O=search(ra,de)
        if not O: return dict(id=i,ns=0)
        lp,P,h,sn=best(O); d=dict(id=i,G=G,ns=len(O),lp=lp,P=P,h=h,sn=sn,scat=np.median([o['s'] for o in O])/10**(-.4*(G-20.44)))
        if lp<-3: l,a,_=locate(O,P,h,ra,de); d.update(l); d['amp']=np.median([x[0] for x in a])/10**(-.4*(G-20.44)); d['secs']=' '.join(f"{o['k'][0]}:{100*x[0]/10**(-.4*(G-20.44)):.0f}" for o,x in zip(O,a))
        return d
    except Exception as e: return dict(id=i,err=repr(e)[:80])
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    L=pd.read_csv(sys.argv[1],dtype={'id':str}); out=[]; t0=time.time(); N=int(sys.argv[3]) if len(sys.argv)>3 else 8
    with ProcessPoolExecutor(N) as ex:
        for n,d in enumerate(ex.map(job,L[['id','ra','dec','G']].values.tolist())):
            out.append(d)
            if n%20==0: pd.DataFrame(out).to_csv(sys.argv[2],index=False); print(n,len(L),round(time.time()-t0),flush=True)
    pd.DataFrame(out).to_csv(sys.argv[2],index=False); print('DONE',round(time.time()-t0),flush=True)
