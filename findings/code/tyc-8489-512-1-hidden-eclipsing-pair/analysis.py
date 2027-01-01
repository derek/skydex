#!/usr/bin/env python3
"""Weigh the unseen partner of TYC 8489-512-1 from eclipse delays plus Gaia's orbit.
Inputs beside this file: eclipse_delays.csv, gaia_g_visits.csv, gaia_speeds.csv, gaia_orbit.json. Needs numpy and pandas."""
import json, os, numpy as np, pandas as pd
H=os.path.dirname(os.path.abspath(__file__)); R=lambda n: os.path.join(H,n)
o=json.load(open(R("gaia_orbit.json"))); C=499.004784/60  # light minutes per au
def kep(t,P,e,w,tp):
    M=2*np.pi*((t-tp)/P%1); E=M.copy()
    for _ in range(80): E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E,2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2))
P,e,w,tp=o["period"],o["eccentricity"],np.radians(o["arg_periastron"]),936.875+o["t_periastron"]
def z(t):  # distance of the visible star behind the balance point, in units of a1 sin i
    E,nu=kep(np.asarray(t,float),P,e,w,tp); return (1-e*np.cos(E))*np.sin(nu+w)
# 1. size of the delay in TESS
d=pd.read_csv(R("eclipse_delays.csv")); t,y,s=d.btjd.values,d.delay_min.values,d.error_with_scatter_min.values
def lsq(A,y,s):
    A=A/s[:,None]; b=y/s; C_=np.linalg.inv(A.T@A); x=C_@(A.T@b); return x,np.sqrt(np.diag(C_)),((b-A@x)**2).sum()
one=np.ones_like(t); x,sx,c1=lsq(np.c_[one,t-t.mean(),z(t)],y,s); _,_,c0=lsq(np.c_[one,t-t.mean()],y,s)
print(f"TESS delay {x[2]:.2f} +- {sx[2]:.2f} min; chi2 {c0:.1f} without, {c1:.1f} with the delay ({len(t)} points)")
amp,eamp=x[2],sx[2]
# 2. the same delay in Gaia's own visits (period free in a narrow range, two harmonics)
g=pd.read_csv(R("gaia_g_visits.csv")); tg,f=g.btjd.values,g.g_flux.values
A=np.arange(-16,8.1,.5); Ps=o["dip_period_days"]*(1+np.linspace(-3e-5,3e-5,101)); m=[]
for a in A:
    v=[]
    for p in Ps:
        h=2*np.pi*(tg-a/1440*z(tg))/p; M=np.c_[np.ones_like(h),np.cos(h),np.sin(h),np.cos(2*h),np.sin(2*h)]; q,*_=np.linalg.lstsq(M,f,rcond=None); v.append(((f-M@q)**2).sum())
    m.append(min(v))
m=np.array(m); c=m/m.min()*(len(tg)-8); c-=c.min(); print(f"Gaia alone: {A[c.argmin()]:.1f} min, 1-sigma {A[c<1].min()} to {A[c<1].max()}; no delay is worse by chi2 {c[abs(A)<.01][0]:.1f}")
# 3. weights, no assumed star mass
n=100000; r=np.random.default_rng(1); G=lambda k: r.normal(o[k],o[k+"_error"],n)
K,ee,i=G("semi_amplitude_primary"),G("eccentricity"),np.radians(G("inclination")); ap=abs(r.normal(amp,eamp,n))/C
a1=K*P*86400*np.sqrt(1-ee**2)/(2*np.pi)/1.495978707e8; a=(a1+ap)/np.sin(i); M=a**3/(P/365.25)**2
light=(a1/np.sin(i)-G("semi_major_axis")/G("parallax"))/a
for k,v in {"visible star (Suns)":M*ap/(a1+ap),"hidden pair (Suns)":M*a1/(a1+ap),"pair's share of the light (%)":100*light}.items(): print(k,"%.2f (%.2f to %.2f)"%tuple(np.percentile(v,[50,16,84])))
print("star's own delay would be +%.2f min"%(np.median(a1)*C))
