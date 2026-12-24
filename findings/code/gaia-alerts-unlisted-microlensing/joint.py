
"""Joint Gaia + ZTF fits: simple lens, lens with Earth's orbit (parallax), and a lopsided-rise comparison."""
import sys,os,json,numpy as np,pandas as pd,warnings
from multiprocessing import Pool
from scipy.optimize import least_squares
warnings.filterwarnings('ignore')
C=sys.argv[1];sys.path.insert(0,C)
import fit as FT,zfit as ZF
FT.C=C;ZF.C=C
def data(n):
    D=[]
    try:
        t,m,e=FT.load(n)
        if len(t)>=5:
            r=np.median(m);f=10**(-.4*(m-r));D.append(('G',t,f,e*f/1.0857,r))
    except FileNotFoundError:pass
    if os.path.exists(C+'ztf/'+n+'.json'):
        for l,t,f,e,r in ZF.load(n):
            if len(t)>=15:D.append((l,t,f,e,r))
    return D
def sun(t): # Sun's geocentric position, low precision (USNO), equatorial, AU
    d=t+2450000-2451545.0;g=np.radians((357.529+.98560028*d)%360);q=280.459+.98564736*d;L=np.radians(q+1.915*np.sin(g)+.02*np.sin(2*g));R=1.00014-.01671*np.cos(g)-.00014*np.cos(2*g);e=np.radians(23.439-3.6e-7*d)
    return np.c_[R*np.cos(L),R*np.cos(e)*np.sin(L),R*np.sin(e)*np.sin(L)]
def shift(t,ra,de,t0):
    a,d=np.radians(ra),np.radians(de);E=np.array([-np.sin(a),np.cos(a),0]);N=np.array([-np.sin(d)*np.cos(a),-np.sin(d)*np.sin(a),np.cos(d)])
    s=sun(t);s0=sun(np.array([t0]))[0];v=(sun(np.array([t0+1.]))[0]-sun(np.array([t0-1.]))[0])/2;x=s-s0-np.outer(t-t0,v);return x@N,x@E
def mag(t,p,sh=None):
    ta=(t-p[0])/np.exp(p[1]);be=np.full(len(t),p[2])
    if sh is not None:ta=ta+p[3]*sh[0]+p[4]*sh[1];be=be+p[3]*sh[1]-p[4]*sh[0]
    u2=ta**2+be**2+1e-8;return (u2+2)/np.sqrt(u2*(u2+4))
def solve(D,A):
    z=[];c=[]
    for d,a in zip(D,A):
        k,r=FT.lin(a-1,d[2],d[3],True);z.append(r);c.append(k)
    return z,c
def run(D,starts,sh=None,sc=None):
    if sc is None:sc=[1]*len(D)
    def f(p):
        z,_=solve(D,[mag(d[1],p,None if sh is None else sh[i]) for i,d in enumerate(D)]);r=np.concatenate([x/s for x,s in zip(z,sc)])
        r=np.r_[r,20*max(abs(p[2])-1.5,0),20*max(p[1]-np.log(900),0)]
        if sh is not None:r=np.r_[r,p[3]/.6,p[4]/.6]
        return r
    b=None
    for s in starts:
        try:q=least_squares(f,s,loss='soft_l1',f_scale=3,x_scale=np.r_[3,.2,.1,[.1]*(len(s)-3)],max_nfev=150)
        except Exception:continue
        if b is None or q.cost<b.cost:b=q
    return b
def one(a):
    n,ra,de,t0,te,u0=a
    try:
        D=data(n);S=[(t0,np.log(te*k),u) for k in(.7,1.4) for u in(max(u0,.02),.4)]
        b=run(D,S);z,_=solve(D,[mag(d[1],b.x) for d in D]);sc=[max(1.4826*np.median(abs(x-np.median(x))),.8) for x in z]
        b=run(D,[b.x]+S,sc=sc);z,c=solve(D,[mag(d[1],b.x) for d in D]);cov=np.linalg.pinv(b.jac.T@b.jac)
        sh=[shift(d[1],ra,de,b.x[0]) for d in D]
        p=run(D,[np.r_[b.x[:2],s*abs(b.x[2]),x,y] for s in(1,-1) for x,y in((0,0),(.15,.15),(-.15,.15),(.15,-.15),(-.15,-.15))],sh=sh,sc=sc);cp=np.linalg.pinv(p.jac.T@p.jac)
        zp,cc=solve(D,[mag(d[1],p.x,s) for d,s in zip(D,sh)])
        A=mag(np.array([b.x[0]]),b.x)[0];q=dict(name=n,t0=b.x[0],t0_err=cov[0,0]**.5,te=np.exp(b.x[1]),te_err=np.exp(b.x[1])*cov[1,1]**.5,u0=abs(b.x[2]),u0_err=cov[2,2]**.5,n=sum(len(d[1]) for d in D),chi=np.mean([np.mean((x/s)**2) for x,s in zip(z,sc)]),
          dcost_par=2*(b.cost-p.cost),te_p=np.exp(p.x[1]),te_p_err=np.exp(p.x[1])*cp[1,1]**.5,u0_p=p.x[2],piN=p.x[3],piE=p.x[4],pi=np.hypot(p.x[3],p.x[4]),pi_err=np.sqrt((cp[3,3]*p.x[3]**2+cp[4,4]*p.x[4]**2))/max(np.hypot(p.x[3],p.x[4]),1e-6),t0_p=p.x[0])
        for tag,k in(('G','G'),('g','zg'),('r','zr'),('i','zi')):
            v=[(ci[0]/ci[1],len(d[1]),d[4]-2.5*np.log10(ci[1]),2.5*np.log10(1+ci[0]*(A-1)/ci[1])) for d,ci in zip(D,c) if d[0].startswith(k)]
            vp=[(ci[0]/ci[1],len(d[1])) for d,ci in zip(D,cc) if d[0].startswith(k)]
            if v:w=[x[1] for x in v];q['fs_'+tag]=np.average([x[0] for x in v],weights=w);q['base_'+tag]=np.average([x[2] for x in v],weights=w);q['amp_'+tag]=np.average([x[3] for x in v],weights=w);q['fsp_'+tag]=np.average([x[0] for x in vp],weights=w)
        # how far each telescope alone supports the brightening
        for tag,sel in(('G',lambda l:l=='G'),('ZTF',lambda l:l!='G')):
            I=[i for i,d in enumerate(D) if sel(d[0])]
            q['gain_'+tag]=sum(np.sum((FT.lin(np.zeros(len(D[i][1])),D[i][2],D[i][3])[1]/sc[i])**2)-np.sum((z[i]/sc[i])**2) for i in I) if I else np.nan
            q['non_'+tag]=int(sum((1+c[i][0]*(mag(D[i][1],b.x)-1)/c[i][1]>1.05).sum() for i in I))
        return q
    except Exception as x:return dict(name=n,err=repr(x)[:100])
if __name__=='__main__':
    d=pd.read_csv(sys.argv[2])
    with Pool(4) as p:R=p.map(one,d[['name','ra','dec','t0','te','u0']].values.tolist(),chunksize=1)
    pd.DataFrame(R).to_csv(sys.argv[3],index=False)
