"""TIC 322159738: which star is in front? One three-star model for TESS, ZTF and WISE, fitted both ways, plus controls,
masses and forecasts. Needs numpy, scipy, pandas. About a minute."""
import json, os
import numpy as np, pandas as pd
from scipy.optimize import least_squares, brentq
H = os.path.dirname(os.path.abspath(__file__)) + "/"
t = pd.read_csv(H + "tess_s19.csv"); z = pd.read_csv(H + "ztf.csv"); w = pd.read_csv(H + "wise.csv"); s = pd.read_csv(H + "spectra_speeds.csv")
PI, T0, P0, GAP = .25804737, 1819.142, 154.742, 60.35   # pair period; first guesses for middle, outer period, gap between the two eclipses
R = {}
fold = lambda x, p: (x + p / 2) % p - p / 2

# ---------- 1. simple measurements
def flicker(a, b):   # the pair's 0.258-day flicker as a share of normal
    m = (t.btjd > a) & (t.btjd < b); x = t.btjd[m] - t.btjd[m].mean(); p = t.quiet_pair_model[m] - t.quiet_pair_model.mean()
    A = np.column_stack([np.ones(m.sum()), x, x**2, p]); k = np.linalg.lstsq(A, t.flux[m], rcond=None)[0]
    return [round(float(v), 3) for v in (k[0], k[3], np.sqrt(np.linalg.inv(A.T @ A)[3, 3]) * .0029)]
R["tess_bottom_flux_flicker_error"] = flicker(1819.0, 1819.35); R["tess_before_flux_flicker_error"] = flicker(1818.0, 1818.4)
x, r = z.btjd.values, z.below_usual_mag.values; c = np.abs(fold(x - T0, P0)) < .2
R["ztf_points_in_deep_window"] = int(c.sum()); R["of_these_fainter_than_0.1"] = int((r[c] > .1).sum()); R["all_points_fainter_than_0.1"] = [int((r > .1).sum()), len(r)]
rng = np.random.default_rng(305633466); R["most_faint_points_at_2000_random_times"] = int(max((r[np.abs(fold(x - T, P0)) < .2] > .1).sum() for T in T0 + rng.uniform(1.5, P0 - 1.5, 2000)))

# ---------- 2. the model: a round, limb-darkened big star (radius 1) and two touching, stretched stars on a pixel grid
g = np.linspace(-1.05, 1.05, 44); GX, GY = np.meshgrid(g, g); px = g[1] - g[0]
def picture(ph, r1, r2, q, inc):
    th = 2 * np.pi * ph; x, y = np.sin(th), -np.cos(th) * np.cos(inc); l = np.hypot(x, y) + 1e-9; cx, cy = x / l, y / l
    def star(X, Y, r):
        a = r * np.sqrt((1.12 * l)**2 + 1 - l**2); u, v = (GX - X) * cx + (GY - Y) * cy, -(GX - X) * cy + (GY - Y) * cx
        return np.clip(.5 + (1 - np.hypot(u / a, v / r)) * r / px, 0, 1)
    return np.maximum(star(-x * q / (1 + q), -y * q / (1 + q), r1), star(x / (1 + q), y / (1 + q), r2))
LIMB = dict(T=.5, zg=.75, zr=.63, w1=.2, w2=.18); SUB = (np.arange(5) - 2) / 5 * .0208
def light(ti, off, IM, a, pa, S, u, mode, v, b, ph0, sub):   # off = days from the middle of that eclipse
    X, Y = (GX * np.cos(pa) - GY * np.sin(pa)) * a, (GX * np.sin(pa) + GY * np.cos(pa)) * a + b; f = px * px * a * a / np.pi
    L = np.array([S * I.sum() * f for I in IM]); out = np.zeros(len(ti))
    for d in sub:
        k = np.floor((((ti + d) / PI + ph0) % 1) * 48).astype(int) % 48; out += 1 + L[k]
        for i in np.where(np.abs((off + d) * v) < 2.2)[0]:
            R2 = (X + (off[i] + d) * v)**2 + Y**2; on = R2 < 1; I = IM[k[i]]
            hide = S if mode == "behind" else (1 - u * (1 - np.sqrt(np.clip(1 - R2, 0, 1)))) / (1 - u / 3)
            out[i] -= (I * on * hide).sum() * f
    return out / len(sub) / (1 + L.mean())
def gap(e, om):      # share of the orbit from the shallow to the deep eclipse; om belongs to the Gaia orbit, 110 +- 17 degrees
    def tm(a): n = np.radians(a - om); E = 2 * np.arctan2(np.sqrt(1 - e) * np.sin(n / 2), np.sqrt(1 + e) * np.cos(n / 2)); return (E - e * np.sin(E)) / (2 * np.pi)
    return (tm(270) - tm(90)) % 1
OM = np.linspace(108, 165, 40); EC = np.array([brentq(lambda e: gap(e, o) - GAP / P0, .001, .85) for o in OM])

