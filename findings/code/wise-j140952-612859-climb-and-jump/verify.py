"""Recompute the numbers quoted for WISE J140952.47-612859.4 from the attached tables."""
from pathlib import Path
import csv, math, statistics as st

here = Path(__file__).parent
rows = lambda name: list(csv.DictReader(open(here / name)))

visits = [{k: float(v) for k, v in r.items()} for r in rows("neowise_visits.csv")]
quiet = {b: st.median(r[b] for r in visits[:5]) for b in ("w1", "w2")}
last = visits[-1]
print(f"quiet 2014-2016: W1 {quiet['w1']:.2f}, W2 {quiet['w2']:.2f}")
print(f"{last['year']:.2f}: W1 {last['w1']:.2f}, W2 {last['w2']:.2f}")

# Vega zero points in mJy and the wavelength range averaged for each band
bands = {"J": (1.15, 1.33, 1594e3), "H": (1.54, 1.78, 1024e3), "K": (2.05, 2.28, 666.7e3),
         "W1": (3.05, 3.8, 309540), "W2": (4.35, 5.0, 171787)}
before = {"J": 16.98, "H": 15.26, "K": 14.10, "W1": quiet["w1"], "W2": quiet["w2"]}  # JHK: VIRAC2, 2010-2015
spec = rows("spherex_fluxes.csv")
for epoch in ("2025", "early 2026", "late 2026"):
    for band, (lo, hi, zero) in bands.items():
        flux = [float(r["flux_mjy"]) for r in spec
                if r["epoch"] == epoch and lo < float(r["wavelength_um"]) < hi and float(r["flux_mjy"]) > 0]
        if flux:
            mag = -2.5 * math.log10(st.median(flux) / zero)
            rise = before[band] - mag
            print(f"{epoch:11s} {band:2s} {mag:6.2f} (n={len(flux):2d})  brighter by {rise:.2f} mag, x{10**(.4*rise):.0f}")

ks = [float(r["mag"]) for r in rows("ks_single_2010_2019.csv")]
print(f"2.15 um, 2010-2019: median {st.median(ks):.2f}, scatter {st.stdev(ks):.3f} mag, n={len(ks)}")
