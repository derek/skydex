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
w = pd.read_csv(D/"neowise_exposures.csv")
w["visit"] = ((2000 + (w.mjd - 51544.5)/365.25)*2).round()/2
flux = lambda mag: 10**(-0.4*mag)
for band, normal in (("w1", 7.92), ("w2", 7.95)):
    m = w.groupby("visit")[band].median()
    blend = m[[2015, 2015.5, 2016, 2017, 2017.5, 2018, 2018.5, 2019]].median()  # steady light of close neighbours while the star was gone
    for visit, name in ((2019.5, "September 2019"), (2020.0, "March 2020")):
        print(f"NEOWISE {band} {name}: {-2.5*np.log10(flux(m[visit]) - flux(blend)) - normal:.2f} mag below normal, neighbours taken off")
f = a[a.band.isin(["z (Pan-STARRS)", "y (Pan-STARRS)", "i (Pan-STARRS)"]) & a.year.between(2013, 2015)]
slope, zero = np.polyfit(f.year, f.dimming_mag, 1)
print(f"fade: {slope:.1f} mag a year, starting near {-zero/slope:.1f}")
i = pd.read_csv(D/"pick_ztf_i.csv")
i = i.groupby(np.floor(i.mjd)).mag.median()
normal_i = i[i.index > 60000].median()
for lo, hi in ((58980, 59000), (59040, 59065)):
    k = i[(i.index >= lo) & (i.index <= hi)]
    print(f"2020 dip: MJD {k.idxmax():.0f}, {k.max() - normal_i:.2f} mag below normal in i")
g = pd.read_csv(D/"leftover_infrared.csv"); e = pd.read_csv(D/"leftover_empty_places.csv")
for um in (3.4, 4.6):
    k = g[(g.band_um == um) & g.year.between(2014.5, 2019.5)].percent
    print(f"dark years, {um} um: {k.min():.1f} to {k.max():.1f} per cent of normal light left, median {k.median():.1f}")
print(f"empty places: at most {e[['w1', 'w2']].max().max():.2f} per cent")
