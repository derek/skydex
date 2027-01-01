#!/usr/bin/env python3
"""Hot-body model for the slow riser (reference; needs sncosmo only for the DECam filters, numpy, pandas, scipy).

usage: hot_body.py 168555_16408
Spectrum: a black body whose light below 3000 A (rest frame) drops linearly with wavelength, the usual rough picture of a
superluminous supernova (Nicholl et al. 2017). Brightness: L = Lp * max(0, 1 - ((t - tp)/tr)^2)^p, rest-frame days.
For each redshift the five numbers (Lp, tp, tr, T, p) are fitted; a 7% model error is added. Fluxes in nanomaggies."""
import numpy as np, pandas as pd, sncosmo, sys, os
from scipy.optimize import minimize
H=6.62607e-27; C=2.99792e10; KB=1.38065e-16; SB=5.6704e-5; MPC=3.08568e24
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
def dl(z,h0=70.,om=.3):
    x=np.linspace(0,z,400); return (1+z)*299792.458/h0*np.trapezoid(1/np.sqrt(om*(1+x)**3+1-om),x)*MPC
BND={k:sncosmo.get_bandpass('des'+k) for k in 'griz'}
WL={k:np.linspace(b.minwave(),b.maxwave(),80) for k,b in BND.items()}; TR={k:BND[k](WL[k]) for k in BND}
def f_nmgy(L,T,z,k,uv=True):
    w=WL[k]/(1+z)*1e-8; B=2*H*C**2/w**5/np.expm1(H*C/(w*KB*T)); 
    g=np.ones_like(w) if not uv else np.clip(WL[k]/(1+z)/3000.,0,1)
    fl=L*np.pi*B/(SB*T**4)/(4*np.pi*dl(z)**2)/(1+z)*g*1e-8  # erg/s/cm2/A observed
    w_=WL[k]; fn=np.trapezoid(fl*TR[k]*w_,w_)/np.trapezoid(3.631e-20*2.99792e18/w_**2*TR[k]*w_,w_); return fn*1e9
def model(p,q,z,uv):
    lL,tp,ltr,T,a=p; x=(q.mjd.values-tp)/(1+z)/np.exp(ltr); s=np.clip(1-x**2,0,None)**a
    u={k:f_nmgy(10**lL,T,z,k,uv) for k in set(q.f)}; return s*np.array([u[k] for k in q.f])
def chi(p,q,z,uv):
    lL,tp,ltr,T,a=p
    if not(3500<T<30000 and .5<a<4 and ltr<np.log(200) and ltr>np.log(5) and q.mjd.max()-60<tp<q.mjd.max()+200): return 1e6
    m=model(p,q,z,uv); return float((((q.flux-m)**2)/(q.err**2+(.07*m)**2)).sum())
def fit(q,z,uv=True):
    best=(1e9,None)
    for tp in (q.mjd.max()-5,q.mjd.max()+25,q.mjd.max()+60):
        for T in (5500,9000,15000):
            for tr in (60,110):
                l0=44+2*np.log10(max(z,.03)/.8); r=minimize(chi,[l0,tp,np.log(tr),T,1.5],args=(q,z,uv),method='Nelder-Mead',options=dict(maxiter=4000,maxfev=4000,initial_simplex=np.array([l0,tp,np.log(tr),T,1.5])+np.vstack([np.zeros(5),np.diag([.4,15,.3,2500,.5])])))
                if r.fun<best[0]: best=(r.fun,r.x)
    return best
if __name__=='__main__':
    import fit_all_curves as zfit
    from multiprocessing import Pool
    o=sys.argv[1]; q=zfit.data(o); J=[(q,z,uv) for uv in (True,False) for z in (.03,.05,.1,.2,.3,.4,.5,.6,.7,.8,.9,1.,1.1,1.2,1.4)]
    print(q.round(3).to_string())
    with Pool(3) as p: R=p.starmap(fit,J)
    out=[]
    for (q_,z,uv),(c,x) in zip(J,R):
        fr=f_nmgy(10**x[0],x[3],z,'r',uv); Mr=22.5-2.5*np.log10(fr)-5*np.log10(dl(z)/MPC*1e5)+2.5*np.log10(1+z)
        out.append(dict(uv_drop=uv,redshift=z,chi_squared=round(c,1),measurements=len(q),log10_peak_luminosity=round(x[0],2),peak_mjd=round(x[1]),rise_days_rest=round(float(np.exp(x[2])),0),temperature_K=round(x[3],-2),shape=round(x[4],2),absolute_mag=round(Mr,1)))
    d=pd.DataFrame(out); d.to_csv(f'hot_body_{o}.csv',index=False); print(d.to_string())
