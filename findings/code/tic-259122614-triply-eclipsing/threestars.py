"""Three-star geometry of TIC 259122614: a 1.185-day pair (A, B) and a third star (C) on a 326-day orbit.
Units: Suns (mass, radius), days (BTJD = BJD - 2457000). z points away from us."""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__)) + "/"
PI, TI = 1.18526412, 1638.73989          # inner period and a time when A is farthest from us (from the TESS pattern)
TIDE = .0131                             # measured half-size of the twice-per-orbit pattern in TESS light
GM = 2.959122e-4 * 215.032**3; KMS = 695700 / 86400.
N = ["mA", "mB", "mC", "cos_i_in", "node", "e", "w", "P", "T1", "cos_i_out", "RA", "RB", "RC", "LC", "LB", "extra", "dT", "gamma", "mix"]
lo = np.array([1.2, .2, .6, -.98, 0, .05, 1.0, 322, 1641.2, -.02, 1.5, .2, .5, .005, 0, 0, -.01, -30, 0])
hi = np.array([3.5, 3, 3, .98, 2 * np.pi, .55, 2.5, 331, 1643.2, .02, 4.5, 3.5, 3.5, .5, .45, .25, .01, 0, 1])
s12, s99, sp = [pd.read_csv(H + n) for n in ("tess_s12.csv", "tess_s99.csv", "gaia_speeds.csv")]
t12, f12, e12 = s12.values.T; t99, f99, e99 = s99.values.T; tv, y, ev = sp.values.T
qt = pd.read_csv(H + "quiet_light.csv"); qt = qt[qt.source.isin(["gaia", "s65"]) | ((qt.source == "s100") & (qt.btjd < 4078))]      # light with no eclipse in it
tq, fq, eq = qt.btjd.values, qt.light.values, qt.error.values
FAST = os.environ.get("FAST") == "1"; NS = 3 if FAST else 7; nr, na = (7, 14) if FAST else (14, 28)
if FAST: e12, e99 = e12 * 0 + .006, e99 * 0 + .006                       # coarse, forgiving first search
T12s = (t12[:, None] + (np.arange(NS) - (NS - 1) / 2) / NS * 30 / 1440).ravel()      # 30-minute exposures
rg = (np.arange(nr) + .5) / nr; ag = (np.arange(na) + .5) / na * 2 * np.pi
gx, gy, gw = (rg[:, None] * np.cos(ag)).ravel(), (rg[:, None] * np.sin(ag)).ravel(), np.repeat(rg, na); gw = gw / gw.sum(); mug = np.sqrt(1 - gx**2 - gy**2)
def ld(mu, u): return (1 - u * (1 - mu)) / (1 - u / 3)
def kep(M, e):
    M = (M + np.pi) % (2 * np.pi) - np.pi; E = M + e * np.sin(M)
    for _ in range(12): E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return E
def nu(M, e): E = kep(M, e); return 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))
def blocked(dx, dy, Rb, Rf, u):
    """Share of the back disc's light hidden by the front disc (dx, dy: front minus back)."""
    d = np.hypot(dx, dy); out = np.zeros(len(d)); q = d < Rb + Rf
    if not q.any(): return out
    if Rf < Rb:
        r2 = ((dx[q][:, None] + Rf * gx)**2 + (dy[q][:, None] + Rf * gy)**2) / Rb**2
        soft = np.clip((1 - np.sqrt(r2)) * Rb / (Rf * .05) + .5, 0, 1)
        out[q] = (soft * ld(np.sqrt(np.maximum(1 - r2, 0)), u)) @ gw * (Rf / Rb)**2
    else:
        w = gw * ld(mug, u); w = w / w.sum(); r = np.hypot(Rb * gx - dx[q][:, None], Rb * gy - dy[q][:, None])
        out[q] = np.clip((Rf - r) / (Rb * .05) + .5, 0, 1) @ w
    return out
