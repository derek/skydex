"""Recompute the numbers quoted for WISE J175512.92-255422.9 from the attached tables."""
from pathlib import Path
import csv, math, statistics as st

here = Path(__file__).parent
rows = lambda name: list(csv.DictReader(open(here / name)))
num = lambda r, *k: [float(r[x]) for x in k]

# VISTA Ks before the rise: weighted mean of the nights before 2018, error widened by the scatter
night = [num(r, "year", "flux_vega", "flux_err") for r in rows("pick_vista.csv") if r["band"] == "Ks"]
pre = [r for r in night if r[0] < 2017.9]
w = [1 / e**2 for _, _, e in pre]
mean = sum(f * a for (_, f, _), a in zip(pre, w)) / sum(w)
chi = math.sqrt(sum(((f - mean) / e)**2 for _, f, e in pre) / (len(pre) - 1))
err = max(1, chi) / math.sqrt(sum(w))
before, limit = -2.5 * math.log10(mean), -2.5 * math.log10(mean + 3 * err)
print(f"Ks 2010-2017: {before:.2f} (3-sigma bright limit {limit:.2f}), {len(pre)} nights")
for y, f, e in night:
    if y > 2017.9: print(f"Ks {y:.2f}: {-2.5 * math.log10(f):.2f}  ({f / e:.0f} sigma)")

# NEOWISE
for r in rows("pick_neowise.csv"): print("NEOWISE", r["year"], r["w1"], r["w2"])

# SPHEREx 2025-2026: median flux in each band; error = rms of the same fit at six empty places
bands = {"H": (1.54, 1.78, 1024e3), "K": (2.03, 2.28, 666.7e3), "W1": (3.1, 3.8, 309540), "W2": (4.35, 5.0, 171787)}
spec = [num(r, "wavelength_um", "flux_mjy") for r in rows("pick_spherex.csv")]
empty = {}
for r in rows("spherex_empty_places.csv"): empty.setdefault(r["place"], []).append(num(r, "wavelength_um", "flux_mjy"))
def med(s, lo, hi): return st.median(f for l, f in s if lo < l < hi and not 4.62 < l < 4.72)
now = {}
for b, (lo, hi, z) in bands.items():
    f = med(spec, lo, hi); s = math.sqrt(st.mean(med(e, lo, hi)**2 for e in empty.values()))
    now[b] = [-2.5 * math.log10(x / z) for x in (f, f - s)]
    print(f"SPHEREx {b}: {f:.1f} +- {s:.1f} mJy = {now[b][0]:.2f} mag")
print(f"K rise: {before - now['K'][0]:.1f} mag, x{10**(.4 * (before - now['K'][0])):.0f}; at least {limit - now['K'][1]:.1f} mag, x{10**(.4 * (limit - now['K'][1])):.0f}")
print(f"W2 rise: at least {12.968 - now['W2'][0]:.1f} mag (GLIMPSE 4.5 um source includes a neighbour)")
