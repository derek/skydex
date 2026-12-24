"""Recompute the numbers quoted for WISE J074501.11-253829.6 from the attached tables (standard library only)."""
from pathlib import Path
import csv, statistics as st
here = Path(__file__).parent
rows = lambda n: list(csv.DictReader(open(here / n)))
h = [(float(r["year"]), float(r["w1"]), float(r["w2"]), r["source"]) for r in rows("pick_history.csv")]
old = [r for r in h if r[3] == "WISE"]; neo = [r for r in h if r[3] == "NEOWISE"]; spx = [r for r in h if r[3] == "SPHEREx"]
for i, b in ((1, "3.4 um"), (2, "4.6 um")):
    o = st.mean(r[i] for r in old); d = o - neo[0][i]; s = st.mean(r[i] for r in spx)
    print(f"{b}: {o:.2f} (2010), {neo[0][i]:.2f} ({neo[0][0]:.1f}), {neo[-1][i]:.2f} ({neo[-1][0]:.1f}), {s:.2f} (SPHEREx 2025-26); rise by {neo[0][0]:.1f}: {d:.2f} mag, x{10**(.4*d):.1f}; still up {o-s:.2f} mag")
p = [(float(r["yr"]), r["band"], float(r["mag"])) for r in rows("pick_panstarrs.csv")]
z = lambda a, b, f: st.mean(m for y, k, m in p if a < y < b and k == f)
for f, a, b in (("z", (2010, 2011), (2013.5, 2014)), ("y", (2010, 2011), (2013.5, 2014)), ("i", (2011, 2011.2), (2013, 2013.2))):
    x, y = z(*a, f), z(*b, f); print(f"Pan-STARRS {f}: {x:.2f} ({a[0]}-{a[1]}) to {y:.2f} ({b[0]}-{b[1]}); {x-y:.2f} mag, x{10**(.4*(x-y)):.0f}")
print("Pan-STARRS z, season by season:", [(round(y, 2), round(m, 2)) for y, k, m in sorted(p) if k == "z"])
d = {r["band"]: r for r in rows("dust_test.csv")}
rise = {k: float(v["before"]) - float(v["now_spherex"]) for k, v in d.items()}; law = {k: float(v["dust_law_relative_to_K"]) for k, v in d.items()}
print("Rise per band, 1999 (J, H, K) or 2010 (3.4, 4.6 um) to 2025-26:", {k: round(v, 2) for k, v in rise.items()})
print("If the K rise were all clearing dust:", {k: round(law[k]*rise["K"], 2) for k in rise})
print(f"Dust that the colours allow to have cleared at K: {(rise['J']-rise['K'])/(law['J']-1):.2f} mag from J-K, {(rise['H']-rise['K'])/(law['H']-1):.2f} from H-K, of {rise['K']:.2f}")
s = [(float(r["wavelength_um"]), float(r["pick"])) for r in rows("spectrum_binned_with_neighbour.csv") if int(r["images"]) >= 3]
m = lambda a, b: st.median(f for l, f in s if a < l < b)
print(f"Light at 4.27 um (CO2 ice) against the level on both sides: {100*m(4.25,4.30)/st.mean([m(4.05,4.15), m(4.35,4.45)]):.0f}%; near 3.0 um (water ice): {100*m(2.95,3.10)/st.mean([m(2.7,2.8), m(3.45,3.6)]):.0f}%")
n = [r for r in rows("neighbours_2010_to_now.csv") if r["w1_24"] and r["w1_10"] and r["w2_10"] and r["w2_24"] and float(r["distance_arcsec"]) > 5]
print(f"{len(n)} neighbours, 2010 to 2024: changed by at most {max(abs(float(r['w1_10'])-float(r['w1_24'])) for r in n):.2f} (3.4 um) and {max(abs(float(r['w2_10'])-float(r['w2_24'])) for r in n):.2f} (4.6 um); typical {st.median(abs(float(r['w1_10'])-float(r['w1_24'])) for r in n):.2f} and {st.median(abs(float(r['w2_10'])-float(r['w2_24'])) for r in n):.2f}")
t = rows("patches.csv")
for k in ("main", "bonus"):
    q = [r for r in t if r["patch_set"] == k]; print(f"{k}: {len(q)} patches, {sum(int(r['stars_compared']) for r in q):,} stars compared, {sum(int(r['checked_against_2010']) for r in q)} checked against 2010, {sum(int(r['brighter_since_2010']) for r in q)} brighter since")
