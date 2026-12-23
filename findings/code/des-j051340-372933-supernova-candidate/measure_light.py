#!/usr/bin/env python3
"""Forced photometry of the 2017-18 transient beside WISEA J051340.01-372931.2.

Reads exposures.csv (public DECam chips at the NOIRLab Astro Data Archive) and
ref_stars.csv (NOIRLab Source Catalog DR2 magnitudes), writes light_curve.csv,
positions.csv and model_fits.csv.  Needs numpy, scipy, pandas, astropy; sncosmo for the fits.
Usage: python3 measure_light.py [folder for the downloaded chips]
"""
import math, os, sys, urllib.request, warnings
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter, map_coordinates
from scipy.optimize import least_squares
from scipy.signal import fftconvolve
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
CHIPS = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "chips")
DOT, GAL = (78.41506, -37.49248), (78.416596, -37.492035)
PS, H, S2, ZP, UJY = 0.263, 200, 2.3548, 30.0, 3.631e-3
EVENT = (58050, 58250)                       # images in this MJD range are never templates
cosd = math.cos(math.radians(DOT[1]))
yy, xx = np.mgrid[-H:H + 1, -H:H + 1]
RA, DE = DOT[0] - xx * PS / 3600 / cosd, DOT[1] + yy * PS / 3600
gx, gy = -(GAL[0] - DOT[0]) * 3600 * cosd / PS, (GAL[1] - DOT[1]) * 3600 / PS
REF = pd.read_csv(os.path.join(HERE, "ref_stars.csv"))
EXP = pd.read_csv(os.path.join(HERE, "exposures.csv"))


def fetch(e):
    out = os.path.join(CHIPS, e.file)
    if not os.path.exists(out):
        urllib.request.urlretrieve(f"https://astroarchive.noirlab.edu/api/retrieve/{e.md5}/?hdus=0,{e.hdu}", out)
    return out


def psf(x, y, ft):
    s = ft / S2
    return np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / 2 / s ** 2) / (2 * math.pi * s ** 2)


def load(e):
    """Chip containing the spot, resampled north-up around it, plus its star measurements."""
    h = fits.open(fetch(e)); u = [v for v in h if v.data is not None and v.data.ndim == 2][0]
    w = WCS(u.header); x, y = (float(v) for v in w.all_world2pix(*DOT, 0)); ny, nx = u.data.shape
    if not (40 < x < nx - 40 and 40 < y < ny - 40): return None
    d = np.array(u.data, float); px, py = w.all_world2pix(RA, DE, 0)
    im = map_coordinates(d, [py, px], order=3, cval=np.nan)
    im[(px < 8) | (py < 8) | (px > nx - 9) | (py > ny - 9)] = np.nan
    fw = float(u.header["FWHM"]); q = REF[(REF["filter"] == e.band) & REF.mag.between(17.0, 20.5)]; st = []
    for X, Y, m in zip(*w.all_world2pix(q.ra.values, q.dec.values, 0), q.mag):
        if not (np.isfinite(X) and np.isfinite(Y)): continue
        x0, y0 = int(X), int(Y)
        if 40 < x0 < nx - 40 and 40 < y0 < ny - 40:
            c = d[y0 - 35:y0 + 36, x0 - 35:x0 + 36]; b, a = np.mgrid[-35:36, -35:36]; r = np.hypot(a + x0 - X, b + y0 - Y)
            c = c - np.median(c[(r > 3 * fw) & (r < 4.5 * fw)]); st.append((c, X - x0, Y - y0, m, (np.clip(2 * fw + .5 - r, 0, 1) * c).sum()))
    return dict(im=im - np.nanmedian(im), fw=fw, st=st, x=x, y=y, mjd=float(h[0].header["MJD-OBS"]), band=e.band)


