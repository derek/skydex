"""Was the variable star itself lensed? If it was, its own rhythm grows by the same factor as its light.

Model for each KMTNet site and field:  F(t) = Fs (A(t) - 1) + Fb + p(phase) * (1 + k (A(t) - 1))
p is a Fourier series at the star's published period. k = 1: the variable is the magnified star.
k = 0: the variable is a bystander in the same blur and its rhythm does not grow.
Times HJD - 2450000. Needs numpy, scipy, pandas. Light curves: .cache/kmt/<event>.tgz (KMTNet pysis.tar.gz).
"""
import io, os, re, tarfile, warnings
import numpy as np, pandas as pd
from scipy.optimize import least_squares
warnings.filterwarnings("ignore")
D0 = os.environ.get("KMTDIR", ".cache/kmt")


def raw(n, band="I"):
    out = {}
    with tarfile.open(f"{D0}/{n}.tgz") as T:
        for x in T.getmembers():
            q = re.search(r"KMT([ACS])(\d\d)_" + band + r"\.pysis", x.name)
            if not q: continue
            a = np.genfromtxt(io.BytesIO(T.extractfile(x).read()), comments="#", invalid_raise=False)
            if a.ndim < 2 or a.shape[1] < 6: continue
            d = pd.DataFrame(a[:, :6], columns=["t", "df", "edf", "mag", "em", "fw"]).dropna()
            if len(d) < 15: continue
            if d.t.iloc[0] > 2e6: d["t"] -= 2450000
            out[q[1] + q[2]] = d
    return out


def prep(n, cut=90, band="I"):
    out = {}
    for k, d in raw(n, band).items():
        d = d[(d.mag > 5) & (d.mag < 25) & (d.em > 0) & (d.em < .4) & (d.fw > 0)]
        if len(d) < 30: continue
        d = d[d.fw <= np.percentile(d.fw, cut)]
        f = 10**(-.4*(d.mag - 18)); e = d.em*f/1.0857
        out[k] = dict(t=d.t.values, f=f.values, e=np.maximum(e.values, 2e-3*f.values))
    return out


def Amag(t, t0, te, u0):
    u2 = ((t - t0)/te)**2 + u0**2; return (u2 + 2)/np.sqrt(u2*(u2 + 4) + 1e-12)


def lin(D, p, per, nh, k, full=False):
    R, CO = [], {}
    for s, d in D.items():
        A = Amag(d["t"], *p); M = [A - 1, np.ones(len(A))]
        if nh:
            w = 2*np.pi*d["t"]/per; g = 1 + k*(A - 1); M += [h(j*w)*g for j in range(1, nh + 1) for h in (np.sin, np.cos)]
        M = np.array(M).T/d["e"][:, None]; y = d["f"]/d["e"]
        try: c = np.linalg.solve(M.T @ M + 1e-10*np.diag((M**2).sum(0) + 1e-30), M.T @ y)
        except np.linalg.LinAlgError: c = np.linalg.lstsq(M, y, rcond=None)[0]
        R.append(y - M @ c); CO[s] = c
    return (R, CO) if full else np.concatenate(R)


def go(D, p, per, nh, k, nfev=25):
    lo, hi = [p[0] - 60, -1.5, 0], [p[0] + 60, 6.5, 3]
    x0 = [p[0], np.clip(np.log(p[1]), -1.4, 6.4), np.clip(p[2], 1e-3, 2.9)]
    r = least_squares(lambda q: lin(D, (q[0], np.exp(q[1]), q[2]), per, nh, k), x0, x_scale=[1, .2, .1], bounds=(lo, hi), max_nfev=nfev)
    return 2*r.cost, (r.x[0], np.exp(r.x[1]), r.x[2])


KS = [0, .25, .5, .75, 1, 1.25, 1.5, 2]


