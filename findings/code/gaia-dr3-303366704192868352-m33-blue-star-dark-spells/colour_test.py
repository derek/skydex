"""Gaia DR3 303366704192868352: was the light lost evenly in all colours?
Fits each period with (a) even dimming, (b) Milky Way dust (Cardelli et al. 1989, Rv 3.1), (c) Small Magellanic Cloud dust (Gordon et al. 2003 bar curve in the ultraviolet).
Values are the star's own light in percent of normal; the neighbours' fixed share (34% green, 39.9% red) is taken out. Swift values come from difference pictures and carry an extra 5.8% error, the scatter of the normal years.
Needs numpy. Run: python3 colour_test.py"""
import numpy as np
LAM = {'UVW2': 0.203, 'UVM2': 0.2246, 'UVW1': 0.258, 'U': 0.3467, 'g': 0.478, 'r': 0.642}  # effective wavelength, micrometres
DATA = {'fade Feb 2024': [('g', 63.5, 4.5), ('g', 74.7, 12.1), ('r', 37.8, 15.8)],
 'return Dec 2024': [('g', 81.7, 5.3), ('g', 75.6, 6.4), ('r', 79.2, 9.0), ('r', 89.7, 7.0), ('g', 71.8, 3.9), ('r', 78.4, 8.8)],
 'Oct-Nov 2025': [('UVW2', 21.1, 14.4),
                  ('UVM2', 20.4, 10.7),
                  ('UVW1', 17.0, 7.7),
                  ('U', 2.7, 11.4),
                  ('g', 25.9, 10.9),
                  ('r', 27.6, 26.0),
                  ('r', 22.8, 10.1),
                  ('g', 10.5, 17.9),
                  ('r', -9.0, 24.1),
                  ('g', 13.9, 6.7),
                  ('r', 1.7, 10.1),
                  ('g', 9.8, 6.7)],
 'mid Nov 2025-Mar 2026': [('g', 57.1, 8.9), ('r', 40.1, 12.1), ('g', 58.0, 5.3), ('r', 25.0, 15.8), ('g', 57.4, 12.0), ('r', 57.9, 11.6)]}
def ccm(l, rv=3.1):
    x = 1 / l
    if x < 3.3:
        y = x - 1.82
        a = np.polyval([.32999, -.7753, .01979, .72085, -.02427, -.50447, .17699, 1], y); b = np.polyval([-2.09002, 5.3026, -.62251, -5.38434, 1.07233, 2.28305, 1.41338, 0], y)
    else:
        a = 1.752 - .316 * x - .104 / ((x - 4.67) ** 2 + .341); b = -3.09 + 1.825 * x + 1.206 / ((x - 4.62) ** 2 + .263)
    return a + b / rv
def smc(l):
    x = 1 / l
    return ccm(l, 2.74) if x < 3.3 else (-4.959 + 2.264 * x + .389 * x * x / ((x * x - 4.6 ** 2) ** 2 + x * x)) / 2.74 + 1
T = np.linspace(.001, 1.2, 1200)
for period, v in DATA.items():
    y = np.array([q[1] for q in v]) / 100; e = np.array([q[2] for q in v]) / 100; print(period, len(v), "values")
    for name, f in (("even dimming", lambda l: 1), ("Milky Way dust", lambda l: ccm(l) / ccm(LAM["g"])), ("SMC dust", lambda l: smc(l) / smc(LAM["g"]))):
        k = np.array([f(LAM[q[0]]) for q in v]); c = (((y - T[:, None] ** k) / e) ** 2).sum(1); print(f"   {name:15s} green light left {100 * T[c.argmin()]:4.0f}%   chi2 {c.min():5.1f}")
