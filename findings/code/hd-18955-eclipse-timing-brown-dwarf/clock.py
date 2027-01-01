"""Every eclipse time of the three-body model."""
import numpy as np, pandas as pd, trio as T3
def allecl(x,t0,t1):
    q_=dict(zip(T3.NAMES,x)); n0=int(np.floor((t0-q_['T'])/q_['P'])); n1=int(np.ceil((t1-q_['T'])/q_['P'])); off=(-1.42,1.60); N=[(n,k) for n in range(n0,n1+1) for k in (0,1)]
    tt=np.concatenate([q_['T']+n*43.3203+off[k]+np.array([-.25,-.12,0,.12,.25]) for n,k in N]); X=T3.run(q_,tt); o=[]
    for j,(n,k) in enumerate(N):
        S=X[j*5:j*5+5]; tl=tt[j*5:j*5+5]; d=S[:,1,:2]-S[:,0,:2]; c=np.polyfit(tl-tl[2],(d**2).sum(1),4); r=np.roots(np.polyder(c)); r=np.real(r[abs(np.imag(r))<1e-6]); r=r[np.argmin(np.polyval(c,r))] if len(r) else np.nan
        z=(q_['m1']*S[2,0,2]+q_['m2']*S[2,1,2])/(q_['m1']+q_['m2'])/T3.CAU; o.append((n,k,tl[2]+r+z))
    return pd.DataFrame(o,columns=['n','kind','t'])
def times(a): return allecl(*a).t.values
def stab(a):
    """Largest and smallest inner/outer stretch over `yr` years."""
    import reboundx; x,yr=a; q_=dict(zip(T3.NAMES,x)); s=T3.build(q_); rx=reboundx.Extras(s); f=rx.load_force('gr_potential'); rx.add_force(f); f.params['c']=T3.CAU; o=[]
    for t in np.linspace(0,yr*365.25,400): s.integrate(T3.TREF+t); b=s.orbits(primary=s.particles[0])[0] if False else s.particles[1].orbit(primary=s.particles[0]); c=s.particles[2].orbit(primary=s.com(last=2)); o.append((b.a,b.e,np.degrees(b.inc),c.a,c.e,np.degrees(c.inc)))
    return np.array(o)