def test(n, t, te, u0, per, nh=4, retD=False):
    D = prep(n)
    if not D: return dict(name=n, note="no data")
    b = min((go(D, (t, max(te*m, .7), u), per, 0, 0) for m in (1, .5) for u in (max(u0, .02), .4)), key=lambda x: x[0])
    p = b[1]
    for it in range(3):
        _, p = go(D, p, per, nh, 1. if it else .5, 12)
        R, _ = lin(D, p, per, nh, 1. if it else .5, True)
        for s, r in zip(list(D), R):
            sc = 1.4826*np.median(abs(r)); g = abs(r) < 5*sc; d = D[s]
            for q in d: d[q] = d[q][g]
            d["e"] = d["e"]*max(np.sqrt((r[g]**2).mean()), 1e-3)
    o = dict(name=n, N=sum(len(d["t"]) for d in D.values()), sites=len(D))
    cn, _ = go(D, p, per, 0, 0); F = [go(D, p, per, nh, k, 15) for k in KS]; ch = np.array([f[0] for f in F]); i = int(np.argmin(ch)); q = F[4][1]
    o.update(t0=q[0], te=q[1], u0=q[2], Amax=float(Amag(q[0], *q)), per_gain=cn - ch.min(), k0_minus_k1=ch[0] - ch[4], kbest=KS[i], k1_minus_best=ch[4] - ch[i], n_in=sum(int((abs(d["t"] - q[0]) < q[1]*max(q[2], .3)).sum()) for d in D.values()))
    return (o, D, q) if retD else o


def tt(a):
    try: return test(*a)
    except Exception as e: return dict(name=a[0], note=repr(e)[:90])


# ---------- finer fit: Earth's motion, k free, controls ----------
def _sun(jd):
    n = jd - 2451545.0; g = np.radians(357.528 + .9856003*n); L = np.radians(280.46 + .9856474*n)
    lam = L + np.radians(1.915*np.sin(g) + .02*np.sin(2*g)); r = 1.00014 - .01671*np.cos(g) - .00014*np.cos(2*g); e = np.radians(23.4393)
    return np.array([r*np.cos(lam), r*np.sin(lam)*np.cos(e), r*np.sin(lam)*np.sin(e)]).T


def shifts(t, tp, ra, dec):
    a, d = np.radians(ra), np.radians(dec)
    E = np.array([-np.sin(a), np.cos(a), 0]); N = np.array([-np.sin(d)*np.cos(a), -np.sin(d)*np.sin(a), np.cos(d)])
    s = _sun(t + 2450000); s0 = _sun(np.array([tp + 2450000.]))[0]
    v = (_sun(np.array([tp + 2450001.]))[0] - _sun(np.array([tp + 2449999.]))[0])/2
    ds = s - s0 - np.outer(t - tp, v); return ds @ N, ds @ E


def AP(d, q):
    """q = t0, ln tE, u0, piEN, piEE"""
    te = np.exp(q[1]); n, e = d["sh"]; a = (d["t"] - q[0])/te + q[3]*n + q[4]*e; b = q[2] - q[3]*e + q[4]*n; u2 = a*a + b*b
    return (u2 + 2)/np.sqrt(u2*(u2 + 4) + 1e-12)


def lin2(D, q, per, nh, k, full=False, tref=0.):
    R, CO = [], {}
    for s, d in D.items():
        A = AP(d, q); M = [A - 1, np.ones(len(A))]; g = 1 + k*(A - 1); w = 2*np.pi*(d["t"] - tref)/per
        M += [h(j*w)*g for j in range(1, nh + 1) for h in (np.sin, np.cos)]
        M = np.array(M).T/d["e"][:, None]; y = d["f"]/d["e"]
        c = np.linalg.solve(M.T @ M + 1e-10*np.diag((M**2).sum(0) + 1e-30), M.T @ y); R.append(y - M @ c); CO[s] = c
    return (R, CO) if full else np.concatenate(R)


