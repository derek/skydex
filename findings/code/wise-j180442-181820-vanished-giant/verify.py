"""Recomputes the numbers quoted in the entry from the tables beside this file."""
import numpy as np
import pandas as pd
from pathlib import Path
D = Path(__file__).parent
NORMAL = {"J": 10.822, "H": 9.132, "Ks": 8.320}  # 2MASS, May 1999
v = pd.read_csv(D/"pick_vista.csv")
print("VISTA pictures:", len(v), dict(v.band.value_counts()))
for band, normal in NORMAL.items():
    m = v[(v.band == band) & v.year.between(2017.4, 2017.7)].mag.median()
    print(f"2017 {band}: {m:.2f}, fade {m - normal:.2f} mag, {10**(0.4*(m - normal)):.0f} times")
for y in (2016, 2017, 2018, 2019):
    m = v[(v.band == "Ks") & v.year.between(y, y + 1)].mag.median()
    print(f"{y} Ks: {m:.2f}, {100*10**(-0.4*(m - NORMAL['Ks'])):.2f} per cent of normal light")
n = pd.read_csv(D/"neighbours_vista.csv")
print("neighbours: largest scatter between pictures", round(n.sd.max(), 3), "mag; largest 2016 to 2019 change", round((n.ks2016 - n.ks2019).abs().max(), 3))
a = pd.read_csv(D/"pick_all_brightness.csv")
print(a[~a.source.str.contains("VISTA")][["year", "band", "mag", "dimming_mag", "kind", "source"]].to_string(index=False))
s = pd.read_csv(D/"pick_spherex.csv")
s = s[s.wavelength_um.between(4.4, 4.8)]
for lo, hi in ((2025, 2026), (2026, 2026.45), (2026.45, 2027)):  # three visits
    f = s[s.year.between(lo, hi)].flux_mjy
    print(f"SPHEREx {lo} to {hi}: {len(f)} images, 4.4 to 4.8 um, magnitude {-2.5*np.log10(f.median()/171787):.2f} (WISE W2 zero point; 7.98 in 2010)")
