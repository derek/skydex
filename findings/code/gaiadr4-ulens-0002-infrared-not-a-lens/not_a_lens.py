"""Is Gaia DR4 4135677580466393216 (GaiaDR4-ULENS-0002, "Navysia") a gravity lens?

A lens magnifies every colour of a star by the same factor. With steady extra light
from a neighbour, the rise in one colour must stay a fixed multiple of the rise in
another. This script tests that with Gaia, ASAS-SN and NEOWISE brightness, checks the
neighbour stars, and looks for a shift of the light in Gaia's own positions.

Needs numpy and scipy. Run: python3 not_a_lens.py   (a few seconds)
Times are JD - 2450000. Brightness is relative to the quiet level (1.0 = quiet).
"""
import csv, os
import numpy as np
from scipy.optimize import least_squares, nnls

HERE = os.path.dirname(os.path.abspath(__file__))
RA, DEC = 258.07172, -16.86772


def table(name):
    with open(os.path.join(HERE, name)) as f:
        rows = list(csv.DictReader(f))
    return {k: np.array([float(r[k]) if r[k] not in ("", "nan") else np.nan for r in rows]) for k in rows[0]}


gaia, vband, wise, near, pos = (table(n) for n in (
    "gaia_visits.csv", "asassn_v.csv", "neowise_visits.csv", "neowise_neighbours.csv", "gaia_positions.csv"))

# 1. The rise in infrared against the rise in visible light on the same dates
print("1. Infrared rise against Gaia rise")
for t, w1, w2 in zip(wise["jd"], wise["w1_rel"], wise["w2_rel"]):
    i = np.argmin(abs(gaia["jd"] - t))
    if t < 8000 and abs(gaia["jd"][i] - t) < 40:
        print(f"   JD {t:6.0f}  Gaia {100*(gaia['g'][i]-1):5.1f}%  3.4 um {100*(w1-1):5.1f}%  4.6 um {100*(w2-1):5.1f}%"
              f"  (Gaia visit {abs(gaia['jd'][i]-t):.0f} d away)")

# 2. Neighbour stars in the same infrared pictures
d = near["change_percent"]
print(f"2. {len(set(near['star']))} neighbour stars: largest change at any visit {np.nanmax(abs(d)):.1f}%")


# 3. Best single lens, with free steady light in every band and the Earth's motion
def sun(t):
    d = t + 2450000 - 2451545.0
    g = np.radians(357.529 + .98560028 * d)
    L = np.radians(280.459 + .98564736 * d + 1.915 * np.sin(g) + .02 * np.sin(2 * g))
    R, e = 1.00014 - .01671 * np.cos(g) - .00014 * np.cos(2 * g), np.radians(23.439 - 3.6e-7 * d)
    return np.c_[R * np.cos(L), R * np.cos(e) * np.sin(L), R * np.sin(e) * np.sin(L)]


def offsets(t, t0=7150.):
    a, d = np.radians(RA), np.radians(DEC)
    east = np.array([-np.sin(a), np.cos(a), 0])
    north = np.array([-np.sin(d) * np.cos(a), -np.sin(d) * np.sin(a), np.cos(d)])
    v = (sun(np.array([t0 + 1.]))[0] - sun(np.array([t0 - 1.]))[0]) / 2
    x = sun(t) - sun(np.array([t0]))[0] - np.outer(t - t0, v)
    return x @ north, x @ east


bands = []
for b, s in (("g", .012), ("bp", .016), ("rp", .016)):
    k = np.isfinite(gaia[b])
    bands.append((b, gaia["jd"][k], gaia[b][k], s))
bands.append(("V", vband["jd"], vband["v_rel"], .045))
optical = list(bands)
bands += [("W1", wise["jd"], wise["w1_rel"], .012), ("W2", wise["jd"], wise["w2_rel"], .018)]


