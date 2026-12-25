"""Infrared against visible rise for three events on Gaia's DR4 lensing list.

Reads the small tables beside this file and prints the numbers quoted in the
entry. Needs numpy and pandas. Runs in about a second.

A single lens magnifies every colour by the same factor. If only part of the
light in a band is magnified (blending), the rise in that band is scaled by a
constant share, so the ratio between two bands stays fixed through the event.
"""
import os
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
gaia = pd.read_csv(os.path.join(HERE, "gaia_visits.csv"), dtype={"source_id": str})
neo = pd.read_csv(os.path.join(HERE, "neowise_visits.csv"), dtype={"source_id": str})
ratio = pd.read_csv(os.path.join(HERE, "infrared_ratio_82_events.csv"), dtype={"source_id": str})
ztf = pd.read_csv(os.path.join(HERE, "ztf_seasons.csv"), dtype={"source_id": str, "ztf_oid": str})

print("1. Infrared (NEOWISE) against visible (Gaia G) on the nearest dates")
for sid, n in neo.groupby("source_id"):
    g = gaia[(gaia.source_id == sid) & (gaia.g_pct.abs() < 300)].sort_values("mjd")
    peak = n.loc[n.w1_pct.idxmax()]
    near = g.iloc[(g.mjd - peak.mjd).abs().argmin()]
    interp = np.interp(peak.mjd, g.mjd, g.g_pct)
    print(f"   {n.event.iloc[0]}  MJD {peak.mjd:.0f}: 3.4 um +{peak.w1_pct:.0f}%, "
          f"4.6 um +{peak.w2_pct:.0f}%; Gaia +{near.g_pct:.0f}% "
          f"({abs(near.mjd - peak.mjd):.0f} d away), interpolated +{interp:.0f}%; "
          f"ratio {peak.w1_pct / interp:.1f}")

print("\n2. The same ratio for all 82 events with same-date pairs")
r = ratio.ir_over_g
print(f"   median {r.median():.2f}; between 0.3 and 1.3: {((r > 0.3) & (r < 1.3)).sum()}; "
      f"above 3: {(r > 3).sum()}; above 4: {(r > 4).sum()}")
print(ratio[r > 3].sort_values("ir_over_g", ascending=False)[
    ["ulens_name", "ir_over_g", "ir_over_g_err", "fs_g", "in_mass_table"]].to_string(index=False))

print("\n3. GaiaDR4-ULENS-0045: blue rise / visible rise through the event")
g = gaia[(gaia.event == "GaiaDR4-ULENS-0045") & (gaia.g_pct > 8) & (gaia.g_pct < 300)].copy()
g = g[(g.mjd > 57900) & (g.mjd < 58250)]
g["blue_share"] = g.bp_pct / g.g_pct
g["err"] = np.hypot(g.bp_err, 1.0) / g.g_pct
print(g[["mjd", "g_pct", "bp_pct", "blue_share", "err"]].round(2).to_string(index=False))
x, y, e = g.g_pct.values, g.bp_pct.values, np.hypot(g.bp_err.values, 1.0)
k = np.sum(x * y / e**2) / np.sum(x * x / e**2)
print(f"   fixed-share fit: share {k:.2f}, chi-square {np.sum(((y - k * x) / e) ** 2):.0f} "
      f"for {len(x) - 1} degrees of freedom")

print("\n4. GaiaDR4-ULENS-0669: ZTF red light per season (percent above all-years median)")
z = ztf[(ztf.source_id == "2175723435928457984") & (ztf["filter"] == "zr") & (ztf.n > 40)]
print(z.pivot(index="season", columns="ztf_oid", values="brighter_than_all_years_pct").round(1).to_string())

print("\n5. GaiaDR4-ULENS-0143: ZTF red light per season")
z = ztf[(ztf.source_id == "2199354109779637120") & (ztf["filter"] == "zr") & (ztf.n > 40)]
print(z.pivot(index="season", columns="ztf_oid", values="brighter_than_all_years_pct").round(1).to_string())
