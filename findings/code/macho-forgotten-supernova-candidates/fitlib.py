
import numpy as np
from scipy.optimize import least_squares
def A(t,t0,lte,u0):
    u2=u0*u0+((t-t0)/np.exp(lte))**2+1e-9; return (u2+2)/np.sqrt(u2*(u2+4))
def bands(L):
    D=[]
    for m,e in ((L['mr'],L['er']),(L['mb'],L['eb'])):
        g=(e>0)&(e<.7);t=L['T'][g].astype(float);m0=np.median(m[g]);f=10**(-.4*(m[g].astype(float)-m0));s=np.sqrt((1.4*e[g])**2+.0002)*.921*np.maximum(f,.3)
        D.append([t,f,s])
    # rescale errors on data outside the bump
    a,b=L['ta'],L['tb'];w=max(b-a,10)
    for d in D:
        o=(d[0]<a-w)|(d[0]>b+w);k=1.4826*np.median(abs(d[1][o]-np.median(d[1][o]))/d[2][o]) if o.sum()>30 else 1; d[2]*=max(k,.6)
    return D
def lin(M,f,s,lo=0,hi=1.5):
    # f = c*(1 + fs*(M-1)); solve with 0<=fs<=hi
    w=1/s**2;x=M-1;sw=w.sum();mx=(w*x).sum()/sw;mf=(w*f).sum()/sw;b=(w*(x-mx)*(f-mf)).sum()/((w*(x-mx)**2).sum()+1e-12);a=mf-b*mx
    fs=b/max(a,1e-3)
    if fs<0:b=0;a=mf
    elif hi and fs>hi:
        y=1+hi*x;a=(w*y*f).sum()/(w*y*y).sum();b=hi*a
    return a,b
def rob(r):return np.where(abs(r)<3,r,np.sign(r)*np.sqrt(np.maximum(6*abs(r)-9,0)))
def fitlens(D,ts,te,blend=True):
    def res(p,full=False):
        o=[];c=[]
        for t,f,s in D:
            M=A(t,*p)
            if blend:a,b=lin(M,f,s)
            else:
                y=M;a=(y*f/s**2).sum()/(y*y/s**2).sum();b=a
            o.append((f-a-b*(M-1))/s);c.append((a,b/a))
        r=np.concatenate(o);pen=[max(abs(p[2])-2,0)*20,max(p[1]-7,0)*20,max(.3-p[1],0)*20]
        return (r,c) if full else np.r_[rob(r),pen]
    best=None
    for lt in te:
        for u in (.1,.5,1.):
            q=least_squares(res,[ts,np.log(lt),u],x_scale=[2,.3,.2],max_nfev=60)
            if best is None or q.cost<best.cost:best=q
    r,c=res(best.x,True);return best.x,2*best.cost,c,r,best
def bump(t,t0,l1,l2,k):
    x=t-t0;tau=np.where(x<0,np.exp(l1),np.exp(l2));return np.exp(-np.power(abs(x)/tau+1e-9,np.exp(k)))
def fitbump(D,ts,te):
    """free lopsided bump: free heights in each colour, separate rise and fall, free peakedness"""
    def res(p,full=False):
        o=[];c=[]
        for t,f,s in D:
            M=1+bump(t,*p);a,b=lin(M,f,s,hi=None);o.append((f-a-b*(M-1))/s);c.append((a,b/a))
        r=np.concatenate(o);pen=[max(p[1]-7,0)*20,max(p[2]-7,0)*20,max(-1-p[1],0)*20,max(-1-p[2],0)*20,max(abs(p[3])-1.3,0)*20]
        return (r,c) if full else np.r_[rob(r),pen]
    best=None
    for a in te:
        for k in (0.,.6):
            q=least_squares(res,[ts,np.log(a),np.log(a),k],x_scale=[2,.3,.3,.3],max_nfev=80)
            if best is None or q.cost<best.cost:best=q
    r,c=res(best.x,True);return best.x,2*best.cost,c
