"""KIC 11904671: is the 0.6-solar-mass partner of this Sun-like star dark?

Recomputes every number in the finding from the tables beside this file and writes results.json.
Needs numpy, scipy and pandas. Takes under a minute.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import brentq, least_squares

HERE = Path(__file__).resolve().parent
J2017 = 2457936.875                      # JD of Gaia DR4's reference time, J2017.5
rng = np.random.default_rng(1)
orb = pd.read_csv(HERE / "orbit_dr4.csv").set_index("quantity")
val, err = orb.value, orb.error
out = {}


def pct(x):
    return [round(float(v), 4) for v in np.percentile(x, [16, 50, 84])]


def anomalies(t, P, e, T):
    M = 2 * np.pi * (t - T) / P
    E = np.array(M, float)
    for _ in range(60):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return E


def speed_shape(jd, P, e, T, w):
    """Radial speed for K = 1 and no systemic speed."""
    E = anomalies(np.asarray(jd) - J2017, P, e, T)
    nu = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))
    w = np.radians(w)
    return np.cos(nu + w) + e * np.cos(w)


def draw_shape():
    keys = ("period", "eccentricity", "t_periastron", "arg_periastron")
    return [rng.normal(val[k], err[k]) for k in keys]


best = [val[k] for k in ("period", "eccentricity", "t_periastron", "arg_periastron")]

# 1. Our own fit of Gaia's 82 visits (position, proper motion and parallax already taken out)
g = pd.read_csv(HERE / "gaia_visits.csv")
g = g[g.used == 1]
yr = g.jd.to_numpy()                      # Julian year
t = (yr - 2017.5) * 365.25
psi = np.radians(g.scan_angle_deg.to_numpy())
y, s = g.along_scan_mas.to_numpy(), g.err_mas.to_numpy()


def linear(p):
    P, e, T = p
    E = anomalies(t, P, e, T)
    X, Y = np.cos(E) - e, np.sqrt(1 - e * e) * np.sin(E)
    A = np.c_[X * np.sin(psi), Y * np.sin(psi), X * np.cos(psi), Y * np.cos(psi),
              np.sin(psi), np.cos(psi), t / 365.25 * np.sin(psi), t / 365.25 * np.cos(psi)]
    c = np.linalg.lstsq(A / s[:, None], y / s, rcond=None)[0]
    return c, y - A @ c


fits = []
for P0 in np.geomspace(100, 3000, 60):    # blind start: no period taken from Gaia
    for T0 in np.arange(0, 1, 0.25):
        r = linear((P0, 0.1, T0 * P0))[1]
        fits.append((np.sum((r / s) ** 2), P0, T0 * P0))
sols = [least_squares(lambda p: linear(p)[1] / s, (f[1], 0.1, f[2]), x_scale=(30, 0.05, 50),
                      bounds=((50, 0, -9000), (6000, 0.95, 9000))) for f in sorted(fits)[:6]]
f = min(sols, key=lambda q: q.cost)
c, r = linear(f.x)
B, G, A_, F = c[:4]
k1 = (A_**2 + B**2 + F**2 + G**2) / 2
k2 = A_ * G - B * F
a_fit = np.sqrt(k1 + np.sqrt(k1**2 - k2**2))
out["own_wobble_fit"] = dict(period_d=round(f.x[0], 1), eccentricity=round(f.x[1], 3), a_mas=round(a_fit, 3),
                             inclination_deg=round(float(np.degrees(np.arccos(k2 / a_fit**2))), 1),
                             rms_before_mas=round(float(y.std()), 2), rms_after_mas=round(float(r.std()), 3))

# 2. Partner's weight if it gives no light, and the speed swing that then follows
n = 40000
m1 = rng.normal(val.m1, 0.0513, n)
aAU = rng.normal(val.semi_major_axis, err.semi_major_axis, n) / rng.normal(val.parallax, err.parallax, n)
Pyr = val.period / 365.25
fm = aAU**3 / Pyr**2


def dark_mass(f, m):
    x = np.full_like(m, 0.6)
    for _ in range(60):
        x = (f * (m + x) ** 2) ** (1 / 3)
    return x


m2 = dark_mass(fm, m1)
out["partner_mass_if_dark"] = pct(m2)
out["partner_mass_if_dark_95"] = [round(float(v), 3) for v in np.percentile(m2, [2.5, 97.5])]
K = 29.7847 * aAU * np.sin(np.radians(val.inclination)) / Pyr / np.sqrt(1 - val.eccentricity**2)
out["K_expected_if_dark"] = pct(K)
out["separation_au"] = round(float(np.median((Pyr**2 * (m1 + m2)) ** (1 / 3))), 2)

# 3. Could one ordinary star make the wobble? Its light pulls the centre of light back.
ms = pd.read_csv(HERE / "red_dwarfs.csv")
g0, dm = 11.3823, 5 * np.log10(100 / val.parallax)
grid = np.arange(0.2, 0.7501, 0.005)
share = 10 ** (-0.4 * (np.interp(grid, ms.mass, ms.M_G) + dm - g0))
out["ordinary_star_best_shortfall_percent"] = {}
for m in (0.90, 1.05, 1.12, 1.17):
    a = (Pyr**2 * (m + grid)) ** (1 / 3) * (grid / (m + grid) - share)
    out["ordinary_star_best_shortfall_percent"][str(m)] = round(float(100 * (a.max() / np.median(aAU) - 1)), 1)
# Speed swing an ordinary star of each mass would need for the same wobble
for m in (0.6, 0.7):
    sh = float(np.interp(m, grid, share))
    f_ = m / (1.12 + m)
    out[f"K_needed_ordinary_{m}"] = round(float(np.median(K)) * f_ / (f_ - sh), 1)

# 4. Speeds that Gaia never saw
apo = np.array([2456848.78, 2456850.87])
gam = val.centre_of_mass_velocity
sim = [rng.normal(gam, err.centre_of_mass_velocity) + rng.normal(val.K1, 0) * speed_shape(apo, *best).mean() for _ in range(4000)]
out["apogee_2014"] = dict(measured=-39.635, predicted=pct(sim))
mv = pd.read_csv(HERE / "marvels_plate.csv")


def fit_k(d, shape, jitter=0.18):
    b, v, e = d.beam.to_numpy(), d.rv.to_numpy(), np.hypot(d.err_m_s.to_numpy() / 1e3, jitter)
    X = np.c_[speed_shape(d.jd.to_numpy(), *shape), b == 1, b == 2].astype(float) / e[:, None]
    X = X[:, np.abs(X).sum(0) > 0]
    return float(np.linalg.lstsq(X, v / e, rcond=None)[0][0])


mv["rv"] = mv.rv_m_s / 1e3
mv["rv"] -= mv.groupby(["star", "beam"]).rv.transform("mean")
STAR = "TYC-3549-00411-1"
quiet = mv.groupby("star").rv.std()
quiet = quiet[(quiet < 0.25)].index.drop(STAR, errors="ignore")
mv["visit"] = mv.jd.round(2)
plate = mv[mv.star.isin(quiet)].groupby(["visit", "beam"]).rv.median().rename("plate").reset_index()
mv = mv.merge(plate, on=["visit", "beam"])
raw = mv[mv.star == STAR].copy()
cor = mv.copy()
cor["rv"] = cor.rv - cor.plate
me = cor[cor.star == STAR]
visits = me.visit.unique()


def boot(d):
    o = []
    for _ in range(1500):
        pick = rng.choice(visits, len(visits))
        dd = pd.concat([d[d.visit == v] for v in pick])
        o.append(fit_k(dd, draw_shape()))
    return o


def rms_against(d, k):
    q = d.rv - k * speed_shape(d.jd.to_numpy(), *best)
    q = q - q.groupby(d.beam).transform("mean")
    return float(q.std())


ctl = []
for name, d in cor.groupby("star"):
    if name != STAR and len(d) >= 20:
        ctl.append((name, fit_k(d, best), rms_against(d, 0), rms_against(d, val.K1)))
ctl = pd.DataFrame(ctl, columns=["star", "K_fit", "rms_no_motion", "rms_gaia_orbit"])
ctl.to_csv(HERE / "marvels_controls.csv", index=False, float_format="%.3f")
Kb, Kr = boot(me), boot(raw)
out["marvels_2009_2010"] = dict(
    n_speeds=int(len(me)), n_visits=int(len(visits)), quiet_plate_stars=int(len(quiet)),
    rms_no_motion=round(rms_against(me, 0), 3), rms_gaia_orbit=round(rms_against(me, val.K1), 3),
    rms_gaia_orbit_uncorrected=round(rms_against(raw, val.K1), 3), rms_no_motion_uncorrected=round(rms_against(raw, 0), 3),
    K_corrected=pct(Kb), K_corrected_95=[round(float(v), 2) for v in np.percentile(Kb, [2.5, 97.5])], K_uncorrected=pct(Kr),
    control_stars=int(len(ctl)), controls_better_with_gaia_orbit=int((ctl.rms_gaia_orbit < ctl.rms_no_motion).sum()),
    controls_K_median=round(float(ctl.K_fit.median()), 2))
me[["jd", "beam", "rv", "err_m_s"]].to_csv(HERE / "marvels_star_corrected.csv", index=False, float_format="%.4f")

# 5. A second star's lines in the near-infrared spectrum
sp = pd.read_csv(HERE / "spectrum_test.csv")
star, sib = float(sp.share_found.iloc[-1]), sp.iloc[:-1]
out["spectrum"] = dict(star_percent=round(100 * star, 2), n_siblings=int(len(sib)), siblings_median_percent=round(100 * sib.share_found.median(), 2),
                       siblings_scatter_percent=round(148.26 * float((sib.share_found - sib.share_found.median()).abs().median()), 2),
                       planted_16p7_lowest_percent=round(100 * sib.share_planted_16p7.min(), 1), siblings_highest_percent=round(100 * sib.share_found.max(), 1),
                       planted_16p7_found=float((sib.share_planted_16p7 > 0.081).mean()), false_alarms=float((sib.share_found > 0.081).mean()),
                       planted_6p7_lowest_percent=round(100 * sib.share_planted_6p7.min(), 1))

# 6. Infrared colours against 828 similar stars
ir = pd.read_csv(HERE / "siblings_infrared.csv")
R = ir[["dGJ", "dGH", "dGK", "dGW2"]].to_numpy()
C = np.array([[0.00037906, 9.6099e-05, 8.0986e-05, 1.8758e-05], [9.6099e-05, 0.00039431, 0.00012471, 3.7267e-05], [8.0986e-05, 0.00012471, 0.00027021, 4.2595e-05], [1.8758e-05, 3.7267e-05, 4.2595e-05, 0.00014185]])   # outlier-resistant scatter of the siblings
Ci = np.linalg.inv(C)
obs = np.array([0.0436, 0.0139, 0.0018, -0.0013])
one, two = np.array([0.0216, 0.0656, 0.0780, 0.0837]), np.array([0.0088, 0.0149, 0.0231, 0.0336])
q = lambda d: float(d @ Ci @ d)
delta = lambda d, p: float(q(d) - q(d - p))            # below 0: better without the partner
dark, D1, D2 = q(obs), delta(obs, one), delta(obs, two)
out["infrared"] = dict(n_siblings=len(ir), chi2_no_light=round(dark, 1), chi2_ordinary=round(q(obs - one), 1), chi2_two_small=round(q(obs - two), 1),
                       ordinary_planted_look_as_dark=int(sum(delta(x + one, one) <= D1 for x in R)), two_small_planted_look_as_dark=int(sum(delta(x + two, two) <= D2 for x in R)))

# 7. Ultraviolet light against similar stars
uv = pd.read_csv(HERE / "siblings_ultraviolet.csv")
c1, c0 = np.polyfit(uv.colour_diff, uv.nuv_g, 1)
rr = uv.nuv_g - (c0 + c1 * uv.colour_diff)
sc = 1.4826 * float((rr - rr.median()).abs().median())
nuvg = 17.075 - g0
out["ultraviolet"] = dict(n_siblings=len(uv), expected=round(float(c0), 3), scatter=round(sc, 3), measured=round(nuvg, 3), fainter_than_percent=round(100 * float((rr < nuvg - c0).mean()), 1))
wd = pd.read_csv(HERE / "montreal_da.csv")
w = wd[(wd.mass - 0.6).abs() < 0.001].sort_values("teff")
share_uv = 10 ** (-0.4 * (w.NUV + dm - 17.075))
faint = 10 ** (-0.4 * ((c0 + 2 * sc + g0) - 17.075))   # least light the G star itself should give
room = max(0.0, 1 - faint)
out["ultraviolet"]["room_for_white_dwarf_percent"] = round(100 * room, 1)
T = float(np.interp(room, share_uv, w.teff))
out["ultraviolet"].update(hottest_0p6_white_dwarf_K=round(T, -2), cooled_for_at_least_Gyr=round(float(np.interp(T, w.teff, w.age_yr)) / 1e9, 2))

(HERE / "results.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
