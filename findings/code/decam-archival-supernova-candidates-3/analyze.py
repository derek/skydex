#!/usr/bin/env python3
"""Every measured number quoted in the entry, from the tables in this folder. Standard library only."""
import csv, math, os, statistics as st
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
rows = lambda n: list(csv.DictReader(open(os.path.join(HERE, n), encoding="utf-8")))
mag = lambda f: 22.5 - 2.5 * math.log10(f)
CAT = rows("catalog.csv")
SAMPLE = [r for r in CAT if r["counted"] == "yes"]
PHOT = defaultdict(list)
for r in rows("photometry.csv"):
    if r["used"] == "yes":
        PHOT[r["nsc_dr2_id"]].append((float(r["mjd"]), r["filter"], float(r["flux_nmgy"]), float(r["flux_err_nmgy"]), r["season"]))


def nights(mjds):
    m = sorted(mjds)
    return (1 + sum(b - a > 0.5 for a, b in zip(m, m[1:]))) if m else 0


def dist_mod(z, h0=70.0, om=0.3, n=2000):
    g = lambda x: 1 / math.sqrt(om * (1 + x) ** 3 + 1 - om)
    s = sum((g(z * k / n) + g(z * (k + 1) / n)) / 2 * z / n for k in range(n))
    return 5 * math.log10((1 + z) * 299792.458 / h0 * s * 1e5)


col = lambda name: [float(r[name]) for r in SAMPLE]
print(f"lights measured: {len(CAT)}; counted: {len(SAMPLE)}; in {len({r['patch'] for r in SAMPLE})} patches")
for name in ("nights_clearly_seen", "days_covered", "brightest_mag", "other_year_nights_checked"):
    print(f"{name}: {min(col(name))} to {max(col(name))}, median {st.median(col(name))}")
bad = []
for r in SAMPLE:
    n = nights([p[0] for p in PHOT[r["nsc_dr2_id"]] if p[4] == "own" and p[2] > 5 * p[3]])
    if n != int(r["nights_clearly_seen"]):
        bad.append((r["name"], n, r["nights_clearly_seen"]))
print(f"nights recounted from the photometry: {len(SAMPLE) - len(bad)} of {len(SAMPLE)} agree; differ: {bad}")

win = hit = 0
for r in SAMPLE:
    seasons = defaultdict(list)
    for p in PHOT[r["nsc_dr2_id"]]:
        if p[4] == "other":
            seasons[math.floor((p[0] - 150) / 365.25)].append(p)
    for q in seasons.values():
        if nights([p[0] for p in q]) >= 2:
            win += 1
            hit += nights([p[0] for p in q if p[2] > 5 * p[3]]) >= 2
print(f"false alarms: {hit} of {win} other light-seasons have two nights above 5 sigma")
E = [r for r in rows("empty_spots.csv") if r["kind"] == "on" and float(r["misfit"]) < 4]
s = [abs(float(r["flux_nmgy"]) / float(r["flux_err_nmgy"])) for r in E]
print(f"empty spots: {len(E)} measurements around {len({r['nsc_dr2_id'] for r in E})} lights; above 5 sigma: {sum(x > 5 for x in s)}; largest {max(s):.2f}")

lead = SAMPLE[0]
print("lead:", lead["name"], lead["decam_name"], lead["ra_deg"], lead["dec_deg"])
for m, f, x, e, u in sorted(PHOT[lead["nsc_dr2_id"]]):
    print(f"  MJD {m:.3f} {f} {mag(x):.2f} +- {1.0857 * e / x:.2f}" if x > 5 * e else f"  MJD {m:.3f} {f} > {mag(3 * e + max(x, 0)):.2f}", u)
for free in ("no", "yes"):
    q = sorted((r for r in rows("lead_shapes.csv") if r["redshift_free"] == free), key=lambda r: float(r["chi_squared"]))
    print(f"curves tried, redshift {'free' if free == 'yes' else 'near the galaxy'}: {len(q)}; best three:", [(r["supernova_kind"], r["template"], float(r["redshift"]), float(r["chi_squared"]), int(r["measurements"]), r["absolute_mag_B"]) for r in q[:3]])
for r in rows("galaxy_distances.csv"):
    print("galaxy of", r["name"] or r["nsc_dr2_id"], "z", r["redshift"], "-> absolute magnitude", round(float(r["brightest_mag"]) - dist_mod(float(r["redshift"])), 1), r["brightest_filter"])
P = rows("patches.csv")
tot = lambda c: sum(int(r[c]) for r in P)
print(f"patches: {len(P)}; dots {tot('dots'):,}; left after the last check {tot('not_a_camera_fault'):,}")
F = rows("planted_fakes.csv")
t = lambda c: sum(int(r[c]) for r in F)
print(f"made-up supernovae found: {t('found'):,} of {t('planted'):,}; of those photographed on 2+ nights {t('found_seen_on_2_nights'):,} of {t('planted_seen_on_2_nights'):,}")
