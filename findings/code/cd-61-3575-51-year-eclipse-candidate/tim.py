import sys;sys.path.insert(0,'code')
from det import *
x,_,d=pd.read_pickle('work/lc/mb441.pkl');d,g=clean(d);y=g.yr.values;m=g.m.values
A=(y>1926)&(y<1938);B=(y>1977)&(y<1990)
def trap(t,t0,dur,tau):   # t0 mid, dur mid-ingress to mid-egress, tau = ingress length
    return np.clip((dur/2+tau/2-abs(t-t0))/tau,0,1)
rng=np.random.default_rng(1)
def lnl(p):
    t1,P,dur,tau,dep,b1,b2,s=p
    if not(1930<t1<1934 and 49<P<53 and 1<dur<4 and .01<tau<1.9 and tau<dur and 0<dep<3 and .05<s<.6): return -1e99
    r1=m[A]-b1-dep*trap(y[A],t1,dur,tau);r2=m[B]-b2-dep*trap(y[B],t1+P,dur,tau);r=np.r_[r1,r2]/s
    return np.sum(-2.0*np.log1p(r*r/3))-len(r)*np.log(s)   # Student-t nu=3
N=48;p0=np.array([1932.1,51,2.3,.1,.8,12.1,12.1,.15]);W=p0+rng.normal(size=(N,8))*[.05,.05,.1,.02,.03,.02,.02,.01];W[:,3]=abs(W[:,3])+.02
L=np.array([lnl(w) for w in W]);ch=[]
for it in range(5000):
    for S in(0,1):
        a=np.arange(S,N,2);b=np.arange(1-S,N,2);z=(rng.random(len(a))+1)**2/2;q=W[rng.choice(b,len(a))];pr=q+(W[a]-q)*z[:,None]
        l=np.array([lnl(w) for w in pr]);ok=np.log(rng.random(len(a)))<7*np.log(z)+l-L[a];W[a[ok]]=pr[ok];L[a[ok]]=l[ok]
    if it>1500 and it%5==0: ch.append(W.copy())
c=np.concatenate(ch);np.save('work/ch441.npy',c)
for n,v in zip('t1 P dur tau dep b1 b2 s'.split(),c.T):print(n,np.percentile(v,[2.5,16,50,84,97.5]).round(3))
print('next start/mid/end',[np.percentile(v,[2.5,50,97.5]).round(2) for v in (c[:,0]+2*c[:,1]-c[:,2]/2-c[:,3]/2,c[:,0]+2*c[:,1],c[:,0]+2*c[:,1]+c[:,2]/2+c[:,3]/2)])
print('prev',np.percentile(c[:,0]-c[:,1]+c[:,2]/2,[2.5,97.5]))
best=np.median(c,0);sm=pd.Series(m).groupby(np.floor(y)).transform('median')
for n in range(2,13):
    P=best[1]/n;o=[]
    for j in range(-n*2,n*3+1):
        if j%n==0 : continue
        t=best[0]+j*P;q=abs(y-t)<best[2]/2-.1
        bb=(abs(y-t)>1.8)&(abs(y-t)<7)
        if q.sum()>2:o.append((round(t,1),int(q.sum()),round(np.median(m[q])-np.median(m[bb]),2)))
    print(n,round(P,2),o)
