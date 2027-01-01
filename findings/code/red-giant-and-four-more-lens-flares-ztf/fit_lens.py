"""Refit every flare as a gravitational lens and as a free lopsided bump.
Reads ztf_nightly.csv (one row per star, colour, camera field and night). Needs numpy, scipy, pandas. About a minute.
'misfit' is a robust chi-square (soft_l1, scale 3). The bump is free in height, rise, fall and pointedness: one shape number more than the lens."""
import os; os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np, pandas as pd
from scipy.optimize import least_squares

def lens(t, p):                       # p = peak time, ln(crossing time), closest approach; returns magnification - 1
    u2 = ((t-p[0])/np.exp(p[1]))**2 + p[2]**2 + 1e-9
    return (u2+2)/np.sqrt(u2*(u2+4)) - 1
def bump(t, p):                       # p = peak time, ln(rise), ln(fall), pointedness
    x = np.where(t < p[0], (t-p[0])/np.exp(p[1]), (t-p[0])/np.exp(p[2])); return np.exp(-.5*np.abs(x)**p[3])
OFF = {"ZTF20abdyrlp": .05}
def residuals(p, groups, shape, off=.05):
    out = []
    for t, f, s, rest in groups:
        a = shape(t, p); known = np.isfinite(rest) and rest > 0; s0 = off*rest if known else 1e3
        cap = 1.05*rest if known and shape is lens else 1e9
        X = np.r_[np.c_[np.ones(len(a)), a]/s[:, None], [[1/s0, 0]]]; y = np.r_[f/s, 0.]
        k = np.linalg.lstsq(X, y, rcond=None)[0]
        if k[1] > cap or k[1] < 0:
            h = cap if k[1] > cap else 0; r = y-h*X[:, 1]; k = np.array([(r@X[:, 0])/(X[:, 0]@X[:, 0]), h])
        out.append(y-X@k)
    return np.concatenate(out)
def best(groups, shape, starts, lo, hi, off):
    return min((least_squares(residuals, np.clip(s, np.add(lo, 1e-6), np.add(hi, -1e-6)), args=(groups, shape, off), bounds=(lo, hi), loss="soft_l1", f_scale=3, x_scale="jac", max_nfev=200) for s in starts), key=lambda r: r.cost)
if __name__ == "__main__":
    d = pd.read_csv("ztf_nightly.csv")
    for name, g in d.groupby("name", sort=False):
        G = [(x.mjd.values, x.extra_flux.values, x.extra_err.values, x.rest_flux.iloc[0]) for _, x in g.groupby(["band", "field"])]
        q = g[g.extra_flux > 0]; t0 = q.mjd[(q.extra_flux/q.groupby("band").extra_flux.transform("max")).idxmax()]; off = .12 if name == "AT 2026ouj" else .05
        a = best(G, lens, [[t0, np.log(w), u] for w in (20, 60, 150) for u in (.03, .15, .4)], [t0-40, 1, 0], [t0+40, 7.3, 2], off)
        b = best(G, bump, [[t0, np.log(r), np.log(f), k] for r in (8, 30) for f in (8, 30) for k in (.8, 1.5)], [t0-40, 0, 0, .4], [t0+40, 7, 7, 6], off)
        print(f"{name:14s} nights {len(g):4d}  peak MJD {a.x[0]:.2f}  crossing {np.exp(a.x[1]):6.1f} d  magnified {lens(a.x[:1], a.x)[0]+1:5.1f}x  misfit lens {2*a.cost:6.1f}  bump {2*b.cost:6.1f}  lens better by {2*b.cost-2*a.cost:6.1f}")
