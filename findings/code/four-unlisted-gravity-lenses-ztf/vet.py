
"""Second look: joint fit of every g, r, i curve of each candidate, against rival shapes."""
import sys,os,glob,pickle,numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
W=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,'.')
from scipy.optimize import least_squares
def Am(t,p):
    u=((t-p[0])/np.exp(p[1]))**2+p[2]**2+1e-9;return (u+2)/np.sqrt(u*(u+4))-1
def sun(t):
    d=t+2400000.5-2451545.0;g=np.radians((357.529+.98560028*d)%360);q=280.459+.98564736*d;L=np.radians(q+1.915*np.sin(g)+.02*np.sin(2*g));R=1.00014-.01671*np.cos(g)-.00014*np.cos(2*g);e=np.radians(23.439-3.6e-7*d)
    return np.c_[R*np.cos(L),R*np.cos(e)*np.sin(L),R*np.sin(e)*np.sin(L)]
def shift(t,ra,de,t0):
    a,d=np.radians(ra),np.radians(de);E=np.array([-np.sin(a),np.cos(a),0]);N=np.array([-np.sin(d)*np.cos(a),-np.sin(d)*np.sin(a),np.cos(d)])
    s0=sun(np.array([t0]))[0];v=(sun(np.array([t0+1.]))[0]-sun(np.array([t0-1.]))[0])/2;x=sun(t)-s0-np.outer(t-t0,v);return x@N,x@E
def Ap(t,p,sh):
    ta=(t-p[0])/np.exp(p[1])+p[3]*sh[0]+p[4]*sh[1];be=p[2]+p[3]*sh[1]-p[4]*sh[0];u=ta**2+be**2+1e-9;return (u+2)/np.sqrt(u*(u+4))-1
def flare(t,p): # lopsided bump: different rise and fall times
    x=np.where(t<p[0],(t-p[0])/np.exp(p[1]),(t-p[0])/np.exp(p[2]));return np.exp(-.5*np.abs(x)**p[3])
def lin(A,F,sg,cap=1.05):
    w=1/sg**2;M=np.c_[np.ones(len(A)),A]*np.sqrt(w)[:,None];c=np.linalg.lstsq(M,F*np.sqrt(w),rcond=None)[0]
    if c[1]>cap*c[0] or c[1]<0:
        x=1+cap*A if c[1]>0 else np.ones(len(A));a=(x*F*w).sum()/(x*x*w).sum();c=np.array([a,cap*a if c[1]>0 else 0.])
    return c,(F-c[0]-c[1]*A)/sg
def night(t,m):
    # nightly medians, error from scatter
    k=np.floor(t);U,i=np.unique(k,return_inverse=True);return np.array([t[i==j].mean() for j in range(len(U))]),np.array([np.median(m[i==j]) for j in range(len(U))]),np.bincount(i)
def prep(L,p0):
    D=[]
    for oid,fl,t,m in L:
        T,M,n=night(t,m);A=Am(T,p0);k=A<.03
        if k.sum()<12: continue
        q=np.median(M[k]);s=max(1.4826*np.median(np.abs(M[k]-q)),.008);F=10**(-.4*(M-q));sg=np.maximum(.921*s,.01)*np.sqrt(np.maximum(F,.5))
        D.append(dict(oid=oid,fl=fl,t=T,F=F,sg=sg,q=q,s=s))
    return D
def run(D,f,starts,xs,lb,ub):
    b=None
    def g(p): return np.concatenate([lin(f(d,p),d['F'],d['sg'])[1] for d in D])
    for s in starts:
        try:r=least_squares(g,np.clip(s,np.array(lb)+1e-6,np.array(ub)-1e-6),loss='soft_l1',f_scale=3,x_scale=xs,bounds=(lb,ub),max_nfev=80)
        except Exception:continue
        if b is None or r.cost<b.cost:b=r
    return b
