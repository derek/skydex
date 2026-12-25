"""Draws the finding's figure from the CSV files and results.json (run analysis.py first)."""
import json, os
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)) + "/"
plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False, "axes.titlesize": 9, "axes.titlelocation": "left", "legend.frameon": False})
R = json.load(open(H + "results.json")); r = R["rv_fit"]; P, T0 = r["P"][0], r["t_peri"][0]
v = pd.read_csv(H + "rv_epochs.csv"); l = pd.read_csv(H + "tess_hourly.csv"); c = pd.read_csv(H + "cluster_spins.csv")
B, O = "#1f5fa8", "#c8551b"
def kep(ph):
    M = 2 * np.pi * ph; e, w = r["e"][0], r["omega"][0]; x = M + e * np.sin(M)
    for _ in range(60): x = x - (x - e * np.sin(x) - M) / (1 - e * np.cos(x))
    f = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(x / 2), np.sqrt(1 - e) * np.cos(x / 2))
    return r["gamma"][0] + r["K"][0] * (np.cos(f + w) + e * np.cos(w))
fig, ax = plt.subplots(1, 3, figsize=(11, 3.6), layout="constrained")
x = np.linspace(-.5, .5, 800); ax[0].plot(x, kep(x % 1), color="#888888", label="orbit fitted to the speeds")
ph = ((v.btjd_tcb - T0) / P + .5) % 1 - .5
ax[0].errorbar(ph, v.rv_kms, v.rv_err_kms, fmt="o", ms=3.5, lw=1, color=B, label="Gaia DR4 visits")
ax[0].set(xlabel="Orbital phase (0 = closest approach)", ylabel="Radial velocity (km/s)", title="a  Velocities on the 773.5-day orbit", ylim=(-23, 44)); ax[0].legend(loc="upper left")
g = l[l.sector.isin([19, 20])]; ax[1].plot(g.btjd - 1816, g.percent, ".", ms=2, color=B)
ax[1].set(xlabel="Time (BTJD - 1816, days)", ylabel="Brightness change (%)", title="b  TESS light, sectors 19 and 20 (of 11)")
names = sorted(c.cluster.unique(), key=lambda s: ["2516", "3532", "Prae", "6811"].index(next(k for k in ("2516", "3532", "Prae", "6811") if k in s)))
rng = np.random.default_rng(1)
for i, n in enumerate(names):
    q = c[c.cluster == n]; d = q.colour - np.where(q.scale == "B-V", .68, .837); q = q[d.abs() <= .04]
    ax[2].plot(i + np.linspace(-.18, .18, len(q))[rng.permutation(len(q))], q.Prot, "o", ms=3, color="#8a8a8a"); ax[2].plot([i - .28, i + .28], [q.Prot.median()] * 2, color="k", lw=2)
S = R["spin"]["median_d"]; ax[2].axhline(S, color=O, lw=1.5, ls="--"); ax[2].text(3.45, S - .25, f"the star, {S:.1f} d", color=O, ha="right", va="top")
ax[2].set_xticks(range(4), [n.replace(" (", "\n(").replace("~", "") for n in names], fontsize=7.5)
ax[2].set(ylabel="Spin period (days)", title="c  Stars of the same color by age (bar: median)", ylim=(0, 16), xlim=(-.5, 3.5))
ax[2].text(1.55, 15.2, "one Praesepe star at 37 d not shown", fontsize=7.5, color="#6B6B6B", ha="center")
fig.savefig(H + "figure.png", dpi=160); plt.close(fig)
