"""Recomputes the numbers in the finding from the CSV files in this folder (numpy, scipy, pandas; under a minute)."""
import json, os
import numpy as np, pandas as pd
from scipy.interpolate import LinearNDInterpolator
from scipy.optimize import least_squares
H = os.path.dirname(os.path.abspath(__file__)) + "/"
rng = np.random.default_rng(5); R = {}
pc = lambda x: [round(float(v), 4) for v in np.nanpercentile(x, [2.5, 16, 50, 84, 97.5])]
# Gaia DR4 AstroSpectroSB1 orbit and nss_masses (value, error)
P, E, INC, A0, TP = (773.52, .18), (.728, .003), (79.79, .11), (4.793, .015), (979.48, .37)
PLX, M1 = (4.693, .015), (.945, .067)          # parallax with zero-point correction (mas); G star mass (Msun)
G, BPRP0 = 11.66, .837                         # Gaia G, dereddened BP-RP
FUV, NUV = 17.592, 16.96                       # mean of the two GALEX visits (AB mag)
EF, EN, VT = np.hypot(.036, .05), np.hypot(.02, .04), 11.88
# 1. eccentric orbit fitted to the Gaia DR4 visit velocities alone
v = pd.read_csv(H + "rv_epochs.csv"); t, y, s = v.btjd_tcb.values, v.rv_kms.values, v.rv_err_kms.values
def kepler(t, g, K, e, w, tp, p):
    M = 2 * np.pi * (((t - tp) / p) % 1); x = M + e * np.sin(M)
    for _ in range(60): x = x - (x - e * np.sin(x) - M) / (1 - e * np.cos(x))
    f = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(x / 2), np.sqrt(1 - e) * np.cos(x / 2))
    return g + K * (np.cos(f + w) + e * np.cos(w))
fits = [least_squares(lambda p: (kepler(t, *p) - y) / s, [y.mean(), 20, .6, w, tp, 773], x_scale=[1, 1, .05, .1, 5, 2],
        bounds=([-200, 0, 0, -10, 0, 700], [200, 100, .95, 10, 1500, 850])) for w in (0, 1.5, 3, 4.5) for tp in (800, 980, 1150)]
b = min(fits, key=lambda f: f.cost); se = np.sqrt(np.diag(np.linalg.inv(b.jac.T @ b.jac)))
R["rv_fit"] = {k: [float(a), float(c)] for k, a, c in zip(("gamma", "K", "e", "omega", "t_peri", "P"), b.x, se)}
R["rv_fit"].update(chi2=2 * b.cost, dof=len(t) - 6)
# 2. partner mass from the speeds and from the wobble
N = 200000; m1 = rng.normal(*M1, N); K = rng.normal(b.x[1], se[1], N); e = rng.normal(*E, N)
def solve(f):
    m = np.ones(N)
    for _ in range(60): m = (f * (m1 + m) ** 2) ** (1 / 3)
    return m
