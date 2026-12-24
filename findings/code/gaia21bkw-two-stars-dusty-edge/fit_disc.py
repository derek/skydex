"""Gaia21bkw (NSV 15700): two stars taking turns to come out from behind an opaque edge.

Fits an 11-parameter picture to the ZTF r-band nights only: two stars on one Kepler orbit, and a straight,
soft edge that moves at a steady speed. Then checks it against light that was NOT used in the fit:
Gaia alert photometry, Gaia DR4 visits, NEOWISE and SPHEREx. Needs numpy and scipy. Run: python3 fit_disc.py
"""
from pathlib import Path
import csv
import numpy as np
from scipy.optimize import least_squares

HERE = Path(__file__).parent
NAMES = ["period_days", "periastron_mjd", "eccentricity", "omega_rad", "a_share", "edge_mjd59500",
         "edge_speed_per_1000d", "edge_softness", "ln_hidden", "ln_star_a", "ln_star_b"]
LO = np.array([250, 59000, 0, -7, .5, -1, -5, .003, -4, -4, -4.])
HI = np.array([500, 60000, .8, 7, .95, 2, 0, .3, 1, 1, 1.])
SCALE = [10, 20, .1, .3, .05, .1, .2, .02, .1, .1, .1]


def table(name):
    rows = list(csv.DictReader(open(HERE / name)))
    return {k: np.array([float(r[k]) if r[k] else np.nan for r in rows]) for k in rows[0]}


def seen(p, t):
    """Share of star A and of star B that shows above the edge at times t (0 = hidden, 1 = in full view)."""
    period, peri, e, om, share, s0, s1, soft = p[:8]
    m = 2*np.pi*(t - peri)/period
    ecc = m + e*np.sin(m)
    for _ in range(12):
        ecc = ecc - (ecc - e*np.sin(ecc) - m)/(1 - e*np.cos(ecc))
    height = (np.cos(ecc) - e)*np.sin(om) + np.sqrt(1 - e*e)*np.sin(ecc)*np.cos(om)
    edge = s0 + s1*(t - 59500)/1000  # in units of the orbit's size
    show = lambda h: 1/(1 + np.exp(-np.clip((h - edge)/soft, -50, 50)))
    return show(share*height), show(-(1 - share)*height)


def model(p, t):
    a, b = seen(p, t)
    return 18 - 2.5*np.log10(np.exp(p[8]) + np.exp(p[9])*a + np.exp(p[10])*b)


def fit(t, m, s, start=None, tries=60, seed=0, circular=False):
    rng = np.random.default_rng(seed)
    hi = HI.copy()
    if circular:
        hi[2] = 1e-3
    best = None
    for _ in range(tries):
        if start is None:
            x = [rng.uniform(280, 440), 59500, rng.uniform(0, .5), rng.uniform(-3, 3), rng.uniform(.52, .8),
                 rng.uniform(.1, .6), rng.uniform(-1.2, -.2), .05, np.log(.126), np.log(.25), np.log(.8)]
            x[1] += rng.uniform(0, 1)*x[0]
        else:
            x = start + .1*np.array(SCALE)*rng.normal(0, 1, 11)
        x = np.clip(x, LO + 1e-6*(hi - LO), hi - 1e-6*(hi - LO))
        r = least_squares(lambda p: (model(p, t) - m)/s, x, bounds=(LO, hi), loss="soft_l1", x_scale=SCALE, max_nfev=300)
        if best is None or r.cost < best.cost:
            best = r
    return best


