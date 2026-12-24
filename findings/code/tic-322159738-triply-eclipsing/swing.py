"""The third star's 155-day swing in the 47 Gaia DR4 RVS visit spectra (each too faint to use alone).
Download the spectra (public, one zip of CSV files):
https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_SPECTRUM_RVS&ID=Gaia+DR4+270031882460719360&RELEASE=Gaia+DR4&FORMAT=CSV&DATA_STRUCTURE=DATAMODEL_STANDARD
then: python3 swing.py spectra.zip     Needs numpy, scipy, pandas. Shifts every visit by the orbit's speed, adds them up,
and scores how much a common pattern of lines explains (higher is better); the control shuffles the speeds between visits."""
import os, sys, zipfile
import numpy as np, pandas as pd
from scipy.ndimage import gaussian_filter1d
H = os.path.dirname(os.path.abspath(__file__)) + "/"; C, DV, P, T0, E, OM = 299792.458, 2., 154.731, 1819.143, .31, 120.
v = pd.read_csv(H + "spectra_visits.csv"); z = zipfile.ZipFile(sys.argv[1]); n = {k.split("-")[-1][:-4]: k for k in z.namelist()}
grid = np.exp(np.arange(np.log(8468), np.log(8694), DV / C)); F, I = [], []
for t in v.transit_id.astype(str):
    d = pd.read_csv(z.open(n[t])).dropna(subset=["flux", "flux_error"]); w, f, e = d.wavelength.values * 10, d.flux.values, d.flux_error.values
    k = np.polyval(np.polyfit((w - 8580) / 100, f, 1, w=1 / e), (w - 8580) / 100); f, e = f / k, e / k; g = np.abs((f - 1) / e) < 5
    iv = 1 / np.interp(grid, w[g], e[g])**2 * (DV / C * 8580 / .25); iv[(grid < w.min() + 1) | (grid > w.max() - 1)] = 0; F.append(np.interp(grid, w[g], f[g]) * iv); I.append(iv)
FF, FI = np.fft.rfft(F, axis=1), np.fft.rfft(I, axis=1); fq = np.arange(FF.shape[1]) * 2 * np.pi / len(grid)
def score(speed):
    ph = np.exp(1j * np.outer(np.asarray(speed) / DV, fq)); a, b = np.fft.irfft((FF * ph).sum(0), len(grid)), np.maximum(np.fft.irfft((FI * ph).sum(0), len(grid)), 0)
    s, d = gaussian_filter1d(a, 3), gaussian_filter1d(b, 3); ok = d > d.max() * .2; T = s[ok] / d[ok]; m = a[ok].sum() / b[ok].sum(); return ((2 * T - 2 * m) * a[ok] - (T**2 - m**2) * b[ok]).sum()
def shape(t):   # speed per unit swing; positive = away from us before the deep eclipse, as needed if the pair is in front then
    n0 = np.radians(270 - OM); E0 = 2 * np.arctan2(np.sqrt(1 - E) * np.sin(n0 / 2), np.sqrt(1 + E) * np.cos(n0 / 2)); M = 2 * np.pi * (t - T0) / P + E0 - E * np.sin(E0); x = M.copy()
    for _ in range(50): x = x - (x - E * np.sin(x) - M) / (1 - E * np.cos(x))
    nu = 2 * np.arctan2(np.sqrt(1 + E) * np.sin(x / 2), np.sqrt(1 - E) * np.cos(x / 2)); return -(np.cos(nu + np.radians(OM)) + E * np.cos(np.radians(OM)))
u = shape(v.btjd.values); s0 = score(0 * u); print("swing km/s: gain over no swing"); [print(f"{K:4d}: {score(K * u) - s0:7.1f}") for K in range(-60, 61, 10)]
r = np.random.default_rng(8); Ks = (-36, -30, -24, 24, 30, 36); print("best gain over 200 shuffles:", round(max(score(K * r.permutation(u)) - s0 for _ in range(200) for K in Ks), 1))
