"""Weigh a gravitational lens: fit brightness (Gaia G, KMTNet) and Gaia DR4 visit-by-visit positions together.

Times are TCB/HJD days since JD 2450000. u = lens-source separation in Einstein radii with the Earth's motion (Gould 2004).
"""
import glob, io, os, re, tarfile, warnings
import numpy as np, pandas as pd
from scipy.optimize import least_squares
warnings.filterwarnings("ignore")
C = os.environ.get("LENS4", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
K = 8.144                                            # mas per solar mass


def sun(jd):
    n = jd - 2451545.0; g = np.radians(357.528 + .9856003*n); L = np.radians(280.46 + .9856474*n)
    lam = L + np.radians(1.915*np.sin(g) + .02*np.sin(2*g)); r = 1.00014 - .01671*np.cos(g) - .00014*np.cos(2*g); e = np.radians(23.4393)
    return np.array([r*np.cos(lam), r*np.sin(lam)*np.cos(e), r*np.sin(lam)*np.sin(e)]).T


def shifts(t, tp, ra, dec):
    a, d = np.radians(ra), np.radians(dec)
    E = np.array([-np.sin(a), np.cos(a), 0]); N = np.array([-np.sin(d)*np.cos(a), -np.sin(d)*np.sin(a), np.cos(d)])
    s = sun(t + 2450000); s0 = sun(np.array([tp + 2450000.]))[0]
    v = (sun(np.array([tp + 2450001.]))[0] - sun(np.array([tp + 2449999.]))[0])/2
    ds = s - s0 - np.outer(t - tp, v); return ds @ N, ds @ E


def arr(s):
    return np.array([{"true": 1., "false": 0., "NaN": np.nan, "": np.nan}.get(x.strip().lower() if x.strip() != "NaN" else "NaN", None)
                     if x.strip().lower() in ("true", "false", "nan", "") else float(x) for x in str(s).strip("()[]").split(",")])


def positions(d):
    """One row per Gaia visit: along-scan position (mas) after CCD cleaning as in Kaczmarek et al. (2026)."""
    out = []
    for r in d.itertuples():
        w, e, fl, t = arr(r.centroid_pos_al), arr(r.centroid_pos_error_al), arr(r.ccd_proc_flags).astype(int), arr(r.obs_time_tcb)
        psi = np.radians(arr(r.scan_pos_angle)); n = len(w); al = arr(r.used_by_agis_al)
        ok = np.isfinite(w) & np.isfinite(e) & (np.arange(n) > 0) & np.isin(fl & 15, (0, 4, 9)) & ((fl & 32) == 0) & ((fl & 1024) == 0)
        o = dict(t=np.nanmean(t)/86400e9 + r.obs_time_bary_corr/86400e9 + 5197.5, psi=np.nanmean(psi), pf=r.parallax_factor_al, n=ok.sum(),
                 bad=int(str(r.multipeak).lower() == "true") + int(str(r.blended).lower() == "true"), nagis=int(np.nansum(al)), transit_id=r.transit_id)
        if ok.sum() >= 3:
            x, s = w[ok], e[ok]; c = np.median(x); k = abs(x - c) < 5*np.hypot(s, 1.4826*np.median(abs(x - c)))
            x, s = x[k], s[k]; W = 1/s**2; o["w"] = (x*W).sum()/W.sum(); o["e"] = 1/np.sqrt(W.sum())
            o["e"] *= max(1, np.sqrt((((x - o["w"])/s)**2).sum()/max(len(x) - 1, 1)))
        out.append(o)
    return pd.DataFrame(out).sort_values("t").reset_index(drop=True)


def load_positions(sid):
    p = f"{C}/pos/{sid}.csv"
    return pd.read_csv(p) if os.path.exists(p) else None


def load_gaia(sid):
    d = pd.read_csv(f"{C}/ep/{sid}.csv"); o = {}
    for b in ("g", "bp", "rp"):
        x = pd.DataFrame(dict(t=d[b + "_obs_time"] + 5197.5, f=d[b + "_flux"], e=d[b + "_flux_error"], tr=d.transit_id)).dropna()
        o[b] = x[(x.f > 0) & (x.e > 0)].sort_values("t").reset_index(drop=True)
    return o


def load_kmt(name, bin_days=1.0):
    """nightly bins for each site and field, I band; worst-seeing tenth dropped"""
    out = []; T = tarfile.open(f"{C}/kmt/{name}.tgz")
    for m in T.getmembers():
        q = re.search(r"KMT([ACS])(\d\d)_I\.pysis", m.name)
        if not q: continue
        a = np.genfromtxt(io.BytesIO(T.extractfile(m).read()), comments="#", invalid_raise=False)
        if a.ndim < 2 or a.shape[1] < 6: continue
        x = pd.DataFrame(a[:, :6], columns=["t", "df", "edf", "mag", "em", "fw"]).dropna()
        if len(x) and x.t.iloc[0] > 2e6: x["t"] -= 2450000
        x = x[(x.mag > 5) & (x.mag < 25) & (x.em > 0) & (x.em < .3)]
        if len(x) < 15: continue
        x = x[x.fw <= np.percentile(x.fw, 90)]
        x["f"] = 10**(-.4*(x.mag - 18)); x["e"] = x.em*x.f/1.0857
        k = np.floor((x.t + .2)/bin_days).astype(int); o = []
        for _, g in x.groupby(k):
            md = g.f.median(); s = 1.4826*(g.f - md).abs().median(); h = g[(g.f - md).abs() < 4*np.maximum(s, g.e)]
            if len(h) == 0: continue
            W = 1/h.e**2; o.append((np.average(h.t, weights=W), h.f.median(), max(1/np.sqrt(W.sum()), 1.25*h.f.std()/np.sqrt(len(h)) if len(h) > 2 else 0, .004*md), len(h)))
        if len(o) > 7: out.append((f"KMT{q[1]}{q[2]}", pd.DataFrame(o, columns=["t", "f", "e", "n"])))
    return out


class Event:
    def __init__(s, ra, dec, tp, phot, ast=None):
        s.ra, s.dec, s.tp = ra, dec, tp
        s.P = [[l, d.t.values, d.f.values, d.e.values.copy()] for l, d in phot]
        s.S = [shifts(p[1], tp, ra, dec) for p in s.P]
        s.A = None
        if ast is not None:
            a = ast; s.A = [a.t.values, a.psi.values, a.pf.values, a.w.values, a.e.values.copy()]; s.SA = shifts(a.t.values, tp, ra, dec)

    def tb(s, q, t, sh):
        t0, lte, u0, pn, pe = q; te = np.exp(lte); n, e = sh
        return (t - t0)/te + pn*n + pe*e, u0 - pn*e + pe*n

    def mag(s, q, t, sh):
        a, b = s.tb(q, t, sh); u2 = a*a + b*b + 1e-9; return (u2 + 2)/np.sqrt(u2*(u2 + 4))

    def phot(s, q, full=False, blend_prior=True):
        R, co = [], []
        for (l, t, f, e), sh in zip(s.P, s.S):
            a = s.mag(q, t, sh) - 1; M = np.c_[a, np.ones(len(a))]/e[:, None]; y = f/e
            c = np.linalg.lstsq(M, y, rcond=None)[0]
            if l == "Gaia G" and blend_prior and (c[0] > c[1] or c[0] < 0):      # source cannot exceed the baseline light
                M1 = M[:, :1] + M[:, 1:]; k = (M1[:, 0]*y).sum()/(M1[:, 0]**2).sum(); c = np.array([k, k])
                if c[0] < 0: c = np.array([0, (M[:, 1]*y).sum()/(M[:, 1]**2).sum()])
            R.append(y - M @ c); co.append(c)
        return (R, co) if full else np.concatenate(R)

    def deflect(s, q, t, psi, sh, fs=1.0):
        """along-scan shift for theta_E = 1 mas; fs < 1: light of an unrelated, unmoving star mixed in at the source"""
        a, b = s.tb(q, t, sh); pn, pe = q[3], q[4]; h = max(np.hypot(pn, pe), 1e-9); c, k = pn/h, pe/h
        pN, pE = a*c + b*k, a*k - b*c; u2 = a*a + b*b
        A = (u2 + 2)/np.sqrt(u2*(u2 + 4) + 1e-12); wt = fs*A/(fs*A + 1 - fs)
        return -(pN*np.cos(psi) + pE*np.sin(psi))/(u2 + 2)*wt

    def ast(s, q, full=False, fs=1.0, harm=False, lens=True, nonneg=True):
        t, psi, pf, w, e = s.A; y = (t - 7936.875)/365.25
        M = [np.sin(psi), np.cos(psi), y*np.sin(psi), y*np.cos(psi), pf]
        if harm: M += [g(k*psi) for k in (2, 3, 4) for g in (np.sin, np.cos)]
        if lens: M.append(s.deflect(q, t, psi, s.SA, fs))
        M = np.array(M).T/e[:, None]; Y = w/e
        c, *_ = np.linalg.lstsq(M, Y, rcond=None)
        if lens and nonneg and c[-1] < 0:
            c = np.r_[np.linalg.lstsq(M[:, :-1], Y, rcond=None)[0], 0]
        r = Y - M @ c
        if not full: return r
        cv = np.linalg.pinv(M.T @ M); return r, c, np.sqrt(np.diag(cv))

    def clean_ast(s, q):
        """clip visits > 4.5 sigma from the five-parameter + lens fit, then scale errors so chi2/dof is 1"""
        for _ in range(4):
            r, c, _e = s.ast(q, full=True); sc = max(1.4826*np.median(abs(r - np.median(r))), .5); k = abs(r) < 4.5*max(sc, 1)
            if k.all(): break
            s.A = [x[k] for x in s.A]; s.SA = tuple(x[k] for x in s.SA)
        r = s.ast(q); s.ascale = max(1, np.sqrt((r**2).sum()/max(len(r) - 6, 1))); s.A[4] = s.A[4]*s.ascale

    def scale_phot(s, q):
        R, _ = s.phot(q, True); s.pscale = {}
        for i, r in enumerate(R):
            g = abs(r) < 5*max(1.4826*np.median(abs(r)), 1); s.P[i][1:] = [x[g] for x in s.P[i][1:]]; s.S[i] = tuple(x[g] for x in s.S[i])
            k = max(np.sqrt((r[g]**2).mean()), 1 if s.P[i][0] == "Gaia G" else .7); s.P[i][3] = s.P[i][3]*k; s.pscale[s.P[i][0]] = k

    def fit(s, starts, joint=True, par=True, fs=1.0, pi_prior=.6, fixed=None):
        best = None
        def ex(p): return np.r_[p, 0, 0] if len(p) == 3 else p
        def fun(p):
            q = ex(p); r = [s.phot(q)]
            if joint and s.A is not None: r.append(s.ast(q, fs=fs))
            r.append([20*max(abs(q[2]) - 3, 0), max(q[1] - np.log(700), 0)*20] + ([q[3]/pi_prior, q[4]/pi_prior] if par else []))
            return np.nan_to_num(np.concatenate(r), nan=1e3, posinf=1e3, neginf=-1e3)
        for x0 in starts:
            x0 = np.asarray(x0, float)[:5 if par else 3]
            try: r = least_squares(fun, x0, x_scale=np.r_[5, .2, .1, [.05, .05] if par else []], max_nfev=150)
            except Exception: continue
            if best is None or r.cost < best.cost: best = r
        if best is None: return None
        best.q = ex(best.x); best.chi2 = 2*best.cost; return best
