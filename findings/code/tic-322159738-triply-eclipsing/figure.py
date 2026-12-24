"""Draws the finding's figure from the CSV files (run analysis.py first)."""
import json, os, sys
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import analysis as A
H = A.H; R = json.load(open(H + "results.json")); f = R["fit_vectors"]
F, B = A.misfit(f["front"], "front", True), A.misfit(f["behind"], "behind", True); BLUE, ORANGE, GREY, GREEN = "#1f5fa8", "#c8551b", "#8a8a8a", "#2a7f5e"
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False, "axes.titlesize": 10, "axes.titlelocation": "left", "legend.frameon": False, "legend.fontsize": 8})
fig, ax = plt.subplots(2, 2, figsize=(10, 7.4), layout="constrained"); a, b, c, e = ax.flat
x, y, m = F[1]["T"]; x2, _, m2 = B[1]["T"]; a.plot(x, 100 * y, ".", color="k", ms=5, label="TESS"); a.plot(x, 100 * m, color=ORANGE, label="model: pair in front"); a.plot(x2, 100 * m2, "--", color=BLUE, lw=1.2, label="model: pair behind")
a.set(xlabel="Days from the middle", ylabel="Brightness (%)", ylim=(86.5, 106.5), title="a  TESS, 1 December 2019"); a.legend(loc="upper center", ncols=3)
def quiet(M, k, x): return M[k][4]
for g, n, mk, col in (("w1", "WISE 3.4 µm", "o", ORANGE), ("w2", "WISE 4.6 µm", "s", BLUE)):
    x, isd, o, p, _ = F[1][g]; b.plot(x, 100 * o, mk, color=col, ms=5, label=n); b.plot(x, 100 * p, "-", color=col, lw=1, alpha=.7)
for g, n, mk, col in (("zg", "ZTF green", "^", GREEN), ("zr", "ZTF red", "D", "#a03050")):
    x, isd, o, p, _ = F[1][g]; b.plot(x[isd], 100 * o[isd], mk, color=col, ms=5, label=n)
    c.errorbar(x[~isd], 100 * o[~isd], 1.8, fmt=mk, color=col, ms=5, lw=.8, label=n); c.plot(x[~isd], 100 * p[~isd], "x", color="k", ms=6, label="model" if g == "zg" else None)
b.set(xlabel="Days from the predicted middle", ylabel="Brightness (%)", ylim=(78, 109), title="b  Deep eclipse, pair in front: WISE (Feb 2024) and ZTF"); b.legend(loc="upper center", ncols=4, columnspacing=.8, handletextpad=.2)
c.set(xlabel="Days from the predicted middle", ylabel="Brightness (%)", ylim=(86, 109), title="c  Shallow eclipse, pair behind: ZTF"); c.legend(loc="upper center", ncols=3)
s = A.s; g_ = s.source.str.startswith("Gaia"); ph = np.linspace(0, 1, 400); d = F[2]; ec, om = F[4], d["omega"]
def speed(ph, K):   # big star's speed: farthest from us at the deep eclipse
    n0 = np.radians(270 - om); E0 = 2 * np.arctan2(np.sqrt(1 - ec) * np.sin(n0 / 2), np.sqrt(1 + ec) * np.cos(n0 / 2)); M = 2 * np.pi * ph + E0 - ec * np.sin(E0); E = M.copy()
    for _ in range(50): E -= (E - ec * np.sin(E) - M) / (1 - ec * np.cos(E))
    nu = 2 * np.arctan2(np.sqrt(1 + ec) * np.sin(E / 2), np.sqrt(1 - ec) * np.cos(E / 2)); return -K * (np.cos(nu + np.radians(om)) + ec * np.cos(np.radians(om)))
e.axhline(0, color="#dddddd", lw=1); e.plot(ph, speed(ph, 29.5), color=ORANGE, label="expected if the pair is in front at phase 0"); e.plot(ph, -speed(ph, 29.5), "--", color=BLUE, lw=1.2, label="expected if it is behind")
e.errorbar(s.outer_phase[g_], s.speed_kms[g_], s.error_kms[g_], fmt="ko", ms=5, label="Gaia, 47 spectra in 10 groups"); e.errorbar(s.outer_phase[~g_] , s.speed_kms[~g_], s.error_kms[~g_], fmt="D", color=GREY, ms=5, label="LAMOST, November 2013")
e.set(xlabel="Share of the 154.73-day orbit since a deep eclipse", ylabel="Big star's speed (km/s, + = away from us)", ylim=(-52, 98), title="d  The big star swings the way the 'in front' picture needs"); e.legend(loc="upper left")
fig.savefig(H + "figure.png", dpi=150)
