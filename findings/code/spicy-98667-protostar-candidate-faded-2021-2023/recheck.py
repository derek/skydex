#!/usr/bin/env python3
"""Recomputes the numbers in the entry from the tables beside this file."""
import os
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: pd.read_csv(os.path.join(HERE, f))
w = rd("star_wise_pictures.csv"); ref = w[w.year.between(2014, 2020.5)]; end = w[w.year > 2023]
flux = lambda m, ap: 10**(.4*(20.5 - ap - m)); base2 = np.mean(flux(end.w2_mag, .280)); lev = flux(ref.w2_mag, .280).median()
print(f"4.6 um: median {ref.w2_mag.median():.2f} in 2014-20, {end.w2_mag.mean():.2f} in 2023-24, {100*base2/lev:.1f}% left")
print(f"3.4 um: median {ref.w1_mag.median():.2f} in 2014-20, last measured {w.w1_mag.dropna().iloc[-1]:.2f} in {w.year[w.w1_mag.notna()].iloc[-1]:.1f}")
for name, r in (("median of 2014-20", ref.median()), ("last year before the drop", w[w.year.between(2020.5, 2021.5)].mean())):
    for q in w[w.year.between(2021.5, 2023)].itertuples():
        a1 = 2.5*np.log10(r.w1_above_final/q.w1_above_final); a2 = 2.5*np.log10(r.w2_above_final/q.w2_above_final)
        print(f"  {q.year:.1f}, against the {name}: fade {a1:.2f} at 3.4 um and {a2:.2f} at 4.6 um, ratio {a1/a2:.2f} (dust laws: 1.30 to 1.50)")
fade = end.w2_mag.mean() - ref.w2_mag.median()
print(f"Dust for a {fade:.2f} mag fade at 4.6 um: {fade/(.43*.112):.0f} (Indebetouw+ 2005 with AK/AV 0.112) to {fade/.026:.0f} mag (Wang and Chen 2019) in visible light")
s = rd("star_spherex_by_image.csv")
def band(q):
    v = [q.star[(q.lam >= a) & (q.lam < a + .1)].median() for a in np.arange(4.1, 4.99, .1)]; return np.nanmean(v)
for a, b in ((2025.5, 2026), (2026, 2026.55), (2026.55, 2027)):
    q = s[s.yr.between(a, b)]; f = band(q); print(f"SPHEREx {q.yr.median():.2f}: {len(q)} images, {f:.2f} mJy over 4.1-5.0 um, magnitude {-2.5*np.log10(f/1000/170.66):.2f}")
bot = s.star[s.lam.between(4.25, 4.30)]; con = s.star[s.lam.between(4.1, 4.19) | s.lam.between(4.38, 4.5)]
print(f"Frozen carbon dioxide, 4.25-4.30 um: {bot.median():.2f} mJy in {len(bot)} images, against {con.median():.2f} beside it")
z = rd("spherex_empty_spots.csv"); print("Empty spots, 4.1-5.0 um, mJy:", {k: round(float(g.mJy[g.lam.between(4.1, 5.0)].median()), 2) for k, g in z.groupby("spot")})
n = rd("neighbour_stars.csv"); x = (n.ra - 287.1502)*.988*3600; y = (n.dec - 8.767)*3600; n["star"] = -1; seen = []
for i in range(len(n)):  # some stars were listed twice under slightly different positions: count each star once
    k = next((j for j, (a, b) in enumerate(seen) if (x[i]-a)**2 + (y[i]-b)**2 < 1.5**2), None)
    if k is None: seen.append((x[i], y[i])); k = len(seen) - 1
    n.loc[i, "star"] = k
src = x**2 + y**2 < 1.5**2; o = n[~src]; e = o[o.survey_year == 2024].drop_duplicates("star")
print(f"{o.star.nunique()} neighbours: change 2014 to 2024 at 4.6 um median {e.d2.median():.3f}, largest {e.d2.abs().max():.2f}; the source {n[src & (n.survey_year == 2024)].d2.iloc[0]:.2f}")
