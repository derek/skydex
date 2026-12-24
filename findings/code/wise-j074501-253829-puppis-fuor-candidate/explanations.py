"""Recompute the numbers that test the ordinary explanations, from the attached tables (standard library only)."""
from pathlib import Path
import csv, math
here = Path(__file__).parent
rows = lambda n: list(csv.DictReader(open(here / n)))

# 1. Cold dust: AKARI 2006-07 against what the Herschel maps of November 2012 predict for AKARI (contrast over the surroundings, MJy/sr)
fir = rows("far_infrared.csv")
star = next(r for r in fir if r["source"] == "star")
print("Far-infrared light, AKARI 2006-07 against Herschel 2012")
for b in ("65", "90", "140"):
    # AKARI reads extended and faint point-like light low, so its scale comes from the six neighbours in the same map
    scale = sorted(float(r[f"seen_{b}"]) / float(r[f"expected_{b}"]) for r in fir if r["source"] != "star" and r[f"expected_{b}"] and float(r[f"expected_{b}"]) > 0)
    seen, err, full, without = (float(star[f"{k}_{b}"]) for k in ("seen", "error", "expected", "expected_without_star"))
    out = [f"  {b} um: neighbours seen/expected {scale[0]:.2f} to {scale[-1]:.2f}, star {seen/full:.2f}"]
    for s in (scale[0], scale[len(scale)//2]):
        now, before = (full - without) * s, seen - without * s
        out.append(f"rose at least {now / (before + 2*err):.1f} times (scale {s:.2f}, 2-sigma)" if before + 2*err > 0 else "no light left for the star")
    print("; ".join(out))

# 2. Titanium oxide in Gaia DR4 spectra (depth of the 710 nm band under a straight line between its edges)
g = rows("gaia_bands.csv")
print("Titanium oxide depth at 710 nm")
for kind in ("star", "FU Orionis", "pulsing star"):
    v = sorted(float(r["tio_710"]) for r in g if r["kind"] == kind)
    print(f"  {kind}: {len(v)} spectra, {v[0]:.2f} to {v[-1]:.2f}, middle {v[len(v)//2]:.2f}")
v = [r for r in g if r["kind"] == "pulsing star"]
print(f"  pulsing stars with a depth above 0.2: {sum(float(r['tio_710']) > .2 for r in v)} of {len(v)}")

# 3. Power before the rise (1999 to 2010), 1.2 to 500 um, at 5.6 kpc, with the 2006-07 far-infrared limits (1.1 Jy at 65 um, 1.6 Jy at 90 um)
#    and the cold dust of 2012 (10.7 K) left in full
um = [1.24, 1.66, 2.16, 3.35, 4.6, 11.56, 22.1, 65, 90, 160]
jy = [2.2e-4, 6.4e-4, 1.54e-3, .0184, .0261, .01508, .01053, 1.1, 1.6, 1.6]
L = 0
for a, b, f, h in zip(um, um[1:], jy, jy[1:]):   # power law between points
    p, q = f * 1e-26 * 2.998e14 / a, h * 1e-26 * 2.998e14 / b
    L += (q - p) / math.log(q / p) * math.log(b / a) if abs(q - p) > 1e-30 else p * math.log(b / a)
L *= 4 * math.pi * (5.6e3 * 3.0857e16)**2 / 3.828e26
print(f"Power before the rise: under about {L:.0f} Suns at 5.6 kpc (1.2 to 160 um)")
for M in (1000, 3000): print(f"  a giant of {M} Suns would have to be at least {5.6 * math.sqrt(M / L):.0f} kpc away")
