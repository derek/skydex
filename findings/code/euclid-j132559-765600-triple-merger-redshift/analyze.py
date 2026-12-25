#!/usr/bin/env python3
"""Redshift of WISEA J132559.70+765600.0 (the middle of three galaxies in one glow) from its public Euclid DR1 spectrum.
Needs numpy and scipy. Reads the csv files beside it and prints the numbers quoted in the entry.
Spectra: Euclid DR1 SIR combined spectra, tile 102164289, object 2014985727769336490 (middle) and 2015003942769315607 (south).
Star templates: PHOENIX library (Husser et al. 2013), rebinned to 5 Angstrom."""
import csv, os
import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import nnls
HERE = os.path.dirname(os.path.abspath(__file__))
LINES = {"[Fe II] 1.257": 12570.2, "Pa beta": 12821.6, "[Fe II] 1.644": 16440.0}  # vacuum, Angstrom

def load(name):
    with open(os.path.join(HERE, name)) as fh:
        return list(csv.DictReader(fh))

tpl = load("star_templates.csv")
rest = np.array([float(r["rest_wavelength_A"]) for r in tpl])
stars = np.array([[float(r[k]) for r in tpl] for k in tpl[0] if k != "rest_wavelength_A"])
pat = load("instrument_pattern.csv")
lam = np.array([float(r["wavelength_A"]) for r in pat])
pattern = np.array([float(r["pattern"]) for r in pat])
WIDE = 700 / np.median(np.diff(lam)) / 2.355      # the smooth curve: 700 Angstrom wide

def flat(y):
    return y / (gaussian_filter1d(y, WIDE) / gaussian_filter1d(np.ones(len(y)), WIDE)) - 1

def spectrum(galaxy, exposures):
    r = [r for r in load("spectra.csv") if r["galaxy"] == galaxy and r["exposures"] == exposures]
    x, y, e = [np.array([float(q[k]) for q in r]) for k in ("wavelength_A", "flux_over_smooth_minus_1", "error")]
    return np.argmin(abs(lam[:, None] - x[None]), axis=0), y, np.maximum(e, 1.4826 * np.median(abs(np.diff(y))) / 1.414)

def scan(spec, zs, lines, templates=stars, hide=False):
    """Non-negative fit of star templates, the shared pattern and (if asked) three lines at each redshift."""
    i, y, e = spec
    if hide:                                         # hide the gas lines, so starlight decides alone
        keep = np.ones(len(i), bool)
        for a, b in HIDE:
            keep &= ~((lam[i] > a) & (lam[i] < b))
        i, y, e = i[keep], y[keep], e[keep]
    chi, best = [], None
    base = nnls(np.array([pattern[i], -pattern[i]]).T / e[:, None], y / e)[1] ** 2
    for z in zs:
        m = [flat(np.interp(lam / (1 + z), rest, gaussian_filter1d(t, 16 / 5.)))[i] for t in templates]
        if lines:
            m += [np.exp(-0.5 * ((lam[i] - w * (1 + z)) / 15.) ** 2) for w in LINES.values()]
        c, rn = nnls(np.array(m + [pattern[i], -pattern[i]]).T / e[:, None], y / e)
        chi.append(rn ** 2)
        if best is None or rn ** 2 < best[0]:
            best = (rn ** 2, c)
    chi = np.array(chi)
    return chi, len(i), best[1], (base - chi.min()) / (chi.min() / len(i))

HIDE = [(13075.8, 13165.8), (13338.2, 13428.2), (17115.1, 17205.1)]

fine = np.arange(0.040, 0.0481, 0.0001)
print("Lines and starlight together, middle galaxy")
for part in ("all", "first", "second", "even", "odd"):
    chi, n, c, _ = scan(spectrum("middle", part), fine, True)
    print("  %-6s exposures: z %.4f, line heights %s %% of the starlight" % (part, fine[chi.argmin()], np.round(100 * c[5:8], 1)))
wide = np.arange(0, 0.2, 0.0005)
for who in ("middle", "south"):
    s = spectrum(who, "all")
    hide = who == "middle"
    chi, n, c, gain = scan(s, wide, False, hide=hide)
    fake = [scan(s, wide, False, t, hide)[3] for t in [stars[:, ::-1]] + [np.roll(stars, k, 1) for k in (137, -211, 301, -389, 463, -540, 620, -700)]]
    print("Starlight alone, %s galaxy: z %.3f, gain %.0f, best of 9 fake template sets %.0f" % (who, wide[chi.argmin()], gain, max(fake)))
ctl = sorted((float(r["three_line_score"]) for r in load("control_scores.csv")), reverse=True)
print("Control: %d spectra on the patch, best three-line score %.1f (this galaxy), next %.1f, median %.1f" % (len(ctl), ctl[0], ctl[1], np.median(ctl)))
glow = [r for r in load("glow.csv") if r["place"] != "west side"]
two = [float(r["times_sky_noise"]) for r in glow if r["filter"] != "Legacy DR9 z"]
print("Shared glow: weakest of %d spot-filter pairs %.1f times the sky noise (ground z left out: weakest %.1f)" % (len(two), min(two), min(float(r["times_sky_noise"]) for r in glow)))
