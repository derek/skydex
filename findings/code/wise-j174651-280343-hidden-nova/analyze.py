#!/usr/bin/env python3
"""Re-measure WISE J174651.97-280343.6 from public archives: NEOWISE history, SPHEREx brightness and lines, Roman colours.
Needs numpy, pandas, pyarrow, scipy, astropy, requests, with hunt3.py and neighbours_used.csv beside this file. Takes a few minutes."""
import io, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd, requests, hunt3 as h3
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
RA, DEC = 266.716548, -28.062124
CD = np.cos(np.radians(DEC))
year = lambda m: 2000 + (np.asarray(m) - 51544)/365.25

# 1. NEOWISE: when did it appear, how did it fade
n = h3.gator("neowiser_p1bs_psd", RA, DEC, "ra,dec,mjd,w1mpro,w2mpro", rad=9)
n["sep"] = np.hypot((n.ra - RA)*CD, n.dec - DEC)*3600
old = n[n.mjd < 59900]; print(f"before Nov 2022: {len(old)} readings within 9 arcsec, nearest {old.sep.min():.1f} arcsec")
k = n[n.sep < 3].sort_values("mjd"); k["visit"] = (k.mjd.diff() > 60).cumsum()
for _, v in k.groupby("visit"): print(f"NEOWISE {year(v.mjd.median()):.2f}: {len(v)} readings, W1 {v.w1mpro.median():.2f}, W2 {v.w2mpro.median():.2f}, W2 flux {170.66e3*10**(-.4*v.w2mpro.median()):.0f} mJy")

# 2. SPHEREx: the star, its listed neighbours and a sloping sky, fitted together in every image
S = pd.read_csv(HERE/"neighbours_used.csv"); LAM = np.log([1.25, 1.65, 2.15, 3.55, 4.49]); ZP = np.array([1594e3, 1024e3, 666.7e3, 280.9e3, 179.7e3])
def sed(m, lam):  # expected brightness of a neighbour, mJy, from its catalogue magnitudes
    ok = np.isfinite(m)
    if not ok.any(): return 0.
    y = np.log(ZP*10**(-.4*m)); i = np.where(ok)[0][-1]
    if i < 4 and ok[:3].any():
        for j in range(i + 1, 5): y[j] = np.log(ZP[j]*10**(-.4*(m[i] - .1))); ok[j] = True
    x = np.log(lam); v = np.interp(x, LAM[ok], y[ok])
    return float(np.exp(v - 2*max(0, x - LAM[-1]) + 6*min(0, x - LAM[ok][0])))
def measure(r, ra, dec, excl, hw=5, prior=.35):
    nb = S[np.hypot((S.ra - ra)*CD, S.dec - dec)*3600 > excl]; w = WCS(fits.Header.fromstring(r["hdr"])); im = (r["img"] - r["zodi"]).astype(float); ny, nx = im.shape; yy, xx = np.mgrid[:ny, :nx]
    hx, hy = [float(v) for v in w.all_world2pix(ra, dec, 0)]; e = .5/3600; a = w.all_world2pix(ra + e/CD, dec, 0); b = w.all_world2pix(ra, dec + e, 0)
    om = e*e*3600**2/abs((a[0] - hx)*(b[1] - hy) - (a[1] - hy)*(b[0] - hx))*2.350443e-11; kk = 1e-9/om
    p = r["psf"]/r["psf"].sum()*25; c = p.shape[0]//2; T = lambda x, y: map_coordinates(p, [(yy - y)*5 + c, (xx - x)*5 + c], order=1, cval=0)
    g = (abs(xx - hx) <= hw) & (abs(yy - hy) <= hw) & ((r["fl"] & h3.BADB) == 0) & np.isfinite(im) & (r["var"] > 0); H = T(hx, hy)
    if (H*g).sum() < .85*H.sum() or H.sum() < .8 or g.sum() < 60: return None
    X, Y = w.all_world2pix(nb.ra.values, nb.dec.values, 0); f = np.array([sed(np.array(q, float), r["lam"]) for q in nb[["j", "h", "k", "m1", "m2"]].values])
    q = (abs(X - hx) < hw + 3) & (abs(Y - hy) < hw + 3) & (f > 0); N = [T(i, j)*z for i, j, z in zip(X[q], Y[q], f[q])]
    A = np.array([H, np.ones_like(H), (xx - hx)/5, (yy - hy)/5] + N); D = im/kk; sg = np.hypot(np.sqrt(r["var"])/kk, .03*np.maximum(abs(np.sum(N, 0)), 0)) if N else np.sqrt(r["var"])/kk
    for _ in range(4):
        M = (A[:, g]/sg[g]).T; P = np.r_[np.zeros(4), np.full(len(N), 1/prior**2)]; cov = np.linalg.pinv(M.T@M + np.diag(P)); s = cov@(M.T@(D[g]/sg[g]) + P)
        z = (D - np.tensordot(s, A, 1))/sg; sc = max(1, 1.4826*np.median(abs(z[g]))); g2 = g & (abs(z) < 5*sc)
        if g2.sum() == g.sum(): break
        g = g2
    return r["lam"], r["t0"], s[0], np.sqrt(cov[0, 0])*sc
