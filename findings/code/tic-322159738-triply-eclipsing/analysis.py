"""TIC 322159738: outer eclipses in TESS and ZTF against the Gaia DR4 orbit. Needs numpy and pandas."""
import json, os
import numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__)) + "/"
o = pd.read_csv(H + "orbit_dr4.csv").iloc[0]; t = pd.read_csv(H + "tess_s19.csv"); z = pd.read_csv(H + "ztf.csv"); s = pd.read_csv(H + "eclipse_shape.csv")
hidden = lambda x: np.interp(x, s.days_from_middle, s.pair_light_hidden, left=0, right=0)
fold = lambda x, p: (x + p / 2) % p - p / 2
R = {}; T0 = 1819.142  # middle of the TESS event (BTJD), from the light-curve model in column "model"

# 1. TESS: does the 0.258-day flicker survive at the bottom of the dip?
def flicker(a, b):
    m = (t.btjd > a) & (t.btjd < b); x = t.btjd[m] - t.btjd[m].mean(); p = t.quiet_pair_model[m]; p = p - t.quiet_pair_model.mean()
    B = np.column_stack([np.ones(m.sum()), x, x**2, p]); k = np.linalg.lstsq(B, t.flux[m], rcond=None)[0]; e = np.sqrt(np.linalg.inv(B.T @ B)[3, 3]) * .0029
    return [round(float(v), 3) for v in (k[0], k[3], e)]
R["tess_bottom_flux_flicker_error"] = flicker(1819.0, 1819.35); R["tess_before_flux_flicker_error"] = flicker(1818.0, 1818.4)

# 2. ZTF: brightness residuals (the pair's own pattern removed) against two eclipse trains locked to the TESS event
x, r = z.btjd.values, z.below_usual_mag.values
def misfit(p, off, deep, shallow):
    a, b = hidden(fold(x - T0, p)), hidden(fold(x - T0 - off, p)); e = np.where(a + b > .02, .03, .016)
    return np.minimum(((r - deep * a - shallow * b) / e) ** 2 + 2 * np.log(e / .016), 25).sum()
g = [(misfit(p, q, d, w), p, q, d, w) for p in np.arange(154.66, 154.82, .006) for q in np.arange(-61, -59.6, .05) for d in (.17, .185, .2) for w in (.06, .075, .09)]
b0 = min(g); g = np.array([(misfit(p, q, d, w), p, q, d, w) for p in b0[1] + np.arange(-.025, .0251, .001) for q in b0[2] + np.arange(-.2, .21, .05) for d in (.16, .17, .18, .19, .2) for w in (.05, .06, .07, .08, .09)])  # finer
k = g[:, 0].argmin(); ok = g[:, 0] < g[k, 0] + 1; wide = g[:, 0] < g[k, 0] + 4; P, off = g[k, 1], g[k, 2]; R["period_range_2sigma"] = [round(g[wide, 1].min(), 3), round(g[wide, 1].max(), 3)]; R["deep_shallow_depth_mag"] = [round(v, 3) for v in g[k, 3:]]
R["outer_period_days"] = round(P, 3); R["period_range"] = [round(g[ok, 1].min(), 3), round(g[ok, 1].max(), 3)]; R["shallow_minus_deep_days"] = round(off, 2)
R["gaia_period_days"] = [round(o.period, 3), round(o.period_error, 3)]; R["misfit_gain_over_no_eclipses"] = round(misfit(P, off, 0, 0) - g[k, 0], 1)

# 3. Controls: every point fainter than 0.1 mag, and 2,000 random eclipse times on the same period
near = np.abs(fold(x - T0, P)) < .2; R["points_in_deep_window"] = int(near.sum()); R["of_these_fainter_than_0.1"] = int((r[near] > .1).sum()); R["all_points_fainter_than_0.1"] = [int((r > .1).sum()), len(r)]
rng = np.random.default_rng(305633466); c = [(r[np.abs(fold(x - T, P)) < .2] > .1).sum() for T in T0 + rng.uniform(1.5, P - 1.5, 2000)]; R["most_faint_points_at_random_times"] = int(max(c))

# 4. Forecasts from the Gaia orbit alone (t_periastron counts from J2017.5; BTJD = t + 936.875)
def crossing(angle):
    nu = np.radians(angle - o.arg_periastron); E = 2 * np.arctan2(np.sqrt(1 - o.eccentricity) * np.sin(nu / 2), np.sqrt(1 + o.eccentricity) * np.cos(nu / 2)); return o.t_periastron + 936.875 + (E - o.eccentricity * np.sin(E)) / (2 * np.pi) * o.period
R["deep_minus_gaia_forecast_days"] = round(float(fold(T0 - crossing(270), o.period)), 2); R["shallow_minus_gaia_forecast_days"] = round(float(fold(T0 + off + 5 * P - crossing(90), o.period)), 2)
R["next_deep_btjd"] = [round(T0 + n * P, 2) for n in (17, 18, 19)]; R["next_shallow_btjd"] = [round(T0 + off + n * P, 2) for n in (18, 19, 20)]
json.dump(R, open(H + "results.json", "w"), indent=1); print(json.dumps(R, indent=1))
