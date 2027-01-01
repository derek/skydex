"""HD 1913 (TIC 231864125): size, orbit range and weight limit of the thing that crossed it.
Run: python3 analysis.py   (numpy, scipy, pandas; about a minute)
Inputs beside this file: tess_dip_10min.csv, tess_all_sectors_30min.csv, gaia_dr4_visits.csv"""
import json, os
import numpy as np, pandas as pd
from scipy.optimize import least_squares, brentq
H = os.path.dirname(os.path.abspath(__file__)); T0 = 4182.4156
RS, eRS, MS, eMS, PLX = 1.67, 0.06, 1.70, 0.10, 3.116      # star: TIC v8 radius; mass from type and light
rng = np.random.default_rng(3); out = {}

# 1. shape of the dip: dark round disc, straight path, quadratic limb darkening, curved baseline
d = pd.read_csv(f"{H}/tess_dip_10min.csv"); x = d.btjd.values - T0; y = d.light.values; s = d.err.values
r = (np.arange(300) + .5) / 300; mu = np.sqrt(1 - r**2); I = (1 - .20*(1-mu) - .30*(1-mu)**2) * r
def disc(z, k):
    z = np.maximum(z, 1e-9)[:, None]
    return 1 - (I*np.arccos(np.clip((z**2 + r**2 - k**2)/(2*z*r), -1, 1))/np.pi).sum(1)/I.sum()
def model(p):
    t1, k, b, v, c0, c1, c2 = p
    return disc(np.hypot(b, (x-t1)*v), k)*(1 + c0 + c1*x + c2*x**2)
best = min((least_squares(lambda p: (y-model(p))/s, [0, .07, b, 2.2, 0, 0, 0], bounds=([-.1,.03,0,.3,-1,-1,-1],[.1,.2,1.1,6,1,1,1]),
            x_scale=[.01,.003,.1,.1,1e-4,1e-4,1e-4]) for b in (.05,.3,.5)), key=lambda q: q.cost).x
def lp(p): return -np.inf if not (0 <= p[2] < 1.05 and .03 < p[1] < .2 and .2 < p[3] < 8) else -.5*np.sum(((y-model(p))/s)**2)
w = best + rng.normal(size=(24, 7))*[.003,.001,.05,.05,1e-4,1e-4,1e-4]; w[:,2] = abs(w[:,2]); L = np.array([lp(p) for p in w]); keep = []
for it in range(1000):
    for h in (0, 1):
        i = np.arange(h, 24, 2); z = (rng.random(12)+1)**2/2; q = w[rng.choice(np.arange(1-h, 24, 2), 12)]
        new = q + (w[i]-q)*z[:,None]; l = np.array([lp(p) for p in new]); a = np.log(rng.random(12)) < 6*np.log(z) + l - L[i]; w[i[a]] = new[a]; L[i[a]] = l[a]
    if it > 300 and it % 5 == 0: keep.append(w.copy())
c = np.concatenate(keep); pc = lambda a, d=3: [round(float(v), d) for v in np.percentile(a, [2.5, 16, 50, 84, 97.5])]
rs = rng.normal(RS, eRS, len(c)); ms = rng.normal(MS, eMS, len(c)); v = c[:,3]*rs*695700/86400; P = ms*(212.9/v)**3
out["percentiles"] = [2.5, 16, 50, 84, 97.5]; out["mid_btjd"] = pc(T0+c[:,0], 4); out["radius_ratio"] = pc(c[:,1], 4); out["impact"] = pc(c[:,2])
out["radius_jupiter"] = pc(c[:,1]*rs*9.731); out["crossing_speed_km_s"] = pc(v, 1); out["period_if_circular_d"] = pc(P, 0)
out["length_h"] = pc(48*np.sqrt((1+c[:,1])**2-c[:,2]**2)/c[:,3], 2)
aau = ms**(1/3)*(P/365.25)**(2/3); out["distance_if_circular_au"] = pc(aau, 2); out["temperature_if_circular_K"] = pc(7450*np.sqrt(rs*.00465047/(2*aau)), 0)

# 2. periods that the 12 TESS sectors rule out (a second dip would have been in view)
A = pd.read_csv(f"{H}/tess_all_sectors_30min.csv"); seen = []
for _, g in A.groupby("sector"):
    t, f = g.btjd.values, g.light.values
    for c0 in np.arange(t.min(), t.max(), .05):
        i = abs(t-c0) < .4; side = [np.median(f[m]) for m in ((t<c0-.5)&(t>c0-1.1), (t>c0+.5)&(t<c0+1.1)) if m.sum() > 8]
        if i.sum() > 19 and side: seen.append((c0, np.mean(side)-np.median(f[i])))