def lens(p, D):
    out = []
    for name, t, f, s in D:
        n, e = offsets(t)
        ta = (t - p[0]) / np.exp(p[1]) + p[3] * n + p[4] * e
        be = p[2] + p[3] * e - p[4] * n
        u2 = ta ** 2 + be ** 2 + 1e-8
        A = (u2 + 2) / np.sqrt(u2 * (u2 + 4)) - 1
        X = np.c_[A, np.ones(len(t))] / s
        c, _ = nnls(X, f / s)
        out.append(f / s - X @ c)
    return out


print("3. Best single lens (free steady light in each band, Earth's motion included)")
for label, D in (("visible light only", optical), ("visible and infrared", bands)):
    best = None
    for u0 in (.6, -.6):
        for pn, pe in ((.1, .1), (-.1, -.2), (.1, -.2)):
            f = lambda p: np.r_[np.concatenate(lens(p, D)), 20 * max(0, abs(p[2]) - 2), 20 * max(0, p[1] - 6.7)]
            r = least_squares(f, [7150, 5., u0, pn, pe], x_scale=[300, .25, .05, .05, .05], loss="soft_l1", f_scale=3, max_nfev=80)
            if best is None or r.cost < best.cost:
                best = r
    R = lens(best.x, D)
    print(f"   {label}: " + ", ".join(f"{d[0]} {np.sum(r**2):.0f} for {len(r)}" for d, r in zip(D, R)))

# 4. Temperature of the extra light, taking the star as 5013 K (Gaia)
planck = lambda l, T: 1 / np.expm1(1.43877e4 / (l * T))
lam, sig, Ts = np.array([.51, .64, .78, 3.35, 4.6]), np.array([.02, .015, .02, .012, .02]), 5013.
print("4. Extra light as one glowing surface")
for t, w1, w2 in zip(wise["jd"], wise["w1_rel"], wise["w2_rel"]):
    if not 7000 < t < 7700:
        continue
    y = [np.interp(t, gaia["jd"][np.isfinite(gaia[b])], gaia[b][np.isfinite(gaia[b])]) - 1 for b in ("bp", "g", "rp")] + [w1 - 1, w2 - 1]
    r = least_squares(lambda p: (p[0] * planck(lam, p[1]) / planck(lam, Ts) - y) / sig, [.5, 3500], x_scale=[.1, 500], bounds=([0, 300], [1e4, 9000]))
    print(f"   JD {t:.0f}: about {r.x[1]:.0f} K, {r.x[0]:.2f} times the star's area, chi-square {2*r.cost:.1f} for 3")

# 5. Did the centre of light move while the star was bright?
s, c = np.sin(np.radians(pos["scan_angle_deg"])), np.cos(np.radians(pos["scan_angle_deg"]))
yr, ex = (pos["jd"] - 7950) / 365.25, np.interp(pos["jd"], gaia["jd"], gaia["g"] - 1)
fr = ex / (1 + ex)
M = np.c_[s, c, s * yr, c * yr, pos["parallax_factor"], s * fr, c * fr]
e = np.hypot(pos["error_mas"], .03)
w = np.ones(len(e))
for _ in range(20):
    b = np.linalg.lstsq(M * (np.sqrt(w) / e)[:, None], pos["along_scan_mas"] * np.sqrt(w) / e, rcond=None)[0]
    r = (pos["along_scan_mas"] - M @ b) / e
    S = 1.4826 * np.median(abs(r - np.median(r)))
    w = 1 / np.maximum(1, abs(r) / (3 * S))
E = np.sqrt(np.diag(np.linalg.inv((M / e[:, None]).T @ (M / e[:, None])))) * max(1, S)
print(f"5. Parallax {b[4]:.3f} +/- {E[4]:.3f} mas (Gaia 0.246). Extra light sits {b[5]:.2f} +/- {E[5]:.2f} mas east, {b[6]:.2f} +/- {E[6]:.2f} mas north of the star")
