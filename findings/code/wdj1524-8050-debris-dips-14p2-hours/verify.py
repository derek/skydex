#!/usr/bin/env python3
"""Redo the main tests from the attached tables (numpy, pandas). About 30 seconds.

1. Best 13 to 15.5 hour rhythm (three harmonics) in each season of TESS light, against
   copies in which blocks of 0.3 days were shuffled.
2. The white dwarf against 20 nearby stars of similar brightness, sector by sector.
3. Infrared light against a bare 11,314 K star, and against other white dwarfs.
"""
import pathlib
import numpy as np, pandas as pd
here = pathlib.Path(__file__).resolve().parent
d = pd.read_csv(here / "tess_light_30min.csv"); rng = np.random.default_rng(1)

def power(t, y, f):
    x = 2 * np.pi * np.outer(f, t - t[0]); p = 0
    for k in (1, 2, 3): p = p + (np.cos(k * x) @ y) ** 2 + (np.sin(k * x) @ y) ** 2
    return p * 2 / len(t) / y.var()

for name, secs in (("2019-20", (19, 20, 21)), ("2022", (47, 48)), ("2022-23", (59, 60)), ("2024", (86,))):
    q = d[d.sector.isin(secs)]; t, y = q.btjd.values, q.change_percent.values
    f = np.arange(1.55, 1.8, 0.1 / np.ptp(t)); p = power(t, y, f)
    b = np.floor(t / 0.3).astype(int); ix = [np.where(b == u)[0] for u in np.unique(b)]
    null = [power(t, np.concatenate([y[ix[i]] for i in rng.permutation(len(ix))]), f[::2]).max() for _ in range(100)]
    print(f"{name}: period {24 / f[p.argmax()]:.2f} h, strength {p.max():.0f}; 100 shuffles: median {np.median(null):.0f}, highest {max(null):.0f}")
c = pd.read_csv(here / "control_stars.csv", dtype={"gaia_dr3": str}); cols = [k for k in c if k.startswith("strength_s")]
star = c[c.gaia_dr3 == "1721066238153407872"][cols].iloc[0]; rest = c[c.gaia_dr3 != "1721066238153407872"][cols]
print("sectors where the white dwarf beats all", len(rest), "nearby stars:", int((star > rest.max()).sum()), "of", len(cols))
i = pd.read_csv(here / "infrared.csv"); B = lambda l: l ** -3 / (np.exp(14387.8 / (l * 11314)) - 1)
z = i[i.source.str.endswith(" z")].iloc[0]
for _, r in i[i.wavelength_um > 2].iterrows():
    m = z.flux_uJy * B(r.wavelength_um) / B(z.wavelength_um); print(f"{r.source}: {r.flux_uJy / m:.1f} times a bare star")
w = pd.read_csv(here / "infrared_controls.csv"); n = ((w.g_w1 >= 1.17) & (w.g_w2 >= 1.5)).sum()
print(f"white dwarfs this red in W1 and W2: {n} of 1434 of similar brightness and temperature, this star included")
