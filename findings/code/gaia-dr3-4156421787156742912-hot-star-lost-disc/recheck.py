#!/usr/bin/env python3
"""Recomputes the numbers in the entry from the tables beside this file."""
import os
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: pd.read_csv(os.path.join(HERE, f))
w = rd("star_wise_by_visit.csv"); hi = w[w.yr.between(2018, 2020.8)]; end = w.iloc[-1]
for b, name in (("w1", "3.4 um"), ("w2", "4.6 um")):
    print(f"{name}: {w[b].iloc[0]:.2f} in 2010, {hi[b].median():.2f} median 2018-20, {end[b]:.2f} in {end.yr:.1f}: {100*10**(-.4*(end[b]-hi[b].median())):.1f}% left; largest change {w[b].max()-w[b].min():.2f}")
z = rd("star_ztf_by_quarter.csv")
for f, q in z.groupby("filter"):
    a, c = q.mag[q.year < 2019].median(), q.mag[q.year > 2024].median(); print(f"ZTF {f}: {a:.2f} in 2018, {c:.2f} since 2024, fade {c-a:.2f}")
g, r = (z[z["filter"] == f] for f in "gr"); col = lambda s: g.mag[s(g.year)].median() - r.mag[s(r.year)].median()
print(f"g-r: {col(lambda y: y < 2019):.2f} before, {col(lambda y: y > 2024):.2f} after (bluer)")
def half(t, m, a, b):
    fr = (10**(-.4*m) - 10**(-.4*b))/(10**(-.4*a) - 10**(-.4*b)); i = [j for j in range(len(fr)-1) if fr[j] >= .5 > fr[j+1]][-1]
    return t[i] + (fr[i]-.5)/(fr[i]-fr[i+1])*(t[i+1]-t[i])
for f, a, c in (("g", 15.007, 15.587), ("r", 12.888, 13.782)):
    q = z[z["filter"] == f]; print(f"half of the {f} fade was over by {half(q.year.values, q.mag.values, a, c):.1f}")
k = w[w.yr > 2018]
for b, a in (("w1", 7.64), ("w2", 7.31)): print(f"half of the {b} fade was over by {half(k.yr.values, k[b].values, a, w[b].iloc[-1]):.1f}")
L = rd("light_lost_by_colour.csv"); x, y = np.log10(L.wavelength_um), np.log10(L.lost_corrected_mJy)
print(f"Lost light, corrected for dust in the way: F_nu goes as wavelength^{np.polyfit(x, y, 1)[0]:.2f} from 0.47 to 4.6 um")
def bb(l, T): return l**-3/np.expm1(14387.77/(l*T))
lost = dict(zip(L.band, L.lost_corrected_mJy))
for T in (1500, 2000): print(f"Dust at {T} K matched at 2.2 um would give {lost['K']*bb(.634, T)/bb(2.159, T):.2f} mJy in r, against {lost['r']:.0f} seen")
print("After the fade against a bare hot star (magnitudes):", dict(zip(L.band, (2.5*np.log10(L.bare_star_model_seen_mJy/L.after_mJy)).round(2))))
p = rd("published_list_peak_to_peak.csv"); print(f"{len(p)} listed stars: largest change {p.w1_peak_to_peak.max():.2f} at 3.4 um, {p.w2_peak_to_peak.max():.2f} at 4.6 um")
n = rd("neighbour_stars_wise.csv"); n = n[n["sep"] > 3]; print(f"{len(n)} neighbours in WISE: largest change {n.dw1.abs().max():.2f} at 3.4 um, {n.dw2.abs().max():.2f} at 4.6 um")
n = rd("neighbour_stars_ztf.csv"); n = n[(n["sep"] > 3) & (n.before < 18)]; print(f"{len(n)} neighbours in ZTF: largest change {n.change.abs().max():.2f}")
s = rd("star_spherex_by_image.csv"); q = s[s.lam_um.between(4.3, 4.9)]; print(f"SPHEREx: {len(s)} images; 4.3-4.9 um median {q.flux_mJy.median():.1f} mJy")