def go2(D, q, per, nh, k=None, par=True, nfev=30):
    """k None: k is fitted too. Returns chi2, q(5), k, sigma_k"""
    x0 = [q[0], q[1], q[2]] + ([q[3], q[4]] if par else []) + ([1.] if k is None else [])
    def un(x):
        return np.r_[x[:3], x[3:5] if par else [0, 0]], (x[-1] if k is None else k)
    def fun(x):
        Q, kk = un(x); return np.r_[lin2(D, Q, per, nh, kk), [Q[3]/.6, Q[4]/.6, 20*max(abs(Q[2]) - 3, 0), 20*max(Q[1] - 6.5, 0), 20*max(-1.5 - Q[1], 0)]]
    xs = [1, .2, .1] + ([.1, .1] if par else []) + ([.3] if k is None else [])
    r = least_squares(fun, x0, x_scale=xs, max_nfev=nfev); Q, kk = un(r.x); sk = np.nan
    if k is None: sk = np.sqrt(np.linalg.pinv(r.jac.T @ r.jac)[-1, -1])
    return 2*r.cost, Q, kk, sk


def refine(n, ra, dec, t, te, u0, per, nh=None, par=True, drop=None, ncontrol=0, seed=1):
    D = prep(n, 95); N = sum(len(d["t"]) for d in D.values()); nh = nh or (8 if N > 2500 else 5)
    if drop: D = {k: v for k, v in D.items() if k[0] not in drop}
    b = min((go(D, (t, max(te*m, .7), u), per, nh, k, 12) for m in (1, .5) for u in (max(u0, .02), .4) for k in (0, 1)), key=lambda x: x[0])[1]
    for d in D.values(): d["sh"] = shifts(d["t"], b[0], ra, dec)
    q = np.array([b[0], np.log(b[1]), b[2], 0, 0]); k = .5
    for it in range(4):
        _, q, k, _ = go2(D, q, per, nh, None, par and it > 0, 12)
        R, _ = lin2(D, q, per, nh, k, True)
        for s, r in zip(list(D), R):
            sc = 1.4826*np.median(abs(r)); g = abs(r) < 5*sc; d = D[s]; d["e"] = d["e"]*max(np.sqrt((r[g]**2).mean()), 1e-3)
            for z in ("t", "f", "e"): d[z] = d[z][g]
            d["sh"] = tuple(z[g] for z in d["sh"])
    c, q, k, sk = go2(D, q, per, nh, None, par); c0, q0, *_ = go2(D, q, per, nh, 0., par); c1, q1, *_ = go2(D, q, per, nh, 1., par)
    R, CO = lin2(D, q1, per, nh, 1., True); s0 = max(D, key=lambda s: len(D[s]["t"])); co = CO[s0]
    ph = np.linspace(0, 1, 400); p = sum(co[2 + 2*(j - 1)]*np.sin(2*np.pi*j*ph) + co[3 + 2*(j - 1)]*np.cos(2*np.pi*j*ph) for j in range(1, nh + 1))
    r = np.concatenate(R); A = np.concatenate([AP(d, q1) for d in D.values()]); hot = A > 1 + .3*(A.max() - 1)
    o = dict(name=n, N=len(r), nh=nh, t0=q1[0], te=np.exp(q1[1]), u0=abs(q1[2]), piN=q1[3], piE=q1[4], Amax_seen=A.max(), n_hot=int(hot.sum()), k=k, sk=sk, d01=c0 - c1, d1best=c1 - c,
             chi_hot=(r[hot]**2).mean(), fs=co[0]/co[1], Is=18 - 2.5*np.log10(max(co[0], 1e-9)), Ibase=18 - 2.5*np.log10(max(co[1], 1e-9)), amp_src=np.ptp(p)/co[0], amp_blend=np.ptp(p)/co[1])
    if ncontrol:
        rng = np.random.default_rng(seed); L = []
        for i in range(ncontrol):
            pp = per*np.exp(rng.uniform(-.25, .25))
            L.append(float((lin2(D, q1, pp, nh, 0.)**2).sum() - (lin2(D, q1, pp, nh, 1.)**2).sum()))
        o.update(ctrl_max=max(L), ctrl_med=float(np.median(L)), own=float((lin2(D, q1, per, nh, 0.)**2).sum() - (lin2(D, q1, per, nh, 1.)**2).sum()))
    return o, D, q1


def rr(a):
    try: return refine(*a[0], **a[1])[0]
    except Exception as e: return dict(name=a[0][0], note=repr(e)[:90])