L = h3.spherex_list(RA, DEC); L = L[L.band.str[-1].isin(list("56"))]; print(len(L), "SPHEREx images, 3.8 to 5 um")
with ThreadPoolExecutor(8) as ex: R = list(ex.map(h3.spx, [(u, RA, DEC) for u in L.uri]))
for r, t in zip(R, L.t0): r["t0"] = t
R = [r for r in R if "err" not in r]; print(len(R), "downloaded")
q = S.iloc[(S.sep - 7.66).abs().argmin()]
for name, a, d, excl in (("the star", RA, DEC, 2.0), ("a neighbour", q.ra, q.dec, .5)):
    F = np.array([m for m in (measure(r, a, d, excl) for r in R) if m]); Y = year(F[:, 1])
    for lo, hi in ((2025, 2026), (2026, 2026.4), (2026.4, 2027.5)):
        z = F[(Y > lo) & (Y < hi)]; l = z[:, 0]; band = (l > 4.1) & (l < 5); line = (l > 4.478) & (l < 4.538); near = ((l > 4.3) & (l < 4.45)) | ((l > 4.56) & (l < 4.65))
        print(f"SPHEREx {name}, {np.median(Y[(Y > lo) & (Y < hi)]):.2f}: 4.1-5 um median {np.median(z[band, 2]):.1f} mJy; at 4.48-4.54 um {z[line, 2].mean() - np.median(z[near, 2]):+.1f} mJy above the light on either side")

# 3. Roman: brightness and colours in the public source lists (three files, about 35 MB in all)
B = "https://stpubdata.s3.amazonaws.com/roman/public/1054/L4/r01054_p_v0"; T = {}
for b, f in (("f158", "4007001001016_267m27x48y42_f158"), ("f184", "3008001001016_267m27x48y42_f184"), ("f213", "3009001001016_267m27x48y42_f213")):
    T[b] = pd.read_parquet(io.BytesIO(h3.G(f"{B}{f}_cat.parquet").content), columns=["ra_psf", "dec_psf", "psf_flux", "psf_flux_err"]).dropna()
from scipy.spatial import cKDTree
xy = lambda t: np.c_[(t.ra_psf - RA)*CD, t.dec_psf - DEC]*3600; o = T["f213"].reset_index(drop=True); ok = np.ones(len(o), bool)
for b, lim in (("f213", .05), ("f184", .05), ("f158", .08)):
    d, i = cKDTree(xy(T[b])).query(xy(o), distance_upper_bound=.1); g = np.isfinite(d); i = np.where(g, i, 0); o[b] = T[b].psf_flux.values[i]; ok &= g & (o[b] > 0) & (T[b].psf_flux_err.values[i] < lim*o[b])
o = o[ok]; o["sep"] = np.hypot(*xy(o).T); o["x"] = 2.5*np.log10(o.f213/o.f158); o["y"] = 2.5*np.log10(o.f213/o.f184); m = o.loc[o.sep.idxmin()]; c = o[(abs(o.x - m.x) < .1) & (o.sep > .2)]
print(f"Roman: source {m.sep:.3f} arcsec away, F158 {m.f158/1e6:.3f}, F184 {m.f184/1e6:.3f}, F213 {m.f213/1e6:.3f} mJy; F184-F213 {m.y:.2f} mag, against {c.y.median():.2f} for {len(c)} stars as red (lowest {c.y.min():.2f})")
