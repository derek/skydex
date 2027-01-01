"""Draws the entry's figure from tess_eclipses.csv and results.json (run analysis.py first). Needs matplotlib and Pillow."""
import json, os, sys, numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, ebmodel as eb
from matplotlib.patches import Circle
here = os.path.dirname(os.path.abspath(__file__)); R = json.load(open(os.path.join(here, 'results.json'))); d = pd.read_csv(os.path.join(here, 'tess_eclipses.csv'))
plt.rcParams.update({'font.size': 11, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.titlesize': 11})
BL, OR, GY = '#1f5fa8', '#c8501e', '#555555'; names = {9: 'Mar 2019', 35: 'Mar 2021', 62: 'Feb 2023', 110: 'Nov 2026'}
a = R['a_rsun'][0]; r1, r2 = R['r1_rsun'][0], R['r2_rsun'][0]
fig = plt.figure(figsize=(10, 7.4), layout='constrained'); top, bot = fig.subfigures(2, 1, height_ratios=[1, 1.15]); ax = top.subplots(1, 4, sharey=True)
x = np.linspace(-.2, .2, 800); m = eb.model(x, r1 / a, r2 / a, np.radians(R['inclination_deg'][0]), R['light_share_star1'][0], .22, .30)
for A, (s, g) in zip(ax, d.groupby('sector')):
    g = g[g.dt.abs() < .2]; A.plot(g.dt * 24, g.flux * 100, '.', ms=3, color=BL); A.plot(x * 24, m * 100, color=OR, lw=1.1); A.set_title(f'Sector {s}, {names[s]}', loc='left'); A.set_xticks([-4, -2, 0, 2, 4])
ax[0].set_ylabel('Light (% of normal)'); top.supxlabel('Hours from mid-eclipse', fontsize=11)
A, B = bot.subplots(1, 2, width_ratios=[1.3, 1]); P, e, w = R['period_d'][0], eb.E, np.radians(eb.W)
t = np.linspace(-22, 22, 4001); M = 2 * np.pi * t / P; E = M + .85 * e * np.sign(np.sin(M))
for _ in range(80): E -= (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
nu = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2)); rr = a * (1 - e * np.cos(E)); k = np.cos(nu + w) + e * np.cos(w)
A.axvline(R['t0_btjd'][0] - 1876.165, color=OR, lw=1.5); A.plot(t, eb.K1 * k, color=BL, lw=2); A.plot(t, -eb.K2 * k, '--', color=GY, lw=2)
A.text(9, -62, 'Star Aa', color=BL, ha='center'); A.text(9, 62, 'Star Ab', color=GY, ha='center'); A.text(1, -140, 'eclipses', color='#9a3a12'); A.set_ylim(-155, 120)
A.set_xlabel('Days from closest approach'); A.set_ylabel('Speed (km/s)'); A.set_title('Orbit published in 2020, from speeds alone', loc='left')
X, Y = rr * np.cos(nu + w), -rr * np.sin(nu + w); i = rr.argmin(); B.plot(X, Y, color='#8a8a8a', lw=1.2); B.add_patch(Circle((0, 0), r1, fc=BL, zorder=3)); B.add_patch(Circle((X[i], Y[i]), r2, fc=GY, zorder=3))
B.set_aspect('equal'); B.set_xlim(-62, 62); B.set_ylim(-32, 138); B.set_xlabel('Distance (solar radii)'); B.set_title('From above, star sizes to scale', loc='left')
B.annotate('eclipse, 12 solar radii', (X[i] + 2, Y[i]), xytext=(12, -24), fontsize=10, arrowprops=dict(arrowstyle='-', color='#8a8a8a')); B.annotate('', (-50, -28), xytext=(-50, -4), arrowprops=dict(arrowstyle='->')); B.text(-50, 0, 'Earth', ha='center', fontsize=10)
fig.savefig(sys.argv[1] if len(sys.argv) > 1 else 'figure.webp', dpi=130)
