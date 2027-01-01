#!/usr/bin/env python3
"""Redo the main tests from the attached tables (numpy, pandas). About 20 seconds.

1. Best 12.2 to 14.2 hour rhythm (four harmonics) in each season of TESS light, against
   100 copies in which blocks of 0.3 days were shuffled.
2. The white dwarf against 20 nearby stars of similar brightness, sector by sector.
3. Infrared light against a bare 10,430 K star.
4. Gaia DR4 scatter against its own errors.
"""
import pathlib
import numpy as np, pandas as pd
here = pathlib.Path(__file__).resolve().parent
d = pd.read_csv(here / "tess_light.csv"); rng = np.random.default_rng(1)

def power(t, y, f):
    x = 2 * np.pi * np.outer(f, t - t[0]); p = 0
    for k in (1, 2, 3, 4): p = p + (np.cos(k * x) @ y) ** 2 + (np.sin(k * x) @ y) ** 2
    return p * 2 / len(t) / y.var()

for name, secs in (("Jul-Aug 2018", (1,)), ("Aug-Sep 2018", (2,)), ("Mar-Apr 2019", (10,)), ("Aug-Sep 2020", (29,)),
                   ("Jul-Sep 2023", (67, 68, 69)), ("Mar-Apr 2025", (90,)), ("Jul-Nov 2025", (95, 96, 97))):
    q = d[d.sector.isin(secs)]; g = q.groupby(np.floor(q.btjd * 48).astype(int)); t, y = g.btjd.mean().values, g.change_percent.mean().values
    f = np.arange(24 / 14.2, 24 / 12.2, 0.08 / np.ptp(t)); p = power(t, y, f)
    b = np.floor(t / 0.3).astype(int); ix = [np.where(b == u)[0] for u in np.unique(b)]
    null = [power(t, np.concatenate([y[ix[i]] for i in rng.permutation(len(ix))]), f[::2]).max() for _ in range(100)]
    print(f"{name}: period {24 / f[p.argmax()]:.2f} h, strength {p.max():.0f}; 100 shuffles: median {np.median(null):.0f}, highest {max(null):.0f}")
ID = "4646377710523903104"
c = pd.read_csv(here / "control_stars.csv", dtype={"source_id": str}); cols = [k for k in c if k[0] == "s" and k[1:].isdigit()]
star = c[c.source_id == ID][cols].iloc[0]; rest = c[c.source_id != ID][cols]
print("sectors where the white dwarf beats all", len(rest), "nearby stars:", int((star > rest.max()).sum()), "of", len(cols))
i = pd.read_csv(here / "infrared.csv"); B = lambda l: l ** -3 / (np.exp(14387.8 / (l * 10430)) - 1)
for _, r in i.iloc[1:].iterrows(): print(f"{r.source}: {r.flux_uJy / (i.flux_uJy[0] * B(r.wavelength_um) / B(0.64)):.1f} times a bare star")
v = pd.read_csv(here / "gaia_dr4_visits.csv").dropna(subset=["g_flux"])
print(f"Gaia DR4: {len(v)} visits, scatter {100 * v.g_flux.std() / v.g_flux.mean():.0f}%, typical error {100 * (v.g_flux_error / v.g_flux).median():.1f}%")
