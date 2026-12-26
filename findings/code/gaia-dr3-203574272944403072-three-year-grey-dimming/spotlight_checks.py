"""Spotlight checks, 26 Dec 2026. (1) PTF 2009-2012 light curve of the star (IRSA catalog ptf_lightcurves, cone 3 arcsec;
PTF cannot split the neighbour 2 arcsec away, so magnitudes are star plus neighbour). (2) Is the 3 micron dip made by the
neighbour light that the SPHEREx fit takes off? Compares the star, the light taken off, and their sum, in five bands."""
import numpy as np, pandas as pd
from astropy.io import ascii
t = ascii.read("ptf.tbl", format="ipac").to_pandas(); t = t[t.mag_autocorr > 0]
for f, g in t.groupby("fid"): print(f, len(g), g.mag_autocorr.median(), np.percentile(g.mag_autocorr, [5, 95]))
d = pd.read_csv("spherex21.csv")
d["visit"] = np.where(d.mjd < 61000, "A", np.where(d.mjd < 61250, "B", "C"))
for ep, g in d.groupby("visit"):
    for lo, hi in [(2.2, 2.6), (2.6, 2.85), (2.85, 3.25), (3.25, 3.6), (3.6, 4.1)]:
        k = (g.lam >= lo) & (g.lam < hi); w = 1 / g.err[k] ** 2
        print(ep, lo, hi, k.sum(), np.average(g.star[k], weights=w), g.nbsub[k].median(), np.average(g.star[k] + g.nbsub[k], weights=w))
