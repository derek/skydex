"""CD-50 2887: refit the two eclipses and the Gaia speeds from the attached tables, then print mass and size. Needs numpy, scipy, pandas; no network; under a minute."""
import json,pathlib
import numpy as np,pandas as pd
from scipy.optimize import least_squares
H=pathlib.Path(__file__).resolve().parent
L=pd.read_csv(H/'cd-50-2887-eclipse-light.csv');V=pd.read_csv(H/'cd-50-2887-gaia-speeds.csv')
P=51.75386;OFF=22.771812           # period and crossing-to-hiding gap (days) from the full fit
NR=250;RR=(np.arange(NR)+.5)/NR;MU=np.sqrt(1-RR**2);WW=RR*2/NR
def lost(d,k,u):                   # share of a limb-darkened disc covered by a disc k times its size
    I=1-u[0]*(1-MU)-u[1]*(1-MU)**2;out=np.zeros(len(d));m=d<1+k
    if m.any():
        D=d[m][:,None];c=(D**2+RR**2-k*k)/(2*D*RR+1e-12);out[m]=(np.arccos(np.clip(c,-1,1))/np.pi*I*WW).sum(1)/(I*WW).sum()
    return out
def orbit(t,ec,es):                # t in days since the crossing
    e=np.hypot(ec,es);w=np.arctan2(es,ec);f0=np.pi/2-w;E0=2*np.arctan2(np.sqrt(1-e)*np.sin(f0/2),np.sqrt(1+e)*np.cos(f0/2))
    M=np.mod(2*np.pi*t/P+E0-e*np.sin(E0)+np.pi,2*np.pi)-np.pi;E=M+e*np.sin(M)
    for _ in range(8):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)),1-e*np.cos(E),e,w
def light(t,rs,k,ci,J,ec,es,u):
    f,r,e,w=orbit(t,ec,es);s=np.sin(f+w);b=s<0
    if b.any(): f,r=orbit(np.where(b,t-.00215,t),ec,es)[:2];s=np.sin(f+w)   # light travel time
    d=r*np.sqrt(np.clip(1-s*s*(1-ci*ci),0,1));r1=rs/(1+k);r2=rs-r1;l2=J*k*k;F=np.ones(len(t))
    F[~b]-=lost(d[~b]/r1,k,u)/(1+l2);F[b]-=lost(d[b]/r2,1/k,(.3,.3))*l2/(1+l2);return F
G=[]
for (sec,ecl),g in L.groupby(['sector','eclipse']):
    ex=(1800 if sec in(7,8) else 600)/86400;n=5 if sec in(7,8) else 3
    G.append((g.hours.values/24+(OFF if ecl=='hidden' else 0),g.flux.values,(np.arange(n)-(n-1)/2)/n*ex,1.4826*np.median(np.abs(g.flux-g.model))))
def res(q):
    rs,k,ci,J,ec,es,K,gam,u1,u2=q;o=[]
    for t,y,x,s in G:
        m=np.mean([light(t+a,rs,k,ci,J,ec,es,(u1,u2)) for a in x],0);o.append((y-m*(y@m)/(m@m))/s)
    f,r,e,w=orbit(V.days_since_crossing.values,ec,es);o.append((gam+K*(np.cos(f+w)+e*np.cos(w))-V.speed_km_s.values)/V.error_km_s.values)
    return np.concatenate(o+[[(u1-.42)/.06,(u2-.18)/.08]])
z=least_squares(res,[.0158,.188,.0065,.062,-.094,.1,7.1,79.5,.42,.18],x_scale=[1e-3,.01,.003,.02,.005,.02,.2,.2,.05,.05],loss='soft_l1')
rs,k,ci,J,ec,es,K,gam,u1,u2=z.x;e=np.hypot(ec,es);si=np.sqrt(1-ci*ci);GM=1.32712440018e20;day=86400
fm=P*day*(K*1e3)**3*(1-e*e)**1.5/(2*np.pi*GM);M1=.745;M2=.1
for _ in range(50):M2=(fm*(M1+M2)**2)**(1/3)/si
a=(GM*(M1+M2)*(P*day)**2/(4*np.pi**2))**(1/3)/6.957e8
out=dict(eccentricity=e,inclination_deg=np.degrees(np.arccos(ci)),speed_swing_km_s=K,size_ratio=k,brightness_per_area_ratio=J,assumed_big_star_mass=M1,small_star_mass=M2,big_star_radius=a*rs/(1+k),small_star_radius=a*rs*k/(1+k))
out={a_:round(float(b),5) for a_,b in out.items()};print(json.dumps(out,indent=1));(H/'results.json').write_text(json.dumps(out,indent=1)+'\n')
