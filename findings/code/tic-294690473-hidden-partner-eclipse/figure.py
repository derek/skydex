"""Draws the four-panel figure from the tables and results.json beside it: python3 figure.py out.png (numpy, pandas, matplotlib)."""
import json, os, sys
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from analysis_model import speed, dip_shape
H = os.path.dirname(os.path.abspath(__file__)) + "/"; r = json.load(open(H + "results.json")); B, O, K = "#1f5fa8", "#b8460e", "#1f2933"
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False, "axes.titlelocation": "left", "axes.titlesize": 11, "legend.frameon": False})
f, a = plt.subplots(2, 2, figsize=(9.5, 7), layout="constrained"); t0 = r["middle_btjd"][1]
d = pd.read_csv(H + "tess_dip.csv"); x = (d.btjd - t0) * 24; m = dip_shape(d.btjd.values, r); X = np.c_[np.ones(len(d)), d.btjd - t0, (d.btjd - t0)**2, -m]; c = np.linalg.lstsq(X, d.light, rcond=None)[0]; base = X[:, :3] @ c[:3]
a[0, 0].plot(x, 100 * (d.light / base - 1), ".", c=K, ms=4); g = np.linspace(-12, 12, 500); a[0, 0].plot(g, -100 * c[3] / c[0] * dip_shape(t0 + g / 24, r), c=O, lw=2); a[0, 0].set(xlim=(-12, 12), xlabel="Hours from BTJD 4148.494", ylabel="Light of star B (%)", title="a  The one dip (TESS sector 102)")
s = pd.read_csv(H + "gaia_speeds.csv"); q = [r["gaia_only"][n][0] for n in ("period_d", "eccentricity", "periastron_btjd", "omega_rad", "swing_km_s", "system_speed_km_s")]; ph = ((s.t - q[2]) / q[0] + .5) % 1 - .5; g = np.linspace(-.5, .5, 400)
a[0, 1].errorbar(ph * q[0], s.rv, s.e, fmt="o", ms=4, c=K, lw=1); a[0, 1].plot(g * q[0], speed(q[2] + g * q[0], *q), c=B, lw=2); a[0, 1].set(xlabel="Days from closest approach", ylabel="Speed of star B (km/s)", title="b  Star B's speed in 50 Gaia spectra")
F = r["forecast_btjd"]; g = np.linspace(4128, 4156, 400); a[1, 0].fill_between(g, np.exp(-.5 * ((g - F[0]) / F[1])**2), color=B, alpha=.35, lw=0); a[1, 0].axvline(t0, c=O, lw=2); a[1, 0].text(4139.5, 1.08, "forecast from Gaia", color=B, ha="center"); a[1, 0].text(t0 + .4, 1.08, "the dip", color=O); a[1, 0].set(ylim=(0, 1.2), yticks=[], xlabel="BTJD (BJD - 2457000)", title="c  When the partner should be hidden")
p = pd.read_csv(H + "pixel_test.csv"); z = p.chi0 - p.chi1; b = np.arange(-60, 80, 6)
for n, col, h in (("A", B, None), ("B", O, "//")): a[1, 1].hist(z[p.planted_on == n], b, color=col, alpha=.75, hatch=h, edgecolor="white", label=f"dips planted on star {n}")
a[1, 1].axvline(z[p.planted_on == "real dip"].iloc[0], c=K, lw=2, label="the real dip"); a[1, 1].legend(loc="upper left", fontsize=9); a[1, 1].set(ylim=(0, 17), xlabel="How much better star B fits than star A", ylabel="Planted dips", title="d  Which star of the pair dims")
f.savefig(sys.argv[1] if len(sys.argv) > 1 else H + "figure.png", dpi=150)
