"""TIC 294690473 / Gaia DR4 5812174942978799360: one TESS dip against Gaia's 212-day orbit.
python3 analysis.py   (numpy, scipy, pandas; under a minute). Reads the tables beside it, writes results.json."""
import json, os
import numpy as np, pandas as pd
from scipy.optimize import least_squares
H = os.path.dirname(os.path.abspath(__file__)) + "/"; res = {}
pos, spd, dip, pix = [pd.read_csv(H + n) for n in ("gaia_positions.csv", "gaia_speeds.csv", "tess_dip.csv", "pixel_test.csv")]
N = 15                                   # whole orbits between Gaia's reference passage and the dip
P0 = np.array([212.314, .5007, 953.858, np.radians(266.6), 17., 41.1, .7317, np.cos(np.radians(89.33)), np.radians(15.64)])   # Gaia DR4 values as the start
SC = np.array([.2, .03, 1, .03, 1, .5, .02, .01, .02]); NM = "period_d eccentricity periastron_btjd omega_rad swing_km_s system_speed_km_s wobble_mas cos_inclination node_rad".split()

def kepler(M, e):
    M = (M + np.pi) % (2 * np.pi) - np.pi; E = M + e * np.sign(np.sin(M)) * .85
    for _ in range(25): E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return E
def speed(t, P, e, T, w, K, g):
    E = kepler(2 * np.pi * (t - T) / P, e); nu = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2)); return g + K * (np.cos(nu + w) + e * np.cos(w))
def hidden(P, e, T, w):                  # time in cycle 0 when the partner is straight behind the star (nu + omega = 270 deg)
    nu = (-np.pi / 2 - w + np.pi) % (2 * np.pi) - np.pi; E = 2 * np.arctan2(np.sqrt(1 - e) * np.sin(nu / 2), np.sqrt(1 + e) * np.cos(nu / 2)); return T + P * (E - e * np.sin(E)) / (2 * np.pi)
def resid(p, V, R, ja, jr, t0=None):
    P, e, T, w, K, g, a, ci, O = p; c, s, C, S = np.cos(w), np.sin(w), np.cos(O), np.sin(O)
    th = a * np.array([c * C - s * S * ci, c * S + s * C * ci, -s * C - c * S * ci, -s * S + c * C * ci]); sn, cs = np.sin(V.psi.values), np.cos(V.psi.values)
    E = kepler(2 * np.pi * (V.t.values - T) / P, e); x, y = np.cos(E) - e, np.sqrt(1 - e * e) * np.sin(E); iw = 1 / np.hypot(V.err.values, ja); yr = V.yr.values
    X = np.c_[sn, cs, yr * sn, yr * cs, V.pf.values] * iw[:, None]; d = (V.al.values - np.c_[x * cs, x * sn, y * cs, y * sn] @ th) * iw; q = np.linalg.lstsq(X, d, rcond=None)[0]
    out = [X @ q - d, (speed(R.t.values, P, e, T, w, K, g) - R.rv.values) / np.hypot(R.e.values, jr)]
    if t0 is not None: out.append([(hidden(P, e, T, w) + N * P - t0) / .01])
    return out
def fit(V, R, ja, jr, t0=None, start=P0):
    s = least_squares(lambda u: np.concatenate(resid(start + u * SC, V, R, ja, jr, t0)), np.zeros(9)); return start + s.x * SC, 2 * s.cost, np.linalg.pinv(s.jac.T @ s.jac) * np.outer(SC, SC)

# 1. the dip: a small round star slides behind a bigger one (Suns); widths and speed held near what Gaia's masses and orbit give
t, f, e = dip.btjd.values, dip.light.values, dip.error.values; V0 = 8.606   # Suns per day at the crossing
def share(z, A, B):
    z = np.abs(z); o = np.where(z <= A - B, 1., 0.); k = (z > A - B) & (z < A + B); y = z[k]
    a1 = np.arccos(np.clip((y**2 + B**2 - A**2) / (2 * y * B), -1, 1)); a2 = np.arccos(np.clip((y**2 + A**2 - B**2) / (2 * y * A), -1, 1))
    o[k] = (B**2 * a1 + A**2 * a2 - .5 * np.sqrt(np.clip((A + B - y) * (y + B - A) * (y - B + A) * (y + B + A), 0, None))) / (np.pi * B**2); return o
def light(q):
    x = t - 4148.5; X = np.c_[np.ones(len(t)), x, x**2, -share(np.hypot(q[1], V0 * q[4] * (t - q[0])), q[2], q[3])]; c = np.linalg.lstsq(X / e[:, None], f / e, rcond=None)[0]; return X @ c, c
