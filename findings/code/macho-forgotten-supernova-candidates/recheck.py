"""Redo the peak dates, brightness and colour test from the tables alone.
usage: python recheck.py candidates.csv macho_light_curves.csv
A lens keeps the blue/red ratio of the EXTRA light fixed. A cooling supernova turns redder."""
import sys, numpy as np, pandas as pd
C = pd.read_csv(sys.argv[1], dtype={"macho_star": str}); L = pd.read_csv(sys.argv[2], dtype={"macho_star": str})
def mean(q): w = 1 / q.error**2; return (q.extra_flux_zp25 * w).sum() / w.sum(), w.sum()**-.5
def ratio(d, t0, lo, hi):
    w = d[(d.mjd > t0 + lo) & (d.mjd <= t0 + hi)]; b, r = w[w.band == "V"], w[w.band == "R"]
    if min(len(b), len(r)) < 2: return np.nan, np.nan
    (B, eB), (R, eR) = mean(b), mean(r)
    return (B / R, abs(np.hypot(eB / R, B / R * eR / R))) if R / eR >= 4 else (np.nan, np.nan)
o = []
for s, d in L.groupby("macho_star"):
    best = (0, np.nan)
    for t in np.arange(d.mjd.min(), d.mjd.max(), 2.):      # brightest 16 days, both colours, at least 5 sigma together
        q = [d[(d.band == b) & (abs(d.mjd - t) < 8)] for b in "RV"]
        if min(map(len, q)) >= 2:
            m = [mean(x) for x in q]
            if sum(f / e for f, e in m) > 5: best = max(best, (sum(f for f, _ in m), t))
    t0 = best[1]; V = mean(d[(d.band == "V") & (abs(d.mjd - t0) < 8)])[0] if t0 == t0 else np.nan
    e, l = ratio(d, t0, -25, 8), ratio(d, t0, 18, 75)
    o.append((s, t0, 25 - 2.5 * np.log10(V), e[0], l[0], (e[0] - l[0]) / np.hypot(e[1], l[1]), l[0] - e[0], np.hypot(e[1], l[1])))
o = pd.DataFrame(o, columns="macho_star peak_mjd peak_V early late sigma d e".split()).merge(C[["macho_star", "label", "grade"]], on="macho_star").sort_values("label")
print(o.drop(columns=["d", "e"]).round(2).to_string(index=False)); x = o[o.label.notna() & o.sigma.notna()]
print(len(x), "flares tested;", (x.sigma > 0).sum(), "turned redder;", (x.sigma >= 2).sum(), "by 2 sigma or more; all together",
      round(-(x.d / x.e**2).sum() / (1 / x.e**2).sum()**.5, 1), "sigma")
