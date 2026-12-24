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

for tag in ("J0901", "J0635"):
    d = pd.read_csv(D / f"spherex_{tag}.csv"); sn = {n: round(float(fit(d, n)), 1) for n in T.columns[1:]}
    b = pd.read_csv(D / f"blank_spots_{tag}.csv")
    print(tag, len(d), "SPHEREx measurements; pattern signal to noise by type:", sn, "| blank spots:", len(b), "highest", b.sn.max())
p = pd.read_csv(D / "picks.csv")
p["pm"] = np.hypot(p.pmra_mas, p.pmdec_mas)
print(p[["name", "W1_W2", "pm", "motion_sigma"]].to_string(index=False))
# DECaPS2 positions of the Vela object in March 2016 and May 2018
a, b = (135.4178214, -53.1475588, 57471), (135.4175073, -53.1474637, 58267)
yr = (b[2] - a[2]) / 365.25
print("DECaPS2 motion (arcsec/yr):", round((b[0] - a[0]) * np.cos(np.radians(a[1])) * 3600 / yr, 2), round((b[1] - a[1]) * 3600 / yr, 2))