prior = lambda q: np.array([(q[2] - .95) / .06, (q[3] - .48) / .04, (q[4] - 1) / .06])
s = min((least_squares(lambda q: np.r_[(light(q)[0] - f) / e, prior(q)], [4148.5, b, .95, .48, 1], x_scale=[.005, .1, .05, .03, .05], bounds=([4148.4, 0, .6, .3, .7], [4148.6, 1.5, 1.3, .7, 1.3])) for b in (.1, .4, .7, 1.)), key=lambda s: s.cost)
lp = lambda q: -.5 * (((light(q)[0] - f) / e)**2).sum() - .5 * (prior(q)**2).sum() if 0 <= q[1] < 1.6 and .2 < q[3] < q[2] else -np.inf
r = np.random.default_rng(2); x, l, ch = s.x, lp(s.x), []
for i in range(24000):
    y = x + np.array([.001, .06, .025, .0175, .025]) * r.normal(size=5); y[1] = abs(y[1]); m = lp(y)
    if np.log(r.random()) < m - l: x, l = y, m
    if i > 3000 and i % 10 == 0:
        c = light(x)[1]; L = c[3] / c[0]; ch.append([x[0], x[1], L * share(np.array([x[1]]), x[2], x[3])[0], L, 48 * np.sqrt(max((x[2] + x[3])**2 - x[1]**2, 0)) / (V0 * x[4]), np.degrees(np.arccos(x[1] / (166.49 * .492)))])
q = np.percentile(ch, [16, 50, 84], axis=0)
for n, a in zip("middle_btjd miss_distance_suns depth partner_share_of_light length_hours tilt_from_dip_deg".split(), q.T): res[n] = [round(float(v), 4) for v in a]
t0 = q[1, 0]

# 2. Gaia alone, then with the dip
g, ja, jr, V = P0, .05, 1., pos
for _ in range(6):
    g, c, C = fit(V, spd, ja, jr, start=P0); a, b = resid(g, V, spd, ja, jr); V = V[abs(a) < 5 * max(1, 1.48 * np.median(abs(a)))]; a, b = resid(g, V, spd, ja, jr)
    ja = float(np.clip(ja * np.sqrt((a**2).sum() / (len(a) - 9)), .01, .5)); jr = float(np.clip(jr * np.sqrt((b**2).mean()), .3, 5))
g, c0, C = fit(V, spd, ja, jr, start=g); D = np.random.default_rng(3).multivariate_normal(g, C, 4000); pr = np.array([hidden(*d[:4]) + N * d[0] for d in D])
j, c1, Cj = fit(V, spd, ja, jr, t0, start=g)
res["gaia_only"] = {n: [float(v), float(u)] for n, v, u in zip(NM, g, np.sqrt(np.diag(C)))}; res["with_dip"] = {n: [float(v), float(u)] for n, v, u in zip(NM, j, np.sqrt(np.diag(Cj)))}
res["forecast_btjd"] = [round(float(pr.mean()), 2), round(float(pr.std()), 2)]; res["dip_minus_forecast_d"] = round(float(t0 - pr.mean()), 2); res["misfit_gaia_only"], res["misfit_with_dip"] = round(c0, 1), round(c1, 1); res["visits"] = [len(V), len(spd)]
rb = np.random.default_rng(5); gr = lambda z: (np.diff(np.r_[-1e9, z]) > 3).cumsum(); Vs, Rs = V.sort_values("t").reset_index(drop=True), spd.sort_values("t").reset_index(drop=True); gv, gs = gr(Vs.t), gr(Rs.t); bs = []
for _ in range(200):
    k = lambda z: np.concatenate([np.where(z == i)[0] for i in rb.choice(np.unique(z), len(np.unique(z)))]); h = fit(Vs.iloc[k(gv)], Rs.iloc[k(gs)], ja, jr, start=g)[0]
    if abs(h[0] - 212.4) < 3 and 0 < h[1] < .9: bs.append(hidden(*h[:4]) + N * h[0])
res["forecast_resampled_percentiles_2.5_16_50_84_97.5"] = np.percentile(bs, [2.5, 16, 50, 84, 97.5]).round(1).tolist(); res["share_resampled_as_late_as_dip"] = round(float((np.array(bs) >= t0).mean()), 3)
res["next_eclipses"] = [{"btjd": round(t0 + n * j[0], 2), "utc": str(pd.Timestamp("2000-01-01 12:00") + pd.Timedelta(days=t0 + n * j[0] + 2457000 - 2451545 - 69.2 / 86400))[:16], "error_d": round(n * float(np.sqrt(Cj[0, 0])), 2)} for n in range(1, 7)]

# 3. which star of the pair? misfit with the dip on A minus misfit with it on B, for the real dip and for dips planted on each star
real = pix[pix.planted_on == "real dip"].iloc[0]; d = real.chi0 - real.chi1; A = pix[pix.planted_on == "A"]; B = pix[pix.planted_on == "B"]
res["pixel_test"] = dict(real_A_minus_B=round(float(d), 1), planted_on_A_at_least_this=int(((A.chi0 - A.chi1) >= d).sum()), n_A=len(A), planted_on_B_median=round(float((B.chi0 - B.chi1).median()), 1), n_B=len(B))
json.dump(res, open(H + "results.json", "w"), indent=1); print(json.dumps(res, indent=1))
