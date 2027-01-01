"""Weigh Gaia DR4 5253746078319030400 (TIC 460528978) from three public data sets.

Reads three small tables beside this file:
  tess_eclipse_delays.csv  mid-time delays of the 0.498 d eclipses (TESS, QLP light curves)
  gaia_visit_speeds.csv    Gaia DR4 visit speeds of the giant
  gaia_positions.csv       Gaia DR4 visit positions along the scan, with the five-parameter terms
Needs numpy and scipy. Runs in seconds: python3 weigh.py
"""
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
H = Path(__file__).resolve().parent
rd = lambda n: np.genfromtxt(H / n, delimiter=",", names=True)
T, V, G = rd("tess_eclipse_delays.csv"), rd("gaia_visit_speeds.csv"), rd("gaia_positions.csv")
AU_KM, AU_MIN = 1.495978707e8, 499.004784 / 60
X5 = np.c_[[G[f"x{i}"] for i in range(5)]].T / G["err_mas"][:, None]

def anomaly(t, P, e, tp):
    M = (2*np.pi*(t-tp)/P) % (2*np.pi); E = M + e*np.sin(M)
    for _ in range(30): E = E - (E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E

def along(t, P, e, w, tp):
    "distance along our line for an orbit of size 1"
    E = anomaly(t, P, e, tp)
    return np.sin(w)*(np.cos(E)-e) + np.cos(w)*np.sqrt(1-e*e)*np.sin(E)

def lin(A, y): return y - A @ np.linalg.lstsq(A, y, rcond=None)[0]

def resid(p, parts=False):
    P, e, w, tp, ci, Om, a1, a2, s = p; si = np.sqrt(1-ci*ci)
    E = anomaly(V["btjd"], P, e, tp); nu = 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2), np.sqrt(1-e)*np.cos(E/2))
    K = 2*np.pi*a1*AU_KM*si/(P*86400*np.sqrt(1-e*e)); sv = np.sqrt(V["rv_err_kms"]**2+.25)
    r1 = lin(1/sv[:, None], (V["rv_kms"]-K*(np.cos(nu+w)+e*np.cos(w)))/sv)
    # the pair is on the other side of the balance point, hence the plus sign
    t = T["mid_time_btjd"]; er = T["error_min"]; d = T["delay_vs_reference_min"] + a2*si*AU_MIN*along(t, P, e, w, tp)
    r2 = lin(np.c_[t*0+1, T["turns_term"]]/er[:, None], d/er)
    E = anomaly(G["btjd"], P, e, tp); x = np.cos(E)-e; y = np.sqrt(1-e*e)*np.sin(E); a = a1*s
    A = a*(np.cos(w)*np.cos(Om)-np.sin(w)*np.sin(Om)*ci); B = a*(np.cos(w)*np.sin(Om)+np.sin(w)*np.cos(Om)*ci)
    F = a*(-np.sin(w)*np.cos(Om)-np.cos(w)*np.sin(Om)*ci); Q = a*(-np.sin(w)*np.sin(Om)+np.cos(w)*np.cos(Om)*ci)
    r3 = lin(X5, (G["along_scan_mas"]-G["sin_scan"]*(B*x+Q*y)-G["cos_scan"]*(A*x+F*y))/G["err_mas"])
    return (r1, r2, r3) if parts else np.concatenate([r1, r2, r3])

if __name__ == "__main__":
    p0 = [1807, .48, 2.93, 1705, -.23, 5.58, 2.4, 1.6, .37]
    f = least_squares(resid, p0, x_scale=[10, .05, .1, 10, .05, .1, .2, .2, .03]); p = f.x
    sd = np.sqrt(np.diag(np.linalg.inv(f.jac.T @ f.jac)))
    for n, v, s in zip("period_d ecc omega peri_btjd cos_i node a_star_au a_pair_au mas_per_au".split(), p, sd):
        print(f"{n:11s} {v:10.4f} +- {s:.4f}")
    tot = (p[6]+p[7])**3/(p[0]/365.25)**2
    print(f"giant {tot*p[7]/(p[6]+p[7]):.2f} Suns, hidden pair {tot*p[6]/(p[6]+p[7]):.2f} Suns")
    print("chi2 speeds, dips, positions:", *[round(float((r**2).sum()), 1) for r in resid(p, True)])
    t, er = T["mid_time_btjd"], T["error_min"]
    r = lin(np.c_[t*0+1, T["turns_term"]]/er[:, None], T["delay_vs_reference_min"]/er)
    print("dips against a steady clock, chi2:", round(float((r**2).sum()), 1))