ms = solve(P[0] * 86400 * K ** 3 * (1 - e ** 2) ** 1.5 / (2 * np.pi * 1.32712440018e11) / np.sin(np.radians(rng.normal(*INC, N))) ** 3)
mw = solve((rng.normal(*A0, N) / rng.normal(*PLX, N)) ** 3 / (P[0] / 365.25) ** 2)
a = ((m1 + mw) * (P[0] / 365.25) ** 2) ** (1 / 3)
R["partner_mass_speed"], R["partner_mass_wobble"] = pc(ms), pc(mw); R["separation_au"], R["closest_au"] = pc(a), pc(a * (1 - e))
# 3. temperature and cooling age of one white dwarf of that mass that makes the far-ultraviolet light
f = lambda m: 10 ** (-.4 * m); mu = 5 * np.log10(1000 / PLX[0]) - 5; n = 4000
M = rng.normal(.98, .045, n); X = rng.uniform(0, .04, n); q = rng.normal(FUV, EF, n) - mu - 7.9 * X
for typ in ("da", "db"):
    w = pd.read_csv(H + f"montreal_{typ}.csv"); w = w[w.teff.between(12000, 40000) & w.mass.between(.7, 1.25)]
    I = LinearNDInterpolator(np.c_[w.mass, 3 * np.log10(w.teff)], np.c_[w[["FUV", "NUV", "G3"]].values, np.log10(w.age_yr)])
    T = np.linspace(14000, 32000, 361); z = I(np.c_[np.repeat(M, len(T)), np.tile(3 * np.log10(T), n)]).reshape(n, len(T), 4)
    j = np.nanargmin(abs(z[:, :, 0] - q[:, None]), 1); r = z[np.arange(n), j]; rest = f(NUV) - f(r[:, 1] + mu + 8.2 * X)
    cool = 10 ** r[:, 3] / 1e6; mi = (M - .471) / .107                              # Cummings et al. 2018, their upper segment
    life = 1.15 * 120 * (mi / 5) ** -2.6                                            # Myr, about 120 x 1.15 at 5 Msun
    R["white_dwarf_" + typ] = dict(teff=pc(T[j]), cooling_myr=pc(cool), percent_of_G=pc(100 * f(r[:, 2] + mu + 2.7 * X - G)),
        share_of_NUV=pc(f(r[:, 1] + mu + 8.2 * X - NUV)), star_NUV_minus_G_left=pc(-2.5 * np.log10(np.clip(rest, 1e-12, None)) - G),
        progenitor_msun=pc(mi), total_age_myr_rough=pc(cool + life))
c = pd.read_csv(H + "nuv_controls.csv"); c = c[c.FUVmag.isna() | (c.FUVmag - c.NUVmag > 2)]
R["similar_stars_NUV_minus_G"] = dict(n=len(c), range=pc(c.NUVmag - c.phot_g_mean_mag))
k = pd.read_csv(H + "active_suns.csv"); d = k.FUVmag - k.Vmag
R["active_suns"] = dict(FUV_minus_V=dict(zip(k.star, d.round(2))), star_FUV_minus_VT=FUV - VT, magnitudes_bluer_than_most_active=float(d.min() - (FUV - VT)))
# 4. spin: two sine waves (P and P/2) in each TESS sector
l = pd.read_csv(H + "tess_hourly.csv"); ps = np.arange(2, 13, .01); out = []; curves = {}
for sec, g in l.groupby("sector"):
    tt, yy = g.btjd.values, g.percent.values; tt = tt - tt.mean(); base = np.c_[np.ones_like(tt), tt]
    r0 = yy - base @ np.linalg.lstsq(base, yy, rcond=None)[0]; pw = []
    for p in ps:
        A = np.c_[base, *[g(2 * np.pi * h * tt / p) for h in (1, 2) for g in (np.sin, np.cos)]]
        pw.append(1 - np.sum((yy - A @ np.linalg.lstsq(A, yy, rcond=None)[0]) ** 2) / np.sum(r0 ** 2))
    pw = np.array(pw); curves[sec] = pw; near = (ps > 4) & (ps < 7); i = np.argmax(np.where(near, pw, -1)); lo, hi = np.percentile(yy, [2.5, 97.5])
    out.append(dict(sector=sec, best_2_to_13_d=round(ps[pw.argmax()], 2), best_4_to_7_d=round(ps[i], 2), variance_explained=round(pw[i], 3), swing_percent=round(hi - lo, 2)))
q = pd.DataFrame(out); q.to_csv(H + "spin_by_sector.csv", index=False); med = float(q.best_4_to_7_d.median()); PS = pd.DataFrame(curves, index=ps)
R["spin"] = dict(median_d=med, scatter_d=float(1.4826 * (q.best_4_to_7_d - med).abs().median()), sectors=len(q), best_common_d=float(PS.loc[2:9].median(axis=1).idxmax()))
# 5. stars of the same colour in clusters of known age
cl = pd.read_csv(H + "cluster_spins.csv"); cl["d"] = np.where(cl.scale == "B-V", cl.colour - .68, cl.colour - BPRP0)
R["clusters"] = {k: dict(n=len(g), median_d=round(float(g.Prot.median()), 2), share_as_fast=round(float((g.Prot <= 5.5).mean()), 3)) for k, g in cl[cl.d.abs() <= .04].groupby("cluster")}
json.dump(R, open(H + "results.json", "w"), indent=1, default=float); print(json.dumps(R, indent=1, default=float))