def main():
    z = table("ztf_r_nights.csv")
    t, m = z["mjd"], z["r_mag"]
    s = np.hypot(z["error"], .07)
    best = fit(t, m, s)
    p = best.x
    print(f"ZTF r: {len(t)} nights, MJD {t.min():.0f} to {t.max():.0f}")
    print(f"cost {best.cost:.1f}; a constant star costs {least_squares(lambda q: (q[0]-m)/s, [19], loss='soft_l1').cost:.0f}; a circular orbit costs {fit(t, m, s, circular=True).cost:.0f}")
    rng = np.random.default_rng(1)
    block = np.round(t/20)
    names = np.unique(block)
    boot = []
    for i in range(60):
        w = np.zeros(len(t))
        for u in rng.choice(names, len(names)):
            w[block == u] += 1
        k = w > 0
        boot.append(fit(t[k], m[k], s[k]/np.sqrt(w[k]), start=p, tries=3, seed=i).x)
    sd = np.std(boot, axis=0)
    for n, v, e in zip(NAMES, p, sd):
        print(f"  {n:22s} {v:10.4f} +- {e:.4f}")
    a, b = seen(p, t)
    med = {}
    for name, k in (("hidden", (a < .02) & (b < .02)), ("A only", (a > .98) & (b < .02)), ("B only", (b > .98) & (a < .02)), ("both", (a > .98) & (b > .98))):
        med[name] = np.median(m[k])
        print(f"  r with {name:7s} {med[name]:.2f}  ({k.sum()} nights)")
    f = lambda x: 10**(-.4*x)
    add = lambda d: -2.5*np.log10(f(d["A only"]) + f(d["B only"]) - f(d["hidden"]))
    print(f"SUM TEST, ZTF r: A + B - hidden predicts {add(med):.2f}; measured with both in view {med['both']:.2f}")

    k = t < 60110
    early = fit(t[k], m[k], s[k], start=p, tries=25, seed=3)
    miss = model(early.x, t[~k]) - m[~k]
    print(f"FORECAST TEST: fit to nights before mid 2023, checked on {(~k).sum()} later nights: median miss {np.median(abs(miss)):.2f} mag, {100*np.mean(abs(miss) < .25):.0f}% within 0.25")

    g = table("gaia_alert_g.csv")
    a, b = seen(p, g["mjd"])
    gm = {}
    for name, k in (("hidden", (a < .02) & (b < .02)), ("A only", (a > .98) & (b < .04)), ("B only", (b > .98) & (a < .04)), ("both", (a > .98) & (b > .98))):
        gm[name] = np.median(g["g_mag"][k])
        print(f"  Gaia G with {name:7s} {gm[name]:.2f}  ({k.sum()} readings)")
    print(f"SUM TEST, Gaia G (not used in the fit): predicts {add(gm):.2f}; measured {gm['both']:.2f}")
    d = table("gaia_dr4_g.csv")
    a, b = seen(p, d["mjd"])
    print(f"Gaia DR4: {len(d['mjd'])} visits 2014.7 to 2019.8, median {np.median(d['g_mag']):.2f}, scatter {np.std(d['g_mag']):.3f}; largest share in view in the model {max(a.max(), b.max()):.3f}")

    n = table("neowise_half_years.csv")
    sp = table("spherex_half_years.csv")
    a, b = seen(p, n["mjd"])
    for band, col in (("3.4 um", "w1"), ("4.6 um", "w2")):
        y = f(n[col] - 10)
        c, *_ = np.linalg.lstsq(np.c_[np.ones(len(y)), a, b]/y[:, None], np.ones(len(y)), rcond=None)
        q = 10 - 2.5*np.log10(np.c_[np.ones(len(y)), a, b] @ c)
        print(f"NEOWISE {band} (timing not used in the fit): scatter {np.std(n[col]):.2f} mag, left after the model {np.std(n[col]-q):.2f}; both in view should be {10-2.5*np.log10(c.sum()):.2f}")
    print("SPHEREx at 4.6 um, 2025 to 2026, measured:", ", ".join(f"{x:.2f}" for x in sp["w2"]))
    al = table("ztf_alerts_r.csv")
    k = al["mjd"] > 60934.6
    print(f"ZTF alerts after the last public night: {k.sum()} to MJD {al['mjd'].max():.0f}, median {np.median(al['r_mag'][k]):.2f}, faintest {al['r_mag'][k].max():.2f}")


if __name__ == "__main__":
    main()
