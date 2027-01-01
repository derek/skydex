#!/usr/bin/env python3
"""Re-check HD 197818 and its dim partner from Gaia DR4 numbers alone.

1. Pair test: parallax gap, sky-motion gap in km/s (perspective removed), escape speed, separation, orbit time.
2. Orbit test: refit the 3.2-year wobble from the per-visit positions in gaia_visits.csv,
   with and without an orbit, and again without the visits where a background star is close along the scan.
Needs numpy and scipy only. Usage: python3 check_pair_and_orbit.py [gaia_visits.csv]
"""
import csv, sys, os
import numpy as np
from scipy.optimize import minimize
K = 4.74047
# Gaia DR4 gaia_source, epoch J2017.5: ra, dec, parallax, error, pmra, pmdec, radial velocity
S = dict(ra=311.642452, de=-17.163185, p=27.1665, ep=.0129, mr=-65.565, md=-59.186, rv=43.28)
D = dict(ra=311.643488, de=-17.144973, p=27.3186, ep=.1629, mr=-65.323, md=-60.432)
def basis(ra, de):
    r, d = np.radians([ra, de])
    return (np.array([np.cos(d)*np.cos(r), np.cos(d)*np.sin(r), np.sin(d)]), np.array([-np.sin(r), np.cos(r), 0]),
            np.array([-np.sin(d)*np.cos(r), -np.sin(d)*np.sin(r), np.cos(d)]))
u, e, n = basis(S['ra'], S['de']); u2, e2, n2 = basis(D['ra'], D['de'])
sep = np.degrees(2*np.arcsin(np.linalg.norm(u-u2)/2))*3600; au = sep*1000/S['p']; k = K/S['p']
V = k*S['mr']*e + k*S['md']*n + S['rv']*u
dv = np.hypot(V@e2 - k*D['mr'], V@n2 - k*D['md']); m = 1.05+.087+.042
print(f"separation {sep:.2f} arcsec = {au:.0f} AU; parallax gap {abs(S['p']-D['p'])/np.hypot(S['ep'],D['ep']):.1f} sigma")
print(f"speed gap {dv:.2f} km/s, escape speed {np.sqrt(2*887.13*m/au):.2f} km/s; orbit time about {np.sqrt(au**3/m):,.0f} years")
f = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gaia_visits.csv')
R = [{a: float(b) for a, b in r.items()} for r in csv.DictReader(open(f))]
g = lambda c: np.array([r[c] for r in R])
t, psi, y, s, pf, nb = g('jyear')-2017.5, np.radians(g('scan_angle_deg')), g('along_scan_mas'), g('err_mas'), g('parallax_factor'), g('neighbour_along_scan_arcsec')
def model(w, P=None, ec=0, T0=0):
    sn, cs, tt = np.sin(psi[w]), np.cos(psi[w]), t[w]; M = [sn, cs, tt*sn, tt*cs, pf[w]]
    if P:
        a = 2*np.pi*((tt-T0)/P % 1); E = a+ec*np.sin(a)
        for _ in range(40): E = E-(E-ec*np.sin(E)-a)/(1-ec*np.cos(E))
        X, Y = np.cos(E)-ec, np.sqrt(1-ec*ec)*np.sin(E); M += [X*cs, X*sn, Y*cs, Y*sn]
    return np.array(M).T
def solve(w, *q):
    A = model(w, *q)/s[w][:, None]; c = np.linalg.lstsq(A, y[w]/s[w], rcond=None)[0]; return ((y[w]/s[w]-A@c)**2).sum(), c
for name, w in (('all visits', np.ones(len(t), bool)), ('background star out of the way', abs(nb) >= 1)):
    c0, _ = solve(w); best = min((solve(w, P, ec, h*P)[0], P, ec, h*P) for P in np.linspace(2.5, 4.2, 12) for ec in (.05, .3, .6) for h in np.arange(0, 1, .14))
    o = minimize(lambda q: solve(w, q[0], min(max(q[1], 0), .95), q[2])[0] + 1e4*max(0, -q[1], q[1]-.95), best[1:], method='Nelder-Mead', options=dict(maxiter=3000, xatol=1e-5, fatol=1e-4))
    c1, c = solve(w, *o.x); A, B, F, G = c[5:]; U = (A*A+B*B+F*F+G*G)/2; Q = A*G-B*F; a = np.sqrt(U+np.sqrt(U*U-Q*Q))
    print(f"{name}: {w.sum()} visits, chi2 without orbit {c0:.0f}, with orbit {c1:.0f}; period {o.x[0]*365.25:.0f} d, stretch {o.x[1]:.2f}, wobble {a:.2f} mas, parallax {c[4]:.2f} mas")
# weight of the unseen object if it gives off no light, and the visible one weighs m1
from scipy.optimize import brentq
for m1 in (.078, .0874):
    m2 = brentq(lambda x: x/(m1+x)*((m1+x)*3.2018**2)**(1/3) - 9.62/27.1665, .001, 1); print(f"visible object {m1} Sun: dark object {m2:.3f} Sun = {m2*1047.57:.0f} Jupiters")
