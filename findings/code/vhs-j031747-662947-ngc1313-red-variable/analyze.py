"""Very red star in NGC 1313 (RA 49.449283, Dec -66.496438): red and near-infrared light 2003 to 2026.
Needs numpy, pandas. Run: python3 analyze.py
Flux unit: 1 = AB magnitude 22.5, so mag = 22.5 - 2.5 log10(flux). "Same scale" columns are divided by the median
ratio of up to 40 steady red stars in the same photo and tied to the DECam photos.
1. Weighted mean flux per season and band, for the star and for the steady star 0.9 arcsec west of it.
2. Place of the star among 482 red stars of NGC 1313 (DECam 2013-2019 stack against VST 2023-24 stack)."""
import os, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
h = pd.read_csv(os.path.join(HERE, "brightness_history.csv"))
h = h[~h.telescope.str.contains("stack|1 m")]
S = [(2003, 2004), (2007, 2008), (2014, 2014.5), (2016, 2016.5), (2018.9, 2019.2), (2020, 2021), (2023.7, 2024.05), (2024.05, 2024.3), (2024.8, 2024.9), (2024.9, 2025.2), (2025.7, 2025.9), (2026, 2027)]
print("band season          flux   error  mag    photos  neighbour")
for b in "Vgriz":
    for a, z in S:
        q = h[(h.band == b) & h.year.between(a, z)]
        if not len(q): continue
        w = 1 / (q.error_same_scale**2 + .05**2); f = (q.flux_same_scale * w).sum() / w.sum(); e = w.sum()**-.5
        m = f"{22.5 - 2.5*np.log10(f):.2f}" if f > 3 * e else f">{22.5 - 2.5*np.log10(max(f, 0) + 3*e):.2f}"
        n = np.average(q.neighbour_same_scale, weights=1/q.neighbour_error**2)
        print(f"{b}    {a}-{z:<7}  {f:6.2f}  {e:5.2f}  {m:>6}  {len(q):3d}     {n:5.2f}")
c = pd.read_csv(os.path.join(HERE, "comparison_red_stars.csv")).sort_values("r_light_lost")
o = c.iloc[:-1]
print(f"\nred light lost, this star {c.r_light_lost.iloc[-1]:.0%}; {len(o)} other red stars: median {o.r_light_lost.median():.0%}, middle 95% {o.r_light_lost.quantile(.025):.0%} to {o.r_light_lost.quantile(.975):.0%}, largest {o.r_light_lost.max():.0%}")
