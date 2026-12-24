#!/usr/bin/env python3
"""Redshift of WISEA J042340.55-450133.6 from four infrared lines in its public Euclid DR1 spectrum.
Needs numpy. Reads the csv files beside it and prints the numbers quoted in the entry.
Spectrum source: Euclid DR1 SIR combined spectra, tile 102024499, object -659189679450259749 (IRSA)."""
import csv, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
LINES = {"He I 1.0833": 10833.3, "Pa gamma": 10941.1, "[Fe II] 1.257": 12570.2, "Pa beta": 12821.6}  # vacuum, Angstrom

def load(name):
    with open(os.path.join(HERE, name)) as fh:
        return list(csv.DictReader(fh))

def arrays(rows):
    rows = [r for r in rows if r["good"] == "1" and 12700 < float(r["wavelength_A"]) < 15900]
    return [np.array([float(r[k]) for r in rows]) for k in ("wavelength_A", "flux_1e16", "sigma_1e16")]

def fit(x, y, e, z, s, names=tuple(LINES)):
    """Linear fit of line heights and a fifth-order baseline at fixed redshift and width."""
    M = np.array([np.exp(-0.5 * ((x - LINES[n] * (1 + z)) / s) ** 2) for n in names]
                 + [((x - 14300) / 1600) ** k for k in range(6)]).T
    A = M / e[:, None]
    cov = np.linalg.inv(A.T @ A)
    p = cov @ A.T @ (y / e)
    return (((y - M @ p) / e) ** 2).sum(), p, np.sqrt(np.diag(cov))

x, y, e = arrays(load("spectrum.csv"))
zs, ss = np.arange(0.2030, 0.2070, 0.00002), np.arange(10, 24, 0.5)
grid = np.array([[fit(x, y, e, z, s)[0] for s in ss] for z in zs])
i, j = np.unravel_index(grid.argmin(), grid.shape)
z, s, chi2 = zs[i], ss[j], grid.min()
red = chi2 / (len(x) - 12)
near = zs[grid.min(1) < chi2 + red]            # one sigma, noise rescaled to reduced chi2 = 1
print("redshift %.5f +- %.5f, line width %.1f A, reduced chi2 %.2f" % (z, (near[-1] - near[0]) / 2, s, red))
_, p, err = fit(x, y, e, z, s)
for n, a, b in zip(LINES, p, err * red ** 0.5):
    print("  %-14s seen at %.0f A, height/noise %.1f, flux %.2e erg/s/cm2" % (n, LINES[n] * (1 + z), a / b, a * s * 2.5066e-16))
print("no-line model: chi2 is larger by %.0f" % (fit(x, y, e, z, s, ())[0] - chi2))

exposures = load("exposures.csv")
for k in sorted({r["exposure"] for r in exposures}):
    _, p, err = fit(*arrays([r for r in exposures if r["exposure"] == k]), z, s)
    print("exposure", k, ", ".join("%s %.1f" % (n, a / b) for n, a, b in zip(LINES, p, err)))

ctl = sorted((float(r["four_line_score"]) for r in load("control_scores.csv")), reverse=True)
print("control: %d spectra, best score %.1f (this galaxy), next %.2f, median %.2f" % (len(ctl), ctl[0], ctl[1], np.median(ctl)))
tails = [r for r in load("tails.csv") if "tail" in r["place"] or "fan" in r["place"]]
print("faint light: %d spot-filter pairs, weakest %.1f times sky noise" % (len(tails), min(float(r["times_sky_noise"]) for r in tails)))
