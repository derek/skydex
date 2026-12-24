#!/usr/bin/env python3
"""Recomputes the numbers in the entry from the tables beside this file."""
import os
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: pd.read_csv(os.path.join(HERE, f))
b = rd("brightness.csv"); wise = b[b.source.str.startswith("WISE")]
for band in ("W1", "W2"):
    q = wise[wise.band == band].sort_values("year"); p = q.mag[q.year.between(2014, 2014.6)].iloc[0]; e = q.mag.iloc[-1]
    s = q[q.year > 2014.6]; k = np.polyfit(s.year, s.mag, 1); step = s.mag.diff().min()
    print(f"{band}: {p:.2f} in 2014.4, {e:.2f} in {q.year.iloc[-1]:.1f}, {e-p:.2f} mag fainter = {100*10**(-.4*(e-p)):.1f}% left; {k[0]:.3f} mag a year, halving every {2.5*np.log10(2)/k[0]:.1f} years; largest rise between visits {-step:.2f} mag")
s = rd("star_spherex_by_image.csv"); z = rd("spherex_empty_spots.csv")
F0 = dict(K=666.7, W1=309.5, W2=171.8); now = {}
for band, (lo, hi) in dict(K=(2.0, 2.35), W1=(3.05, 3.75), W2=(4.2, 5.0)).items():
    v = s.star[s.lam.between(lo, hi)]; off = z.star[z.lam.between(lo, hi)].median(); f = v.median() - off
    now[band] = -2.5*np.log10(f/1e3/F0[band])
    print(f"SPHEREx {band} range: {len(v)} images, {f:.2f} mJy after taking off the empty spots ({off:.2f}), magnitude {now[band]:.2f}")
peak = dict(K=10.83, W1=9.01, W2=7.93); fade = {k: now[k]-peak[k] for k in now}
print("Fade since the peak:", {k: round(v, 2) for k, v in fade.items()})
for law, r in (("usual law (Indebetouw+ 2005)", (.56, .43)), ("flat law of dense clouds", (.80, .70))):
    print(f"  if dust made the whole K fade, {law} allows W1 {fade['K']*r[0]:.2f}, W2 {fade['K']*r[1]:.2f}")
q = s[s.lam.between(2.4, 4.1)].sort_values("lam"); off = z[z.lam.between(2.4, 4.1)].star.median()
e = np.array([2.4, 2.55, 2.7, 2.85, 3.0, 3.15, 3.3, 3.5, 3.7, 3.9, 4.1]); m = [(q.lam[q.lam.between(a, c)].median(), q.star[q.lam.between(a, c)].median()-off) for a, c in zip(e[:-1], e[1:])]
l, f = np.array(m).T; side = ((l > 2.4) & (l < 2.72)) | (l > 3.65); p = np.polyfit(np.log(l[side]), np.log(f[side]), 1)
near = (l > 2.9) & (l < 3.15); print("Optical depth near 3.05 um:", round(float(-np.log(f[near]/np.exp(np.polyval(p, np.log(l[near])))).mean()), 2))
n = rd("neighbour_stars.csv"); print(f"{len(n)} neighbour stars: median change 2014 to 2024 {n.d1.median():.2f} mag, scatter {1.4826*(n.d1-n.d1.median()).abs().median():.2f}, largest {n.d1.max():.2f}")
