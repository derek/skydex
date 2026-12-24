"""Check the giant's 2016 event in VISTA infrared data (VIRAC2 light curve, source 13685755003460, ESO archive).

Averages Ks per night, takes the median before late 2015 as normal, and compares the nights around the
December 2016 peak with the lens curve fitted to KMTNet and Gaia data only (no blended light in Gaia assumed).
"""
import io
import numpy as np, pandas as pd, requests

T0, TE, U0 = 7728.4, 49.5, 0.78          # HJD-2450000, days, Einstein radii
r = requests.post("https://archive.eso.org/tap_cat/sync", timeout=90, data=dict(
    REQUEST="doQuery", LANG="ADQL", FORMAT="csv",
    QUERY="SELECT mjdobs,filter,mag,emag FROM safcat.VVVX_VIRAC_V2_LC WHERE sourceid=13685755003460"))
r.raise_for_status()
d = pd.read_csv(io.StringIO(r.text)); d.columns = d.columns.str.lower()
d = d[d["filter"] == "Ks"]; d["t"] = d.mjdobs + 0.5 - 50000
base = d.mag[d.t < 7300].median(); d["rise"] = base - d.mag
n = d.groupby(np.floor(d.t)).agg(t=("t", "mean"), rise=("rise", "mean"), frames=("rise", "size"))
quiet = n[n.t < 7300]
u2 = U0**2 + ((n.t - T0) / TE)**2
n["lens"] = 2.5 * np.log10((u2 + 2) / np.sqrt(u2 * (u2 + 4)))
print(f"{len(n)} nights, normal Ks {base:.3f}, nightly scatter {1.4826 * quiet.rise.abs().median():.4f} mag, "
      f"brightest quiet night +{quiet.rise.max():.3f} mag")
print(n[n.t > 7300].round(4).to_string(index=False))
