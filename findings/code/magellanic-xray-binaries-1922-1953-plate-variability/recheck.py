#!/usr/bin/env python3
"""Rebuild the 1934 and 1945 brightenings of RX J0535.0-6700 from the public DASCH DR7 service (no login).

Downloads the star and 20 neighbours of similar brightness, cleans them the same way, and prints how much each
changed in the two windows (negative = brighter). Needs numpy, pandas, requests. This short version removes one
offset per plate series; the full search also corrects every plate with nearby stars.
Usage: python3 recheck.py [ra_deg dec_deg]
"""
import csv, io, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd, requests

API = "https://api.starglass.cfa.harvard.edu/public/dasch/dr7/"
RA, DEC = (float(sys.argv[1]), float(sys.argv[2])) if len(sys.argv) > 2 else (83.774908, -67.004379)
BAD = sum(1 << k for k in (6, 7, 9, 10, 11, 12, 13, 15, 23, 24, 25, 27))  # AFLAGS that spoil a reading
WINDOWS = ((1933.8, 1934.7), (1945.4, 1946.0))


def post(name, payload):
    for _ in range(3):
        r = requests.post(API + name, json=payload, timeout=90)
        if r.ok:
            return r.json()
    r.raise_for_status()


def catalogue(refcat, radius):
    rows = csv.DictReader(post("querycat", dict(refcat=refcat, ra_deg=RA, dec_deg=DEC, radius_arcsec=radius)))
    out = [dict(r, refcat=refcat, n=int(r["num_matches"])) for r in rows if r["num_matches"]]
    for r in out:
        r["sep"] = 3600 * np.hypot((float(r["ra_deg"]) - RA) * np.cos(np.radians(DEC)), float(r["dec_deg"]) - DEC)
    return out


def history(src):
    """Cleaned nightly magnitudes with a constant offset per plate series removed."""
    lines = post("lightcurve", dict(refcat=src["refcat"], ref_number=int(src["ref_number"]),
                                    gsc_bin_index=int(src["gsc_bin_index"])))
    d = pd.read_csv(io.StringIO("\n".join(lines)), low_memory=False)
    d = d[d.date_jd.notna() & d.magcal_magdep.notna()]
    d = d[((d.aflags.fillna(0).astype("int64") & BAD) == 0) & (d.magcal_magdep < d.limiting_mag_local - 0.2)
          & (d.magcal_local_rms < 0.6) & (d.time_accuracy_days.fillna(0) < 5)]
    d = d[d.series.map(d.series.value_counts()) >= 15].copy()
    d["yr"] = 2000 + (d.date_jd - 2451545) / 365.25
    m = d.magcal_magdep.astype(float).to_numpy().copy()
    block = np.floor(d.yr.to_numpy() / 5)
    for _ in range(3):
        base = pd.Series(m).groupby(block).transform("median").to_numpy()
        m -= pd.Series(m - base).groupby(d.series.to_numpy()).transform("median").to_numpy()
    d["m"] = m
    return d.groupby(np.floor(d.date_jd)).agg(yr=("yr", "mean"), m=("m", "median"))


def offsets(g):
    out = []
    for a, b in WINDOWS:
        inside = g[(g.yr > a) & (g.yr < b)].m
        near = g[((g.yr > a - 6) & (g.yr < a - 0.6)) | ((g.yr > b + 0.4) & (g.yr < b + 6))].m
        out += [round(inside.median() - near.median(), 2) if len(inside) > 2 and len(near) > 5 else np.nan, len(inside)]
    return out


if __name__ == "__main__":
    star = max((r for c in ("apass", "atlas") for r in catalogue(c, 15)), key=lambda r: r["n"])
    g = history(star)
    print(f"star: {len(g)} nights, {g.yr.min():.0f}-{g.yr.max():.0f}; change (mag, nights) in 1934 and 1945:", offsets(g))
    mag = float(star["stdmag"])
    near = [r for r in catalogue(star["refcat"], 900) if r["sep"] > 40 and r["n"] > 300 and abs(float(r["stdmag"]) - mag) < 1.5]
    near = sorted(near, key=lambda r: abs(float(r["stdmag"]) - mag))[:20]
    with ThreadPoolExecutor(5) as p:
        for r, o in zip(near, p.map(lambda r: offsets(history(r)), near)):
            print(f"neighbour {r['ref_number']} mag {float(r['stdmag']):.2f}:", o)
