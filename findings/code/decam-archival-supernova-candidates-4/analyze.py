#!/usr/bin/env python3
"""Every measured number quoted in the entry, from the tables in this folder. Standard library only."""
import csv, math, os, statistics as st
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
rows = lambda n: list(csv.DictReader(open(os.path.join(HERE, n), encoding="utf-8")))
CAT = rows("catalog.csv")
SAMPLE = [r for r in CAT if r["counted"] == "yes"]
col = lambda name: [float(r[name]) for r in SAMPLE]

print(f"lights looked at: {len(CAT)}; counted: {len(SAMPLE)}; in {len({r['patch'] for r in SAMPLE})} of {len(rows('patches.csv'))} patches")
for name in ("nights_seen", "days_covered", "brightest_mag"):
    print(f"{name}: {min(col(name))} to {max(col(name))}, median {st.median(col(name))}")
print("first seen:", min(r["first_seen"] for r in SAMPLE), "to", max(r["first_seen"] for r in SAMPLE))
print("not counted:", sorted((r["nsc_dr2_id"], r["verdict"], r["reason"]) for r in CAT if r["counted"] != "yes"))

lead = SAMPLE[0]
print("lead:", lead["name"], lead["decam_name"], lead["ra_deg"], lead["dec_deg"], "galaxy offset", lead["galaxy_offset_arcsec"], "arcsec, r", lead["galaxy_r_mag"], "redshift", lead["galaxy_redshift"], lead["ztf_name"])
for r in rows("photometry.csv"):
    if r["id"] == lead["nsc_dr2_id"]:
        print(f"  {r['date']} {r['f']} " + (f"{float(r['mag']):.2f} +- {float(r['mag_err']):.2f}" if r["mag"] else f"> {float(r['lim3']):.2f}"), r["kind"])
for r in rows("ztf_detections.csv"):
    print(f"  ZTF MJD {float(r['mjd']):.2f} g {float(r['magpsf']):.2f} +- {float(r['sigmapsf']):.2f} at {r['ra']} {r['dec']}")


def dist_mod(z, h0=70.0, om=0.3, n=2000):
    g = lambda x: 1 / math.sqrt(om * (1 + x) ** 3 + 1 - om)
    s = sum((g(z * k / n) + g(z * (k + 1) / n)) / 2 * z / n for k in range(n))
    return 5 * math.log10((1 + z) * 299792.458 / h0 * s * 1e5), 299792.458 / h0 * s / (1 + z) * math.pi / 648000 * 1e3


mu, kpc = dist_mod(0.120)
print(f"distance modulus at redshift 0.120: {mu:.2f}; {kpc:.2f} kpc per arcsec; offset {kpc * float(lead['galaxy_offset_arcsec']):.1f} kpc")
q = sorted(rows("lead_shapes.csv"), key=lambda r: float(r["chi2"]))
print(f"curves tried: {len(q)}; best four:", [(r["template"], r["kind"], float(r["chi2"]), r["peak_abs_r"]) for r in q[:4]], "measurements:", len(rows("lead_fit_data.csv")))

E = [r for r in rows("empty_spots.csv") if float(r["chi"]) < 4 and float(r["err"]) > 0]
sn = defaultdict(list)
for r in E:
    sn[r["id"]].append(abs(float(r["flux"]) / float(r["err"])))
allsn = [x for v in sn.values() for x in v]
print(f"empty spots: {len(allsn)} measurements around {len(sn)} lights; above 4 sigma: {sum(x > 4 for x in allsn)}; above 5 sigma: {sum(x > 5 for x in allsn)}")
print("  per light, above 4 sigma:", {k: sum(x > 4 for x in v) for k, v in sn.items() if sum(x > 4 for x in v)})
L = [float(r["flux"]) / float(r["err"]) for r in E if r["id"] == lead["nsc_dr2_id"]]
print(f"  lead: {len(L)} measurements, scatter {st.pstdev(L):.2f} sigma, largest {max(map(abs, L)):.2f}")

P = rows("patches.csv")
print("planted fakes: 30 per patch:", sum(int(r["fakes30_found"]) for r in P), "of", 30 * len(P), "; 1000 per patch:", sum(int(r["fakes1000_found"]) for r in P), "of", 1000 * len(P))
first = [k for k in P[0] if k.startswith("objects")][0]
last = [k for k in P[0] if k.startswith("(g)")][0]
print("short-lived dots:", sum(int(r[first]) for r in P), "; left after every check:", sum(int(r[last]) for r in P))