# ---------- 3. the data to fit: eclipses point by point, and the everyday flicker as folded averages
tx = t[np.abs(t.btjd - T0) < 1.3]; near = (np.abs(fold(z.btjd - T0, P0)) < 1) | (np.abs(fold(z.btjd - T0 + GAP, P0)) < 1)
def folded(ti, y, n):
    k = (((ti / PI) % 1) * n).astype(int); md = np.array([np.median(y[k == j]) for j in range(n)]); sc = 1.48 * np.median(np.abs(y - md[k])); return md, 1.253 * sc / np.sqrt(np.bincount(k, minlength=n)), sc
Q = {}
for f in ("zg", "zr"):
    q, a = z[(z["filter"] == f) & ~near], z[(z["filter"] == f) & near]; m0 = q.mag.median(); Q[f] = (folded(q.btjd.values, 10**(-.4 * (q.mag.values - m0)), 24), a.btjd.values, 10**(-.4 * (a.mag.values - m0)), .018)
for f in ("w1", "w2"):
    a = w[["btjd", f + "_flux", "in_eclipse_of_feb_2024"]].dropna(); e = a.in_eclipse_of_feb_2024 == 1; c_ = folded(a.btjd[~e].values, a[f + "_flux"][~e].values, 16); Q[f] = (c_, a.btjd[e].values, a[f + "_flux"][e].values, c_[2])
N = ["speed", "impact", "pair_separation", "r1", "r2", "mass_ratio", "tilt", "turn", "S_T", "S_zg", "S_zr", "S_w1", "S_w2", "phase_T", "phase_z", "phase_w", "middle", "period", "shallow_minus_deep", "omega", "neighbour_light"]
LO = np.array([1.2, 0, .2, .3, .2, .1, .7, -1.6] + [.05] * 5 + [-1, -1, -1, T0 - .1, 154.7, -60.7, 108, 0]); HI = np.array([4.5, 1.1, 1.3, .6, .5, 1, 1.571, 1.6] + [4] * 5 + [2, 2, 2, T0 + .1, 154.77, -59.8, 165, .6])
SC = np.array([.2, .2, .1, .05, .05, .2, .1, .3] + [.15] * 5 + [.03] * 3 + [.02, .01, .1, 8, .1])
def misfit(p, way, full=False):
    d = dict(zip(N, p)); IM = [picture((k + .5) / 48, d["r1"], d["r2"], d["mass_ratio"], d["tilt"]) for k in range(48)]; a, pa = d["pair_separation"], d["turn"]; out = []; M = {}
    deep, shallow = ("front", "behind") if way == "front" else ("behind", "front"); e = np.interp(d["omega"], OM, EC); fast = (1 + e * np.cos(np.radians(90 - d["omega"]))) / (1 + e * np.cos(np.radians(270 - d["omega"])))
    ti = tx.btjd.values; m = (light(ti, ti - d["middle"], IM, a, pa, d["S_T"], LIMB["T"], deep, d["speed"], d["impact"], d["phase_T"], SUB) + d["neighbour_light"]) / (1 + d["neighbour_light"])
    A = np.column_stack([np.ones(len(ti)), ti - T0]); k = np.linalg.lstsq(A * m[:, None], tx.flux.values, rcond=None)[0]; out.append((tx.flux.values - m * (A @ k)) / .003); M["T"] = (ti - d["middle"], tx.flux.values / (A @ k), m)
    for f, ph0 in (("zg", d["phase_z"]), ("zr", d["phase_z"]), ("w1", d["phase_w"]), ("w2", d["phase_w"])):
        (qb, qe, _), te, ob, er = Q[f]; S = d["S_" + f]; n = len(qb); L = 1 + S * np.array([I.sum() for I in IM]) * px * px * a * a / np.pi; L /= L.mean()
        mb = np.interp(((np.arange(n) + .5) / n + ph0) % 1, (np.arange(50) - .5) / 48, np.r_[L[-1], L, L[0]]); se = np.hypot(qe, .004); k = (mb * qb / se**2).sum() / (mb**2 / se**2).sum(); out.append((qb - k * mb) / se)
        xd, xs = fold(te - d["middle"], d["period"]), fold(te - d["middle"] - d["shallow_minus_deep"], d["period"]); isd = np.abs(xd) < 2; pr = np.empty(len(te))
        pr[isd] = light(te[isd], xd[isd], IM, a, pa, S, LIMB[f], deep, d["speed"], d["impact"], ph0, [0]); pr[~isd] = light(te[~isd], xs[~isd], IM, a, pa, S, LIMB[f], shallow, d["speed"] * fast, d["impact"] / fast, ph0, [0])
        out.append((ob - k * pr) / er); M[f] = (np.where(isd, xd, xs), isd, ob, k * pr, L)
    out.append(np.array([(d["omega"] - 126) / 15])); return (out, M, d, IM, e, fast) if full else np.concatenate(out)
