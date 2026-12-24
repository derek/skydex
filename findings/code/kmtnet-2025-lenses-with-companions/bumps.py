"""Find light curves that one lens cannot explain.

For each event: fit one point lens to all KMTNet I-band sites together (difference flux; each site has its
own source and blend flux), rescale errors on the scatter, then slide windows of 0.1 to 12 days along what is
left over. Scores are in sigma. The same windows on the quiet part of the light curve give the control score.
"""
import glob, os, re, sys, warnings
import numpy as np, pandas as pd
from scipy.optimize import least_squares
warnings.filterwarnings("ignore")
ROOT = os.environ.get("LENS_DIR", ".") + "/"   # folder that holds lists/ and kmt/

def events(y):
    s = open(f"{ROOT}lists/k{y}", errors="replace").read(); out = []
    for tr in re.findall(r"<tr align=center>(.*?)</tr>", s, re.S):
        c = [re.sub(r"<[^>]*>|&nbsp;", " ", x).strip() for x in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
        if c and c[0].startswith("KMT-"): out.append(c[:16])
    d = pd.DataFrame(out, columns="name field star ef al ra dec t0 te u0 isrc ibase icat ctype ai related".split())
    for k in ("t0", "te", "u0", "isrc", "ibase"): d[k] = pd.to_numeric(d[k], errors="coerce")
    d["t0"] = np.where(d.t0 > 5e4, d.t0 - 5e4 + .5*0, d.t0)
    return d

def load(name, band="I"):
    D = []
    for f in sorted(glob.glob(f"{ROOT}kmt/{name}/*_{band}.pysis")):
        try: a = pd.read_csv(f, sep=r"\s+", comment="#", header=None).values.astype(float)
        except Exception: continue
        if len(a) < 15: continue
        if a[0, 0] < 2e6: a[:, 0] += 2450000
        fw, sky, air = (a[:, 5], a[:, 6], a[:, 7]) if band == "I" else (a[:, 3], a[:, 4], a[:, 5])
        ok = np.isfinite(a).all(1) & (a[:, 2] > 0) & (fw > 0)
        ok &= (fw < np.percentile(fw, 92)) & (sky < np.percentile(sky, 97)) & (a[:, 2] < 6*np.median(a[:, 2]))
        a = a[ok]
        if len(a) >= 15: D.append([os.path.basename(f)[3:-8], a[:, 0]-2450000, (-1 if band == "V" or np.corrcoef(a[:, 1], a[:, 3])[0, 1] > 0 else 1)*a[:, 1]/1e3, a[:, 2]/1e3])
    return D

def A(t, t0, te, u0):
    u2 = u0*u0 + ((t-t0)/te)**2
    return (u2+2)/np.sqrt(u2*(u2+4))

def lin(D, amps):
    """Weighted linear fit of flux = fs*A + fb at each site; returns residual/err list and coefficients."""
    R, C = [], []
    for (l, t, f, e), a in zip(D, amps):
        w = 1/e; M = np.c_[a-1, np.ones(len(t))]*w[:, None]
        c = np.linalg.lstsq(M, f*w, rcond=None)[0]
        if c[0] < 0: c = np.array([0, np.average(f, weights=w*w)])
        R.append(f*w - M@c); C.append(c)
    return R, C

def fit1(D, t0, te, u0, extra=True):
    def fun(p): return np.nan_to_num(np.concatenate(lin(D, [A(t, p[0], np.exp(p[1]), np.exp(p[2])) for _, t, _, _ in D])[0]), nan=1e3)
    best = None
    st = [(t0, te, u0)] + ([(t0, te*1.6, max(u0, .05)*.6), (t0, te*.6, min(u0*1.5+.1, 1.2))] if extra else [])
    for a, b, c in st:
        try: r = least_squares(fun, [a, np.log(max(b, .3)), np.log(min(max(c, .003), 1.8))], loss="soft_l1", f_scale=2.5, x_scale=[max(.02, .1*b), .2, .2],
                 bounds=([a-3*b-5, np.log(.05), np.log(1e-4)], [a+3*b+5, np.log(500), np.log(2.5)]), max_nfev=60)
        except Exception: continue
        if best is None or r.cost < best.cost: best = r
    return best

def rescale(D, R):
    out = []
    for (l, t, f, e), r in zip(D, R):
        k = max(1.4826*np.median(abs(r-np.median(r))), .7)
        out.append([l, t, f, np.hypot(e*k, 0)])
    return out

W = np.geomspace(.1, 12, 13)
def windows(t, r, e, site, lo, hi):
    """Best |sum| over windows, with the number of sites that agree. r, e in units of the source flux."""
    s = (t >= lo) & (t <= hi)
    if s.sum() < 8: return (0, 0, 0, 0, 0, 0)
    t, r, e, site = t[s], np.clip(r[s]/e[s], -12, 12)*e[s], e[s], site[s]; w = 1/e**2
    best = (0, 0, 0, 0, 0, 0); cw, cr = np.r_[0, np.cumsum(w)], np.r_[0, np.cumsum(w*r)]
    for h in W:
        i = np.searchsorted(t, t-h/2); j = np.searchsorted(t, t+h/2, "right")
        S = (cr[j]-cr[i])/np.sqrt(cw[j]-cw[i]); S[j-i < 5] = 0
        for k in np.argsort(-abs(S))[:3]:
            if abs(S[k]) <= abs(best[0]): break
            a, b = i[k], j[k]; z = []
            for q in np.unique(site[a:b]):
                m = site[a:b] == q; z.append((w[a:b]*r[a:b])[m].sum()/np.sqrt(w[a:b][m].sum()))
            z = np.array(z)*np.sign(S[k])
            best = (S[k], t[k], h, b-a, int((z > 3).sum()), np.sort(z)[-2] if len(z) > 1 else 0)
    return best

def one(row):
    name, t0, te, u0 = row
    try:
        D = load(name)
        if not D or not np.isfinite(t0): return dict(name=name, err="no data")
        te = te if np.isfinite(te) and te > 0 else 15; u0 = u0 if np.isfinite(u0) else .5
        b = fit1(D, t0, te, u0); p = b.x
        amp = lambda q: [A(t, q[0], np.exp(q[1]), np.exp(q[2])) for _, t, _, _ in D]
        D = rescale(D, lin(D, amp(p))[0]); b = fit1(D, p[0], np.exp(p[1]), np.exp(p[2]), False); p = b.x
        R, C = lin(D, amp(p)); T0, TE, U0 = p[0], np.exp(p[1]), np.exp(p[2])
        x = [(t, r*e/c[0], e/c[0], np.full(len(t), i)) for i, ((l, t, f, e), r, c) in enumerate(zip(D, R, C)) if c[0] > 0]
        if not x: return dict(name=name, err="no source flux")
        t, r, e, s = (np.concatenate(v) for v in zip(*x)); o = np.argsort(t); t, r, e, s = t[o], r[o], e[o], s[o]
        half = max(min(3*TE, 80), 8); inn = windows(t, r, e, s, T0-half, T0+half)
        m = abs(t-T0) > half; ctl = windows(t[m], r[m], e[m], s[m], -1e9, 1e9)
        signal = sum((((f-np.average(f, weights=1/ee**2))/ee)**2).sum() for _, _, f, ee in D) - sum((q**2).sum() for q in R)
        am = float(A(np.array([inn[1]]), T0, TE, U0)[0])
        return dict(name=name, n=len(t), sites=len({d[0][0] for d in D}), t0=T0, te=TE, u0=U0, signal=signal, chi=sum((q**2).sum() for q in R)/len(t),
                    score=inn[0], tw=inn[1], width=inn[2], npt=inn[3], nsite=inn[4], z2=inn[5], A_there=am, control=ctl[0], tctl=ctl[1], wctl=ctl[2], nctl=ctl[4])
    except Exception as ex: return dict(name=name, err=repr(ex)[:80])
