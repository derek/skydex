#!/usr/bin/env python3
"""Fit standard supernova curves to the lead's ten measurements at a fixed redshift (reference; needs sncosmo, numpy, pandas).

For each template the date of peak is stepped over a grid and the brightness scale is solved exactly,
which avoids fits that stall at zero brightness. Fluxes are in nanomaggies (zero point 22.5, AB)."""
import os, sys
import numpy as np, pandas as pd, sncosmo

HERE = os.path.dirname(os.path.abspath(__file__))
D = pd.read_csv(os.path.join(HERE, "lead_fit_data.csv"))
Z, MWEBV, ZP = 0.120, 0.05, 22.5
TEMPLATES = sys.argv[1:] or ["salt2", "hsiao", "snana-2006ez", "v19-2011ht", "nugent-sn91t", "nugent-sn2p", "nugent-sn1bc"]


def chi2_at(model, t0, **pars):
    model.set(z=Z, t0=t0, mwebv=MWEBV, **pars)
    mf = np.array([model.bandflux(b, t, zp=ZP, zpsys="ab") for b, t in zip(D.f, D.mjd)])
    if not np.all(np.isfinite(mf)) or np.sum(mf**2) <= 0:
        return np.inf, 0.0
    a = np.sum(mf * D.flux / D.err**2) / np.sum(mf**2 / D.err**2)
    return float(np.sum(((D.flux - a * mf) / D.err) ** 2)), a


for name in TEMPLATES:
    m = sncosmo.Model(name, effects=[sncosmo.CCM89Dust()], effect_names=["mw"], effect_frames=["obs"])
    amp = m.param_names[2]
    m.set(**{amp: 1e-4 if name.startswith("salt") else 1.0})
    grid = [dict(x1=x1, c=c) for x1 in np.arange(-3, 3.01, 0.5) for c in np.arange(-0.3, 0.51, 0.05)] if name.startswith("salt") else [{}]
    best = min(((*chi2_at(m, t0, **g), t0, g) for g in grid for t0 in np.arange(58380, 58450, 1.0)), key=lambda r: r[0])
    print(f"{name}: chi-squared {best[0]:.1f} for {len(D)} measurements, peak or start date MJD {best[2]:.0f}, {best[3]}")
