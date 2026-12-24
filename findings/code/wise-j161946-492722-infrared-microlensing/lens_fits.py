"""Fit the infrared light of 2MASS 16194650-4927222: one lens, one lens with Earth's motion, two source stars; then the tests.
Reads data/joined.csv (NEOWISE and VISTA, one row per visit). About a minute. Magnitudes; times are JD - 2450000."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import json, numpy as np, lensmodel as L
from scipy.optimize import least_squares
tt, A, u2f = L.tt, L.A, L.u2f
def best(f, starts):
    b = None
    for s in starts:
        try: q = least_squares(f, s, x_scale='jac', max_nfev=300)
        except Exception: continue
        if b is None or q.cost < b.cost: b = q
    return b
plain = lambda p: L.res(A(u2f(tt, p))); earth = lambda p: L.res(A(u2f(tt, p, L.SH)))
def two(p):  # one lens passing two source stars, no Earth motion
    f = np.exp(p[5]); return L.res((A(u2f(tt, p[:3]))+f*A(u2f(tt, (p[3], p[1], p[4]))))/(1+f))
s0 = best(plain, [(8175, np.log(k), .12) for k in (60, 110, 200)])
par = [best(earth, [(8173, np.log(125), s*.12, -.05, -.17), (8169, np.log(142), s*.11, .04, -.18)]) for s in (1, -1)]; e0 = min(par, key=lambda q: q.cost)
rng = np.random.default_rng(3); b2 = best(two, [(8175, np.log(rng.uniform(50, 130)), rng.uniform(.05, .15), rng.uniform(7850, 8080), rng.uniform(.1, 1.2), np.log(rng.uniform(.01, .5))) for _ in range(40)])
print(f'{len(tt)} points. chi-square: one lens {2*s0.cost:.1f}, with Earth motion {2*par[0].cost:.1f} (u0>0) and {2*par[1].cost:.1f} (u0<0), two source stars {2*b2.cost:.1f}')
print('two source stars: tE %.0f d, second star %.3f as bright' % (np.exp(b2.x[1]), np.exp(b2.x[5])))
for nm, m in (('Sept 2017', (tt > 7975) & (tt < 7990)), ('VISTA', L.bd == 'K'), ('the bright visit', (tt > 8178) & (tt < 8190)), ('Sept 2018', (tt > 8340) & (tt < 8355)), ('3.4 micron', L.bd == 'w1'), ('4.6 micron', L.bd == 'w2')):
    a = best(lambda p: plain(p)*~m, [s0.x]+[(8175, np.log(z), .12) for z in (80, 140)]); b = best(lambda p: earth(p)*~m, [q.x for q in par]); print(f'  gain from Earth motion without {nm}: {2*(a.cost-b.cost):.1f}')
if __name__ == '__main__':
    mags = L.y.copy(); r = np.random.default_rng(4); p0 = (8174., np.log(118.), .118); mu = A(u2f(tt, p0)); base = np.where(L.bd == 'w1', 9.775, np.where(L.bd == 'w2', 9.715, 0.)); g = []
    for j in range(300):  # fakes: the same lens with no Earth motion, same dates, heavy-tailed noise
        L.y = base-2.5*np.log10(mu)+L.er*r.standard_t(5, len(tt)); a = best(plain, [p0]); b = best(earth, [(*a.x, .02, .02), (a.x[0], a.x[1], -a.x[2], -.02, .02)]); g.append(2*(a.cost-b.cost))
    L.y = mags; print(f'300 fakes: largest gain {max(g):.1f}, median {np.median(g):.1f}; the real star {2*(s0.cost-e0.cost):.1f}'); np.savetxt('data/fake_gains.csv', g, fmt='%.2f')