def zeropoint(o, ft):
    """Zero point for a Gaussian-profile fit at blur ft, from the tight locus of point sources."""
    s = math.sqrt(max(ft ** 2 - o["fw"] ** 2, 0)) / S2; g = np.arange(-15, 16); a, b = np.meshgrid(g, g)
    P = np.exp(-(a ** 2 + b ** 2) / 2 / (ft / S2) ** 2); P /= P.sum(); rows = []
    for c, dx, dy, m, ap in o["st"]:
        c = gaussian_filter(c, s) if s > .3 else c
        f = (map_coordinates(c, [b + 35 + dy, a + 35 + dx], order=3) * P).sum() / (P ** 2).sum()
        if f > 0 and ap > 0: rows.append((m + 2.5 * math.log10(f), 2.5 * math.log10(ap / f)))
    if len(rows) < 6: return np.nan, 0
    z, q = np.array(rows).T; v = np.sort(q[(q > -.5) & (q < 2)])
    while len(v) > 3:                         # half-sample mode = the point sources
        k = (len(v) + 1) // 2; j = np.argmin(v[k - 1:] - v[:len(v) - k + 1]); v = v[j:j + k]
    ok = abs(q - v.mean()) < .06
    return np.median(z[ok]), int(ok.sum())


def blur(o, ft, zp):
    a = o["im"] * 10 ** (-.4 * (zp - ZP)); m = np.isfinite(a); a = np.where(m, a, 0)
    s = math.sqrt(max(ft ** 2 - o["fw"] ** 2, 0)) / S2; a = gaussian_filter(a, s) if s > .3 else a
    a[~m] = np.nan; return a


def measure(o, temps):
    """Fit dot + (shifted, scaled template galaxy) + core residual + sky; errors from control spots."""
    ft = max(t["fw"] for t in temps + [o]) + .2; zp, n = zeropoint(o, ft); T = []
    for t in temps:
        z, k = zeropoint(t, ft)
        if k >= 5: T.append(blur(t, ft, z))
    if n < 5 or not T: return None
    A, B = blur(o, ft, zp), np.nanmean(T, 0); m = (np.hypot(xx - gx, yy - gy) < 34) & np.isfinite(A) & np.isfinite(B)
    if m.sum() < 3000: return None
    B0 = np.nan_to_num(B); By, Bx = np.gradient(B0); base = [B0[m], Bx[m], By[m], np.ones(m.sum()), psf(gx, gy, ft)[m]]
    fit = lambda cols: np.linalg.lstsq(np.stack(cols, 1), A[m], rcond=None)[0]
    c = fit([psf(0, 0, ft)[m]] + base); a0, rg = math.atan2(-gy, -gx), math.hypot(gx, gy)
    ring = [fit([psf(gx + rg * math.cos(a0 + t), gy + rg * math.sin(a0 + t), ft)[m], psf(0, 0, ft)[m]] + base)[0] for t in np.radians(np.arange(50, 311, 20))]
    D = A - B; good = np.isfinite(D); P = psf(0, 0, ft)[H - 15:H + 16, H - 15:H + 16]; F = fftconvolve(np.nan_to_num(D), P, "same") / (P ** 2).sum()
    q = (fftconvolve(good.astype(float), np.ones((31, 31)), "same") > 960) & (np.hypot(xx, yy) > 30); v = F[q][::23]
    sky = 1.4826 * np.median(abs(v - np.median(v)))
    return c[0], max(sky, np.std(ring), .03 * abs(c[0])), len(T), n


