#!/usr/bin/env python3
"""Recomputes the numbers in the entry from the tables beside this file."""
import os
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: pd.read_csv(os.path.join(HERE, f))
h = rd("star_history.csv"); h = h[~h.source.str.contains("ZTF")]
mean = lambda b, a, c: h[(h.band == b) & h.year.between(a, c)].mag.mean()
left = lambda m: 100*10**(-.4*m)
print("Visible light, mean before 2009, in 2010 and in late 2017:")
for b in "riz":
    a, c, d = mean(b, 1998, 2009), mean(b, 2010, 2010.99), mean(b, 2017, 2018)
    print(f"  {b}: {a:.2f}, {c:.2f}, {d:.2f}; lost {c - a:.2f} by 2010 and {d - a:.2f} by 2017 ({left(d - a):.1f}% left)")
print("Infrared, WISE May 2010, then NEOWISE:"); step = {}
for b, l in (("W1", "3.4 um"), ("W2", "4.6 um")):
    q = h[(h.band == b) & (h.year > 2014)].sort_values("year"); a = mean(b, 2010, 2011); x, m, e = q.mag.iloc[0], q[(q.year > 2017.7) & (q.year < 2018)].mag.iloc[0], q.mag.iloc[-2:].mean(); step[b] = (x - a, m - x, e - a)
    print(f"  {l}: {a:.2f} in May 2010, {x:.2f} in 2014, {m:.2f} in late 2017, {e:.2f} in 2023-24; lost {e - a:.2f} ({left(e - a):.1f}% left)")
print("Fade at 3.4 over fade at 4.6 um: " + ", ".join(f"{step['W1'][i]/step['W2'][i]:.2f} {t}" for i, t in enumerate(("2010 to 2014", "2014 to 2017", "2010 to 2024"))))
print("Spitzer 2007 and WISE 2010: 3.6 um %.2f, 3.4 um %.2f; 4.5 um %.2f, 4.6 um %.2f" % (mean("3.6", 2007, 2008), mean("W1", 2010, 2011), mean("4.5", 2007, 2008), mean("W2", 2010, 2011)))
r = mean("r", 2017, 2018) - mean("r", 1998, 2009)
print(f"Ordinary dust that dims red light by {r:.2f} would dim 3.4 um by {r*.06/.87:.2f} and 4.6 um by {r*.05/.87:.2f}; to dim 4.6 um by {step['W2'][2]:.2f} it needs A_V near {step['W2'][2]/.05:.0f}")
print("ZTF, photos fitted by year:"); print(rd("star_ztf_by_year.csv")[["band", "year", "photos", "flux_uJy", "err_uJy", "empty_spot_uJy", "mag", "err"]].round(2).to_string(index=False))
print("SPHEREx 2025 to 2026, the star against three empty spots:"); print(rd("star_spherex_limits.csv").round(2).to_string(index=False))
n = rd("neighbour_stars_visible.csv"); n = n[n["sep"] > 1]; print(f"{len(n)} neighbours in red light, 2003 to 2017: median change {n.dr.median():.2f}, {(n.dr > 1.3).sum()} faded by more than 1.3 (a bad SDSS reading: its other colours disagree)")
n = rd("neighbour_stars_wise.csv"); print(f"{len(n)} neighbours in NEOWISE: median change {n.d1.median():.2f} and {n.d2.median():.2f}; faded by more than 1 at both 3.4 and 4.6 um: {((n.d1 > 1) & (n.d2 > 1)).sum()}")
o = rd("other_variable_young_stars.csv"); a, b = step["W1"][2] - step["W1"][0], step["W2"][2] - step["W2"][0]; print(f"2014 to 2024 fade {a:.2f} and {b:.2f}; as large at both in {((o['change_3.4um'] >= a) & (o['change_4.6um'] >= b)).sum()} of {len(o)} other strongly variable young stars")