def mean_at_front(e, w3):          # mean anomaly when C is straight in front of the pair
    n = -np.pi / 2 - w3; E = 2 * np.arctan2(np.sqrt(1 - e) * np.sin(n / 2), np.sqrt(1 + e) * np.cos(n / 2)); return E - e * np.sin(E)
def geom(q, t):
    mA, mB, mC, ci1, dO, e, w, P, T1, ci2 = q[:10]; m = mA + mB
    a1 = (GM * m * (PI / 2 / np.pi)**2)**(1 / 3); a2 = (GM * (m + mC) * (P / 2 / np.pi)**2)**(1 / 3); w3 = w + np.pi
    n = nu(mean_at_front(e, w3) + 2 * np.pi * (t - T1) / P, e); r = a2 * (1 - e * e) / (1 + e * np.cos(n)); th = n + w3
    X, Y, Z = r * np.cos(th), r * np.sin(th) * ci2, r * np.sin(th)
    late = -Z * mC / (m + mC) * 695700 / 299792.458 / 86400                 # light has farther to go when the pair is behind
    f = 2 * np.pi * (t - late - TI - q[16]) / PI + np.pi / 2; x, yy = np.cos(f) * a1, np.sin(f) * ci1 * a1; c, s = np.cos(dO), np.sin(dO)
    x, yy = c * x - s * yy, s * x + c * yy; return X, Y, Z, x * mB / m, yy * mB / m, -x * mA / m, -yy * mA / m
def light(q, t):
    X, Y, Z, xA, yA, xB, yB = geom(q, t); RA, RB, RC, LC, LB, ex = q[10:16]; f = np.ones(len(t)); k = Z < 0
    if k.any(): f[k] -= (1 - LC - LB) * blocked(X[k] - xA[k], Y[k] - yA[k], RA, RC, .4) + LB * blocked(X[k] - xB[k], Y[k] - yB[k], RB, RC, .5)
    k = ~k
    if k.any(): f[k] -= LC * np.minimum(1, blocked(xA[k] - X[k], yA[k] - Y[k], RC, RA, .45) + blocked(xB[k] - X[k], yB[k] - Y[k], RC, RB, .45))
    return ex + (1 - ex) * f
def derived(q):
    mA, mB, mC, ci1, dO, e, w, P, T1, ci2 = q[:10]; m = mA + mB; a1 = (GM * m * (PI / 2 / np.pi)**2)**(1 / 3); a2 = (GM * (m + mC) * (P / 2 / np.pi)**2)**(1 / 3)
    K1 = 2 * np.pi * a1 * mB / m / PI * np.sqrt(1 - ci1**2) * KMS; K2 = 2 * np.pi * a2 * mC / (m + mC) / P / np.sqrt(1 - e * e) * np.sqrt(1 - ci2**2) * KMS
    return K1, K2, a2 / 215.032 * (mC / (m + mC) - q[13]), a1, a2         # swing in, swing out (km/s), wobble of the light (au)
def seen_swing(q):
    """Inner swing that a blended line shows: star B's light moves the other way and pulls the line back by a share 'mix'."""
    K1 = derived(q)[0]; return K1 - q[18] * q[14] / (1 - q[13]) * K1 * (1 + q[0] / q[1])
def speed(q, t):
    K1, K2 = seen_swing(q), derived(q)[1]; e, w, P, T1 = q[5:9]; n = nu(mean_at_front(e, w + np.pi) + 2 * np.pi * (t - T1) / P, e)
    return q[17] - K1 * np.sin(2 * np.pi * (t - TI) / PI) + K2 * (np.cos(n + w) + e * np.cos(w))
def tide(q):
    """Half-size of the twice-per-orbit brightening from the tidal stretch of A and B (Morris 1985), as a share of all light."""
    mA, mB, ci = q[0], q[1], q[3]; a1 = derived(q)[3]; k = 1.42 * (1 - ci * ci) / a1**3
    return (1 - q[15]) * k * ((1 - q[13] - q[14]) * mB / mA * q[10]**3 + q[14] * mA / mB * q[11]**3)
