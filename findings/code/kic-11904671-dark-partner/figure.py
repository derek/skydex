"""Draws the three-panel figure (figure.png) from the tables beside this file. Run analysis.py first."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False, "axes.titlelocation": "left"})
BLUE, ORANGE, GREY = "#1f5fa8", "#c8551b", "#6B6B6B"
P, e, T0, w = 1397.7095, 0.154109, -440.008 + 2457936.875, np.radians(214.576)


def orbit(jd, K=8.02, g=-44.36):
    M = 2 * np.pi * (np.asarray(jd, float) - T0) / P
    E = M.copy()
    for _ in range(50):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    n = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))
    return g + K * (np.cos(n + w) + e * np.cos(w))


def year(jd):
    return 2000 + (np.asarray(jd) - 2451545) / 365.25


def speeds(ax):
    m = pd.read_csv(HERE / "marvels_star_corrected.csv")
    for b in (1, 2):                      # MARVELS speeds are relative: one offset per beam
        k = m.beam == b
        m.loc[k, "rv"] -= (m.rv[k] - orbit(m.jd[k])).mean()
    v = m.groupby(m.jd.round(1)).agg(jd=("jd", "mean"), rv=("rv", "mean"))
    jd = np.linspace(2454700, 2459000, 900)
    ax.axvspan(2014.84, 2020.01, color="#dce8f5", lw=0)
    ax.plot(year(jd), orbit(jd), color=GREY, lw=1.4)
    ax.errorbar(year(v.jd), v.rv, 0.2, fmt="o", ms=4, color=ORANGE, lw=0.8)
    ax.plot(year([2456849.8]), [-39.635], "D", ms=7, color="k")
    ax.set(xlabel="Year", ylabel="Radial velocity (km/s)", xlim=(2008.4, 2020.4), ylim=(-55.5, -33))
    ax.text(2017.4, -34.8, "Gaia's own visits", color=BLUE, ha="center")
    ax.text(2008.6, -36.0, "MARVELS\n2009 to 2010", color=ORANGE, va="bottom")
    ax.text(2014.4, -36.0, "APOGEE\n2014", ha="right", va="bottom")


def plate(ax):
    c = pd.read_csv(HERE / "marvels_controls.csv")
    c = c[c.rms_no_motion < 1.2]
    ax.plot([0.02, 1.4], [0.02, 1.4], color=GREY, lw=1, ls="--")
    ax.plot(c.rms_no_motion, c.rms_gaia_orbit, "o", ms=4.5, mfc="none", color=GREY)
    ax.plot([0.672], [0.197], "*", ms=15, color=ORANGE)
    ax.set(xlabel="Scatter if the star never moves (km/s)", ylabel="Scatter around Gaia's orbit (km/s)", xlim=(0, 1.25), ylim=(0, 1.35))
    ax.text(0.72, 0.1, "this star", color=ORANGE)
    ax.text(0.03, 1.13, "other stars on\nthe same plate", color=GREY)


def spectrum(ax):
    s = pd.read_csv(HERE / "spectrum_test.csv")
    sib, bins = s.iloc[:-1], np.arange(-3, 21, 0.75)
    ax.hist(100 * sib.share_found, bins, color="#b9b9b9")
    ax.hist(100 * sib.share_planted_16p7, bins, histtype="stepfilled", color="#f3c7ae", edgecolor=ORANGE, hatch="///", lw=0.8)
    ax.axvline(100 * s.share_found.iloc[-1], color=BLUE, lw=2.2)
    ax.set(xlabel="Light with red dwarf lines (%)", ylabel="Similar stars", ylim=(0, 118))
    ax.text(1.0, 108, "this star, 0.5%", color=BLUE)
    ax.text(3.0, 38, "similar stars\nas they are", color=GREY)
    ax.text(16.3, 70, "ordinary\npartner\nplanted", color=ORANGE, ha="center")


if __name__ == "__main__":
    fig, ax = plt.subplots(1, 3, figsize=(13, 4), gridspec_kw=dict(width_ratios=[1.5, 1, 1], wspace=0.3))
    for f, a, n in zip((speeds, plate, spectrum), ax, "abc"):
        f(a)
        a.set_title(n, weight="bold")
    fig.savefig(HERE / "figure.png", dpi=150, bbox_inches="tight")
