#!/usr/bin/env python3
"""Re-measure WISE J130854.80-634736.1 from public archives: NEOWISE history, its neighbours, SPHEREx brightness.
Needs numpy, pandas, scipy, astropy, requests, and hunt3.py beside this file. Takes a few minutes."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd, hunt3 as h3
RA, DEC = 197.2283325, -63.7933564
year = lambda m: 2000 + (np.asarray(m) - 51544)/365.25
ne = h3.gator("neowiser_p1bs_psd", RA, DEC, "ra,dec,mjd,w1mpro,w2mpro", rad=62); ne["visit"] = ((ne.mjd - 56650)/182.6).round()
def history(a, b):
    k = ne[np.hypot((ne.ra - a)*np.cos(np.radians(b)), ne.dec - b)*3600 < 2.5]
    g = k.groupby("visit").agg(mjd=("mjd", "median"), n=("mjd", "size"), w1=("w1mpro", "median"), w2=("w2mpro", "median")); return g[g.n >= 4]
s = history(RA, DEC); print("NEOWISE", [(round(float(year(r.mjd)), 1), round(r.w1, 2), round(r.w2, 2)) for r in s.itertuples()])
near = h3.field(RA, DEC, 62)
for q in near.itertuples():
    z = history(q.ra, q.dec)
    if len(z) > 5: print(f"neighbour {q.ra:.5f} {q.dec:.5f}: range W1 {np.ptp(z.w1):.2f} W2 {np.ptp(z.w2):.2f}")
# 28 VISTA (VIRAC2) stars brighter than Ks 15.6 within 25 arcsec that CatWISE lacks also need fitting
near = pd.concat([near, pd.read_csv(pathlib.Path(__file__).with_name("vista_neighbours_added.csv"))], ignore_index=True)
im = h3.spherex_list(RA, DEC); im = im[im.band.str[-1].isin(list("123456"))]; print(len(im), "SPHEREx images")
with ThreadPoolExecutor(8) as ex: S = list(ex.map(h3.spx, [(u, RA, DEC) for u in im.uri]))
F = []
for r, t in zip(S, im.t0):
    if "err" not in r:
        r["t0"] = t; q = h3.fit(r, RA, DEC, near)
        if q: F.append(q)
F.sort(key=lambda q: q["lam"]); L = np.array([q["lam"] for q in F]); A = np.array([q["f"] for q in F]); T = np.array([q["t0"] for q in F])
print(len(F), "used; star W1 %.2f W2 %.2f" % (h3.syn(L, A[:, 0], "w1"), h3.syn(L, A[:, 0], "w2")))
for a, b in ((0, 60950), (60950, 61130), (61130, 62000)):
    m = (T > a) & (T < b)
    if m.sum() > 12: print("  %.2f: W1 %.2f W2 %.2f" % (year(np.median(T[m])), h3.syn(L[m], A[m, 0], "w1"), h3.syn(L[m], A[m, 0], "w2")))
for k, q in enumerate(near.itertuples()): print(f"neighbour CatWISE {q.w1:.2f} {q.w2:.2f}, SPHEREx {h3.syn(L, A[:, k+1], 'w1'):.2f} {h3.syn(L, A[:, k+1], 'w2'):.2f}")
