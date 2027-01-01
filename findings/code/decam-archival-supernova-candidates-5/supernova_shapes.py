#!/usr/bin/env python3
"""Compare standard supernova curves with the forced photometry of one light (reference; needs sncosmo, numpy, pandas).

usage: supernova_shapes.py NAME REDSHIFT
The date is stepped, dust in the host galaxy runs from E(B-V) 0 to 0.6, and the brightness scale is solved exactly.
A 7% model error is added. Fluxes are in nanomaggies (AB zero point 22.5)."""
import os, sys, numpy as np, pandas as pd, sncosmo
HERE = os.path.dirname(os.path.abspath(__file__))
KINDS = {"Ia": ["salt3", "hsiao"], "Ia (91T-like)": ["nugent-sn91t"], "Ia (91bg-like)": ["nugent-sn91bg"],
         "Ib/c": ["nugent-sn1bc", "v19-2007gr", "v19-2009jf", "v19-2004gq", "v19-1998bw"], "IIb": ["v19-1993j", "v19-2011dh", "v19-2008ax"],
         "II": ["nugent-sn2p", "nugent-sn2l", "v19-2013ej", "v19-1999em", "v19-2012aw", "v19-2009bw", "v19-2008bj", "v19-2007od", "v19-2013fs", "v19-2014g", "v19-2016bkv"],
         "IIn": ["nugent-sn2n", "v19-2010al", "v19-2007pk", "v19-2011ht", "snana-2006ez", "snana-2006ix"]}


def dist_mod(z, h0=70.0, om=0.3):
    x = np.linspace(0, z, 400)
    return 5 * np.log10((1 + z) * 299792.458 / h0 * np.trapezoid(1 / np.sqrt(om * (1 + x) ** 3 + 1 - om), x) * 1e5)


def fit(t, f, e, b, z, ebv, src, name):
    ia = name == "salt3"
    m = sncosmo.Model(src, effects=[sncosmo.F99Dust(), sncosmo.F99Dust()], effect_names=["mw", "host"], effect_frames=["obs", "rest"])
    m.set(z=z, mwebv=ebv, t0=0)
    grid = np.arange(src.minphase(), min(src.maxphase(), 150), 1.0) * (1 + z)
    seen = f > 5 * e
    first, best = t[seen].min(), None
    pars = [dict(x0=1, x1=x, c=c) for x in (-2, -1, 0, 1, 2) for c in (-.1, 0, .1, .2)] if ia else [dict(amplitude=1)]
    for dust in (0, .2, .4, .6):
        for p in pars:
            m.set(hostebv=dust, **p)
            try:
                curve = {k: np.clip(np.nan_to_num(m.bandflux(k, grid, zp=22.5, zpsys="ab")), 0, None) for k in set(b)}
            except ValueError:
                continue
            for t0 in np.arange(first - 60, t[seen].max() + 40, 1.0):
                ph = t - t0
                if ph.max() > grid[-1] + 3 or ph[seen].min() < grid[0]:
                    continue
                mod = np.array([np.interp(x, grid, curve[k], left=0) for x, k in zip(ph, b)])
                if mod.max() <= 0:
                    continue
                err = e
                for _ in range(3):
                    a = max((f * mod / err**2).sum() / (mod * mod / err**2).sum(), 1e-40)
                    err = np.sqrt(e**2 + (.07 * a * mod) ** 2)
                c2 = (((f - a * mod) / err) ** 2).sum()
                if best is None or c2 < best[0]:
                    r = curve.get("desr", curve[b[0]])
                    best = (c2, t0 + grid[r.argmax()], dust, 22.5 - 2.5 * np.log10(a * r.max()) - dist_mod(z))
    return best


def light(name, z, ebv=0.02):
    q = pd.read_csv(os.path.join(HERE, "photometry.csv"))
    q = q[(q.name == name) & (q.season == "own") & (q.used == "yes")]
    clear = q.mjd[q.flux_nmgy > 5 * q.flux_err_nmgy]
    q = q[(q.mjd > clear.min() - 60) & (q.mjd < clear.max() + 40)]
    band = "des" + q["filter"]
    if name == "DGB03-014":  # the lead was also seen by ZTF
        d = pd.read_csv(os.path.join(HERE, "ztf_detections.csv"))
        x = 10 ** (0.4 * (22.5 - d.magpsf))
        q = pd.concat([q, pd.DataFrame(dict(mjd=d.mjd, flux_nmgy=x, flux_err_nmgy=x * d.sigmapsf / 1.0857))])
        band = pd.concat([band, pd.Series(["ztfg"] * len(d))])
    out = []
    for kind, names in KINDS.items():
        for s in names:
            r = fit(q.mjd.values, q.flux_nmgy.values, q.flux_err_nmgy.values, band.values, z, ebv, sncosmo.get_source(s), s)
            if r:
                out.append(dict(name=name, redshift=z, supernova_kind=kind, template=s, chi_squared=round(r[0], 1), measurements=len(q),
                                peak_mjd=round(r[1]), host_dust_ebv=r[2], absolute_mag_r=round(r[3], 1)))
    return out


if __name__ == "__main__":
    for r in sorted(light(sys.argv[1], float(sys.argv[2])), key=lambda r: r["chi_squared"]):
        print(r)
