#!/usr/bin/env python3
"""How bright was the star on six sky survey photos taken from 1953 to 1996?
Adds up the darkening within 5 arcsec on Digitized Sky Survey scans, turns it into magnitudes with several
hundred Pan-STARRS stars per photo (their light is added up in the same circle, so blends count), allows for
each star's colour, and takes off the steady light of the close neighbours. Writes old_plates_new.csv."""
import io, requests, numpy as np, pandas as pd
from astropy.io import fits; from astropy.wcs import WCS
from scipy.ndimage import map_coordinates; from scipy.spatial import cKDTree
RA, DE = 71.4324633, 42.0738255; C = np.cos(np.radians(DE)); SIG = 2.2; ME = np.array([RA * C, DE]) * 3600
PLATES = [("poss1_blue", "g", 1953.03), ("poss1_red", "r", 1953.03), ("quickv", "V", 1983.02), ("poss2ukstu_red", "r", 1989.75), ("poss2ukstu_blue", "g", 1994.03), ("poss2ukstu_ir", "i", 1996.69)]
t = requests.get("https://vizier.cfa.harvard.edu/viz-bin/asu-tsv", params={"-source": "II/349", "-c": f"{RA} {DE:+}", "-c.rs": 420, "-out": "RAJ2000,DEJ2000,gmag,rmag,imag", "-out.max": 20000}, timeout=90).text
L = [l for l in t.split("\n") if l and l[0] != "#"]; ps = pd.read_csv(io.StringIO("\n".join([L[0]] + L[3:])), sep="\t").apply(pd.to_numeric, errors="coerce")
ps = ps[ps.rmag.between(10, 23)].reset_index(drop=True); XY = np.c_[ps.RAJ2000 * C, ps.DEJ2000] * 3600; tree = cKDTree(XY)
for b in "gri": ps["F" + b] = np.where(ps[b + "mag"].between(10, 23), 10 ** (-.4 * ps[b + "mag"].fillna(99)), 0)
ps["FV"] = ps.Fg ** .55 * ps.Fr ** .45
gx, gy = np.meshgrid(np.arange(-5, 5.1, .5), np.arange(-5, 5.1, .5)); inn = np.hypot(gx, gy) <= 5
dist = np.arange(0, 13, .25); share = np.array([(np.exp(-((gx[inn] - d) ** 2 + gy[inn] ** 2) / 2 / SIG ** 2)).sum() * .25 / (2 * np.pi * SIG ** 2) for d in dist])
near = tree.query_ball_point(XY, 12)
AP = {c: np.array([(ps[c].values[k] * np.interp(np.hypot(*(XY[k] - XY[i]).T), dist, share)).sum() for i, k in enumerate(near)]) for c in ("Fg", "Fr", "Fi", "FV")}
me = tree.query(ME)[1]; frac = ps.Fr * share[0] / AP["Fr"]; gr = ps.gmag - ps.rmag; ri = ps.rmag - ps.imag; out = []
for v, b, year in PLATES:
    r = requests.get("https://archive.stsci.edu/cgi-bin/dss_search", params=dict(v=v, r=RA, d=DE, e="J2000", h=12, w=12, f="fits", c="none", fov="NONE", v3=""), timeout=90)
    h = fits.open(io.BytesIO(r.content))[0]; im = h.data.astype(float); w = WCS(h.header); ny, nx = im.shape; px = 720 / nx
    X, Y = w.all_world2pix(ps.RAJ2000, ps.DEJ2000, 0); ok = (X > 25) & (X < nx - 25) & (Y > 25) & (Y < ny - 25)
    def centre(x, y):
        n = int(5 / px) + 1; a, c = int(round(y)), int(round(x)); k = im[a-n:a+n+1, c-n:c+n+1]; k = np.clip(k - np.median(k), 0, None); q, p = np.mgrid[-n:n+1, -n:n+1]
        return (k * p).sum() / k.sum() + c - x, (k * q).sum() / k.sum() + a - y
    sh = np.median([centre(X[i], Y[i]) for i in np.where(ok & (frac > .95) & ps.rmag.between(14.5, 17))[0]], 0); X, Y = X + sh[0], Y + sh[1]
    g1, g2 = np.meshgrid(np.arange(-24, 24.1, .5), np.arange(-24, 24.1, .5)); rr = np.hypot(g1, g2); S = np.full(len(ps), np.nan)
    for i in np.where(ok & ps.rmag.between(14, 19.5))[0]:
        c = map_coordinates(im, [Y[i] + g2 / px, X[i] + g1 / px], order=1); S[i] = (c[rr <= 5] - np.percentile(c[(rr > 14) & (rr < 24)], 40)).sum()
    m = -2.5 * np.log10(AP["F" + b]); q = (S > 0) & (np.abs(m - m[me] + .8) < 1.8) & gr.between(.7, 2.4).values & np.isfinite(ri).values & (np.arange(len(ps)) != me)
    A = lambda k: np.c_[np.ones(k.sum()), np.log10(S[k]), np.log10(S[k]) ** 2, np.log10(S[k]) ** 3, gr[k], ri[k]]
    k = q.copy()
    for _ in range(6):
        co = np.linalg.lstsq(A(k), m[k], rcond=None)[0]; res = np.full(len(m), np.nan); res[q] = m[q] - A(q) @ co
        sd = 1.48 * np.median(np.abs(res[k] - np.median(res[k]))); k = q & (np.abs(np.nan_to_num(res, nan=99)) < 3 * sd)
    one = np.arange(len(ps)) == me; mag = (A(one) @ co)[0]; own = ps["F" + b][me] * share[0]
    out.append(dict(plate=v, year=year, band=b, expected_mag=m[me], measured_mag=mag, brighter_by_mag=m[me] - mag, scatter_mag=sd, star_times_usual=(10 ** (-.4 * mag) - AP["F" + b][me] + own) / own, comparison_stars=int(k.sum())))
    print(f"{year} {v}: {m[me]-mag:.2f} mag brighter than expected (scatter {sd:.2f}, {k.sum()} stars); star alone {out[-1]['star_times_usual']:.1f} times its 2010-2014 light")
pd.DataFrame(out).round(3).to_csv("old_plates_new.csv", index=False)
