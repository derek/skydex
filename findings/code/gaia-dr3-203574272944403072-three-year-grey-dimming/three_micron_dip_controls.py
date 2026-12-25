#!/usr/bin/env python3
"""Light missing at 3 um for the star, visit by visit, and for the neighbour stars fitted in the same SPHEREx images."""
import os, numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__)); s = pd.read_csv(os.path.join(H, "spherex_by_image.csv")); rng = np.random.default_rng(5)
def trio(z, c, rng=None):
    o = []
    for a, b in ((2.35, 2.8), (2.9, 3.2), (3.45, 4.0)):
        v = z[c][z.lam.between(a, b)].dropna().values
        if len(v) < 2: return None
        o.append(np.median(rng.choice(v, len(v)) if rng is not None else v))
    return np.array(o)
def missing(k): c = k[0] + .42 * (k[2] - k[0]); return c - k[1], c
visits = {"hidden, Aug-Oct 2025": s[s.year < 2025.9], "hidden, Feb-Mar 2026": s[s.year.between(2026, 2026.4)], "hidden, both": s[s.year < 2026.4], "returning, Aug-Sep 2026": s[s.year > 2026.4]}
rows = []
for c in ["star"] + [c for c in s if c.startswith("nb") and c != "nbsub"] + [f"blank{i}" for i in range(5)]:
    for name, z in visits.items():
        k = trio(z, c)
        if k is None: continue
        d, cont = missing(k); b = [missing(trio(z, c, rng))[0] for _ in range(400)]
        rows.append(dict(object=c, when=name, continuum_mJy=cont, missing_mJy=d, err=np.std(b), dip_percent=100 * d / cont if cont > .25 else np.nan))
N = pd.DataFrame(rows); print(N[N.object == "star"].round(3).to_string(index=False))
for name in ("hidden, both", "returning, Aug-Sep 2026"):
    q = N[(N.when == name) & N.object.str.startswith("nb") & N.continuum_mJy.between(.3, 3) & (N.object != "nb22")]
    print(f"{name}: {len(q)} neighbours of 0.3 to 3 mJy: median {q.missing_mJy.median():.2f}, spread {q.missing_mJy.std():.2f}, largest {q.missing_mJy.max():.2f} mJy; dips of 14% or more: {(q.dip_percent >= 14).sum()}")
