#!/usr/bin/env python3
"""Recomputes the numbers in the entry from the tables beside this file."""
import os
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: pd.read_csv(os.path.join(HERE, f))
v = rd("infrared_by_visit.csv")
print("NEOWISE, visit medians (Vega magnitudes):")
f14, f23, f24 = {}, {}, {}
for b, l in (("w1", "3.4 um"), ("w2", "4.6 um")):
    f14[b], f23[b], f24[b] = v[b][:2].mean(), v[b][18:20].mean(), v[b].iloc[-1]
    print(f"  {l}: {v[b][0]:.2f} in early 2014, {f14[b]:.2f} mean of 2014, {f23[b]:.2f} mean of 2023, {f24[b]:.2f} in March 2024; "
          f"fade 2014 to 2023 {f23[b] - f14[b]:.2f}; brighter by a factor {10**(.4*(f23[b] - f24[b])):.1f} since")
print("  colour W1-W2: %.2f (2014), %.2f (2016), %.2f (2023), %.2f (2024)" % tuple((v.w1 - v.w2).iloc[i] for i in (0, 5, 19, 20)))
s = rd("infrared_second_measurement.csv")
print("Legacy Surveys DR11, share of the 2010 light (3.4 um, 4.6 um):")
for a, b, t in ((2, 3, "early 2014"), (7, 8, "late 2016"), (18, 22, "2022 to 2023"), (22, 23, "March 2024")):
    print(f"  {t}: {100*s.w1_share_of_2010[a:b].mean():.1f}%, {100*s.w2_share_of_2010[a:b].mean():.1f}%")
g = rd("gaia_visits.csv"); a, c = g.g_flux[:2].mean(), g.g_flux.iloc[-1]; fade = -2.5*np.log10(c/a)
print(f"Gaia DR4, light of the centre: {a:.0f} (September 2014) to {c:.0f} (October 2016) electrons a second, {fade:.2f} mag")
k = rd("gaia_control_small.csv"); o = k[~k.is_galaxy]
print(f"  {len(o)} other lights in the same file: lowest share left {o.last_over_first.min():.2f}; the galaxy {k[k.is_galaxy].last_over_first.iloc[0]:.2f}")
print(f"Ordinary dust that explains the Gaia fade would dim 3.4 um by {.06*fade:.2f} and 4.6 um by {.05*fade:.2f} mag")
n = rd("infrared_neighbours.csv"); n = n[~n.is_galaxy]
for a, b in ((2014, 2023), (2023, 2024)):
    d = (n[f"w1_{b}"] - n[f"w1_{a}"]).dropna(); print(f"{len(n)} WISE neighbours, {a} to {b}: median change {d.median():.3f}, biggest {d.abs().max():.2f}")
q = rd("other_active_galaxies.csv")
print(f"{len(q)} other sources with active-galaxy colours, 2014 to 2023: {((q.w1_change > 1) & (q.w2_change > 1)).sum()} faded by more than 1 mag at both, "
      f"{((q.w1_change > 2) & (q.w2_change > 2)).sum()} by more than 2; biggest fade at 3.4 um {q.w1_change.max():.2f}")
print("SPHEREx by season (mJy):"); print(rd("spherex_by_season.csv").round(2).to_string(index=False))
