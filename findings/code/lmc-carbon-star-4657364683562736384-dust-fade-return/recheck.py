#!/usr/bin/env python3
"""Recomputes the numbers in the entry from brightness.csv, then fetches the DECam rows again from Astro Data Lab."""
import io, os, urllib.parse, urllib.request
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
h = pd.read_csv(os.path.join(HERE, "brightness.csv")); t = pd.read_csv(os.path.join(HERE, "tess_star_and_controls.csv"))
s = lambda tel, band: h[(h.telescope == tel) & (h.band == band)].sort_values("year")
g = s("Gaia", "G"); early = g.mag[g.year < 2018].median()
print(f"Gaia G: {early:.2f} before 2018, faintest {g.mag.max():.2f}, last visit {g.mag.iloc[-1]:.2f} ({g.year.iloc[-1]:.2f})")
for b in "ri":
    q = s("SkyMapper", b); print(f"SkyMapper {b}: {q.mag.iloc[0]:.2f} ({q.year.iloc[0]:.1f}) to {q.mag.iloc[-1]:.2f} ({q.year.iloc[-1]:.1f})")
for a, b in ((2020.5, 2020.8), (2023, 2024), (2025, 2026)):
    q = t[t.year.between(a, b)]; c = [100*(t[f"control_{i}"]/t[f"control_{i}"].median())[q.index].mean() for i in range(1, 6)]
    print(f"TESS {a}-{b}: star {100*q.star.mean():.0f}% of old light; five neighbours {min(c):.0f} to {max(c):.0f}%")
for b in ("W1", "W2"):
    q = s("NEOWISE", b); print(f"NEOWISE {b}: {q.mag.iloc[0]:.2f} (2014) to {q.mag.min():.2f} at its brightest")
sql = "SELECT exposure,filter,mjd,mag_auto FROM nsc_dr2.meas WHERE ra BETWEEN 88.3036 AND 88.3056 AND dec BETWEEN -70.2962 AND -70.2955"
u = "https://datalab.noirlab.edu/tap/sync?" + urllib.parse.urlencode(dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", QUERY=sql))
try:
    x = urllib.request.urlopen(u, timeout=60).read().decode()
    if x.startswith("<"): raise RuntimeError("Astro Data Lab is busy, try again later")
    d = pd.read_csv(io.StringIO(x)); r = d[d["filter"] == "r"].sort_values("mjd")
    print("DECam r, fetched now:", ", ".join(f"{2000+(m-51544.5)/365.25:.2f}: {v:.2f}" for m, v in zip(r.mjd, r.mag_auto)))
except Exception as e:
    print("DECam rows could not be fetched:", repr(e)[:200])