def one(r,par=True):
    p0=[r['t0'],np.log(r['te']),r['u0']];D=prep(r['lc'],p0)
    if not D: return None
    B=run(D,lambda d,p:Am(d['t'],p),[p0,[r['t0'],np.log(r['te']*.6),.3],[r['t0'],np.log(r['te']*1.5),.3]],[2,.2,.1],[r['t0']-r['te']-20,0,0],[r['t0']+r['te']+20,6.8,2])
    if B is None: return None
    D=prep(r['lc'],B.x)
    if not D: return None
    p=B.x;te=np.exp(p[1]);o=dict(oid=r['oid'],ra=r['ra'],dec=r['dec'],med=r['med'],t0=p[0],te=te,u0=p[2],chi=2*B.cost,n=sum(len(d['t']) for d in D),ncur=len(D))
    lb0=[p[0]-te*1.5-10,0,0];ub0=[p[0]+te*1.5+10,6.8,2]
    B=run(D,lambda d,q:Am(d['t'],q),[p],[2,.2,.1],lb0,ub0);p=B.x;o['chi']=2*B.cost
    try:cv=np.linalg.pinv(B.jac.T@B.jac);o['te_err']=np.exp(p[1])*cv[1,1]**.5;o['t0_err']=cv[0,0]**.5;o['u0_err']=cv[2,2]**.5
    except Exception:pass
    F=run(D,lambda d,q:flare(d['t'],q),[[p[0],np.log(te*.6),np.log(te*.6),1.2],[p[0]-te/4,np.log(te*.2),np.log(te*.8),1.],[p[0]+te/4,np.log(te*.8),np.log(te*.3),1.5]],[2,.3,.3,.3],[p[0]-te-10,-1,-1,.5],[p[0]+te+10,6.5,6.5,4])
    if F is not None: o['chi_flare']=2*F.cost;o['asym']=F.x[2]-F.x[1]
    if par:
        S=[shift(d['t'],r['ra'],r['dec'],p[0]) for d in D]
        for d,s in zip(D,S): d['sh']=s
        P=run(D,lambda d,q:Ap(d['t'],q,d['sh']),[np.r_[p[:2],s*max(p[2],.03),x,y] for s in (1,-1) for x,y in ((0,0),(.2,.2),(-.2,.2),(.2,-.2),(-.2,-.2))],[2,.2,.1,.1,.1],[lb0[0],0,-2,-1.5,-1.5],[ub0[0],6.8,2,1.5,1.5])
        if P is not None:
            cv=np.linalg.pinv(P.jac.T@P.jac);o.update(chi_par=2*P.cost,te_p=np.exp(P.x[1]),u0_p=P.x[2],t0_p=P.x[0],piN=P.x[3],piE=P.x[4],piN_err=cv[3,3]**.5,piE_err=cv[4,4]**.5,te_p_err=np.exp(P.x[1])*cv[1,1]**.5)
    A0=Am(p[:1],p)[0];Z=[]
    for nm,fl in (('g',1),('r',2),('i',3)):
        v=[]
        for d in D:
            if d['fl']!=fl: continue
            A=Am(d['t'],p);c,z=lin(A,d['F'],d['sg'],9.);c1,z=lin(A,d['F'],d['sg']);w=A>.05*0+.1*A0;w=A>.06
            Z.append((w.sum(),np.sum(np.minimum(z[w]**2,25)),(~w).sum(),np.sum(np.minimum(z[~w]**2,25)),np.abs(z[~w]).max() if (~w).any() else 0))
            if w.sum()>=3:
                e=1/np.sqrt((A**2/d['sg']**2).sum()-((A/d['sg']**2).sum())**2/(1/d['sg']**2).sum());v.append((c[1]/c[0],e/c[0],w.sum()))
        if v:
            v=np.array(v);w=1/v[:,1]**2;o['fs_'+nm]=(v[:,0]*w).sum()/w.sum();o['fse_'+nm]=max(w.sum()**-.5,.03);o['nin_'+nm]=int(v[:,2].sum());o['q_'+nm]=float(np.median([d['q'] for d in D if d['fl']==fl]))
    Z=np.array(Z);o['cin']=Z[:,1].sum()/max(Z[:,0].sum(),1);o['cout']=Z[:,3].sum()/max(Z[:,2].sum(),1);o['nin']=int(Z[:,0].sum())
    a=np.concatenate([d['t'] for d in D]);A=Am(a,p);o['nl']=int(np.unique(np.floor(a[(A>.06)&(a<p[0])])).size);o['nr']=int(np.unique(np.floor(a[(A>.06)&(a>p[0])])).size);o['npk']=int(np.unique(np.floor(a[np.abs(a-p[0])<.35*np.exp(p[1])])).size);o['Aobs']=float(A.max());o['span']=a.max()-a.min()
    # any second bump: best 3-night mean residual outside
    sb=0
    for d in D:
        c,z=lin(Am(d['t'],p),d['F'],d['sg']);
        if len(z)>4: sb=max(sb,np.max(np.convolve(np.clip(z,-6,6),np.ones(4)/2,'valid')))
    o['second']=sb
    return o
def loadall():
    R=[];I=[]
    for f in glob.glob(W+'/out/*.pkl'):
        r,i=pickle.load(open(f,'rb'));I.append(i);R+=r
    return R,pd.DataFrame(I)
def select(R):
    d=pd.DataFrame([{k:x.get(k) for k in ('oid','ra','dec','med','t0','te','ampobs','agree','nother','p')} for x in R]);d['i']=np.arange(len(d))
    d['has']=[x['lc'] is not None for x in R]
    # dates shared by many stars of one patch are camera or weather faults
    d['same']=[int(((d.p==p)&((d.t0-t).abs()<4)).sum()) for p,t in zip(d.p,d.t0)]
    return d