def parts(q, gaia=True):
    K1, K2, ap, a1, a2 = derived(q)
    if q[13] + q[14] > .95: return (np.array([1e4]),) * 4
    r1 = (light(q, T12s).reshape(-1, NS).mean(1) - f12) / e12; r2 = (light(q, t99) - f99) / e99; r3 = (speed(q, tv) - y) / np.hypot(ev, 8)
    LA = 1 - q[13] - q[14]; r4 = [(q[0] - 2.1) / .4, (q[15] - .07) / .04, q[16] / .003, (q[10] - 2.8) / .5, (tide(q) - TIDE) / .0015,
          np.log10(max(q[13], 1e-4) / LA / (q[2] / q[0])**4) / .25, np.log10(max(q[14], 1e-4) / LA / (q[1] / q[0])**4) / .25,
          max(0, q[10] + q[11] - a1 * abs(q[3])) / .1, max(0, q[14] - LA) / .02]          # no eclipses inside the pair; A is the brighter
    if gaia: r4 += [(seen_swing(q) - 38) / 4, (K2 - 17.3) / 1.5, (ap - .2716) / .012, (q[5] - .29) / .05, (np.degrees(q[6]) - 100.5) / 9, (q[7] - 326.5) / .8, q[9] / .025]
    return r1, r2, r3, np.array(r4)
def chi(q):
    r1, r2, r3, r4 = parts(q)
    if len(r1) == 1: return 1e8
    q0 = (((light(q, tq) - fq) / eq)**2 - ((1 - fq) / eq)**2).sum()          # cost of any eclipse forecast where none was seen
    return q0 + (r1**2).sum() + (r2**2).sum() + (r3**2 / (1 + r3**2 / 25)).sum() + (r4**2).sum()
def de(a):
    import time
    seed, T, X0 = a; r = np.random.default_rng(seed); n = len(lo); NP = 90
    X = lo + (hi - lo) * r.random((NP, n))
    if X0 is not None: X = np.clip(X0 + .03 * (hi - lo) * r.normal(size=(NP, n)), lo, hi)
    F = np.array([chi(x) for x in X]); t0 = time.time(); it = 0
    while time.time() - t0 < T:
        it += 1; b = X[np.argsort(F)[:12]].copy()
        for i in range(NP):
            j, k, l = r.integers(0, NP, 3); fw = r.uniform(.3, .95)
            v = X[i] + fw * (b[r.integers(12)] - X[i]) * (r.random() < .6) + fw * (X[j] - X[k]) if r.random() < .75 else X[l] + fw * (X[j] - X[k])
            u = np.where(r.random(n) < r.choice([.3, .6, .95]), v, X[i]); u[4] %= 2 * np.pi; bad = (u < lo) | (u > hi); u[bad] = X[i][bad]
            f = chi(u)
            if f < F[i]: X[i], F[i] = u, f
    i = F.argmin(); return F[i], X[i], it
def chain(a):
    """Differential-evolution Markov chain from a starting cloud."""
    seed, X, T = a; import time
    r = np.random.default_rng(seed); X = X.copy(); n = X.shape[1]; L = np.array([chi(x) for x in X]); out = []; t0 = time.time(); acc = tot = 0
    while time.time() - t0 < T:
        for i in range(len(X)):
            j, k = r.integers(0, len(X), 2); m = r.random(n) < r.choice([.3, .7, 1]); g = 1. if r.random() < .1 else 2.38 / np.sqrt(2 * max(m.sum(), 1)) * r.uniform(.4, 1)
            u = X[i] + m * (g * (X[j] - X[k]) + 1e-5 * (hi - lo) * r.normal(size=n)); u[4] %= 2 * np.pi; tot += 1
            if ((u < lo) | (u > hi)).any(): continue
            f = chi(u)
            if np.log(r.random()) < (L[i] - f) / 2: X[i], L[i] = u, f; acc += 1
        out.append(np.c_[X, L])
    return np.array(out), acc / tot
