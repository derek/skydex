"""Measures the first and later brightening of the seven flagged stars.

Run repeat_audit.py first (it fills the cache), then:
python3 measure_repeats.py [--cache FOLDER] [--out FOLDER]
Rises are relative to each light curve's own median away from both events.
Second-event windows were set by eye from the flagged bins.
"""
import argparse, os
import numpy as np, pandas as pd
from scipy.optimize import minimize_scalar
from repeat_audit import alert, bins, lens_dm, ztf

WINDOWS = {2028409734172869248: (4700, 5400, "Gaia18dvi"), 5972737411950736256: (3600, 4300, "Gaia20bsd"),
           2175723435928457984: (5500, 5900, None), 4265847834395446912: (3950, 4350, None),
           2202849491607327360: (4450, 4850, None), 4320988750504502272: (3850, 4150, None),
           4090553073540231680: (4400, 4800, None)}

a = argparse.ArgumentParser(); a.add_argument("--cache", default="cache"); a.add_argument("--out", default="."); a = a.parse_args()
d = pd.read_csv(f"{a.cache}/pos.csv").merge(pd.read_csv(f"{a.cache}/ml.csv"), on="source_id").set_index("source_id")
rows = []
for s, (w1, w2, name) in WINDOWS.items():
    r = d.loc[s]; tm, te, u0 = r.paczynski0_tmax, r.paczynski0_te, r.paczynski0_u0
    rec = dict(source_id=s, ra=r.ra, dec=r.dec, G=r.phot_g_mean_mag, first_peak_t=tm, first_u0=u0, first_tE_days=te,
               first_rise_mag=lens_dm(tm, tm, te, u0)); best = {}
    if os.path.exists(f"{a.cache}/ztf/{s}.json"):
        for oid, f, t, m, e in sorted(ztf(s, r.ra, r.dec, a.cache), key=lambda v: -len(v[2])):
            if len(t) < 10: continue
            b = bins(t, m, e); k = f[1]
            if len(b) < 8 or k in best: continue
            out = (lens_dm(b[:, 0], tm, te, u0) < .02) & ~((b[:, 0] > w1-100) & (b[:, 0] < w2+100)); i = (b[:, 0] > w1) & (b[:, 0] < w2)
            if out.sum() < 5 or not i.any(): continue
            base = np.median(b[out, 1]); p = b[i][b[i][:, 1].argmin()]
            rec[f"later_rise_{k}_mag"], rec[f"later_peak_t_{k}"] = base-p[1], p[0]
            best[k] = pd.DataFrame(dict(k=np.floor(b[i, 0]/4), f=10**(.4*(base-b[i, 1]))-1, e=b[i, 2]))
    if "g" in best and "r" in best:
        q = best["g"].merge(best["r"], on="k", suffixes=("g", "r"))
        if len(q) > 2:
            c = lambda x: ((q.fg-x*q.fr)**2/(q.eg**2+(x*q.er)**2)).sum()
            o = minimize_scalar(c, bounds=(0, 3), method="bounded"); h = 1e-3
            rec["g_over_r"] = o.x; rec["g_over_r_err"] = np.sqrt(2*h*h/(c(o.x+h)+c(o.x-h)-2*c(o.x)))*max(1, np.sqrt(o.fun/(len(q)-1)))
    if name:
        t, m = alert(name, a.cache); i = (t > w1) & (t < w2)
        rec["later_rise_GaiaG_mag"], rec["later_peak_t_GaiaG"] = np.median(m[~i])-m[i].min(), t[i][m[i].argmin()]
    rows.append(rec)
rows = pd.DataFrame(rows).round(4); rows.to_csv(f"{a.out}/repeaters_measured.csv", index=False); print(rows.T.to_string())
