#!/usr/bin/env python3
"""Recomputes the numbers in the entry from the tables beside this file. Needs numpy and pandas; about ten seconds."""
import os
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: pd.read_csv(os.path.join(HERE, f))
b = rd("brightness_all_telescopes.csv"); neo = b[b.telescope == "NEOWISE"]; old = b[b.telescope.str.startswith("AllWISE")]; spx = b[b.telescope.str.startswith("SPHEREx")]; spi = b[b.telescope.str.startswith("Spitzer")]
def waves(t, p, n):
    return np.column_stack([np.ones(len(t))] + [f(2*np.pi*k*(np.asarray(t) - 58000)/p) for k in range(1, n + 1) for f in (np.sin, np.cos)])
def fit(t, y, e, n, grid):
    r = []
    for p in grid:
        A = waves(t, p, n)/e[:, None]; c = np.linalg.lstsq(A, y/e, rcond=None)[0]; r.append((((A@c - y/e)**2).sum(), p, c))
    return r
for l in ("3p4", "4p6"):
    m, s = f"mag_{l}um", f"err_{l}um"; y = neo[m].values; e = np.hypot(neo[s].values, .05); print(f"--- {l.replace('p', '.')} um")
    print(f"NEOWISE swing {y.max() - y.min():.2f} mag: {100*10**(-.4*(y.max() - y.min())):.0f}% of the light left at the faintest visit")
    for n in (1, 2):
        r = fit(neo.mjd, y, e, n, np.arange(900, 2400, 5)); x, p, c = min(r, key=lambda q: q[0]); k = x/(len(y) - 2*n - 2); ok = [q[1] for q in r if q[0] < x + k]
        print(f"waves {n}, 2014 to 2024 only: period {p} d ({min(ok)} to {max(ok)})")
        for name, g in (("WISE 2010-11", old), ("SPHEREx 2025-26", spx), ("Spitzer 2004-06", spi)):
            print(f"   {name}: forecast {np.round(waves(g.mjd, p, n)@c, 2)}, seen {g[m].round(2).values}")
    a = pd.concat([old, neo, spx]); x, p, c = min(fit(a.mjd, a[m].values, np.hypot(a[s].values, .05), 2, np.arange(1400, 1650, 5)), key=lambda q: q[0])
    print(f"WISE, NEOWISE and SPHEREx together: period {p} d, scatter {np.std(a[m].values - waves(a.mjd, p, 2)@c):.2f} mag")
n = rd("neighbours.csv"); print(f"neighbours: {(n.arcsec_from_star > 3).sum()}, largest swing {n[n.arcsec_from_star > 3].range_of_visit_medians.max():.2f}, the star {n[n.arcsec_from_star < 3].range_of_visit_medians.iloc[0]:.2f}")
z = rd("random_light_curves.csv"); s = z[z.kind == "the star"].iloc[0]; z = z[z.kind == "random"]
print(f"random light curves: {len(z)}; best explained share {z.explained_share.max():.3f}, the star {s.explained_share:.3f}; the star's forecast error {s.forecast_rms_mag:.2f} mag")
