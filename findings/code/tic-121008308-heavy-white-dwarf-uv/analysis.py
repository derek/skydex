"""Recomputes the numbers in the finding from the CSV files in this folder (numpy, scipy, pandas; about 20 s)."""
import json, os
import numpy as np, pandas as pd
np.seterr(divide="ignore")
from scipy.interpolate import LinearNDInterpolator
from scipy.optimize import least_squares
H = os.path.dirname(os.path.abspath(__file__)) + "/"
rng = np.random.default_rng(3)
o = pd.read_csv(H + "orbit_dr4.csv").set_index("quantity").value
R = {}
pc = lambda x: [round(float(v), 4) for v in np.percentile(x, [2.5, 16, 50, 84, 97.5])]
# 1. circular orbit fitted to the Gaia DR4 visit velocities alone
v = pd.read_csv(H + "rv_epochs.csv"); t, y, e = v.jd_tcb.values, v.rv_kms.values, v.rv_err_kms.values
cir = lambda p, t: p[0] + p[1] * np.cos(2 * np.pi * (t - p[2]) / p[3])
fits = [least_squares(lambda p: (cir(p, t) - y) / e, [6, 49, 2457900 + d, 21.326], x_scale=[1, 1, .1, 1e-3]) for d in np.arange(0, 21, 3)]
b = min((f for f in fits if f.x[1] > 0), key=lambda f: f.cost)
cov = np.linalg.inv(b.jac.T @ b.jac); se = np.sqrt(np.diag(cov)); P = b.x[3]
R["rv_fit"] = dict(gamma=b.x[0], K=b.x[1], t_max_speed=b.x[2], period=P, errors=list(se), chi2=2 * b.cost, dof=len(y) - 4)
# 2. test against the RAVE velocity of 2011 (DR6, 16.18 +- 1.09 km/s, 2011-10-03 16:09-18:51 UT)
tr = 2455838.22920
pr = [cir(p, tr) for p in rng.multivariate_normal(b.x, cov, 5000)]
R["rave"] = dict(predicted=cir(b.x, tr), error=float(np.std(pr)), measured=16.18, measured_error=1.09, days_before_gaia=float(t.min() - tr))
# 3. partner mass: K dwarf 0.814 Msun with 5% error, tilt and wobble size from the Gaia orbit
N = 200000; M1 = rng.normal(o.m1, .05 * o.m1, N); K = rng.normal(b.x[1], se[1], N)
inc = np.radians(rng.normal(o.inclination, o.inclination_error, N)); plx = rng.normal(o.parallax + .066, o.parallax_error, N)
a0 = rng.normal(o.semi_major_axis, o.semi_major_axis_error, N)
def solve(f):
    m = np.full(N, 1.1)
    for _ in range(60): m = (f * (M1 + m) ** 2) ** (1 / 3)
    return m
fm = P * 86400 * K ** 3 / (2 * np.pi * 1.32712440018e11)
mrv = solve(fm / np.sin(inc) ** 3); mas = solve((a0 / plx) ** 3 / (P / 365.25) ** 2); mmin = solve(fm)
a1 = K * P * 86400 / (2 * np.pi * np.sin(inc)) / 1.495978707e8
beta = mrv / (M1 + mrv) * (1 - a0 / plx / a1)
R["partner_mass_speed"] = pc(mrv); R["partner_mass_wobble"] = pc(mas); R["partner_mass_minimum"] = pc(mmin); R["partner_share_of_G"] = pc(beta)
# 4. white-dwarf mass from the two GALEX magnitudes alone (deep image) and the Gaia distance
FUV, NUV, G = 19.767, 18.947, 12.388; EF, EN = np.hypot(.045, .05), np.hypot(.019, .03)
f = lambda m: 10 ** (-.4 * m); mu = 5 * np.log10(1000 / (o.parallax + .066)) - 5
c = pd.read_csv(H + "controls.csv"); ng = (c.NUVmag - c.phot_g_mean_mag).dropna().values
R["controls"] = dict(with_nuv=len(ng), NUV_minus_G=pc(ng), star=NUV - G, with_fuv=int(c.FUVmag.notna().sum()), bluest_fuv_nuv=float((c.FUVmag - c.NUVmag).min()))
n = 1500000; draws = {}
for typ in ("da", "db"):
    w = pd.read_csv(H + f"montreal_{typ}.csv"); w = w[(w.teff >= 8000) & (w.teff <= 45000)]
    I = LinearNDInterpolator(np.c_[w.mass, 3 * np.log10(w.teff)], np.c_[w[["FUV", "NUV", "G3"]].values, np.log10(w.age_yr)])
    M, T, E = rng.uniform(.5, 1.3, n), rng.uniform(9000, 20000, n), rng.uniform(0, .0174, n)
    q = I(np.c_[M, 3 * np.log10(T)]); kn = f(G + rng.choice(ng, n) + rng.normal(0, .05, n)); kf = kn * f(np.clip(rng.normal(5.5, 1.2, n), 2.2, None))
    mf = -2.5 * np.log10(f(q[:, 0] + mu + 7.9 * E) + kf); mn = -2.5 * np.log10(f(q[:, 1] + mu + 8.2 * E) + kn)
    L = np.exp(-.5 * (((mf - FUV) / EF) ** 2 + ((mn - NUV) / EN) ** 2)); L[~np.isfinite(L)] = 0
    k = rng.choice(n, 20000, p=L / L.sum()); draws[typ] = M[k]
    L2 = L * np.exp(-.5 * ((M - np.median(mrv)) / np.std(mrv)) ** 2); j = rng.choice(n, 20000, p=L2 / L2.sum())
    R["uv_" + typ] = dict(mass_uv_only=pc(M[k]), with_orbit_mass=dict(teff=pc(T[j]), age_gyr=pc(10 ** q[j, 3] / 1e9), percent_of_G=pc(100 * f(q[j, 2] + mu - G))))
    # near-UV of one white dwarf that makes all the far-UV, as a share of all the near-UV seen
    Ts = np.linspace(9000, 20000, 2201); out = {}
    for m in (.57, .6, .7, .8, .9, .95, 1.0, 1.05, 1.1, 1.15, 1.2, 1.25):
        z = I(np.c_[np.full(len(Ts), m), 3 * np.log10(Ts)]); i = np.nanargmin(abs(z[:, 0] + mu - FUV)); out[m] = [int(Ts[i]), round(float(f(z[i, 1] + mu - NUV)), 3)]
    R["one_wd_" + typ + "_teff_and_near_uv_share"] = out
from scipy.ndimage import gaussian_filter1d
b = np.linspace(.5, 1.4, 181); hist = lambda x: gaussian_filter1d(np.histogram(x, b)[0].astype(float), 2)
pd.DataFrame(dict(mass=(b[1:] + b[:-1]) / 2, orbit=hist(mrv) / hist(mrv).max(), uv_da=hist(draws["da"]) / hist(draws["da"]).max())).round(5).to_csv(H + "mass_curves.csv", index=False)
json.dump(R, open(H + "results.json", "w"), indent=1, default=float); print(json.dumps(R, indent=1, default=float))
