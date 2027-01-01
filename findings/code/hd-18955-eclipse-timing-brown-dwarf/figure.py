"""Draws the entry's figure from the tables in this folder (run analysis.py first). Needs matplotlib and Pillow."""
import os, sys, numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
here = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: pd.read_csv(os.path.join(here, f))
plt.rcParams.update({'font.size': 11, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.titlesize': 12, 'axes.titlelocation': 'left'})
BL, OR, GY = '#1f5fa8', '#c8501e', '#555555'
e, c, m, g, s = rd('eclipse_chart.csv'), rd('eclipse_times.csv'), rd('model_clock.csv'), rd('gaia_sway.csv'), rd('sway_curve.csv')
fig, ax = plt.subplots(3, 1, figsize=(9.5, 11.5), layout='constrained')
for (k, d), col, mk in zip(e.groupby('eclipse', sort=False), (GY, OR, BL), 'osD'):
    ax[0].plot(d.hours_from_steady_clock, d.light * 100, mk, ms=3.5, color=col, label=k); ax[0].plot(d.hours_from_steady_clock, d.model * 100, color=col, lw=1)
ax[0].axvline(0, color=GY, ls=':', lw=1); ax[0].set_xlim(-3, 4.6); ax[0].set_xlabel('Hours from the time a steady clock gives'); ax[0].set_ylabel('Light (% of normal)'); ax[0].legend(frameon=False, loc='lower right', markerscale=2); ax[0].set_title('Star A hidden three times: the 2020 eclipse comes 24 minutes late')
for k, ls, n in ((0, '-', 'star A hidden'), (1, ':', 'star B hidden')):
    d = m[m.kind == k]; ax[1].plot(d.year, d['min'], ls, color=OR, lw=1.7, label='Model, ' + n); d = c[c.kind == n]; ax[1].plot(d.year, d.minutes_off_steady_clock, 'os'[k], ms=8, color=BL, label='Measured, ' + n)
d = c[c.sector == 31]; ax[1].plot(d.year, d.forecast_without_sector31_min, 'D', ms=15, mfc='none', mec='black', label='Forecast without sector 31'); ax[1].axhline(0, color=GY, ls='--', lw=1)
ax[1].set_ylim(-37, 62); ax[1].set_xlim(2018, 2028.9); ax[1].legend(frameon=False, ncols=3, loc='upper center'); ax[1].set_ylabel('Minutes late (+) or early (\u2212)'); ax[1].set_title('The eclipse clock')
d = g[g.used_in_picture]; ax[2].errorbar(2015.5 + (d.bjd - 2457206.375) / 365.25, d.sway_mas, d.err_mas, fmt='o', ms=4.5, color=BL, ecolor='#9db8d8', lw=1, label='Gaia DR4 visits, the pair\'s own orbit taken off'); ax[2].plot(s.year, s.sway_mas, color=OR, lw=1.8, label='Same model'); ax[2].axhline(0, color=GY, ls='--', lw=1)
ax[2].set_ylim(-.95, 1.0); ax[2].legend(frameon=False, ncols=2, loc='upper center'); ax[2].set_ylabel('Sway (milliarcseconds)'); ax[2].set_xlabel('Year'); ax[2].set_title('The pair sways in step')
fig.savefig(sys.argv[1] if len(sys.argv) > 1 else 'figure.webp', dpi=110)
