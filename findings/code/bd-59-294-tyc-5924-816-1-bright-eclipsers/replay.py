"""Refits both pairs from the TESS tables beside this file, then tests the result on Gaia's visits and on ASAS. No network; numpy, scipy, pandas, astropy; seconds."""
import os,sys,json
H=os.path.dirname(os.path.abspath(__file__));os.chdir(H);sys.path.insert(0,H)
import numpy as np,pandas as pd
from scipy.optimize import least_squares
from ebfit import smear,model,phys
# start values, limb darkening, and Gaia DR4 nss_two_body_orbit: e, its error, omega (deg), K1, K2 (km/s)
G={'bd59294':dict(x=[34.62134,1795.296,.0487,.95,.003,.94],u=(.26,.28),e=.634894,ee=.0075,w=111.734,K1=59.1585,K2=59.7637),
   'tyc5924':dict(x=[40.44755,2177.257,.0576,.73,.028,1.12],u=(.2753,.2735),e=.353952,ee=.0098,w=240.957,K1=43.2183,K2=46.0133)}
out={}
for n,g in G.items():
    d=pd.read_csv(f'{n}_tess_eclipses.csv');S=[z for _,z in d.groupby(['tess_sector','eclipse'])];w=np.radians(g['w']);es0=g['e']*np.sin(w)
    def res(x):
        o=[]
        for z in S:
            r=z.brightness.values-smear(z.btjd.values,(*x,0.),g['u'],z.minutes_per_point.iloc[0]/1440);o.append((r-r.mean())/.0015)
        return np.r_[np.concatenate(o),(x[7]-es0)/g['ee']]
    x=least_squares(res,g['x']+[g['e']*np.cos(w),es0],x_scale=[1e-4,.003,.01,.1,.02,.1,.01,.03],loss='soft_l1',max_nfev=80).x
    e=np.hypot(x[6],x[7]);M1,M2,R1,R2,a=phys(x,x[0],e,g['K1'],g['K2'])
    v=pd.read_csv(f'{n}_gaia_visits.csv');m=model(v.btjd.values,(*x,0.),g['u']);k=m<.995
    out[n]=dict(period_days=round(x[0],5),eccentricity=round(e,4),tilt_deg=round(np.degrees(np.arccos(x[4])),2),mass1_suns=round(M1,3),mass2_suns=round(M2,3),radius1_suns=round(R1,2),radius2_suns=round(R2,2),width_sum_suns=round(R1+R2,2),gaia_visits_in_eclipse=[[round(p,3),round(q,3)] for p,q in zip(v.brightness[k],m[k])],gaia_visits_outside=int((~k).sum()),outside_and_3_percent_low=int((v.brightness[~k]<.97).sum()))
    if n=='tyc5924':
        s=pd.read_csv('tyc5924_asas.csv');y=1-s.brightness.clip(.6,1.1).values;sg=1.48*np.median(abs(y-np.median(y)))
        def f(sh): L=1-model(s.btjd.values-sh,(*x,0.),g['u']);return (L*y).sum()/np.sqrt((L**2).sum())/sg
        P=x[0];D=15.5455;z=[f(q) for q in np.arange(1,P-1,.25) if min(abs(q),abs(q-P),abs(q-D),abs(q-P+D))>.6]
        out[n].update(asas_match_on_time=round(f(0),1),asas_best_match_at_other_shifts=round(max(z),1))
json.dump(out,open('results.json','w'),indent=1);print(json.dumps(out))
