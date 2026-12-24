#!/usr/bin/env python3
"""Fetch the brightness history of WISE J074501.11-253829.6 again from public archives (Pan-STARRS DR2, WISE, NEOWISE).
Needs numpy, pandas, requests, astropy, scipy, and hunt3.py beside this file. Takes about a minute."""
import io, pathlib, sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import numpy as np, pandas as pd, requests, hunt3 as h3
RA, DEC = 116.254631, -25.641553
year = lambda m: 2000 + (np.asarray(m) - 51544)/365.25
u = "https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/detection.csv"
p = pd.read_csv(io.StringIO(requests.get(u, params=dict(ra=RA, dec=DEC, radius=1.5/3600, columns="[obsTime,filterID,psfFlux,infoFlag]"), timeout=60).text))
p = p[p.psfFlux > 0]; p["band"] = p.filterID.map({1: "g", 2: "r", 3: "i", 4: "z", 5: "y"}); p["mag"] = 8.90 - 2.5*np.log10(p.psfFlux); p["year"] = year(p.obsTime)
print(p.sort_values("year")[["year", "band", "mag", "infoFlag"]].round(2).to_string(index=False))
for t in ("allsky_4band_p1bs_psd", "allsky_2band_p1bs_psd", "neowiser_p1bs_psd"):
    try: d = h3.gator(t, RA, DEC, "ra,dec,mjd,w1mpro,w2mpro", rad=2.5)
    except Exception as e: print(t, "no answer:", repr(e)[:80]); continue
    d["visit"] = ((d.mjd - 56650)/182.6).round()
    for _, g in d.groupby("visit"):
        if len(g) >= 4: print(t, f"{float(year(g.mjd.median())):.2f}  3.4 um {g.w1mpro.median():.2f}  4.6 um {g.w2mpro.median():.2f}  ({len(g)} readings)")
