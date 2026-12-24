"""Brightness of the source in WISE pictures, visit by visit. Input: nw23.pkl made by nw23.py (up to 5 cut-outs per half-year visit and colour).
Each visit is stacked, the mean of the 2023-24 stacks is subtracted, and the rest is fitted with the source's own shape
(its 2014 to early 2021 stacks minus 2023-24). Errors are the scatter of the same fit at 24 places 30 arcsec away."""
import pickle, numpy as np, pandas as pd, warnings
from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import map_coordinates, shift
warnings.filterwarnings("ignore")
RA, DE = 287.1502, 8.7670; C = np.cos(np.radians(DE)); g = np.arange(-60, 61.); XX, YY = np.meshgrid(-g, g); rr = np.hypot(XX, YY)
def grid(r):
    x, y = WCS(fits.Header.fromstring(r["h"])).all_world2pix(RA + XX/3600/C, DE + YY/3600, 0)
    d = r["d"]*10**(-.4*(r["zp"] - 20.5)); bad = ~np.isfinite(d); d = np.where(bad, np.nanmedian(d), d)
    m = map_coordinates(d, [y, x], order=3, mode="nearest"); m[map_coordinates(bad.astype(float), [y, x], order=1) > .05] = np.nan
    return m - np.nanmedian(m)
def main(path="nw23.pkl"):
    R = [r for r in pickle.load(open(path, "rb")) if "err" not in r]; eps = sorted({r["ep"] for r in R})
    ST = {(b, e): np.nanmedian([grid(r) for r in R if r["ep"] == e and r["b"] == b], 0) for b in (1, 2) for e in eps}
    out = []; ap = rr < 8.25; an = (rr > 14) & (rr < 24); psf, late = {}, {}
    for b in (1, 2):
        late[b] = np.nanmean([ST[b, e] for e in (2023.0, 2023.5, 2024.0)], 0)
        p = np.nanmean([ST[b, e] for e in eps if 2014 < e < 2021.4], 0) - late[b]; p = np.where(rr < 22, p - np.nanmedian(p[an]), 0); psf[b] = p/p[ap].sum()
    def fit(D, p, dx=0, dy=0):
        m = np.isfinite(D) & (np.hypot(XX - dx, YY - dy) < 14); return np.linalg.lstsq(np.c_[p[m], np.ones(m.sum())], D[m], rcond=None)[0][0]
    for e in eps:
        o = dict(year=2000 + (np.mean([r["mjd"] for r in R if r["ep"] == e]) - 51544.5)/365.25)
        for b in (1, 2):
            D = ST[b, e] - late[b]; z = [fit(D, shift(psf[b], (30*np.cos(a), -30*np.sin(a)), order=1), 30*np.sin(a), 30*np.cos(a)) for a in np.arange(0, 2*np.pi, np.pi/12)]
            o[f"w{b}_above_final"] = fit(D, psf[b])/2.75**2; o[f"w{b}_err"] = 1.4826*np.median(np.abs(z - np.median(z)))/2.75**2
        out.append(o)
    print(pd.DataFrame(out).round(3).to_string())
if __name__ == "__main__": main()
