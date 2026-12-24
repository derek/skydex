"""Fit single-lens curves to public KMTNet pySIS light curves.

Files expected: lc/KMT-YYYY-BLG-NNNN/*.pysis
Times are HJD-2450000. Fluxes are in units where I = 20.5 is 1.
"""
import glob, os, re, warnings
import numpy as np, pandas as pd
from scipy.optimize import least_squares
warnings.filterwarnings("ignore")
LC = os.environ.get("LENS_LC", ".cache/lc")


def magnification(t, t0, te, u0):
    u2 = u0**2 + ((t - t0) / te)**2
    return (u2 + 2) / np.sqrt(u2 * (u2 + 4))


def _table(f, ncol):
    a = pd.read_csv(f, sep=r"\s+", comment="#", header=None, usecols=range(ncol)).values.astype(float)
    if a[0, 0] < 2e6:            # early KMTNet files leave 2450000 off
        a[:, 0] += 2450000
    return a


def load(name):
    """[(label, half-day bins with t, f, ef)] for one event; poor-seeing tenth dropped."""
    raw = []
    for f in sorted(glob.glob(f"{LC}/{name}/**/*.pysis", recursive=True)):
        try:
            a = _table(f, 6)
        except Exception:
            continue
        m = re.search(r"KMT([ACS])(\d\d)_(\w)", f)
        raw.append((f"KMT{m[1]}{m[2]} {m[3]}", a[:, 0], a[:, 3], a[:, 4], a[:, 5]))
    out = []
    for lab, t, m, e, s in raw:
        x = pd.DataFrame(dict(t=t - 2450000, m=m, e=e, s=s)).replace([np.inf, -np.inf], np.nan).dropna()
        x = x[(x.m > 5) & (x.m < 25) & (x.e > 0) & (x.e < .5)]
        if len(x) < 5:
            continue
        x = x[x.s <= np.percentile(x.s, 90)]
        x["f"] = 10**(-.4 * (x.m - 20.5)); x["ef"] = x.e * x.f / 1.0857
        k = np.floor(x.t * 2).astype(int); w = 1 / x.ef**2; g = x.groupby(k)
        b = pd.DataFrame(dict(t=(x.t * w).groupby(k).sum() / w.groupby(k).sum(), f=g.f.median(),
                              ef=1 / np.sqrt(w.groupby(k).sum())))
        sc = (g.f.std() / np.sqrt(g.size())).fillna(0)
        b["ef"] = np.maximum(np.maximum(b.ef, sc), .004 * b.f)
        b = b.reset_index(drop=True)
        if len(b) >= 5:
            out.append((lab, b))
    return out


def solve(D, shape):
    """Best source and blend flux in each data set for a given shape."""
    res, co = [], []
    for _, b in D:
        a = shape(b.t.values) - 1; w = 1 / b.ef.values
        M = np.c_[a, np.ones(len(a))] * w[:, None]
        c = np.linalg.lstsq(np.nan_to_num(M), b.f.values * w, rcond=None)[0]
        if c[0] < 0:
            c = np.array([0, np.sum(b.f * w * w) / np.sum(w * w)])
        res.append(b.f.values * w - M @ c); co.append(c)
    return np.nan_to_num(np.concatenate(res), nan=1e3, posinf=1e3, neginf=-1e3), co


lens = lambda p: lambda t: magnification(t, p[0], np.exp(p[1]), np.exp(p[2]))
skew = lambda p: lambda t: np.where(t < p[0], magnification(t, p[0], np.exp(p[1]), np.exp(p[2])),
                                    magnification(t, p[0], np.exp(p[3]), np.exp(p[2])))
bell = lambda p: lambda t: 1 + np.exp(-.5 * ((t - p[0]) / np.exp(p[1]))**2)


def fit(D, model, starts):
    best = None
    def fun(p):
        r = solve(D, model(p))[0]
        if len(p) > 2:           # keep u0 between 0.002 and 2
            r = np.r_[r, 20 * max(p[2] - np.log(2), 0), 20 * max(np.log(.002) - p[2], 0)]
        return r
    for s in starts:
        s = np.asarray(s, float)
        try:
            r = least_squares(fun, s, loss="soft_l1", f_scale=3, x_scale=np.r_[3, np.full(len(s) - 1, .3)], max_nfev=80)
        except Exception:
            continue
        if best is None or r.cost < best.cost:
            best = r
    return best


def rescale(D, shape):
    _, C = solve(D, shape); out = []
    for (l, b), c in zip(D, C):
        z = (b.f - c[0] * (shape(b.t.values) - 1) - c[1]) / b.ef
        out.append((l, b.assign(ef=b.ef * max(1.4826 * np.median(abs(z - np.median(z))), 1))))
    return out


def med_fs(C):
    v = np.array([c[0] for c in C]); v = v[v > 0]
    return np.median(v) if len(v) else np.nan


def peak(names, t0, te, u0):
    """Fit one brightening; compare with a bell curve and a lopsided lens; profile the source flux; measure colour."""
    D = []
    for n in names:
        for l, b in load(n):
            if l.endswith("V"):
                continue
            if len(b) >= 8:
                D.append((f"{n} {l}", b))
    if not D:
        return None
    st = [(t0, np.log(te), np.log(max(u0, .05))), (t0, np.log(te * .7), np.log(.8)), (t0, np.log(te * 1.8), np.log(.15))]
    r = fit(D, lens, st); D = rescale(D, lens(r.x)); r = fit(D, lens, [r.x] + st[1:])
    z, C = solve(D, lens(r.x))
    g = fit(D, bell, [(t0, np.log(te * x)) for x in (.4, 1)]); a = fit(D, skew, [np.r_[r.x, r.x[1]]])
    cov = np.linalg.pinv(r.jac.T @ r.jac)
    flat = sum((((b.f - np.average(b.f, weights=1 / b.ef**2)) / b.ef)**2).sum() for _, b in D)
    t = np.concatenate([b.t.values for _, b in D]); tm, tE = r.x[0], np.exp(r.x[1])
    q = dict(names=names, t0=tm, te=tE, u0=np.exp(r.x[2]), ete=tE * np.sqrt(cov[1, 1]), eu0=np.exp(r.x[2]) * np.sqrt(cov[2, 2]),
             et0=np.sqrt(cov[0, 0]), n=len(z), chi=(z**2).sum() / len(z), dflat=flat - (z**2).sum(),
             dbell=2 * (g.cost - r.cost), dskew=2 * (r.cost - a.cost), rf=np.exp(a.x[1] - a.x[3]), fs=med_fs(C),
             before=int(((t < tm) & (t > tm - 1.5 * tE)).sum()), after=int(((t > tm) & (t < tm + 1.5 * tE)).sum()),
             D=D, C=C, p=r.x, cost=2 * r.cost)
    pr = []
    for u in np.unique(np.r_[np.geomspace(.004, 2, 26), q["u0"]]):
        try:
            s = least_squares(lambda p: solve(D, lens([p[0], p[1], np.log(u)]))[0],
                              [tm, np.log(tE * (max(q["u0"], .02) / u)**.5)], loss="soft_l1", f_scale=3, x_scale=[1, .2], max_nfev=40)
            F = med_fs(solve(D, lens([*s.x, np.log(u)]))[1])
            if F > 0:
                pr.append((u, np.exp(s.x[1]), F, 2 * s.cost))
        except Exception:
            pass
    q["prof"] = np.array(pr)
    return q


def job(a):
    g, c, names, (t0, te, u0) = a
    try:
        return a, peak(names, t0, min(max(te, 1), 100), min(max(u0, .05), 1))
    except Exception as e:
        return a, repr(e)[:200]
