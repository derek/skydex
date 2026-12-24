"""Recompute the numbers quoted in the entry from the tables beside this file. Needs numpy and pandas."""
from pathlib import Path
import numpy as np, pandas as pd
D = Path(__file__).resolve().parent
T = pd.read_csv(D / "mean_t_dwarf_spectra.csv")  # mean SPHEREx spectra of known dwarfs, Zenodo 24527431 (CC BY 4.0)

def fit(d, name):
    """Best scale of one mean spectrum plus a constant, with 4-sigma clipping. Returns signal to noise of the scale."""
    ok = T[name].notna(); L, A, E = d.wavelength_um.values, d.flux_uJy.values, d.err_uJy.values
    g = L > .75; t = np.interp(L, T.wavelength_um[ok], T[name][ok]); w = 1 / E[g]
    for _ in range(4):
        M = np.vstack([t[g] * w, w]).T
        c = np.linalg.lstsq(M, A[g] * w, rcond=None)[0]
        r = A[g] - c[0] * t[g] - c[1]; s = 1.4826 * np.median(abs(r) / E[g]); w = np.where(abs(r) < 4 * s * E[g], 1 / E[g], 0)
    cov = np.linalg.inv(M.T @ M) * max(1, ((r * w) ** 2).sum() / (w > 0).sum())
    return c[0] / cov[0, 0] ** .5


d = pd.read_csv(D / "spherex_J0550.csv")
print(len(d), "SPHEREx measurements; pattern signal to noise by type:", {n: round(float(fit(d, n)), 1) for n in T.columns[1:]})
b = pd.read_csv(D / "blank_spots_J0550.csv")
print("the same fit at", len(b), "blank spots: highest", b.sn.max())
p = pd.read_csv(D / "pick.csv").iloc[0]
print("W1-W2", round(p.W1 - p.W2, 2), "| J-W2", round(p.J_UHS_our_measurement - p.W2, 2), "| y-J", round(p.y_PS1 - p.J_UHS_our_measurement, 2))
print("CatWISE2020 motion (arcsec/yr):", round(np.hypot(p.pmra_mas, p.pmdec_mas) / 1000, 3), "+-", round(p.e_pmdec_mas / 1000, 3))
# Pan-STARRS (2012) to SPHEREx (2026): a motion that uses no WISE measurement
yr = 2000 + (p.spherex_mjd - 51544.5) / 365.25 - p.ps1_year; e = np.hypot(p.spherex_offset_err_arcsec, 0.1) / yr
e_, n_ = (p.spherex_offset_east_arcsec - p.ps1_offset_east_arcsec) / yr, (p.spherex_offset_north_arcsec - p.ps1_offset_north_arcsec) / yr
print("Pan-STARRS to SPHEREx motion (arcsec/yr, east and north):", round(e_, 3), round(n_, 3), "+-", round(e, 3))
print("tangential speed at 30 pc (km/s):", round(4.74 * 30 * np.hypot(e_, n_)))
