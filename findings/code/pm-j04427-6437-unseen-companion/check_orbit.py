#!/usr/bin/env python3
"""Re-check the unseen companion of PM J04427+6437 (Gaia DR4 482014593263080320) from Gaia DR4 numbers alone.

1. Speeds: period search over 60 visits, the same search on shuffled speeds, and on the quiet twin.
2. Positions: fit Gaia's along-scan positions with the period and start time taken from the speeds,
   for the star and for the twin, and try thousands of other periods for comparison.
3. Joint fit of speeds and positions: tilt, and the weight of the companion.
Needs numpy and scipy. Put gaia_speeds.csv and gaia_positions.csv beside this file, or give their folder.
Usage: python3 check_orbit.py [folder]
"""
import csv, os, sys
import numpy as np
from scipy.optimize import least_squares
F = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
def read(name, star):
    R = [r for r in csv.DictReader(open(os.path.join(F, name))) if r['star'] == star]
    return [np.array([float(r[c]) for r in R]) for c in R[0] if c not in ('star', 'gaia_dr4')]
AU = 1.495978707e8; T00 = 2739.
JV, JA = 10.44, .0488          # extra scatter (km/s, mas) that brings chi-squared per degree of freedom to 1
def power(t, v, s, f):
    """chi-squared gain of a sine plus a constant at each frequency"""
    w = 1/s**2; out = []
    for q in f:
        a = 2*np.pi*q*t; M = np.c_[np.ones(len(t)), np.cos(a), np.sin(a)]*np.sqrt(w)[:, None]; y = v*np.sqrt(w)
        c = np.linalg.lstsq(M, y, rcond=None)[0]; out.append(-((y-M@c)**2).sum())
    return np.array(out)+((v-np.average(v, weights=w))**2*w).sum()
t, v, e = read('gaia_speeds.csv', 'fast star'); s = np.hypot(e, JV)
f = np.arange(.05, 2.5, 1/(t.max()-t.min())/5); p = power(t, v, s, f); P = 1/f[p.argmax()]
rng = np.random.default_rng(1); sh = max(power(t, v[k], s[k], f).max() for k in (rng.permutation(len(t)) for _ in range(5)))
print(f"1. speeds: best period {P:.4f} d, chi2 gain {p.max():.0f}; best of 5 shuffles {sh:.0f}")
tb, vb, eb = read('gaia_speeds.csv', 'twin'); print(f"   twin: speed {vb.mean():.2f} km/s, scatter {vb.std():.2f} km/s over {len(tb)} visits")
fit = lambda q: (v-(q[3]-q[2]*np.sin(2*np.pi*(t-q[1])/q[0])))/s
r = min((least_squares(fit, [P, 1900+k*P/8, 110, 13], x_scale=[1e-5, .01, 1, 1]) for k in range(8)), key=lambda r: (r.cost if r.x[2] > 0 else 1e9))
P, T0, K, g = r.x; print(f"   circular orbit: P {P:.5f} d, K {K:.1f} km/s, mean speed {g:.1f} km/s")
def design(star):
    ta, psi, y, sg, pf = read('gaia_positions.csv', star); psi = np.radians(psi); tt = (ta-T00)/365.25; S, C = np.sin(psi), np.cos(psi)
    return ta, S, C, y, np.hypot(sg, JA), pf, np.c_[S, C, tt*S, tt*C, pf]
def chi(star, P=None):
    ta, S, C, y, sg, pf, M = design(star)
    if P: a = 2*np.pi*(ta-T0)/P; M = np.c_[M, np.cos(a)*S, np.cos(a)*C, np.sin(a)*S, np.sin(a)*C]
    c = np.linalg.lstsq(M/sg[:, None], y/sg, rcond=None)[0]; return (((y-M@c)/sg)**2).sum()
for star in ('fast star', 'twin'):
    c0 = chi(star); o = np.array([c0-chi(star, 1/q) for q in np.arange(.05, 3, 3e-4)])
    print(f"2. positions, {star}: chi2 {c0:.0f} without the orbit, {chi(star, P):.0f} with it; typical gain of another period {np.median(o):.0f}")
ta, S, C, y, sg, pf, M0 = design('fast star')
def res(q):
    P, T0, K, g, ci, Om = q[:6]; a = 2*np.pi*(ta-T0)/P; A = K*P*86400/(2*np.pi*AU)/np.sqrt(1-ci*ci)*q[10]
    E = A*(np.sin(a)*np.sin(Om)+np.cos(a)*ci*np.cos(Om)); N = A*(np.sin(a)*np.cos(Om)-np.cos(a)*ci*np.sin(Om))
    return np.r_[(y-M0@q[6:11]-E*S-N*C)/sg, (v-(g-K*np.sin(2*np.pi*(t-T0)/P)))/s]
b = min((least_squares(res, [P, T0, K, g, c, Om, 0, 0, 0, 0, 21.65], x_scale=[1e-5, .01, 1, 1, .1, .1, 1, 1, 1, 1, .1],
         bounds=([0, 0, 0, -99, -.99, -9]+[-1e4]*5, [9, 1e5, 300, 99, .99, 9]+[1e4]*5)) for c in (-.4, .4) for Om in (0, 1.5, 3, 4.5)), key=lambda r: r.cost)
Z = rng.multivariate_normal(b.x, np.linalg.inv(b.jac.T@b.jac), 5000); si = np.sqrt(1-np.clip(Z[:, 4], -.99, .99)**2)
m1 = rng.normal(.515, .03, 5000); fm = 1.0361e-7*Z[:, 2]**3*Z[:, 0]; lo, hi = np.full(5000, .01), np.full(5000, 50.)
for _ in range(50): m = (lo+hi)/2; k = m**3*si**3/(m1+m)**2 < fm; lo = np.where(k, m, lo); hi = np.where(k, hi, m)
q = lambda x: '%.3f (%.3f to %.3f)' % tuple(np.percentile(x, [50, 16, 84]))
print(f"3. joint fit: chi2 {2*b.cost:.0f} for {len(y)+len(t)-11} degrees of freedom; parallax {b.x[10]:.3f} mas")
print("   tilt (degrees)", q(np.degrees(np.arcsin(si)))); print("   companion weight (Suns), if the red dwarf weighs 0.515 +- 0.03 Suns and the companion is dark", q(m))
