"""Draws the finding's figure from the CSV files (run analysis.py first)."""
import json, os
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)) + "/"; R = json.load(open(H + "results.json")); P, off, T0 = R["outer_period_days"], R["shallow_minus_deep_days"], 1819.142
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False, "axes.titlesize": 10, "axes.titlelocation": "left", "legend.frameon": False})
t = pd.read_csv(H + "tess_s19.csv"); z = pd.read_csv(H + "ztf.csv"); s = pd.read_csv(H + "eclipse_shape.csv")
fig, ax = plt.subplots(1, 3, figsize=(12, 3.9), layout="constrained")
m = (t.btjd > 1817.9) & (t.btjd < 1820.4); ax[0].plot(t.btjd[m], 100 * t.quiet_pair_model[m], color="#b9b9b9", label="pair's normal flicker"); ax[0].plot(t.btjd[m], 100 * t.model[m], color="#c8551b", label="model: pair hidden"); ax[0].plot(t.btjd[m], 100 * t.flux[m], ".", ms=5, color="#1f5fa8", label="TESS")
ax[0].set(xlabel="Time (BTJD, days)", ylabel="Brightness (%)", ylim=(86, 107), title="a  TESS, 1 December 2019"); ax[0].legend(loc="upper center", ncols=2, fontsize=8)
for a, o, d, c, n in ((ax[1], 0, .185, "#1f5fa8", "b  ZTF: pair behind the third star"), (ax[2], off, .09, "#c8551b", "c  ZTF: pair in front")):
    x = (z.btjd - T0 - o + P / 2) % P - P / 2; g = np.linspace(-6, 6, 1200); a.plot(g, d * np.interp(g, s.days_from_middle, s.pair_light_hidden, left=0, right=0), color=c)
    for f, k, w in (("zg", "o", "k"), ("zr", "s", "none")):
        q = (np.abs(x) < 6) & (z["filter"] == f); a.plot(x[q], z.below_usual_mag[q], k, ms=4.5, mfc=w, mec="k", label={"zg": "green light", "zr": "red light"}[f])
    a.set(xlabel=f"Days from predicted middle (P = {P:.2f} d)", ylabel="Fainter than usual (mag)", ylim=(.24, -.07), title=n)
ax[1].legend(loc="lower left"); fig.savefig(H + "figure.png", dpi=150)
