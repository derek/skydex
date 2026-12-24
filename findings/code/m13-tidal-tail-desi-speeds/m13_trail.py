#!/usr/bin/env python3
"""Search DESI DR1 for stars that left the globular cluster M13.

Input : a CSV of DESI DR1 stars within 12 degrees of M13 with Gaia DR3 columns
        (RVTAB and GAIA extensions of mwsall-pix-iron.fits, data.desi.lbl.gov).
Output: m13-base-stars-to-12deg.csv, the stars that pass every cut except speed.
Usage : python3 m13_trail.py desi_stars.csv
Needs : numpy, pandas, scipy, astropy, galpy
"""
import sys

import astropy.coordinates as coord
import astropy.units as u
import numpy as np
import pandas as pd
from scipy.spatial import cKDTree

K = 4.74047
# Pace 2025, Local Volume Database: position, distance (kpc), motion (mas/yr), speed (km/s)
M13 = dict(ra=250.4218, dec=36.4599, d=7.42, pmra=-3.149, pmdec=-2.574, rv=-245.8)


def triad(ra, dec):
    a, d = np.radians(np.atleast_1d(ra)), np.radians(np.atleast_1d(dec))
    return (np.array([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)]),
            np.array([-np.sin(a), np.cos(a), 0 * a]),
            np.array([-np.sin(d) * np.cos(a), -np.sin(d) * np.sin(a), np.cos(d)]))


def relative_to_m13(ra, dec):
    """Offsets on the sky, and M13's own motion seen from each star's direction."""
    er, ea, ed = (x[:, 0] for x in triad(M13["ra"], M13["dec"]))
    e1, e2, e3 = triad(ra, dec)
    velocity = M13["rv"] * er + K * M13["d"] * (M13["pmra"] * ea + M13["pmdec"] * ed)
    cosine = er @ e1
    return pd.DataFrame(dict(
        ang=np.degrees(np.arccos(np.clip(cosine, -1, 1))),
        xi=np.degrees(ea @ e1 / cosine), eta=np.degrees(ed @ e1 / cosine),
        v0=velocity @ e1, pr=velocity @ e2 / (K * M13["d"]), pd=velocity @ e3 / (K * M13["d"])))


