#!/usr/bin/env python3
"""Recomputes the numbers quoted for WISEA J135838.62-621725.6 from the tables beside this file. Standard library only."""
import csv, math, os, statistics as st
D = os.path.dirname(os.path.abspath(__file__))
T = lambda f: list(csv.DictReader(open(os.path.join(D, f))))
N = lambda v: float(v) if v not in ("", None) else math.nan
mjy = lambda m, zero: zero*1e3*10**(-0.4*m)          # zero points in Jy (Vega)
old = mjy(11.141, 179.7); w10 = mjy(8.946, 171.787)
n = T("pick_neowise_visits.csv"); w2 = [N(r["W2_mag"]) for r in n]
print(f"4.5 um: Spitzer 2004 {old:.2f} mJy; WISE 2010 {w10:.1f} mJy = {w10/old:.1f} times; brightest half-year {mjy(min(w2),171.787)/old:.1f} times")
print(f"{len(w2)} half-years {n[0]['year']} to {n[-1]['year']}: W2 {min(w2):.2f} to {max(w2):.2f}, scatter {st.stdev(w2):.2f} mag")
s = T("pick_spherex_readings.csv")
for r in s: r["net"] = N(r["star"]) - st.median(N(r[f"blank{i}"]) for i in range(5))
sel = lambda a, b, k="net": [r[k] for r in s if a <= N(r["lam"]) <= b and r[k] == r[k]]
for a, b, o, nm in ((3.2, 3.9, mjy(12.339, 280.9), "3.6 um"), (4.05, 5.0, old, "4.5 um")):
    v = st.median(sel(a, b)); print(f"SPHEREx 2025-26 at {nm}: {v:.1f} mJy, {v/o:.1f} times 2004")
def fit(xs, ys):
    mx, my = st.mean(xs), st.mean(ys); b = sum((x-mx)*(y-my) for x, y in zip(xs, ys))/sum((x-mx)**2 for x in xs); return my-b*mx, b
c = [(math.log(N(r["lam"])), math.log(r["net"])) for r in s if r["net"] > 0 and (2.3 <= N(r["lam"]) <= 2.6 or 3.65 <= N(r["lam"]) <= 3.95)]
a, b = fit([x for x, _ in c], [y for _, y in c])
t = [a + b*math.log(N(r["lam"])) - math.log(r["net"]) for r in s if 2.95 <= N(r["lam"]) <= 3.15 and r["net"] > 0]
print(f"dip at 3.0 um: optical depth {st.median(t):.2f} from {len(t)} readings")
k = [r for r in T("pick_vista_nights.csv") if r["filter"] == "Ks"]
first, best = N(k[0]["mag"]), min(N(r["mag"]) for r in k)
print(f"2.2 um: 14.41 (2MASS, 2000), {first:.2f} (VISTA, {k[0]['year']}), brightest {best:.2f}; rise by 2010 {14.411-first:.1f} mag, at 4.5 um {11.141-8.946:.1f} mag. Clearing dust would give about 4.4 at 2.2 um")
q = T("neighbour_control.csv"); d = [N(r["rise45"]) for r in q if r["pick"] == "0"]
print(f"{len(d)} neighbours: median change {st.median(d):.2f}, largest {max(d):.2f} mag; the pick {11.141-8.946:.2f}")
m = T("spitzer_wise_patches.csv"); print(len(m), "patches,", f"{sum(int(float(r['compared'])) for r in m):,}", "stars compared;", len(T("spitzer_wise_181.csv")), "brightenings kept")
