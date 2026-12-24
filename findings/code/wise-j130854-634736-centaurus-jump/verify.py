"""Recompute the numbers quoted for WISE J130854.80-634736.1 from the attached tables (standard library only)."""
from pathlib import Path
import csv, math, statistics as st
here = Path(__file__).parent
rows = lambda n: list(csv.DictReader(open(here / n)))
neo = [(float(r["year"]), float(r["w1"]), float(r["w2"])) for r in rows("pick_neowise.csv")]
first, last, peak = neo[0], neo[-1], min(neo, key=lambda r: r[2]); jan22 = min(neo, key=lambda r: abs(r[0] - 2022.1))
for i, b in ((1, "3.4 um"), (2, "4.6 um")):
    d = first[i] - peak[i]
    print(f"NEOWISE {b}: {first[i]:.2f} ({first[0]:.1f}), {jan22[i]:.2f} ({jan22[0]:.1f}), peak {peak[i]:.2f} ({peak[0]:.1f}), {last[i]:.2f} ({last[0]:.1f}); rise to peak {d:.2f} mag, x{10**(.4*d):.1f}, of which {jan22[i]-peak[i]:.2f} after early 2022")
r = (first[1] - peak[1])/(first[2] - peak[2]); print(f"3.4 um rise over 4.6 um rise: {r:.2f}; clearing dust alone gives about 1.2 (0.55/0.45)")
c = 13.4; flux = lambda m: 10**(-.4*m) - 10**(-.4*c)  # take out a steady star of 13.4 mag, 4.1 arcsec away
d1 = 2.5*math.log10(flux(peak[1])/flux(first[1])); print(f"  with the light of the star 4.1 arcsec away removed at 3.4 um: {d1/(first[2]-peak[2]):.2f}")
v = rows("pick_vista.csv")
g = {}
for q in v:
    if q["band"] == "Ks": g.setdefault(round(float(q["year"])), []).append(float(q["pick_flux_mag15units"]))
m = {y: st.median(x) for y, x in sorted(g.items())}; print(f"VISTA Ks at the position, {sum(map(len, g.values()))} pictures: fainter than {15-2.5*math.log10(max(m.values())):.1f} in every year group {list(m)}")
spec = [(float(r["wavelength_um"]), float(r["year"]), float(r["flux_mjy"])) for r in rows("pick_spherex.csv")]
def band(lo, hi, zero, a, b):  # mean of medians in steps of 0.1 um
    s = []
    for i in range(round((hi - lo)*10)):
        f = [x for l, y, x in spec if lo + i*.1 <= l < lo + (i + 1)*.1 and a <= y < b]
        if f: s.append(st.median(f))
    return -2.5*math.log10(st.mean(s)/1000/zero)
for a, b in ((2025, 2025.8), (2025.8, 2026.3), (2026.3, 2027)):
    t = [y for l, y, f in spec if a <= y < b]
    print(f"SPHEREx {st.median(t):.2f} ({len(t)} images): 3.4 um {band(2.9, 3.8, 306.68, a, b):.2f}, 4.6 um {band(4.1, 5.0, 170.66, a, b):.2f}")
md = lambda lo, hi: st.median(f for l, y, f in spec if lo < l < hi)
print(f"Light left at 4.27 um (CO2 ice): {100*md(4.24,4.30)/st.mean([md(4.10,4.19), md(4.35,4.45)]):.0f}%; near 3.0 um (water ice): {100*md(2.95,3.15)/math.sqrt(md(2.4,2.65)*md(3.75,3.95)):.0f}%")
nb = rows("neighbours_neowise.csv")
print(f"{len(nb)} neighbours: first to last three half-years changed by at most {max(abs(float(r['w1_change'])) for r in nb):.2f} (3.4 um) and {max(abs(float(r['w2_change'])) for r in nb):.2f} (4.6 um)")
pt = rows("patches.csv")
for s in ("main", "bonus"):
    q = [r for r in pt if r["patch_set"] == s]; print(f"{s}: {len(q)} patches, {sum(int(r['stars_compared']) for r in q):,} stars, {sum(int(r['brightened']) for r in q)} brightened")
