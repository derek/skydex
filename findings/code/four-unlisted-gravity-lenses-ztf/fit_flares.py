"""Refit eleven one-time flares as a single gravity lens, and as a lopsided flare for comparison.
Reads ztf_nightly.csv beside this file (nightly ZTF brightness in units of the resting level) and prints one line per star.
Needs numpy, scipy, pandas. Takes under a minute."""
import os,sys,numpy as np,pandas as pd
from scipy.optimize import least_squares
H=os.path.dirname(os.path.abspath(__file__));f=os.path.join(H,'ztf_nightly.csv')
if not os.path.exists(f):f=os.path.join(H,'..','tables','ztf_nightly.csv')
D=pd.read_csv(f)
def lens(t,p):                      # extra light of a point lens: p = peak day, log crossing time, closest approach
    u=np.sqrt(((t-p[0])/np.exp(p[1]))**2+p[2]**2+1e-9);return (u*u+2)/(u*np.sqrt(u*u+4))-1
def flare(t,p):                     # bump with its own rise time, fall time and pointedness
    x=np.where(t<p[0],(t-p[0])/np.exp(p[1]),(t-p[0])/np.exp(p[2]));return np.exp(-.5*np.abs(x)**p[3])
def resid(p,model,C,lin=False):     # every curve has its own resting level and share of changing light
    R=[];S=[]
    for t,y,e,rest in C:
        A=model(t,p)
        if not rest:h=(A*y/e**2).sum()/max((A*A/e**2).sum(),1e-9);R.append((y-h*A)/e);continue   # alert brightness: extra light only
        X=np.c_[np.ones(len(t)),A];c=np.linalg.lstsq(X/e[:,None],y/e,rcond=None)[0]
        if model is lens and c[1]>1.05*c[0]:x=1+1.05*A;a=(x*y/e**2).sum()/(x*x/e**2).sum();c=np.array([a,1.05*a])
        R.append((y-X@c)/e);S.append(c[1]/c[0])
    return S if lin else np.concatenate(R)
def fit(model,C,starts,lo,hi):
    b=[least_squares(resid,np.clip(s,np.add(lo,1e-6),np.add(hi,-1e-6)),args=(model,C),loss='soft_l1',f_scale=3,bounds=(lo,hi),x_scale=[2,.2,.1] if model is lens else [2,.3,.3,.3],max_nfev=150) for s in starts];return min(b,key=lambda r:r.cost)
if __name__=='__main__':
    out=[]
    for k,d in D.groupby('star',sort=False):
        C=[(g.mjd.values,g.flux.values,g.err.values,not n.startswith('ALERT')) for n,g in d.groupby('curve')];t0,te,u0=d.start_t0.iloc[0],d.start_te.iloc[0],d.start_u0.iloc[0]
        lo,hi=[t0-1.5*te-10,0,0],[t0+1.5*te+10,6.8,2];r=fit(lens,C,[[t0,np.log(te),u0],[t0,np.log(te*.6),.3],[t0,np.log(te*1.5),.3]],lo,hi);p=r.x
        cv=np.linalg.pinv(r.jac.T@r.jac);T=np.exp(p[1])
        q=fit(flare,C,[[p[0],np.log(T*.6),np.log(T*.6),1.2],[p[0]-T/4,np.log(T*.2),np.log(T*.8),1.],[p[0]+T/4,np.log(T*.8),np.log(T*.3),1.5]],[p[0]-T-10,-1,-1,.5],[p[0]+T+10,6.5,6.5,4])
        n=len(d);out.append(dict(star=k,peak_mjd=round(p[0],2),peak_err=round(cv[0,0]**.5,2),crossing_days=round(T,2),crossing_err=round(T*cv[1,1]**.5,2),closest_u0=round(p[2],3),peak_times_brighter=round(1+lens(p[:1],p)[0],2),misfit_lens=round(2*r.cost,1),misfit_lopsided_flare=round(2*q.cost,1),nights=n));print(out[-1],flush=True)
    pd.DataFrame(out).to_csv(os.path.join(H,'refit.csv') if len(sys.argv)<2 else sys.argv[1],index=False)