seen = np.array(seen); far = seen[abs(seen[:,0]-T0) > 1.2]; out["deepest_other_dip_ppm"] = round(far[:,1].max()*1e6); out["dip_ppm"] = round(seen[abs(seen[:,0]-T0) < .06][:,1].mean()*1e6)
clean = np.sort(seen[seen[:,1] < .0025][:,0]); Ps = np.arange(20, 3000, .02); ok = np.ones(len(Ps), bool)
for n in range(1, 160):
    for sg in (-1, 1):
        q = T0+sg*n*Ps; j = np.clip(np.searchsorted(clean, q), 1, len(clean)-1); ok &= ~(np.minimum(abs(clean[j]-q), abs(clean[j-1]-q)) < .03)
out["shortest_allowed_period_d"] = round(float(Ps[ok][0]), 1)
out["share_of_periods_still_allowed"] = {f"{a}-{b} d": round(float(ok[(Ps>=a)&(Ps<b)].mean()), 2) for a, b in ((20,60),(60,100),(100,200),(200,400),(400,700),(700,1000),(1000,3000))}

# 3. pull on the star in Gaia DR4's visits, for an edge-on orbit that crosses at T0
G = pd.read_csv(f"{H}/gaia_dr4_visits.csv"); t = G.btjd.values; S, C = np.sin(np.radians(G.scan_angle_deg)), np.cos(np.radians(G.scan_angle_deg)); yr = (t-t.mean())/365.25
B = np.c_[S, C, S*yr, C*yr, G.parallax_factor]; o, e = G.offset_mas.values, G.error_mas.values
def fit(M, j):
    W = 1/np.hypot(e, j); q = np.linalg.lstsq(M*W[:,None], o*W, rcond=None)[0]; return q, np.linalg.inv((M*W[:,None]).T@(M*W[:,None])), (((o-M@q)*W)**2).sum()
jit = brentq(lambda j: fit(B, j)[2]-(len(o)-5), 0, 2); base = fit(B, jit)
def along(P, ec, w):
    E0 = 2*np.arctan(np.sqrt((1-ec)/(1+ec))*np.tan((np.pi/2-w)/2)); M = np.mod(E0-ec*np.sin(E0)+2*np.pi*(t-T0)/P+np.pi, 2*np.pi)-np.pi; E = M.copy()
    for _ in range(40): E -= (E-ec*np.sin(E)-M)/(1-ec*np.cos(E))
    nu = 2*np.arctan2(np.sqrt(1+ec)*np.sin(E/2), np.sqrt(1-ec)*np.cos(E/2)); return (1-ec*np.cos(E))*np.cos(nu+w)
pull = lambda P, m: m/(MS+m)**(2/3)*(P/365.25)**(2/3)*PLX
R = []
for P_ in np.r_[np.arange(100,200,5), np.arange(200,1000,20), np.arange(1000,1501,50)]:
    for ec, ws in ((0,[0]), (.3,np.arange(0,6.28,np.pi/3)), (.6,np.arange(0,6.28,np.pi/4))):
        for w_ in ws:
            X = along(P_, ec, w_); q, cv, c2 = fit(np.c_[B, S*X, C*X], jit); a = np.hypot(*q[5:]); sg = np.linalg.eigvalsh(cv[5:,5:]).max()**.5
            R.append((P_, ec, w_, base[2]-c2, a, sg, brentq(lambda m: pull(P_, m)-a-3*sg, 0, 50)*1047.6, (pull(P_, .075)-a)/sg))
R = pd.DataFrame(R, columns="period_d ecc omega chi2_gain pull_mas err_mas limit3sigma_Mjup smallest_star_sigma".split()); R.round(4).to_csv(f"{H}/gaia_mass_limits.csv", index=False)
out["gaia"] = {"visits": len(o), "extra_scatter_mas": round(jit, 4), "parallax_mas": round(base[0][4], 3),
  "limit_Mjup_3sigma_by_period": {f"{a}-{b} d": [round(g.limit3sigma_Mjup.median()), round(g.limit3sigma_Mjup.max())] for a, b in ((100,200),(200,400),(400,700),(700,1000),(1000,1501)) for g in [R[(R.period_d>=a)&(R.period_d<b)]]},
  "smallest_star_excluded_at_least_sigma": {f"{a}-{b} d": round(R[(R.period_d>=a)&(R.period_d<b)].smallest_star_sigma.min(), 1) for a, b in ((100,200),(200,400),(400,1000))},
  "strongest_hint": R.sort_values("chi2_gain").iloc[-1][["period_d","ecc","chi2_gain","pull_mas"]].round(3).to_dict()}
json.dump(out, open(f"{H}/results.json", "w"), indent=1); print(json.dumps(out, indent=1))
