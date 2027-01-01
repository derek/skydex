#!/usr/bin/env python3
"""Every measured number quoted in the entry, from the tables in this folder. Standard library only."""
import csv, math, os, statistics as st
from collections import Counter, defaultdict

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


def strongest_change(points):
    """Largest same-filter change between two nights of the light's own season, in sigma (3% error floor)."""
    per = defaultdict(list)
    for m, f, x, e, _ in points:
        per[f, math.floor(m - 0.67)].append((m, x, e))
    avg = defaultdict(list)
    for (f, _), v in sorted(per.items()):
        w = [1 / e**2 for _, _, e in v]
        avg[f].append((sum(x * k for (_, x, _), k in zip(v, w)) / sum(w), sum(w) ** -0.5))
    best = 0
    for v in avg.values():
        for i, a in enumerate(v):
            for b in v[i + 1:]:
                best = max(best, abs(a[0] - b[0]) / math.sqrt(a[1] ** 2 + b[1] ** 2 + (0.03 * max(a[0], b[0])) ** 2))
    return best


def passes(points):
    own = [p for p in points if p[4] == "own"]
    d = [p for p in own if p[2] > 5 * p[3]]
    if not d:
        return False
    n, span = nights([p[0] for p in d]), max(p[0] for p in d) - min(p[0] for p in d)
    empty = not any(p[2] > 5 * p[3] for p in points if p[4] == "other")
    return len({p[1] for p in d}) >= 2 and n >= 2 and span > 3 and empty and ((n >= 3 and span >= 10) or strongest_change(own) >= 5)


def light_years(z, h0=70.0, om=0.3, n=2000):
    """Light travel time in billions of years."""
    g = lambda x: 1 / ((1 + x) * math.sqrt(om * (1 + x) ** 3 + 1 - om))
    return 977.8 / h0 * sum((g(z * k / n) + g(z * (k + 1) / n)) / 2 * z / n for k in range(n))


col = lambda name: [float(r[name]) for r in SAMPLE]
P = rows("patches.csv")
print(f"lights looked at: {len(CAT)}; counted: {len(SAMPLE)}; verdicts {dict(Counter(r['verdict'] for r in CAT))}")
print(f"patches: {len(P)}; patches with a counted light: {len({(r['patch']) for r in SAMPLE})}")
for name in ("nights_clearly_seen", "days_covered", "brightest_mag", "other_year_nights_checked"):
    print(f"{name}: {min(col(name))} to {max(col(name))}, median {st.median(col(name)):.2f}")
print("first seen:", min(r["first_seen"] for r in SAMPLE), "to", max(r["first_seen"] for r in SAMPLE))
print("rule re-applied to the photometry; counted lights that fail:", [r["name"] for r in SAMPLE if not passes(PHOT[r["nsc_dr2_id"]])],
      "; lights that pass but are not counted:", [(r["nsc_dr2_id"], r["reason"]) for r in CAT if r["counted"] == "no" and passes(PHOT[r["nsc_dr2_id"]])])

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
print(f"other years: {hit} of {win} light-seasons have two nights above 5 sigma")
E = [r for r in rows("empty_spots.csv") if float(r["misfit"]) < 4 and float(r["flux_err_nmgy"]) > 0]
s = [abs(float(r["flux_nmgy"]) / float(r["flux_err_nmgy"])) for r in E]
print(f"empty spots: {len(E):,} measurements around {len({r['nsc_dr2_id'] for r in E})} lights; above 4 sigma: {sum(x > 4 for x in s)}; largest {max(s):.2f}")

lead = next(r for r in SAMPLE if r["name"] == "DGB05-001")
print("lead:", lead["name"], lead["decam_name"], lead["ra_deg"], lead["dec_deg"])
for m, f, x, e, u in sorted(PHOT[lead["nsc_dr2_id"]]):
    print(f"  MJD {m:.3f} {f} {mag(x):.2f} +- {1.0857 * e / x:.2f} ({x / e:.1f} sigma)" if x > 3 * e else f"  MJD {m:.3f} {f} > {mag(3 * e + max(x, 0)):.2f}", u)
red = [p for p in sorted(PHOT[lead["nsc_dr2_id"]]) if p[4] == "own" and p[1] == "r"]
print(f"  red light grew {red[-1][2] / red[0][2]:.1f} times from MJD {red[0][0]:.1f} to {red[-1][0]:.1f}")
H = defaultdict(list)
for r in rows("lead_other_years.csv"):
    H[r["filter"]].append((float(r["flux_nmgy"]), float(r["flux_err_nmgy"])))
for f, v in sorted(H.items()):
    w = [1 / e**2 for _, e in v]
    x, e = sum(a * b for (a, _), b in zip(v, w)) / sum(w), sum(w) ** -0.5
    print(f"  other years added up, {f}: {x:.4f} +- {e:.4f} nanomaggies ({x / e:.1f} sigma, {len(v)} photos), 3-sigma limit {mag(max(x, 0) + 3 * e):.2f}" + (f", magnitude {mag(x):.2f}" if x > 0 else ""))
print("hot-body model of the lead, chi-squared by redshift:", [(r["redshift"], r["chi_squared"], r["absolute_mag"]) for r in rows("lead_hot_body.csv") if r["uv_drop"] == "True"])

fits = defaultdict(list)
for r in rows("supernova_shapes.csv"):
    fits[r["name"], float(r["redshift"])].append(r)
for (n, z), v in sorted(fits.items()):
    v.sort(key=lambda r: float(r["chi_squared"]))
    print(f"curves for {n} at redshift {z}: {len(v)} fitted, {v[0]['measurements']} measurements; best:", [(r["supernova_kind"], r["template"], float(r["chi_squared"]), r["absolute_mag_r"]) for r in v[:2]])
best = sorted((r for v in fits.values() for r in v if r["name"] == "DGB05-001"), key=lambda r: float(r["chi_squared"]))
print("best curves for the lead at any redshift:", [(r["supernova_kind"], r["template"], r["redshift"], r["chi_squared"], r["absolute_mag_r"]) for r in best[:6]])
for r in rows("galaxy_distances.csv"):
    if r["redshift_used"]:
        print("galaxy of", r["name"], "redshift", r["redshift_used"], r["source"], f"light travel {light_years(float(r['redshift_used'])):.1f} billion years")
tot = lambda c: sum(int(r[c]) for r in P)
print(f"dots {tot('dots'):,}; left after the last check {tot('not_a_camera_fault'):,}; made-up supernovae found {tot('fakes1000_found'):,} of {1000 * len(P):,}")
