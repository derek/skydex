"""Draws the finding's figure from the CSV files and results.json (run analysis.py first)."""
import json, os
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)) + "/"
plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False, "axes.titlesize": 9, "axes.titlelocation": "left", "legend.frameon": False})
R = json.load(open(H + "results.json")); g, K, T0, P = (R["rv_fit"][k] for k in ("gamma", "K", "t_max_speed", "period"))
v = pd.read_csv(H + "rv_epochs.csv"); c = pd.read_csv(H + "controls.csv"); d = pd.read_csv(H + "mass_curves.csv")
fig, ax = plt.subplots(1, 3, figsize=(11, 3.6), layout="constrained")
x = np.linspace(0, 1, 300); ax[0].plot(x, g + K * np.cos(2 * np.pi * x), color="#888888", label="orbit fitted to Gaia")
ax[0].errorbar(((v.jd_tcb - T0) / P) % 1, v.rv_kms, v.rv_err_kms, fmt="o", ms=3.5, lw=1, color="#1f5fa8", label="Gaia DR4 visits")
ax[0].errorbar([((2455838.2292 - T0) / P) % 1], [16.18], [1.09], fmt="D", ms=7, color="#c8551b", label="RAVE 2011, not fitted")
ax[0].set(xlabel="Orbital phase (0 = fastest recession)", ylabel="Radial velocity (km/s)", title="a  Velocities", ylim=(-52, 100)); ax[0].legend(loc="upper center")
ax[1].hist((c.NUVmag - c.phot_g_mean_mag).dropna(), np.arange(5.5, 9, .15), color="#bbbbbb"); ax[1].plot([R["controls"]["star"]] * 2, [0, 92], color="#c8551b", lw=2)
ax[1].text(5.05, 95, "the star:\nwhite dwarf plus K dwarf", color="#c8551b"); ax[1].set(xlim=(5, 9), xlabel="NUV - G (mag)", ylabel="Similar K dwarfs", title="b  Near-ultraviolet of 345 similar stars", ylim=(0, 115))
for k, col, ls in (("orbit", "#1f5fa8", "-"), ("uv_da", "#6b3fa0", "--")):
    ax[2].plot(d.mass, d[k], color=col, ls=ls, lw=2, label={"orbit": "from the orbit", "uv_da": "from ultraviolet light"}[k])
ax[2].set(xlabel="Mass of the unseen companion (Msun)", ylabel="Relative probability", title="c  Two separate masses", xlim=(.8, 1.4), ylim=(0, 1.25)); ax[2].legend(loc="upper left")
fig.savefig(H + "figure.png", dpi=160)
