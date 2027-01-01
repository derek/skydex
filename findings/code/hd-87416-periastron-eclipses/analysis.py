"""HD 87416 (TIC 309025566): four TESS eclipses against the published orbit of Aa,Ab (Tokovinin 2020, AJ 160, 69).

Run: python3 analysis.py   (numpy, scipy, pandas; about a minute). Writes results.json.
Input: tess_eclipses.csv, TESS 2-minute light within 0.3 d of each eclipse, divided by a smooth trend.
"""
import json, os, numpy as np, pandas as pd
from scipy.optimize import least_squares
import ebmodel as eb
here = os.path.dirname(os.path.abspath(__file__))
d = pd.read_csv(os.path.join(here, 'tess_eclipses.csv')); ks = sorted(d.epoch.unique())
SIG = .00025                                                       # starting error of one 2-minute point
def unpack(p): return dict(r1=p[0], r2=p[1], inc=np.radians(p[2]), L1=p[3], u1=p[4], u2=p[5])
# Light share of star Aa: 0.395 +- 0.03 from the areas of its spectral lines in the 2020 paper; limb darkening from tables for 6500 K
prior = lambda p: np.array([(p[3] - .395) / .03, (p[4] - .25) / .07, (p[5] - .28) / .07])

# 1. one shape for all four eclipses, each with its own middle
t0 = {k: d[d.epoch == k].btjd.iloc[0] - d[d.epoch == k].dt.iloc[0] for k in ks}
def resid(p, sig=SIG):
    return np.r_[np.concatenate([(g.flux.values - eb.model(g.btjd.values - t0[k] - p[6 + i], **unpack(p))) / sig
                                 for i, (k, g) in enumerate(d.groupby('epoch'))]), prior(p)]
start = [.0208, .0158, 85.4, .38, .25, .28] + [0] * len(ks)
f = least_squares(resid, start, x_scale=[.001, .001, .1, .01, .05, .05] + [1e-4] * len(ks))
rms = SIG * np.std(f.fun[:-3]); f = least_squares(lambda p: resid(p, rms), f.x, x_scale=[.001, .001, .1, .01, .05, .05] + [1e-4] * len(ks))
# errors grow by the red-noise factor: how much slower than white noise the residuals average down over 30 minutes
b30 = []; i0 = 0
for k, g in d.groupby('epoch'):
    z = f.fun[i0:i0 + len(g)]; i0 += len(g); n = len(z) // 15 * 15; b30.append(z[:n].reshape(-1, 15).mean(1))
beta = max(1, float(np.std(np.concatenate(b30)) * 15**.5)); COV = np.linalg.inv(f.jac.T @ f.jac) * beta**2
err = np.sqrt(np.diag(COV)); mid = np.array([t0[k] + f.x[6 + i] for i, k in enumerate(ks)]); emid = err[6:]

# 2. straight-line clock
A = np.c_[np.ones(len(ks)), ks]; w = 1 / emid
co, *_ = np.linalg.lstsq(A * w[:, None], mid * w, rcond=None); cov = np.linalg.inv((A * w[:, None]).T @ (A * w[:, None])); oc = (mid - A @ co) * 1440
cov *= max(1, float(np.sum((oc / 1440 * w)**2)) / (len(ks) - 2))  # the four times scatter more than their errors

# 3. when should the eclipse come, from the published speeds alone?
T, eT, P0, eP0 = 1876.165, .001, 44.5156, .0009                     # passage of closest approach (JD 2458876.165) and period
rng = np.random.default_rng(1); m = rng.normal(size=(20000, 4))
def conj(T, P, e, wdeg):
    nu = np.pi / 2 - np.radians(wdeg); E = 2 * np.arctan(np.sqrt((1 - e) / (1 + e)) * np.tan(nu / 2)); return T + P * (E - e * np.sin(E)) / 2 / np.pi
c0 = conj(T, P0, eb.E, eb.W); cs = conj(T + eT * m[:, 0], P0 + eP0 * m[:, 1], eb.E + .0005 * m[:, 2], eb.W + .04 * m[:, 3])

# 4. masses and sizes: speeds give M sin^3 i and a sin i, the eclipse gives i and the sizes over a
q = rng.multivariate_normal(f.x[:3], COV[:3, :3], 20000); K1 = eb.K1 + .047 * m[:, 0]; K2 = eb.K2 + .217 * m[:, 1]; e = eb.E + .0005 * m[:, 2]
s = np.sin(np.radians(q[:, 2])); Ps = co[1] * 86400; a = (K1 + K2) * 1e3 * Ps * np.sqrt(1 - e**2) / 2 / np.pi / eb.RS / s
C = Ps * (1 - e**2)**1.5 * 1e9 / (2 * np.pi * eb.G_) / eb.MS / s**3; M1 = C * (K1 + K2)**2 * K2; M2 = C * (K1 + K2)**2 * K1
ms = lambda x: [round(float(np.mean(x)), 4), round(float(np.std(x)), 4)]
tt = np.linspace(-co[1] / 2, co[1] / 2, 400001); sep, front = eb.orbit(tt, np.radians(f.x[2])); other = sep[front < 0].min() * a.mean()
one = 1 - eb.model(np.array([0.]), **unpack(f.x))[0]; x = np.linspace(-.2, .2, 20001); inn = x[eb.model(x, **unpack(f.x)) < 1 - 1e-5]
r = dict(sectors=sorted(int(v) for v in d.sector.unique()), middles_btjd=[round(float(v), 5) for v in mid], middle_errors_min=[round(float(v) * 1440, 2) for v in emid],
         period_d=[round(float(co[1]), 6), round(float(cov[1, 1]**.5), 7)], t0_btjd=[round(float(co[0]), 5), round(float(cov[0, 0]**.5), 6)], clock_residuals_min=[round(float(v), 2) for v in oc],
         forecast_from_speeds_btjd=[round(float(c0), 4), round(float(cs.std()), 4)], eclipse_minus_forecast_min=round(float((co[0] - c0) * 1440), 1), chance_of_match_at_random=float(f'{2 * abs(co[0] - c0) / co[1]:.1e}'),
         depth_pct=round(float(one) * 100, 2), duration_h=round(float(np.ptp(inn)) * 24, 2), rms_ppm=round(float(rms * 1e6)), red_noise_factor=round(beta, 2),
         inclination_deg=[round(float(f.x[2]), 2), round(float(err[2]), 2)], light_share_star1=[round(float(f.x[3]), 3), round(float(err[3]), 3)], a_rsun=ms(a),
         m1_msun=ms(M1), m2_msun=ms(M2), r1_rsun=ms(q[:, 0] * a), r2_rsun=ms(q[:, 1] * a), r_sum_rsun=ms((q[:, 0] + q[:, 1]) * a), closest_gap_at_other_crossing_rsun=round(float(other), 1))
json.dump(r, open(os.path.join(here, 'results.json'), 'w'), indent=1); print(json.dumps(r, indent=1))
