#!/usr/bin/env python3
"""Recomputes the numbers in the entry from the tables beside this file, then fetches the ZTF alerts again from ALeRCE."""
import json, os, urllib.request
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: pd.read_csv(os.path.join(HERE, f))
z = rd("ztf_photo_fits.csv"); z["year"] = 2000 + (z.jd - 2451545) / 365.25
for f in ("zg", "zr", "zi"):
    q = z[z.filt == f]; old = q[q.year < 2022.4]; low = q[q.year.between(2023.4, 2026.3)]; new = q[q.year > 2026.4]
    p = lambda d, c: 100 * d[c].median() / old[c].median()
    print(f"ZTF {f[1]}: usual level {25-2.5*np.log10(old.star_flux.median()):.2f} mag; {len(low)} photos while faint: {p(low,'star_flux'):.1f}% left" + (f"; {len(new)} in August 2026: {p(new,'star_flux'):.0f}%" if len(new) else "") + f"; neighbour {p(low,'neighbour_flux'):.0f}%")
h = rd("brightness.csv")
for b in ("W1", "W2"):
    q = h[h.band == b].sort_values("year"); o = q.mag[q.year < 2022.8].median()
    print(f"{b}: {o:.2f} before, {q.mag.iloc[-1]:.2f} at {q.year.iloc[-1]:.1f} = {100*10**(-.4*(q.mag.iloc[-1]-o)):.0f}% of the light")
s = rd("spherex_by_image.csv"); s["left"] = 100 * s.star / s.before_mJy
edges = [.74, .95, 1.4, 2.0, 2.4, 2.8, 3.2, 3.8, 4.3, 5.05]
for name, d in (("while faint", s[s.year < 2026.4]), ("returning", s[s.year > 2026.4])):
    print(f"SPHEREx {name}:", ", ".join(f"{a}-{b} um {d.left[d.lam.between(a, b)].median():.0f}%" for a, b in zip(edges[:-1], edges[1:])))
def dip(d, c):
    side = (d[c][d.lam.between(2.6, 2.85)].median() + d[c][d.lam.between(3.3, 3.6)].median()) / 2
    return 100 * (1 - d[c][d.lam.between(2.9, 3.2)].median() / side)
print(f"Dip at 2.9-3.2 um below its sides: star while faint {dip(s[s.year<2026.4],'star'):.0f}%, star returning {dip(s[s.year>2026.4],'star'):.0f}%, steady neighbour {dip(s,'nb13'):.0f}%")
print("Empty spots, median of all images (mJy):", ", ".join(f"{s[f'blank{i}'].median():+.2f}" for i in range(5)))
try:
    r = json.load(urllib.request.urlopen("https://api.alerce.online/ztf/v1/objects/ZTF17aaannrp/detections", timeout=60))
    d = pd.DataFrame(r); d["year"] = 2000 + (d.mjd - 51544.5) / 365.25
    print(f"ALeRCE, fetched now: {len(d)} alerts of ZTF17aaannrp, {d.year.min():.2f} to {d.year.max():.2f}; {(d.isdiffpos.astype(int) < 0).mean()*100:.0f}% of them fainter than the reference photo")
except Exception as e:
    print("ALeRCE could not be fetched:", repr(e)[:200])
