import sys,os,json,numpy as np,pandas as pd,warnings
from multiprocessing import Pool
from scipy.optimize import least_squares
warnings.filterwarnings('ignore')
C=sys.argv[1] if len(sys.argv)>1 else ''
sys.path.insert(0,C or '.')
from fit import A,lin
def load(n,rad=1.5,d=None):
    """list of (label, t (JD-2450000), flux/median, err) nightly bins; one entry per ZTF object id"""
    j=json.load(open(C+'ztf/'+n+'.json')) if d is None else d;out=[]
    for k,v in j.items():
        l=v['lc']
        if len(l)<8:continue
        t=np.array([x['mjd'] for x in l])-49999.5;m=np.array([x['mag'] for x in l]);e=np.array([x['magerr'] for x in l])
        ref=np.median(m);f=10**(-.4*(m-ref));ef=np.maximum(e,.01)*f/1.0857;q=np.floor(t+.2).astype(int);u=np.unique(q)
        T=[];Fl=[];E=[]
        for i in u:
            s=q==i;w=1/ef[s]**2;T.append(t[s].mean());Fl.append(np.median(f[s]));E.append(max(np.sqrt(1/w.sum()),.008))
        if len(u)>=8:out.append((v['meta']['filter']+'_'+k,np.array(T),np.array(Fl),np.array(E),ref))
    return out
def rough(D):
    B=[]
    for l,t,f,e,r in D:
        k=np.floor(t/10)
        for i in np.unique(k):
            s=k==i
            if s.sum()>=2:B.append((t[s].mean(),np.median(f[s])/np.median(f)))
    B=np.array(B);return B
def fitall(D,kind,starts):
    sh={'lens':lambda t,p:A(t,p[0],np.exp(p[1]),np.exp(p[2]))-1,
     'skew':lambda t,p:np.where(t<p[0],A(t,p[0],np.exp(p[1]),np.exp(p[2])),A(t,p[0],np.exp(p[3]),np.exp(p[2])))-1,
     'exp':lambda t,p:np.where(t<p[0],np.exp(-((t-p[0])/np.exp(p[1]))**2),np.exp(-(t-p[0])/np.exp(p[2])))}[kind]
    def L(p):
        R=[lin(np.nan_to_num(sh(t,p),nan=0,posinf=1e3),f,e,kind!='exp') for _,t,f,e,_ in D];return [r[0] for r in R],[r[1] for r in R]
    def fun(p):
        r=np.concatenate(L(p)[1])
        if kind!='exp':r=np.r_[r,20*max(p[2]-np.log(1.5),0),20*max(np.log(.005)-p[2],0),20*max(p[1]-np.log(600),0)]
        return r
    b=None
    for s in starts:
        try:r=least_squares(fun,s,loss='soft_l1',f_scale=3,x_scale=np.r_[5,np.full(len(s)-1,.3)],max_nfev=60)
        except Exception:continue
        if b is None or r.cost<b.cost:b=r
    c,z=L(b.x);return b,c,z
def one(n,D=None):
    try:
        D=load(n) if D is None else D
        if not D:return dict(name=n,n=0)
        B=rough(D)
        if len(B)<6:return dict(name=n,n=len(B))
        i=np.argsort(-B[:,1])[:2];pk=[B[i[0],0]];
        st=[(p,np.log(te),np.log(u)) for p in pk for te in(12,40,110) for u in(.15,.7)]
        b,c,z=fitall(D,'lens',st);t0,te,u0=b.x[0],np.exp(b.x[1]),np.exp(b.x[2])
        t=np.concatenate([d[1] for d in D]);Z=np.concatenate(z);mg=np.concatenate([1+ci[0]*(A(d[1],t0,te,u0)-1)/max(ci[1],1e-3) for d,ci in zip(D,c)]);on=mg>1.05
        a0=A(np.array([t0]),t0,te,u0)[0]-1;am={}
        for d,ci in zip(D,c):
            o=(1+ci[0]*(A(d[1],t0,te,u0)-1)/max(ci[1],1e-3))>1.05
            if o.sum()>=3:am.setdefault(d[0][:2],[]).append((2.5*np.log10(1+ci[0]*a0/max(ci[1],1e-3)),o.sum(),ci[0]/ci[1]))
        W={k:(np.average([x[0] for x in v],weights=[x[1] for x in v]),np.average([x[2] for x in v],weights=[x[1] for x in v])) for k,v in am.items()}
        z0=np.concatenate([lin(np.zeros(len(d[1])),d[2],d[3])[1] for d in D])
        q=dict(name=n,n=len(t),t0=t0,te=te,u0=u0,amp_g=W.get('zg',(np.nan,))[0],amp_r=W.get('zr',(np.nan,))[0],fs_g=W.get('zg',(0,np.nan))[1],fs_r=W.get('zr',(0,np.nan))[1],
          chi_on=np.mean(Z[on]**2) if on.any() else np.nan,chi_off=np.mean(Z[~on]**2) if (~on).any() else np.nan,rob_on=1.4826*np.median(abs(Z[on])) if on.any() else np.nan,rob_off=1.4826*np.median(abs(Z[~on])) if (~on).any() else np.nan,
          non=int(on.sum()),nbef=int((on&(t<t0)).sum()),naft=int((on&(t>t0)).sum()),off_bef=int(((~on)&(t<t0)).sum()),off_aft=int(((~on)&(t>t0)).sum()),dflat=np.sum(z0**2)-np.sum(Z**2),mag=np.median([d[4] for d in D if d[0].startswith('zr')] or [d[4] for d in D]))
        s,_,_=fitall(D,'skew',[np.r_[b.x,b.x[1]]]);q['dskew']=2*(b.cost-s.cost);q['skew']=np.exp(s.x[3]-s.x[1])
        g,_,_=fitall(D,'exp',[(t0,np.log(x),np.log(y)) for x,y in((8,25),(40,120))]);q['dexp']=2*(g.cost-b.cost)
        # worst 10-day run of same-sign residual outside the event
        zz=Z[~on];tt=t[~on];kk=np.floor(tt/20);R=[abs(np.sum(zz[kk==i]))/np.sqrt((kk==i).sum()) for i in np.unique(kk) if (kk==i).sum()>=3];q['run_off']=max(R) if R else np.nan
        return q
    except Exception as x:return dict(name=n,err=repr(x)[:90])
if __name__=='__main__':
    out=C+'zfits.csv';old=pd.read_csv(out) if os.path.exists(out) else pd.DataFrame(dict(name=[]))
    N=[x[:-5] for x in os.listdir(C+'ztf')];N=[x for x in N if x not in set(old.name)][:int(sys.argv[2]) if len(sys.argv)>2 else None]
    with Pool(4) as p:R=p.map(one,N,chunksize=4)
    pd.concat([old,pd.DataFrame(R)]).to_csv(out,index=False)
