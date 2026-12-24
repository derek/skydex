#!/usr/bin/env python3
"""Recomputes the quoted numbers for the M13 trail from the tables beside this file."""
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
AXIS = np.radians(129.2)  # long axis of the trail, east of north
WRONG_SPEEDS = [sign * v for v in (35, 50, 65, 80, 95, 110, 125) for sign in (1, -1)]


def matches(stars, shift=0.0):
    """Stars whose speed agrees with the model speed plus a shift (km/s)."""
    return (stars.rdv - shift).abs() < 2.5 * stars.svm


def fit_line(stars, vmax=120.0):
    """Straight line in speed plus an even background; uses no model speed."""
    from scipy.optimize import minimize

    s = (stars.xi * np.sin(AXIS) + stars.eta * np.cos(AXIS)).to_numpy()
    v, err = stars.dv.to_numpy(), stars.VRAD_ERR.to_numpy()
    use = np.abs(v) < vmax
    s, v, err = s[use], v[use], err[use]

    def nll(p):
        centre, slope, log_width, logit = p
        width = np.sqrt(np.exp(2 * log_width) + err**2)
        share = 1 / (1 + np.exp(-logit))
        line = np.exp(-0.5 * ((v - centre - slope * s) / width) ** 2) / width / np.sqrt(2 * np.pi)
        return -np.log(share * line + (1 - share) / (2 * vmax)).sum()

    options = dict(maxiter=4000, maxfev=4000)
    free = min((minimize(nll, [0, b, np.log(5), 0], method="Nelder-Mead", options=options)
                for b in (-6, -3, 0, 3, 6)), key=lambda r: r.fun)
    flat = min((minimize(lambda q: nll([q[0], 0, q[1], q[2]]), [0, np.log(w), 0],
                         method="Nelder-Mead", options=options) for w in (5, 12)), key=lambda r: r.fun)
    return free.x[0], free.x[1], 2 * (flat.fun - free.fun), len(v)


if __name__ == "__main__":
    stars = pd.read_csv(HERE / "m13-base-stars-to-12deg.csv")
    print("ring (deg)   matches   wrong speeds: average, most")
    for lo, hi in ((0.9, 6), (1, 2), (2, 3), (3, 4), (4, 6), (6, 9), (9, 12)):
        ring = stars[(stars.ang > lo) & (stars.ang <= hi)]
        wrong = [matches(ring, v).sum() for v in WRONG_SPEEDS]
        print(f"{lo:>4} to {hi:<4} {matches(ring).sum():>7} {np.mean(wrong):>12.1f} {max(wrong):>6}")
    for hi in (4, 6):
        inner = stars[(stars.ang > 0.9) & (stars.ang <= hi)]
        centre, slope, gain, n = fit_line(inner)
        boot = [fit_line(inner.sample(len(inner), replace=True, random_state=k))[1] for k in range(40)]
        print(f"0.9 to {hi} deg: {slope:.2f} +- {np.std(boot):.2f} km/s per degree, "
              f"{centre:.1f} km/s at M13, 2 x log-likelihood gain over no slope {gain:.0f}, {n} stars")
