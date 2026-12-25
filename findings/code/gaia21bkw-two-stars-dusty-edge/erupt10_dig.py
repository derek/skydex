"""Closer look at Gaia21bkw: two stars behind a dusty edge, or bursts of gas?

Three small tests with public data. Needs numpy, pandas and requests. Run: python3 erupt10_dig.py
Reads model_parameters.csv, neowise_half_years.csv and ztf_alerts_all.csv from its own folder and writes
dig_position_by_state.csv, dig_rise_by_colour.csv and dig_control_levels.csv there.
The control test downloads Gaia Science Alerts light curves (http://gsaweb.ast.cam.ac.uk/alerts).
"""
from pathlib import Path
import io
import numpy as np
import pandas as pd
import requests

HERE = Path(__file__).parent
P = pd.read_csv(HERE / "model_parameters.csv").value.values


def seen(p, t):
    """Share of star A and of star B above the edge at times t (same as fit_disc.py)."""
    period, peri, e, om, share, s0, s1, soft = p[:8]
    m = 2*np.pi*(t - peri)/period
    ecc = m + e*np.sin(m)
    for _ in range(12):
        ecc = ecc - (ecc - e*np.sin(ecc) - m)/(1 - e*np.cos(ecc))
    height = (np.cos(ecc) - e)*np.sin(om) + np.sqrt(1 - e*e)*np.sin(ecc)*np.cos(om)
    edge = s0 + s1*(t - 59500)/1000
    show = lambda h: 1/(1 + np.exp(-np.clip((h - edge)/soft, -50, 50)))
    return show(share*height), show(-(1 - share)*height)


def state(t):
    a, b = seen(P, np.asarray(t, float))
    return np.where((a > .9) & (b > .9), "both", np.where((a > .9) & (b < .1), "A",
           np.where((a < .1) & (b > .9), "B", np.where((a < .1) & (b < .1), "hidden", "mixed"))))


def position_by_state():
    """Does the point of light move between states? A second star 2 arcsec away would move it."""
    d = pd.read_csv(HERE / "ztf_alerts_all.csv")
    r = d[d.band == "r"].copy()
    r["state"] = state(r.mjd)
    ra0, de0 = 52.23736135868, 31.27282396079  # Gaia DR3
    r["dx"] = (r.ra - ra0)*np.cos(np.radians(de0))*3600
    r["dy"] = (r.dec - de0)*3600
    err = lambda x: 1.48*np.median(abs(x - np.median(x)))/np.sqrt(len(x))
    out = r.groupby("state").agg(nights=("dx", "size"), east_arcsec=("dx", "median"), north_arcsec=("dy", "median"),
                                 east_error=("dx", err), north_error=("dy", err), r_mag=("mag", "median"))
    out.round(3).to_csv(HERE / "dig_position_by_state.csv")
    return out


def rise_by_colour():
    """How much brighter each step is than the faint state, from red light to 4.6 micron."""
    nw = pd.read_csv(HERE / "neowise_half_years.csv")
    nw["state"] = state(nw.mjd)
    a = nw[nw.state == "A"]
    # r and G: medians by state (fit_disc.py). J, H, Ks: Giannini et al., arXiv 2601.10404, table 9
    # (15 Oct 2021, faint; 28 Feb 2023, first step). W1, W2: NEOWISE half-years.
    t = pd.DataFrame({"band": ["ZTF r", "Gaia G", "J", "H", "Ks", "W1", "W2"],
                      "micron": [0.64, 0.67, 1.25, 1.65, 2.16, 3.4, 4.6],
                      "hidden": [20.21, 19.02, 13.61, 11.83, 10.88, 10.52, 9.97],
                      "star_A": [19.00, 17.92, 12.48, 10.53, 9.50, a.w1.median(), a.w2.median()],
                      "star_B": [18.12, 17.13, np.nan, np.nan, np.nan, 7.70, 6.79]})
    t["rise_A"] = t.hidden - t.star_A
    t["rise_B"] = t.hidden - t.star_B
    t.round(3).to_csv(HERE / "dig_rise_by_colour.csv", index=False)
    return t


def four_levels(m, k=4):
    """Scatter left after the best k fixed levels (exact 1-D clustering of magnitudes)."""
    m = np.sort(np.asarray(m, float))
    n = len(m)
    c1 = np.concatenate([[0], np.cumsum(m)])
    c2 = np.concatenate([[0], np.cumsum(m*m)])
    sse = lambda i, j: (c2[j] - c2[i]) - (c1[j] - c1[i])**2/(j - i)
    best = np.full((k + 1, n + 1), np.inf)
    best[0, 0] = 0
    for q in range(1, k + 1):
        for j in range(q, n + 1):
            best[q, j] = min(best[q - 1, i] + sse(i, j) for i in range(q - 1, j))
    return np.sqrt(best[k, n]/n)


def control():
    """Are the paper's other bursting stars as step-like? (Gaia G, readings brighter than 20.5.)"""
    names = ["Gaia21bkw", "Gaia22bvi", "Gaia22efa", "Gaia23bab", "Gaia24afw", "Gaia22ehn", "Gaia23bri", "Gaia21aul",
             "Gaia21arv", "Gaia22dbd", "Gaia21ebu", "Gaia23dhi", "Gaia21faq", "Gaia24beh", "Gaia21fji", "Gaia21csu"]
    rows = []
    for name in names:
        text = requests.get(f"http://gsaweb.ast.cam.ac.uk/alerts/alert/{name}/lightcurve.csv", timeout=60).text
        x = pd.read_csv(io.StringIO(text), skiprows=1)
        g = pd.to_numeric(x.iloc[:, 2], errors="coerce").dropna()
        g = g[g < 20.5].values[-400:]
        left = four_levels(g)
        rows.append((name, len(g), round(g.max() - g.min(), 2), round(g.std(), 2), round(left, 3), round(left/g.std(), 3)))
    t = pd.DataFrame(rows, columns=["star", "n", "range_mag", "std_mag", "scatter_about_4_levels", "ratio"])
    t.to_csv(HERE / "dig_control_levels.csv", index=False)
    return t


if __name__ == "__main__":
    print(position_by_state().round(3).to_string(), "\n")
    print(rise_by_colour().round(2).to_string(), "\n")
    # Giannini et al., tables 9 and 10: hydrogen lines against the J-band light, faint state to first step
    print("Pa-gamma x%.1f, Pa-beta x%.1f, J-band light x%.2f\n" % (17.2/5, 65.3/11.3, 10**(.4*1.13)))
    print(control().to_string())
