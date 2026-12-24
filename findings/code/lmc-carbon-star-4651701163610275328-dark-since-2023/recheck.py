#!/usr/bin/env python3
"""Recomputes the numbers in the entry from the tables beside this file, then fetches the Gaia alert light curve again."""
import io, os, urllib.request
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: pd.read_csv(os.path.join(HERE, f))
h = rd("brightness.csv")
g = h[h.band == "G"].sort_values("year"); old = g.mag[g.telescope == "Gaia DR4"].median()
print(f"Gaia G: {old:.2f} before the fade, {g.mag.iloc[-1]:.2f} at {g.year.iloc[-1]:.2f} = {100*10**(-.4*(g.mag.iloc[-1]-old)):.1f}% of the light")
for b in ("W1", "W2"):
    q = h[(h.telescope == "WISE") & (h.band == b)].sort_values("year"); o = q.mag[q.year < 2020].median()
    print(f"{b}: {o:.2f} before 2020, {q.mag.iloc[-1]:.2f} at {q.year.iloc[-1]:.2f} = {100*10**(-.4*(q.mag.iloc[-1]-o)):.0f}% of the light")
s = rd("spherex_star_and_empty_spots.csv"); n = rd("spherex_star_and_neighbours.csv"); c = rd("comparison_carbon_star_spherex.csv")
med = lambda d, l, v, a, b: d.loc[d[l].between(a, b), v].median()
peak = lambda d, l, v: med(d, l, v, 3.05, 3.15) - (med(d, l, v, 2.75, 2.95) + med(d, l, v, 3.4, 3.6)) / 2
for name, d in (("all", s), ("2025", s[s.year < 2026]), ("2026", s[s.year >= 2026])):
    print(f"SPHEREx {name}: 3.1 um peak {peak(d, 'lam', 'star'):+.2f} mJy above its sides; 4.0-4.2 um {med(d, 'lam', 'star', 4, 4.2):.2f}, 4.9-5.0 um {med(d, 'lam', 'star', 4.9, 5.02):.2f} mJy")
print("Empty spots, same peak:", ", ".join(f"{peak(s, 'lam', f'blank{i}'):+.2f}" for i in range(5)))
print("Seven neighbours, same peak:", ", ".join(f"{peak(n, 'lam', k):+.2f}" for k in n.columns if k.startswith("n") and k[1:].isdigit()))
q = c.rename(columns={"lam_um": "lam"}); side = (med(q, "lam", "flux_mJy", 2.75, 2.95) + med(q, "lam", "flux_mJy", 3.4, 3.6)) / 2
print(f"Another carbon star (Gaia DR3 4657364683562736384): 3.1 um is {100*peak(q, 'lam', 'flux_mJy')/side:+.0f}% of its sides; this star {100*peak(s, 'lam', 'star')/((med(s, 'lam', 'star', 2.75, 2.95)+med(s, 'lam', 'star', 3.4, 3.6))/2):+.0f}%")
try:
    t = urllib.request.urlopen("https://gsaweb.ast.cam.ac.uk/alerts/alert/Gaia22ekj/lightcurve.csv/", timeout=60).read().decode()
    r = pd.read_csv(io.StringIO(t), skiprows=2, names=["date", "jd", "mag"]); r["mag"] = pd.to_numeric(r.mag, errors="coerce"); r = r.dropna()
    print("Gaia alert page, fetched now, last three:", "; ".join(f"{a[:10]} G {m:.2f}" for a, m in zip(r.date.tail(3), r.mag.tail(3))))
except Exception as e:
    print("Gaia alert page could not be fetched:", repr(e)[:200])
