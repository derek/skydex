"""How often does an ordinary star have a faint neighbour as close to the forecast place by luck?
Usage: python luck_test.py control_star_neighbours.csv"""
import sys, numpy as np, pandas as pd
d = pd.read_csv(sys.argv[1]); N = 509                   # stars searched, including those with no neighbour in the table
f = np.array([277., 232.]); found = np.array([245.0, 267.9]); lim = np.hypot(*(found-f)); d = d[d.neighbour_flux_ratio.between(.02, .15)]
def share(v, r): return d.control_star[np.hypot(d.neighbour_E_mas-v[0], d.neighbour_N_mas-v[1]) <= r].nunique()
for r in (lim, 100.):
    rot = [share(np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])@f, r) for a in np.arange(8)*np.pi/4]
    print(f'within {r:.0f} mas: {rot[0]} of {N} at the forecast place; {sum(rot)} of {8*N} over eight directions ({100*sum(rot)/8/N:.2f}%)')
