#!/usr/bin/env python3
"""Recomputes the numbers quoted for SSTISAGEMA J053703.58-681317.4 from the tables beside this file."""
import os, numpy as np, pandas as pd
D = os.path.dirname(os.path.abspath(__file__)); T = lambda f: pd.read_csv(os.path.join(D, f) if os.path.exists(os.path.join(D, f)) else os.path.join(D, "..", "tables", f))
h = T("pick_history.csv"); b = h[h.band == "4.6 um"]; old = b[b.telescope == "Spitzer 4.5 um"].mJy.iloc[0]
n = b[b.telescope == "NEOWISE"]; p = n.loc[n.mJy.idxmax()]
print(f"4.6 um: Spitzer {old:.2f} mJy, peak {p.mJy:.2f} mJy in {p.year:.1f}: {p.mJy/old:.1f} times; last SPHEREx {b[b.telescope=='SPHEREx'].mJy.iloc[-1]/old:.1f} times")
k = h[h.band == "2.2 um"]; v = k[k.telescope == "VISTA"].mJy; print(f"2.2 um: {v.min():.3f} to {v.max():.3f} mJy in VISTA ({2.5*np.log10(v.max()/v.min()):.2f} mag); from IRSF 2003 {2.5*np.log10(v.max()/k[k.telescope=='IRSF'].mJy.iloc[0]):.2f} mag")
print(f"4.6 um rise from Spitzer: {2.5*np.log10(p.mJy/old):.2f} mag. Clearing dust alone would make the 2.2 um rise about twice as large as the 4.6 um rise.")
r = T("pick_spherex_readings.csv"); print(len(r), "SPHEREx readings", round(2000+(r.mjd.min()-51544.5)/365.25, 2), "to", round(2000+(r.mjd.max()-51544.5)/365.25, 2))
rng = np.random.default_rng(3)
def tau(c, l, m, u, B=1000):
    g = lambda w: r[(r.lam > w[0]) & (r.lam < w[1])][c].dropna().values
    a, x, z = g(l), g(m), g(u); lm = [np.log(np.mean(w)) for w in (l, m, u)]; f = (lm[1]-lm[0])/(lm[2]-lm[0])
    t = lambda a, x, z: -np.log(np.median(x)) + (1-f)*np.log(np.median(a)) + f*np.log(np.median(z))
    s = [t(*[rng.choice(q, len(q)) for q in (a, x, z)]) for _ in range(B)]; return t(a, x, z), np.percentile(s, 2.5), np.percentile(s, 97.5)
for nm, w in (("CO2 ice 4.27 um", ((4.05, 4.21), (4.235, 4.30), (4.33, 4.45))), ("water ice 3.0 um", ((2.6, 2.8), (2.95, 3.2), (3.45, 3.75)))):
    print(nm, "optical depth (95% range):", *[f"{c}: {tau(c, *w)[0]:.2f} ({tau(c, *w)[1]:.2f} to {tau(c, *w)[2]:.2f})" for c in ("star", "f3", "f4", "f7")])
q = T("neighbour_control.csv"); d = q.w2_2014-q.w2_2017; e = q.w2_2014-q.w2_2024
print(len(q), "neighbours; change 2014 to 2017 median", round(d.median(), 3), "largest except the pick", round(d[q.sep_arcmin > .05].abs().max(), 2), "; to 2024 largest", round(e[q.sep_arcmin > .05].abs().max(), 2))