START = {"front": [[2.4, .5, .75, .45, .35, .55, 1.5, 0, .8, .6, .7, .85, 1, .495, .498, .489, 1819.143, 154.732, -60.2, 126, .3], [2.3, .6, .7, .43, .33, .55, 1.5, 0, .8, .8, 1, 1.1, 1.3, .495, .498, .489, 1819.145, 154.732, -60.2, 126, .1]],
         "behind": [[2.65, .48, .75, .44, .33, .53, 1.34, 0, .73, 1, 1, 1.1, 1.1, .495, .997, .989, 1819.142, 154.731, -60.47, 126, .1], [2.9, .25, .88, .45, .38, .65, 1.28, -.2, .5, .6, .6, .7, .7, .445, .946, .946, 1819.142, 154.735, -60.3, 126, .4], [2.65, .48, .85, .44, .33, .53, 1.34, 0, .7, .7, .7, .8, .8, .495, .498, .489, 1819.142, 154.731, -60.47, 126, .44]]}
def fit(way, nb=None):
    lo, hi = LO.copy(), HI.copy()
    if nb: lo[-1], hi[-1] = nb - .02, nb + .02
    f = [least_squares(misfit, np.clip(p, lo + 1e-3, hi - 1e-3), bounds=(lo, hi), args=(way,), x_scale=SC, diff_step=np.maximum(SC * .05 / np.maximum(np.abs(p), 1e-6), 1e-9), max_nfev=25) for p in START[way]]; return min(f, key=lambda q: q.cost)
if __name__ == "__main__":
    NB = .445   # neighbours' share in the TESS pixels: Gaia RP magnitudes within 70 arcsec, spread over a 1.8-pixel circle
    F = {k: fit(k, NB) for k in START}; R["points_fitted"] = len(F["front"].fun) - 1
    R["misfit_pair_in_front"] = round(2 * F["front"].cost, 1); R["misfit_pair_behind"] = round(2 * F["behind"].cost, 1)
    free = {k: fit(k) for k in START}; R["same_with_free_neighbour_light"] = {k: [round(2 * q.cost, 1), round(float(q.x[-1]), 2)] for k, q in free.items()}
    b = F["front"]; C = np.linalg.pinv(b.jac.T @ b.jac); er = np.sqrt(np.diag(C)); R["fit"] = {n: [round(float(v), 4), round(float(q), 4)] for n, v, q in zip(N, b.x, er)}
    _, M, d, IM, e, fast = misfit(b.x, "front", True); ar = np.mean([I.sum() for I in IM]) * px * px * d["pair_separation"]**2 / np.pi; R["pair_area_over_big_star_area"] = round(ar, 3); R["eccentricity"] = round(float(e), 3)
    R["pair_share_of_light"] = {k: round(d["S_" + k] * ar / (1 + d["S_" + k] * ar), 3) for k in LIMB}
    P, Tm, off = d["period"], d["middle"], d["shallow_minus_deep"]
    # ---------- 4. weights and sizes: big star's size from its brightness, its swing from the spectra, Gaia's photocentre orbit, crossing speed
    n = 1500000; rng = np.random.default_rng(8); K, Rb, om, a = rng.normal(29.5, 3.0, n), rng.normal(2.71, .25, n), np.clip(rng.normal(d["omega"], er[19], n), 109, 164), rng.normal(d["pair_separation"], er[2] * 1.3, n)
    ec = np.interp(om, OM, EC); G, Ms, Rs = 6.6743e-11, 1.98841e30, 6.957e8; fm = (K * 1e3)**3 * P * 86400 * (1 - ec**2)**1.5 / (2 * np.pi * G) / Ms
    m2 = (a * Rb * Rs)**3 * 4 * np.pi**2 / (G * Ms * (PI * 86400)**2); Mt = np.sqrt(m2**3 / fm); m1 = Mt - m2; rel = (G * Mt * Ms * (P * 86400)**2 / 4 / np.pi**2)**(1 / 3)
    v = K * 1e3 * Mt / m2 * (1 + ec * np.cos(np.radians(270 - om))) * 86400 / (Rb * Rs); a0 = rel / 1.495979e11 * (m2 / Mt - R["pair_share_of_light"]["zr"])
    W = np.exp(-.5 * ((v - d["speed"]) / (1.3 * er[0]))**2 - .5 * ((a0 - .409) / .026)**2) * (m1 > .8); W /= W.sum(); i = rng.choice(n, 20000, p=W)
    for k, q in (("big_star_mass", m1), ("pair_mass", m2), ("big_star_radius", Rb), ("pair_separation_radii_of_sun", a * Rb), ("orbit_size_au", rel / 1.495979e11), ("swing_kms", K)): R[k] = [round(float(u), 2) for u in np.percentile(q[i], [16, 50, 84])]
    R["effective_samples"] = int(1 / (W**2).sum())
    R["next_deep_btjd"] = [round(Tm + k * P, 3) for k in (17, 18, 19)]; R["next_shallow_btjd"] = [round(Tm + off + k * P, 3) for k in (18, 19, 20)]
    R["fit_vectors"] = {k: [round(float(v), 6) for v in q.x] for k, q in F.items()}
    json.dump(R, open(H + "results.json", "w"), indent=1); print(json.dumps(R, indent=1))
