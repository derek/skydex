
import sys,os,numpy as np,pandas as pd,warnings
from multiprocessing import Pool
from scipy.optimize import least_squares
warnings.filterwarnings('ignore')
C=sys.argv[1] if len(sys.argv)>1 else ''
def err(g): # Hodgkin et al. 2021 per-transit scatter of alerts photometry
    x=np.clip(g,12,21); return 3.43779-(x/1.13759)+(x/3.44123)**2-(x/6.51996)**3+(x/11.45922)**4
def load(n):
    t,m=[],[]
    for l in open(C+'gal/'+n+'.csv'):
        c=l.strip().split(',')
        try: a,b=float(c[1])-2450000,float(c[2])
        except Exception: continue
        t.append(a);m.append(b)
    t,m=np.array(t),np.array(m)
    if len(t)==0: return t,m,m
    o=np.argsort(t);t,m=t[o],m[o]
    k=np.r_[0,np.cumsum(np.diff(t)>.6)]
    T=np.array([t[k==i].mean() for i in range(k[-1]+1)]);M=np.array([np.median(m[k==i]) for i in range(k[-1]+1)]);N=np.array([(k==i).sum() for i in range(k[-1]+1)])
    E=np.maximum(err(M)/np.sqrt(np.minimum(N,2)),.01)
    return T,M,E
def A(t,t0,te,u0):
    u2=u0**2+((t-t0)/te)**2; return (u2+2)/np.sqrt(u2*(u2+4))
def lin(a,f,e,cap=True):
    w=1/e;M=np.c_[a,np.ones(len(a))]*w[:,None];c=np.linalg.lstsq(M,f*w,rcond=None)[0]
    if c[0]<0:c=np.array([0,np.sum(f*w*w)/np.sum(w*w)])
    elif cap and c[0]>1.05*c[1]:
        g=(1+1.05*a)*w;b=np.sum(g*f*w)/np.sum(g*g);c=np.array([1.05*b,b])
    return c,(f-c[0]*a-c[1])*w
def fit(t,f,e,kind,starts):
    sh={'lens':lambda p:A(t,p[0],np.exp(p[1]),np.exp(p[2]))-1,
        'skew':lambda p:np.where(t<p[0],A(t,p[0],np.exp(p[1]),np.exp(p[2])),A(t,p[0],np.exp(p[3]),np.exp(p[2])))-1,
        'exp':lambda p:np.where(t<p[0],np.exp(-((t-p[0])/np.exp(p[1]))**2),np.exp(-(t-p[0])/np.exp(p[2])))}[kind]
    b=None
    def fun(p):
        r=lin(np.nan_to_num(sh(p),nan=0,posinf=1e3),f,e,kind!='exp')[1]
        if kind!='exp': r=np.r_[r,20*max(p[2]-np.log(1.5),0),20*max(np.log(.005)-p[2],0),20*max(p[1]-np.log(600),0)]
        return r
    for s in starts:
        try:r=least_squares(fun,s,loss='soft_l1',f_scale=3,x_scale=np.r_[5,np.full(len(s)-1,.3)],max_nfev=100)
        except Exception:continue
        if b is None or r.cost<b.cost:b=r
    if b is None:return None
    c,z=lin(sh(b.x),f,e,kind!='exp');return b,c,z
def one(n):
    try:
        t,m,e=load(n)
        if len(t)<15:return dict(name=n,n=len(t))
        ref=np.median(m);m=2*ref-m;f=10**(-.4*(m-ref));ef=e*f/1.0857
        # running 3-point brightest
        i=np.argmax([np.median(f[max(0,j-1):j+2]) for j in range(len(f))]);pk=[t[i],t[np.argmax(f)]]
        st=[(p,np.log(te),np.log(u)) for p in pk for te in(15,50,150) for u in(.1,.6)]
        r=fit(t,f,ef,'lens',st)
        b,c,z=r;t0,te,u0=b.x[0],np.exp(b.x[1]),np.exp(b.x[2])
        a=A(t,t0,te,u0)-1;am=a.max() if len(a) else 0
        on=a*c[0]/max(c[1],1e-3)>.05
        q=dict(name=n,n=len(t),t0=t0,te=te,u0=u0,fs=c[0],fb=c[1]-c[0],base=ref-2.5*np.log10(max(c[1],1e-6)),amp=2.5*np.log10(1+c[0]*a.max()/max(c[1],1e-6)),
          chi_all=np.mean(z**2),chi_on=np.mean(z[on]**2) if on.any() else np.nan,chi_off=np.mean(z[~on]**2) if (~on).any() else np.nan,rob_off=1.4826*np.median(abs(z[~on]-np.median(z[~on]))) if (~on).any() else np.nan,
          non=int(on.sum()),nbef=int((on&(t<t0)).sum()),naft=int((on&(t>t0)).sum()),off_bef=int(((~on)&(t<t0)).sum()),off_aft=int(((~on)&(t>t0)).sum()),
          maxgap=float(np.max(np.diff(np.r_[t0-1.5*te,t[(t>t0-1.5*te)&(t<t0+1.5*te)],t0+1.5*te]))/te))
        c0,z0=lin(np.zeros(len(t)),f,ef);q['dflat']=np.sum(z0**2)-np.sum(z**2)
        s=fit(t,f,ef,'skew',[np.r_[b.x,b.x[1]],np.r_[b.x[0],b.x[1]-.7,b.x[2],b.x[1]+.3]]);q['dskew']=2*(b.cost-s[0].cost);q['skew']=np.exp(s[0].x[3]-s[0].x[1])
        g=fit(t,f,ef,'exp',[(p,np.log(x),np.log(y)) for p in pk for x,y in((5,30),(20,100),(80,300))]);q['dexp']=2*(g[0].cost-b.cost)
        zz=z[~on];q['zmax_off']=np.sort(abs(zz))[-3:].mean() if len(zz)>3 else np.nan
        return q
    except Exception as x:return dict(name=n,err=repr(x)[:80])
if __name__=='__main__':
    out=C+'flip.csv';old=pd.DataFrame(dict(name=[]));N=[l for l in open(C+'names.txt').read().split() if os.path.exists(C+'gal/'+l+'.csv') and l not in set(old.name)]
    with Pool(4) as p:R=p.map(one,N,chunksize=8)
    pd.concat([old,pd.DataFrame(R)]).to_csv(out,index=False)