def model(gyr=2.5, n=9000, mass=5e5, seed=2):
    """Simulated escaped stars (Chen et al. 2024 particle spray in galpy)."""
    from galpy.df import chen24spraydf
    from galpy.orbit import Orbit
    from galpy.potential import MWPotential2014

    np.random.seed(seed)
    ro, vo = 8.122, 233.0
    c = coord.SkyCoord(ra=M13["ra"] * u.deg, dec=M13["dec"] * u.deg, distance=M13["d"] * u.kpc,
                       pm_ra_cosdec=M13["pmra"] * u.mas / u.yr, pm_dec=M13["pmdec"] * u.mas / u.yr,
                       radial_velocity=M13["rv"] * u.km / u.s).transform_to(coord.Galactocentric())
    x, v = c.cartesian.xyz.to_value(u.kpc), c.velocity.d_xyz.to_value(u.km / u.s)
    r = np.hypot(x[0], x[1])
    parent = Orbit([r * u.kpc, (x[0] * v[0] + x[1] * v[1]) / r * u.km / u.s,
                    (x[1] * v[0] - x[0] * v[1]) / r * u.km / u.s, x[2] * u.kpc, v[2] * u.km / u.s,
                    np.arctan2(x[1], -x[0]) * u.rad], ro=ro, vo=vo)
    parts = []
    for leading in (True, False):
        spray = chen24spraydf(mass * u.Msun, progenitor=parent, pot=MWPotential2014,
                              tdisrupt=gyr * u.Gyr, leading=leading, ro=ro, vo=vo)
        o = spray.sample(n=n // 2, return_orbit=True, returndt=False, integrate=True)
        R, vR, vT, z, vz, phi = (np.asarray(getattr(f(), "value", f())) for f in (o.R, o.vR, o.vT, o.z, o.vz, o.phi))
        g = coord.Galactocentric(
            x=-R * np.cos(phi) * u.kpc, y=R * np.sin(phi) * u.kpc, z=z * u.kpc,
            v_x=-(vR * np.cos(phi) - vT * np.sin(phi)) * u.km / u.s,
            v_y=(vR * np.sin(phi) + vT * np.cos(phi)) * u.km / u.s, v_z=vz * u.km / u.s).transform_to(coord.ICRS())
        rel = relative_to_m13(g.ra.deg, g.dec.deg)
        rel["dv"] = g.radial_velocity.to_value(u.km / u.s) - rel.v0
        rel["dpr"] = g.pm_ra_cosdec.to_value(u.mas / u.yr) - rel.pr
        rel["dpd"] = g.pm_dec.to_value(u.mas / u.yr) - rel["pd"]
        rel["lead"] = leading
        parts.append(rel)
    out = pd.concat(parts, ignore_index=True)
    return out[out.ang < 16]


def select(q, sim):
    q = q[(q.RVS_WARN == 0) & (q.RUWE < 1.4) & q.PMRA.notna() & q.BP_RP.notna()]
    q = q.sort_values("SN_R", ascending=False).drop_duplicates("SOURCE_ID").reset_index(drop=True)
    q = pd.concat([q, relative_to_m13(q.RA.to_numpy(), q.DEC.to_numpy())], axis=1)
    q["dv"], q["dpr"], q["dpd"] = q.VRAD - q.v0, q.PMRA - q.pr, q.PMDEC - q["pd"]
    q["g0"], q["c0"] = q.PHOT_G_MEAN_MAG - 2.74 * 0.86 * q.EBV, q.BP_RP - 1.339 * 0.86 * q.EBV
    plz = (q.PARALLAX + 0.035 - 1 / M13["d"]) / np.hypot(q.PARALLAX_ERROR, 0.02)

    # the cluster's own iron content and colour-brightness line, from stars inside it
    chi = q.dpr**2 / (q.PMRA_ERROR**2 + 0.06**2) + q.dpd**2 / (q.PMDEC_ERROR**2 + 0.06**2)
    core = q[(q.ang < 0.35) & (q.dv.abs() < 25) & (chi < 9) & ((q.FEH + 1.5).abs() < 0.6)].assign(chi=chi)
    iron = core.FEH.median()
    edges = [15, 16, 17, 17.5, 18, 18.5, 19, 19.5, 20, 20.7]
    grid = [15.5, 16.5, 17.25, 17.75, 18.25, 18.75, 19.25, 19.75, 20.25]
    ridge = []
    for lo, hi in zip(edges, edges[1:]):
        z = core[(core.g0 >= lo) & (core.g0 < hi) & (core.dv.abs() < 20) & (core.chi < 6)]
        ridge.append(z.c0.median() if len(z) > 2 else np.nan)
    if np.isnan(ridge[0]):
        ridge[0] = 1.0
    width = np.interp(q.g0, [15, 17, 18.5, 19.5, 20.5], [0.1, 0.1, 0.1, 0.15, 0.25])
    on_line = (q.c0 - np.interp(q.g0, grid, ridge)).abs() < width
    subgiant = q.g0.between(16.9, 18, inclusive="neither") & q.c0.between(0.58, 0.95, inclusive="neither")
    colour = (on_line | subgiant) & (q.g0 > 14) & (q.g0 < 20.3)

    # what the model expects at each star: median of the 40 nearest simulated stars
    dist, idx = cKDTree(sim[["xi", "eta"]].to_numpy()).query(q[["xi", "eta"]].to_numpy(), k=40)
    q["r40"] = dist[:, -1]
    for k in ("dv", "dpr", "dpd"):
        near = sim[k].to_numpy()[idx]
        q["m_" + k] = np.median(near, axis=1)
        q["s_" + k] = 1.48 * np.median(np.abs(near - q["m_" + k].to_numpy()[:, None]), axis=1)
    motion = ((q.dpr - q.m_dpr) ** 2 / (q.PMRA_ERROR**2 + 0.05**2 + q.s_dpr**2)
              + (q.dpd - q.m_dpd) ** 2 / (q.PMDEC_ERROR**2 + 0.05**2 + q.s_dpd**2))
    q["rdv"] = q.dv - q.m_dv - 1.5  # 1.5 km/s: median offset of the stars inside M13
    q["svm"] = np.sqrt(q.VRAD_ERR**2 + np.minimum(q.s_dv, 6) ** 2 + 3**2)
    base = ((motion < 9) & (q.PMRA_ERROR < 0.35) & (plz.abs() < 3)
            & ((q.FEH - iron).abs() < 0.35) & colour & (q.VRAD_ERR < 8))
    return q[base & (q.ang > 0.9) & (q.ang <= 12)]


if __name__ == "__main__":
    out = select(pd.read_csv(sys.argv[1]), model())
    cols = ["SOURCE_ID", "RA", "DEC", "ang", "xi", "eta", "VRAD", "VRAD_ERR", "dv", "m_dv", "svm", "rdv", "r40"]
    out[cols].round(4).to_csv("m13-base-stars-to-12deg.csv", index=False)
    near = out[out.ang <= 6]
    print(len(near), "stars pass every cut but speed;", int((near.rdv.abs() < 2.5 * near.svm).sum()), "match in speed")
