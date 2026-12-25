"""False-alarm tests and mass ranges for the heaviest lens candidates."""
import json, os, sys, numpy as np, emcee
from weigh import C, K, shifts
import run, extra


def base(ev, harm=False):
    t, psi, pf, w, e = ev.A; y = (t - 7936.875)/365.25
    M = [np.sin(psi), np.cos(psi), y*np.sin(psi), y*np.cos(psi), pf]
    if harm: M += [g(k*psi) for k in (2, 3, 4, 5) for g in (np.sin, np.cos)]
    return np.array(M).T/e[:, None], w/e


def rss(M, Y):
    c = np.linalg.lstsq(M, Y, rcond=None)[0]; r = Y - M @ c; return (r**2).sum(), c


def blend_cols(ev, q):
    """light-centre shift from an unmoving neighbour blended with the star: follows 1/A, direction free (2 numbers)"""
    t, psi, pf, w, e = ev.A; b = 1/ev.mag(q, t, ev.SA) - 1
    return np.array([b*np.sin(psi), b*np.cos(psi)]).T/e[:, None]


def tests(ev, q, nnull=300, seed=1):
    t, psi, pf, w, e = ev.A; o = {}; rng = np.random.default_rng(seed)
    M, Y = base(ev); r0, _ = rss(M, Y); d = (ev.deflect(q, t, psi, ev.SA)/e)[:, None]
    rl, cl = rss(np.c_[M, d], Y); V = blend_cols(ev, q); rv, _ = rss(np.c_[M, V], Y); rlv, clv = rss(np.c_[M, V, d], Y)
    Mh, _ = base(ev, True); rh0, _ = rss(Mh, Y); rh, ch = rss(np.c_[Mh, d], Y)
    o.update(c0=r0, gain=r0 - rl, thE=cl[-1], gain_blend=r0 - rv, gain_after_blend=rv - rlv, thE_with_blend=clv[-1], gain_harm=rh0 - rh, thE_harm=ch[-1], nh=len(Y) - Mh.shape[1])
    # leave one group of visits out (groups split by gaps over 15 days)
    g = np.r_[0, np.cumsum(np.diff(t) > 15)]; L = []
    for k in np.unique(g):
        s = g != k
        a, _ = rss(M[s], Y[s]); b, c = rss(np.c_[M, d][s], Y[s]); L.append((a - b, c[-1], t[~s].mean()))
    j = int(np.argmin([x[0] for x in L])); o.update(ngroup=len(L), min_gain=L[j][0], min_thE=L[j][1], min_t=L[j][2])
    # luck: same event placed at random dates (at least 1.5 te away) and visit residuals shuffled, best of 24 directions
    te = np.exp(q[1]); ang = np.arange(0, 2*np.pi, np.pi/12); h = np.hypot(q[3], q[4]); Q, _ = np.linalg.qr(M)
    def best(t0, Yr):
        sh = shifts(t, t0, ev.ra, ev.dec); m = 0; Yp = Yr - Q @ (Q.T @ Yr)
        for a in ang:
            x = ev.deflect([t0, q[1], q[2], h*np.cos(a), h*np.sin(a)], t, psi, sh)/e; x = x - Q @ (Q.T @ x); p = (x @ Yp)
            if p > 0: m = max(m, p*p/(x @ x))
        return m
    o["gain_free"] = best(q[0], Y); res = Y - M @ np.linalg.lstsq(M, Y, rcond=None)[0]; resl = Y - np.c_[M, d] @ cl
    n1 = []
    while len(n1) < nnull//3:
        t0 = rng.uniform(t.min(), t.max())
        if abs(t0 - q[0]) > min(1.5*te, 300): n1.append(best(t0, M @ np.zeros(5) + resl))
    n2 = [best(q[0], rng.permutation(res)) for _ in range(nnull)]
    o.update(p_date=(1 + sum(x >= o["gain"] for x in n1))/(1 + len(n1)), p_shuffle=(1 + sum(x >= o["gain"] for x in n2))/(1 + len(n2)), null95=float(np.percentile(n2, 95)), null_max=max(n2))
    o["in_event"] = int((abs(t - q[0]) < 1.5*te).sum())
    return o


def sample(ev, starts, nw=40, ns=1500, prior=.6, seed=1):
    """samples of t0, ln te, u0, piN, piE with theta_E solved exactly (flat prior, >= 0)"""
    M, Y = base(ev); Q, _ = np.linalg.qr(M); t, psi, pf, w, e = ev.A; Yp = Y - Q @ (Q.T @ Y); from math import erf, log, sqrt, pi
    def lin(q):
        x = ev.deflect(q, t, psi, ev.SA)/e; x = x - Q @ (Q.T @ x); s = x @ x; return (x @ Yp)/s, 1/np.sqrt(s)
    def lp(q):
        if abs(q[2]) > 3 or not 1 < q[1] < 6.6 or abs(q[3]) > 4 or abs(q[4]) > 4: return -np.inf
        m, s = lin(q); z = m/s
        l = -.5*(ev.phot(q)**2).sum() + .5*z*z + log(s) + log(max(.5*(1 + erf(z/sqrt(2))), 1e-300)) - .5*(q[3]**2 + q[4]**2)/prior**2
        return l if np.isfinite(l) else -np.inf
    rng = np.random.default_rng(seed); np.random.seed(seed); p0 = []
    for i in range(nw):
        s = np.array(starts[i % len(starts)]); p0.append(s + rng.normal(size=5)*[.3, .02, .02, .02, .02])
    S = emcee.EnsembleSampler(nw, 5, lp, moves=[(emcee.moves.DEMove(), .7), (emcee.moves.StretchMove(), .3)]); S.run_mcmc(p0, ns)
    X = S.get_chain(discard=ns//2, thin=8, flat=True); L = S.get_log_prob(discard=ns//2, thin=8, flat=True); th = []
    from scipy.stats import truncnorm
    for q in X:
        m, s = lin(q); th.append(truncnorm.rvs(-m/s, np.inf, loc=m, scale=s, random_state=rng))
    return X, np.array(th), L


def vet(sid, ns=1500, prior=.6, kmt=True):
    o, ev, fj, fp = run.weigh_event(sid, kmt=kmt, extra=extra.both(sid) if kmt else (), verbose=True); q = fj.q
    o.update(tests(ev, q)); st = [q, np.r_[q[:2], -q[2], q[3:]], fp.q]
    X, th, L = sample(ev, st, ns=ns, prior=prior); h = np.hypot(X[:, 3], X[:, 4]); m = th/K/h
    for k, v in dict(te=np.exp(X[:, 1]), u0=abs(X[:, 2]), piE=h, thE=th, M=m).items(): o.update({f"{k}_{a}": float(np.percentile(v, b)) for a, b in (("p2", 2.5), ("lo", 16), ("med", 50), ("hi", 84), ("p97", 97.5))})
    o["p_over_0.5"] = float((m > .5).mean()); o["p_over_1.4"] = float((m > 1.4).mean()); o["p_over_3"] = float((m > 3).mean())
    tag = sid + ("" if kmt else "_gaia"); np.savez_compressed(f"{C}/vet/{tag}.npz", X=X, th=th, L=L)
    o = {k: (float(v) if isinstance(v, (float, int, np.floating, np.integer)) else v) for k, v in o.items()}
    json.dump(o, open(f"{C}/vet/{tag}.json", "w")); return o
