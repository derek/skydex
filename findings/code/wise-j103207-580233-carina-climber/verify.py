"""Recompute the numbers quoted for WISE J103207.80-580233.7 from the attached tables (standard library only)."""
from pathlib import Path
import csv, math, statistics as st
here = Path(__file__).parent
rows = lambda n: list(csv.DictReader(open(here / n)))
neo = [(float(r["year"]), float(r["w1"]), float(r["w2"])) for r in rows("pick_neowise.csv")]
first, last = neo[0], neo[-1]
for i, b in ((1, "3.4 um"), (2, "4.6 um")):
    d = first[i] - last[i]
    print(f"NEOWISE {b}: {first[i]:.2f} ({first[0]:.1f}) to {last[i]:.2f} ({last[0]:.1f}), {d:.2f} mag, x{10**(.4*d):.1f}")
print(f"ratio of the rises (3.4 / 4.6 um): {(first[1]-last[1])/(first[2]-last[2]):.2f}")
ks = [float(r["ks"]) for r in rows("pick_vista.csv")]
print(f"VISTA Ks 2018-2019: {min(ks):.2f} to {max(ks):.2f}, median {st.median(ks):.2f}, {len(ks)} pictures")
spec = [(float(r["wavelength_um"]), float(r["year"]), float(r["flux_mjy"])) for r in rows("pick_spherex.csv")]
def mag(lo, hi, zero, a=0, b=9999):
    f = [x for l, y, x in spec if lo < l < hi and a <= y < b]
    return -2.5*math.log10(st.median(f)/1000/zero), len(f)
k, n = mag(2.05, 2.28, 666.7)
print(f"SPHEREx 2.05-2.28 um: {k:.2f} ({n} images), rise {st.median(ks)-k:.1f} mag, x{10**(.4*(st.median(ks)-k)):.0f}; from the brightest VISTA picture {min(ks)-k:.1f} mag, x{10**(.4*(min(ks)-k)):.0f}")
def syn(a, b):  # mean of medians in steps of 0.1 um over 4.1-5.0 um
    v = []
    for i in range(9):
        f = [x for l, y, x in spec if 4.1+i*.1 <= l < 4.2+i*.1 and a <= y < b]
        if f: v.append(st.median(f))
    return -2.5*math.log10(st.mean(v)/1000/170.66)
for a, b in ((2025, 2025.9), (2025.9, 2026.3), (2026.3, 2027)):
    print(f"SPHEREx 4.6 um band, {st.median(y for l, y, x in spec if a <= y < b):.2f}: {syn(a, b):.2f}")
nb = rows("neighbours_neowise.csv")
print(f"{len(nb)} neighbours: range up to {max(float(r['w1_range']) for r in nb):.2f} (3.4 um) and {max(float(r['w2_range']) for r in nb):.2f} (4.6 um)")
