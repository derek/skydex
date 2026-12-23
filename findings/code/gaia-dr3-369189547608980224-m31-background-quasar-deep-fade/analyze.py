"""Every number quoted in the entry, from the attached tables. Needs numpy and pandas."""
import os
import numpy as np
import pandas as pd

here = os.path.dirname(os.path.abspath(__file__))
z = pd.read_csv(os.path.join(here, "ztf_measurements.csv"))
z["year"] = 2000 + (z.mjd - 51544.5) / 365.25
P, E = "percent_of_2018_2020", "percent_error"


def mean(q):
    w = 1 / (q[E] ** 2 + 4)
    m = np.average(q[P], weights=w)
    c = max(1, ((q[P] - m) ** 2 * w).sum() / (len(q) - 1)) ** 0.5
    return m, c / w.sum() ** 0.5


spans = [("Jun 2018-Jun 2020", 2018, 2020.5), ("Jul-Dec 2020", 2020.5, 2021), ("Jul-Dec 2021", 2021.5, 2022), ("2022", 2022, 2023),
         ("Jul 2023-Jan 2024", 2023.5, 2024.3), ("May 2024-Jan 2025", 2024.3, 2025.3), ("Jun 2025-Jan 2026", 2025.3, 2026.5),
         ("faint, Jul 2023-Jan 2025", 2023.5, 2025.3)]
print("ZTF, percent of the June 2018 to June 2020 average;", len(z), "photos")
faint = {}
for name, a, b in spans:
    out = []
    for band in "gri":
        q = z[(z.band == band) & (z.year >= a) & (z.year < b)]
        if len(q) > 2:
            m, e = mean(q)
            faint[band] = m
            out.append(f"{band} {m:.1f} +/- {e:.1f} ({-2.5 * np.log10(m / 100):.2f} mag, {len(q)} photos)")
    print(f"  {name:26s}", "; ".join(out))
    if name.startswith("faint"):
        final = dict(faint)

print("\nLas Cumbres stacks, percent of the ZTF 2018 to 2020 average")
print(pd.read_csv(os.path.join(here, "las_cumbres_by_period.csv")).to_string(index=False))

q = pd.read_csv(os.path.join(here, "quasar_comparison.csv"), dtype={"Name": str}).dropna(subset=["dr"]).sort_values("dr")
print("\nQuasars with an emission line and ZTF r light curves in both spans (this one included):", len(q))
print(q[["Name", "z", "dr"]].tail(3).to_string(index=False))


def ccm(micron, rv=3.1):
    """Cardelli, Clayton and Mathis 1989 extinction, A(wavelength)/A(V)"""
    x = 1 / micron
    if x > 3.3:
        return 1.752 - .316 * x - .104 / ((x - 4.67) ** 2 + .341) + (-3.09 + 1.825 * x + 1.206 / ((x - 4.62) ** 2 + .263)) / rv
    y = x - 1.82
    a = np.polyval([.32999, -.7753, .01979, .72085, -.02427, -.50447, .17699, 1], y)
    b = np.polyval([-2.09002, 5.3026, -.62251, -5.38434, 1.07233, 2.28305, 1.41338, 0], y)
    return a + b / rv


def smc(micron):
    """Small Magellanic Cloud bar curve, points of Gordon et al. 2003, straight lines between"""
    return np.interp(micron, [.2, .2174, .231, .239, .263, .276, .296, .330, .367, .440, .55],
                     [3.6, 3.161, 3.0, 2.947, 2.661, 2.428, 2.22, 2.0, 1.672, 1.374, 1.0])


print("\nDust test at z = 1.2962: hide green light down to %.1f%%" % final["g"])
for name, k in (("Milky Way", ccm), ("SMC", smc)):
    a = {b: k(w / 2.2962) for b, w in (("g", .4746), ("r", .6366), ("i", .7829))}
    ag = -2.5 * np.log10(final["g"] / 100)
    print(f"  {name} dust leaves r {100 * 10 ** (-.4 * ag * a['r'] / a['g']):.0f}%, i {100 * 10 ** (-.4 * ag * a['i'] / a['g']):.0f}%"
          f"; measured r {final['r']:.1f}%, i {final['i']:.1f}%")
