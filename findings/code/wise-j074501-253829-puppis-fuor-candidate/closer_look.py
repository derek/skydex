"""Recompute the closer-look numbers for WISE J074501.11-253829.6 from the attached tables (standard library only)."""
from pathlib import Path
import csv, math
here = Path(__file__).parent
rows = lambda n: list(csv.DictReader(open(here / n)))

# 1. The cloud: light in a 2 arcsec circle 6.5 arcsec south of the star, minus the same circle to the north (stray starlight)
print("Cloud south of the star (common units per band)")
z = {}
for r in rows("cloud_light.csv"):
    if not r["S6"]: continue
    net, err = float(r["S6"]) - float(r["N6"]), math.sqrt(2) * float(r["err"])
    print(f"  {r['band']:>2} {r['yr']}: {net:8.0f} +- {err:4.0f}   {1000*net/float(r['star']):6.1f} thousandths of the star")
    if r["band"] == "z": z[r["yr"]] = (net, err)
now = z["2017.05"][0]
for y in ("2010.24", "2011.87"):
    print(f"  a cloud as bright as in 2017 would have stood out by {(now - z[y][0])/z[y][1]:.1f} times the noise in {y}")

# 2. Spectrum, 0.95 to 2.42 um: each comparison may be dimmed by any amount of dust (law: wavelength to the power -1.6 to -2.2)
s = rows("spectra_compared.csv")
def fit(col):
    best = None
    for al in (1.6, 1.8, 2.0, 2.2):
        n = a = b = c = d = 0; P = []
        for r in s:
            x = -(float(r["wavelength_um"])/2.16)**-al; y = float(r["pick_mag"]) - float(r[col]); w = 1/(float(r["pick_err"])**2 + .045**2)
            P.append((x, y, w)); n += w; a += w*x; b += w*x*x; c += w*y; d += w*x*y
        k = (n*d - a*c)/(n*b - a*a); q = (c - k*a)/n; chi = sum(w*(y - q - k*x)**2 for x, y, w in P)
        if best is None or chi < best[0]: best = (chi, k, al)
    return best
print(f"Spectrum against comparisons ({len(s)} points, 4.5% error floor)")
for c, n in (("gaia18dvy_mag", "Gaia18dvy, a known FU Orionis star"), ("m4_dwarf_mag", "M4 dwarf"), ("m7_giant_mag", "M7 giant HD 108849")):
    x, k, al = fit(c); print(f"  {n}: misfit {x:.0f} for {len(s)-2} degrees of freedom, extra dust {k:.2f} mag at K")

# 3. Motion expected for something on a circular orbit in the Galaxy (R0 8.18 kpc, 229 km/s; Sun 11.1, 12.24, 7.25 km/s)
l, b = math.radians(241.6431), math.radians(-.6556); R0, T0 = 8.18, 229.
print("Expected motion on a circular orbit (seen: 75.95 +- 3.70 km/s in Gaia DR4)")
for D in (2, 4, 5.6, 8, 15):
    R = math.sqrt(R0**2 + D*D - 2*R0*D*math.cos(l)); v = (T0/R - T0/R0)*R0*math.sin(l) - (11.1*math.cos(l) + 12.24*math.sin(l)) - 7.25*math.sin(b)
    print(f"  {D:>4} kpc: {v:4.0f} km/s")

# 4. How far a red giant would have to be to look as faint as the star did in 1999 (K 14.09)
for M, A in ((-5, 2), (-5, .9), (-6, .9)):
    print(f"  giant of absolute K {M}, {A} mag of dust at K: {10**((14.09 - A - M + 5)/5)/1000:.0f} kpc")
