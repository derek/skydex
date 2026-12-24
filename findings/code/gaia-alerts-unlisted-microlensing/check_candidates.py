"""Refits every candidate from the attached light curves: python check_candidates.py
Needs numpy, scipy, pandas. Prints peak date, crossing time and rise beside the published table, and the G, g and r rises."""
import os,numpy as np,pandas as pd
from scipy.optimize import least_squares
H=os.path.dirname(os.path.abspath(__file__));T=pd.read_csv(H+'/new_lens_candidates.csv')
L=pd.concat([pd.read_csv(H+'/gaia_light_curves.csv').assign(telescope='Gaia'),pd.read_csv(H+'/ztf_light_curves.csv').assign(telescope='ZTF')])
def mag(t,p): u2=((t-p[0])/np.exp(p[1]))**2+p[2]**2+1e-8;return (u2+2)/np.sqrt(u2*(u2+4))
def lin(a,f,e):
    w=1/e**2;A=np.c_[a,np.ones(len(a))];c=np.linalg.lstsq(A*w[:,None]**.5,f*w**.5,rcond=None)[0]
    if c[0]>1.05*c[1] or c[0]<0: x=1.05*a+1 if c[0]>0 else 0*a+1;b=(x*f*w).sum()/(x*x*w).sum();c=np.array([1.05*b if c[0]>0 else 0,b])
    return c,(f-A@c)/e
R=[]
for q in T.itertuples():
    D=[]
    for (s,b),d in L[L.name==q.name].groupby(['telescope','band']):
        if len(d)<(5 if s=='Gaia' else 15): continue
        r=d.mag.median();f=10**(-.4*(d.mag.values-r));D.append((b,d.jd.values-2450000,f,np.maximum(d.mag_err.values,.01)*f/1.0857))
    fun=lambda p:np.concatenate([lin(mag(t,p)-1,f,e)[1] for b,t,f,e in D]+[[20*max(abs(p[2])-1.5,0),20*max(p[1]-np.log(900),0)]])
    B=min((least_squares(fun,[q.peak_jd-2450000,np.log(q.tE_days*k),u],loss='soft_l1',f_scale=3,x_scale=[3,.2,.1]) for k in (.7,1.3) for u in (max(q.u0,.02),.4)),key=lambda r:r.cost)
    o=dict(name=q.name,peak_table=round(q.peak_jd-2450000,1),peak=round(B.x[0],1),tE_table=q.tE_days,tE=round(np.exp(B.x[1]),1))
    for b,t,f,e in D: c=lin(mag(t,B.x)-1,f,e)[0];o['rise_'+b]=round(2.5*np.log10(1+c[0]*(mag(B.x[:1],B.x)[0]-1)/c[1]),2)
    R.append(o)
R=pd.DataFrame(R);print(R.to_string());R.to_csv(H+'/refit.csv',index=False)
