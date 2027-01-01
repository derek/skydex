#!/usr/bin/env python3
"""Redo the main test from the attached tables (numpy, pandas, astropy).

Reads the TESS light (30-minute bins, percent change), averages Lomb-Scargle power over the
33 good sectors (27 is left out: it has a strong 24-hour instrument signal), and compares the peak with 20 copies where 3-hour blocks were shuffled in time.
"""
import pathlib
import numpy as np, pandas as pd
from astropy.timeseries import LombScargle
here = pathlib.Path(__file__).resolve().parent
d = pd.concat([pd.read_csv(here / f) for f in ("tess_light_2018_2021.csv", "tess_light_2023_2025.csv")])
d = d[d.sector != 27]
fr = np.arange(0.8, 12, 0.002); rng = np.random.default_rng(1)

def power(shuffle=False):
    tot = np.zeros(len(fr)); secs = d.sector.unique()
    for s in secs:
        x = d[d.sector == s]; t, c = x.btjd.values, x.change_percent.values
        if shuffle:
            b = np.array_split(c, max(1, len(c) // 6)); c = np.concatenate([b[i] for i in rng.permutation(len(b))])
        sd = 1.48 * np.median(abs(c - np.median(c)))
        tot += LombScargle(t, c, np.full(len(t), sd)).power(fr, normalization="psd", method="fast")
    return tot / len(secs)

p = power(); i = p.argmax()
null = [power(True).max() for _ in range(20)]
print(f"sectors {d.sector.nunique()}  peak {24/fr[i]:.2f} h  mean power {p[i]:.1f}  shuffled best of 20 {max(null):.1f}")
for a, b in ((1, 12), (27, 39), (61, 68), (87, 98)):
    x = d[(d.sector >= a) & (d.sector <= b)]; q = np.zeros(len(fr))
    for s in x.sector.unique():
        y = x[x.sector == s]; c = y.change_percent.values; q += LombScargle(y.btjd.values, c, np.full(len(c), 1.48*np.median(abs(c-np.median(c))))).power(fr, normalization="psd", method="fast")
    print(f"sectors {a}-{b}: {24/fr[q.argmax()]:.2f} h")
g = pd.read_csv(here / "gaia_dr4_visits.csv"); g = g[g.err < 5]
for n, x in (("before mid-2017", g[g.yr < 2017.4]), ("after", g[g.yr >= 2017.4])): print(f"Gaia {n}: n {len(x)} median {x.percent.median():.1f}% scatter {x.percent.std():.1f}% lowest {x.percent.min():.1f}%")
