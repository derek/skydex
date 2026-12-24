#!/usr/bin/env python3
"""Recomputes the numbers in the entry from the tables beside this file."""
import os
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: pd.read_csv(os.path.join(HERE, f))
z = rd("star_ztf_by_night.csv"); fade = {}
for f in "gr":
    q = z[z["filter"] == f]; m = {}
    for s in ("before", "dark", "after"):
        x = q[q.state == s]; m[s] = x.mag.median(); sd = 1.48*(x.mag - x.mag.median()).abs().median(); er = (x.err/np.sqrt(x.n)).median()
        print(f"{f} {s}: {m[s]:.2f} on {len(x)} nights, scatter {sd:.3f}, measuring error {er:.3f}, own flicker {np.sqrt(max(sd**2 - er**2, 0)):.3f}")
    fade[f] = m["dark"] - m["before"]; print(f"   faded by {fade[f]:.2f}; after the return still {m['after'] - m['before']:.2f} below the old level")
t = rd("three_states.csv").set_index("band"); fade["i"] = t.fade["i"]; print(f"i: {t.before['i']:.2f} to {t.dark['i']:.2f}, fade {fade['i']:.2f}")
w = rd("star_wise_by_visit.csv"); a, d = w[w.yr < 2021.75], w[(w.yr > 2022.25) & (w.yr < 2024.0)]
for b, n in (("w1", "3.4 um"), ("w2", "4.6 um")):
    print(f"{n}: usual {a[b].median():.2f} (range {a[b].min():.2f} to {a[b].max():.2f}), dark visits {d[b].min():.2f} to {d[b].max():.2f}, all dark pictures together {t.dark[b.upper()]:.2f}, fade {t.fade[b.upper()]:.2f}, light lost {100*(1 - 10**(-.4*t.fade[b.upper()])):.0f}%")
def bb(l, T): return l**-3/np.expm1(14387.77/(l*T))
A = {"g": 1.17, "r": .87, "i": .68, "W1": .06, "W2": .05}; Z = {"g": 3631, "r": 3631, "i": 3631, "W1": 309.5, "W2": 171.8}
lost = {b: 1e3*Z[b]*10**(.4*2.37*A[b])*(10**(-.4*t.before[b]) - 10**(-.4*t.dark[b])) for b in A}
def temp(b1, l1, b2, l2):
    T = np.geomspace(300, 50000, 200000); return T[np.argmin(abs(bb(l1, T)/bb(l2, T) - lost[b1]/lost[b2]))]
print(f"Lost light: 3.4 to 4.6 um like a body at {temp('W1', 3.35, 'W2', 4.6):.0f} K; g to i like one at {temp('g', .477, 'i', .76):.0f} K (corrected for A_V 2.37)")
print(f"Fade at 4.6 um minus fade in i: {t.fade['W2'] - t.fade['i']:.2f} (a dust screen would give less than 0)")
L = rd("light_by_colour.csv").dropna(subset=["dark_mJy"]); print("Dark light over bare M0 star:", dict(zip(L.band, (L.dark_mJy/L.bare_star_mJy).round(2))))
n = rd("neighbour_stars_wise.csv"); n = n[n["sep"] > 5]; print(f"{n.d1.notna().sum()} neighbours at 3.4 um: largest change {n.d1.abs().max():.2f}")
n = rd("neighbour_stars_ztf.csv"); n = n[n.r > 2]; print(f"{len(n)} neighbour light curves in ZTF: largest change {n.d.abs().max():.2f}")
s = rd("star_spherex_by_season.csv"); print(s.to_string(index=False))
o = rd("other_variable_young_stars.csv"); c = o.columns[2]; print(f"{(o[c] >= 1.3).sum()} of {len(o)} other strongly variable young stars had a drop of 1.3 mag or more at 4.6 um for four visits in a row")
