"""Recompute the numbers quoted for WISE J095756.78-575653.5 from the attached tables (standard library only)."""
from pathlib import Path
import csv, math, statistics as st
here = Path(__file__).parent
rows = lambda n: list(csv.DictReader(open(here / n)))
neo = [(float(r["year"]), float(r["w1"]), float(r["w2"])) for r in rows("pick_neowise.csv")]
first, last = neo[0], neo[-1]; jan22 = min(neo, key=lambda r: abs(r[0] - 2022.0))
for i, b in ((1, "3.4 um"), (2, "4.6 um")):
    d = first[i] - last[i]
    print(f"NEOWISE {b}: {first[i]:.2f} ({first[0]:.1f}), {jan22[i]:.2f} ({jan22[0]:.1f}), {last[i]:.2f} ({last[0]:.1f}); rise {d:.2f} mag, x{10**(.4*d):.1f}, of which {jan22[i]-last[i]:.2f} after January 2022")
ks = {}
for r in rows("pick_vista.csv"):
    if r["band"] == "Ks": ks.setdefault(r["year"], []).append(float(r["mag"]))
ks = [st.median(v) for v in ks.values()]
print(f"VISTA Ks 2018-2019: {min(ks):.2f} to {max(ks):.2f} on {len(ks)} dates, median {st.median(ks):.2f}")
spec = [(float(r["wavelength_um"]), float(r["year"]), float(r["flux_mjy"])) for r in rows("pick_spherex.csv")]
def flux(lo, hi, a=0, b=9999):
    return st.median(f for l, y, f in spec if lo <= l < hi and a <= y < b)
mag = lambda f, zero: -2.5*math.log10(f/1000/zero)
def band(lo, hi, zero, a=0, b=9999):  # mean of medians in steps of 0.1 um
    v = []
    for i in range(round((hi - lo)*10)):
        f = [x for l, y, x in spec if lo + i*.1 <= l < lo + (i + 1)*.1 and a <= y < b]
        if f: v.append(st.median(f))
    return mag(st.mean(v), zero)
for a, b in ((2025, 2025.75), (2025.75, 2026.25), (2026.25, 2027), (0, 9999)):
    t = st.median(y for l, y, f in spec if a <= y < b)
    print(f"SPHEREx {'all dates' if a == 0 else format(t, '.2f')}: 2.15 um {mag(flux(2.05, 2.28, a, b), 666.8):.2f}, 3.4 um {band(2.9, 3.8, 306.68, a, b):.2f}, 4.6 um {band(4.1, 5.0, 170.66, a, b):.2f}")
q = [r for r in neo if 2017.9 < r[0] < 2019.6]
now = (mag(flux(2.05, 2.28), 666.8), band(2.9, 3.8, 306.68), band(4.1, 5.0, 170.66))
was = (st.median(ks), st.median(r[1] for r in q), st.median(r[2] for r in q))
print("Rise from 2018-2019 to 2025-2026 at 2.15, 3.4, 4.6 um:", ", ".join(f"{a - b:.1f}" for a, b in zip(was, now)), "mag")
print(f"Clearing dust that gives {was[0]-now[0]:.1f} at 2.15 um gives {.55*(was[0]-now[0]):.1f} and {.45*(was[0]-now[0]):.1f} (extinction ratios 0.55 and 0.45)")
nb = rows("neighbours_neowise.csv")
print(f"{len(nb)} neighbours: range up to {max(float(r['w1_range']) for r in nb):.2f} (3.4 um) and {max(float(r['w2_range']) for r in nb):.2f} (4.6 um)")
pt = rows("patches.csv")
for s in sorted({r["patch_set"] for r in pt}, reverse=True):
    g = [r for r in pt if r["patch_set"] == s]; print(f"{s}: {len(g)} patches, {sum(int(float(r['stars_compared'])) for r in g):,} stars, {sum(int(float(r['brightened'])) for r in g)} brightened")