def centroid(o):
    """Gaussian fit of the dot itself in the untouched image: position offset and width against stars."""
    w = np.hypot(xx, yy) < 8; X, Y, I = xx[w], yy[w], o["im"][w]
    f = lambda p, X, Y, I: p[0] * np.exp(-((X - p[1]) ** 2 + (Y - p[2]) ** 2) / 2 / p[3] ** 2) + p[4] - I
    r = least_squares(f, [I.max(), 0, 0, 1.6, 0], args=(X, Y, I)).x; b, a = np.mgrid[-35:36, -35:36]; W = []
    for c, dx, dy, m, ap in o["st"]:
        k = np.hypot(a - dx, b - dy) < 8; s = least_squares(f, [c[k].max(), dx, dy, 1.6, 0], args=(a[k], b[k], c[k])).x; W.append(abs(s[3]) * S2 * PS)
    v = np.sort(W)
    return -r[1] * PS, r[2] * PS, abs(r[3]) * S2 * PS, np.median(v[:max(3, len(v) // 2)])


def main():
    os.makedirs(CHIPS, exist_ok=True)
    with ThreadPoolExecutor(4) as ex: O = {e.file: o for e, o in zip(EXP.itertuples(), ex.map(load, EXP.itertuples())) if o}
    rows, pos = [], []
    for f, o in sorted(O.items(), key=lambda k: k[1]["mjd"]):
        T = [t for g, t in O.items() if g != f and t["band"] == o["band"] and abs(t["mjd"] - o["mjd"]) > 60 and not EVENT[0] < t["mjd"] < EVENT[1] and t["fw"] < 5.2]
        r = measure(o, T) if T else None
        if r is None: print("not measured:", f); continue
        fl, er, nt, ns = r; det = fl > 4 * er
        rows.append(dict(file=f, mjd=round(o["mjd"], 6), band=o["band"], flux_ujy=round(fl * UJY, 4), err_ujy=round(er * UJY, 4), snr=round(fl / er, 2), mag=round(ZP - 2.5 * math.log10(fl), 3) if det else "",
                         mag_err=round(1.0857 * er / fl, 3) if det else "", limit_5sigma=round(ZP - 2.5 * math.log10(5 * er), 2), templates=nt, stars=ns, ccd_x=round(o["x"], 1), ccd_y=round(o["y"], 1)))
        if det and EVENT[0] < o["mjd"] < EVENT[1]:
            e, n, w, s = centroid(o); pos.append(dict(file=f, mjd=round(o["mjd"], 6), band=o["band"], east_arcsec=round(e, 3), north_arcsec=round(n, 3), width_arcsec=round(w, 2), star_width_arcsec=round(s, 2)))
    L = pd.DataFrame(rows); L.to_csv(os.path.join(HERE, "light_curve.csv"), index=False); print(L.drop(columns="file").to_string())
    Q = pd.DataFrame(pos); Q.to_csv(os.path.join(HERE, "positions.csv"), index=False); print(Q.drop(columns="file").to_string())
    try: import sncosmo
    except ImportError: print("sncosmo not installed: model fits skipped"); return
    from astropy.cosmology import FlatLambdaCDM
    U = L[(L.band != "Y") & L.mjd.between(*EVENT)]; w = 1 / U.err_ujy.values ** 2; y = U.flux_ujy.values; out = []; cos = FlatLambdaCDM(70, .3)
    for src in ("hsiao", "nugent-sn91bg", "nugent-sn1bc", "nugent-sn2p", "nugent-sn2l", "nugent-sn2n"):
        M = sncosmo.Model(source=src, effects=[sncosmo.F99Dust()], effect_names=["mw"], effect_frames=["obs"]); M.set(mwebv=.03)
        for z in (.05, .1, .15, .2, .25, .3, .4, .473):
            best = None
            for t0 in np.arange(58000, 58095, 2.):
                M.set(z=z, t0=t0, amplitude=1.)
                try: f = np.array([M.bandflux("des" + b, t, zp=23.9, zpsys="ab") for b, t in zip(U.band, U.mjd)])
                except ValueError: continue
                if not (f > 0).all(): continue     # the template must cover all four dates
                a = (w * f * y).sum() / (w * f * f).sum(); c2 = (w * (y - a * f) ** 2).sum()
                if a > 0 and (best is None or c2 < best[0]): M.set(amplitude=a); best = (c2, t0 + (1 + z) * M.source.peakphase("bessellb"), M.source_peakabsmag("bessellb", "ab", cosmo=cos))
            if best: out.append(dict(model=src, z=z, chi2=round(best[0], 1), points=len(U), peak_mjd=round(best[1], 1), peak_M_B=round(best[2], 2)))
    R = pd.DataFrame(out); R.to_csv(os.path.join(HERE, "model_fits.csv"), index=False); print(R.to_string())


if __name__ == "__main__": main()
