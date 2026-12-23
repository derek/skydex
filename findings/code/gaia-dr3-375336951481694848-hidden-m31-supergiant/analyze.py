"""Gaia DR3 375336951481694848: how much red and infrared light did it lose?
Needs numpy, pandas; the --photos option also needs scipy, astropy, requests and the internet.
Run: python3 analyze.py            season values and infrared bands, from the tables beside this file
     python3 analyze.py --photos   downloads public ZTF cut-outs and fits the star again on each photo
Fluxes in brightness_history.csv are in units where a magnitude 20 star is 1."""
import io, os, sys, time, warnings
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote
import numpy as np, pandas as pd
warnings.filterwarnings("ignore")
RA, DEC = 11.4694359, 42.3459525
HERE = os.path.dirname(os.path.abspath(__file__))
OLD_R = 18.77  # Pan-STARRS mean r, 2010-2014
def read(n): return pd.read_csv(os.path.join(HERE, n))
def seasons():
    d = read("brightness_history.csv"); d["season"] = np.floor(d.year - 0.2).astype(int); rows = []
    for (b, s, y), g in d[d.mag.notna() & ~d.source.str.contains("photo")].groupby(["filter", "source", "season"]):
        e = 1.2533 * g.mag.std() / np.sqrt(len(g)) if len(g) > 2 else g.mag_err.median()
        rows.append((b, s, round(g.year.median(), 2), round(g.mag.median(), 3), round(e, 3), len(g)))
    p = d[d.source.str.contains("photo") & d.flux_mag20_is_1.notna()].sort_values("mjd")
    for b, q in p.groupby("filter"):
        q = q.assign(run=(q.mjd.diff() > 20).cumsum())
        for _, g in q.groupby("run"):
            w = 1 / g.flux_err**2; f = (w * g.flux_mag20_is_1).sum() / w.sum(); e = 1 / np.sqrt(w.sum())
            rows.append((b, "ZTF photos, star-shape fit, combined", round(g.year.mean(), 2), round(20 - 2.5*np.log10(f), 3), round(1.0857*e/f, 3), len(g)))
    t = pd.DataFrame(rows, columns="band source year mag err nights".split()).sort_values(["band", "year"]); t.to_csv(os.path.join(HERE, "season_values.csv"), index=False)
    t["light_vs_2010_14"] = np.where(t.band == "r", 10**(-0.4*(t.mag - OLD_R)), np.nan).round(2); print(t.to_string(index=False))
BANDS = [(0.75, 0.9, None), (0.9, 1.1, None), (1.17, 1.31, 1.005), (1.54, 1.78, 1.626), (2.05, 2.28, 1.515), (3.0, 3.8, 1.232), (4.2, 5.0, 0.902)]  # last value: mJy before the fade, 2MASS (1998) or NEOWISE
EPOCHS = [("Jul-Aug 2025", 60800, 61000), ("Dec 2025-Jan 2026", 61000, 61120), ("Jul-Aug 2026", 61120, 61300)]
def infrared():
    s, k = read("spherex_star.csv"), read("spherex_empty_spots.csv"); rows = []
    for lo, hi, old in BANDS:
        for n, a, b in EPOCHS:
            c = lambda t: t[(t.lam > lo) & (t.lam < hi) & (t.mjd >= a) & (t.mjd < b)]
            z, sky = c(s).f, c(k).groupby("spot_angle_deg").f.median(); m = z.median() - sky.median()
            rows.append((lo, hi, n, round(m, 3), round(np.hypot(1.253*z.std()/np.sqrt(len(z)), sky.std()), 3), len(z), round(sky.median(), 3), old, round(m/old, 2) if old else None))
    t = pd.DataFrame(rows, columns="um_from um_to when mJy err photos empty_spot_mJy_subtracted mJy_before share_of_before".split()); t.to_csv(os.path.join(HERE, "infrared_bands.csv"), index=False); print(t.to_string(index=False))
def get(u):
    import requests
    why = None
    for i in range(6):
        try:
            r = requests.get(u, timeout=90)
            if r.ok: return r.content
            why = r.status_code
        except requests.RequestException as e: why = type(e).__name__
        time.sleep(2 + 2*i)
    raise RuntimeError(f"download failed: {why}")
def fit_photo(b, col, c):
    """fits the star together with its listed neighbours on a tilted sky, with a star shape made from isolated stars on the same photo"""
    from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import map_coordinates; from scipy.spatial import cKDTree
    h = [x for x in fits.open(io.BytesIO(b)) if x.data is not None][0]; im = h.data.astype(float); w = WCS(h.header)
    c = c[(c[col] > 12) & (c[col] < 21.3)].reset_index(drop=True); m = c[col].values; X, Y = w.all_world2pix(c.raMean.values, c.decMean.values, 0); x, y = [float(v) for v in w.all_world2pix(RA, DEC, 0)]
    P = np.c_[X, Y]; T = cKDTree(P); hw = 8; g = np.arange(-hw, hw + .01, .5); GY, GX = np.meshgrid(g, g, indexing="ij"); rr = np.hypot(GX, GY); st = []
    for i in range(len(c)):
        x0, y0 = int(X[i]) - 10, int(Y[i]) - 10
        if not 15 < m[i] < 18.5 or np.hypot(X[i]-x, Y[i]-y) < 3 or x0 < 0 or y0 < 0 or x0+22 > im.shape[1] or y0+22 > im.shape[0]: continue
        q = im[y0:y0+22, x0:x0+22]
        if not np.isfinite(q).all() or any(j != i and m[j] < m[i] + 2.5 for j in T.query_ball_point(P[i], 8)): continue
        p = map_coordinates(q, [GY+Y[i]-y0, GX+X[i]-x0], order=3); p -= np.median(p[rr > 6]); f = p[rr < 3].sum()
        if f > 0: st.append(p/f)
    S = np.median(st, 0); S[rr > 7.5] = 0
    def fit(a, b, k=6):
        x0, y0 = int(round(a)), int(round(b))
        if x0-k < 0 or y0-k < 0 or x0+k >= im.shape[1] or y0+k >= im.shape[0]: return np.nan, np.nan
        yy, xx = np.mgrid[y0-k:y0+k+1, x0-k:x0+k+1]; d = im[y0-k:y0+k+1, x0-k:x0+k+1].ravel()
        nb = [(a, b)] + [(X[j], Y[j]) for j in T.query_ball_point([a, b], 13) if np.hypot(X[j]-a, Y[j]-b) > 1]
        A = np.array([map_coordinates(S, [(yy-v+hw)*2, (xx-u+hw)*2], order=1).ravel() for u, v in nb] + [np.ones(d.size), (xx-a).ravel(), (yy-b).ravel()]).T
        ok = (np.hypot(xx-a, yy-b).ravel() < 5.5) & np.isfinite(d)
        if ok.sum() < 70: return np.nan, np.nan
        A, d = A[ok], d[ok]; s = np.linalg.lstsq(A, d, rcond=None)[0]; r = d - A@s
        return s[0], 1.4826*np.median(abs(r-np.median(r)))*np.sqrt(np.linalg.pinv(A.T@A)[0, 0])
    z = [m[i] + 2.5*np.log10(f) for i in range(len(c)) if 15.3 < m[i] < 19 and np.hypot(X[i]-x, Y[i]-y) > 3 for f, e in [fit(X[i], Y[i])] if f > 0 and f/e > 15]
    zp = np.median(z); f, e = fit(x, y); u = 10**(-0.4*(zp-20)); return f*u, e*u, len(z), 1.4826*np.median(abs(z-zp))
def photos():
    c = pd.read_csv(io.BytesIO(get(f"https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/mean.csv?ra={RA}&dec={DEC}&radius=0.05&nr.gte=3&pagesize=50000&columns=[objID,raMean,decMean,nr,rMeanPSFMag,iMeanPSFMag]")))
    l = pd.read_csv(io.BytesIO(get(f"https://irsa.ipac.caltech.edu/ibe/search/ztf/products/sci?POS={RA},{DEC}&WHERE={quote('obsjd>2459700')}&ct=csv")), dtype={"filefracday": str})
    d = read("brightness_history.csv"); d = d[d.source.str.contains("photo") & d.flux_mag20_is_1.notna()]
    def one(o):
        q = l[(l.filtercode == "z" + o["filter"]) & (abs(l.obsjd - 2400000.5 - o.mjd) < .35)]  # mjd in the table marks the night, not the minute
        if not len(q): return None
        r = q.loc[(q.maglimit - .8*q.seeing).idxmax()]; k = r.filefracday
        u = f"https://irsa.ipac.caltech.edu/ibe/data/ztf/products/sci/{k[:4]}/{k[4:8]}/{k[8:]}/ztf_{k}_{int(r.field):06d}_{r.filtercode}_c{int(r.ccdid):02d}_{r.imgtypecode}_q{int(r.qid)}_sciimg.fits?center={RA},{DEC}&size=300arcsec&gzip=false"
        try: f, e, n, sc = fit_photo(get(u), {"r": "rMeanPSFMag", "i": "iMeanPSFMag"}[o["filter"]], c)
        except Exception as x: print("not measured:", o.mjd, o["filter"], type(x).__name__, str(x)[:80]); return None
        return o.mjd, o["filter"], o.flux_mag20_is_1, o.flux_err, round(f, 3), round(e, 3), n, round(sc, 3)
    with ThreadPoolExecutor(4) as ex: rows = [x for x in ex.map(one, [o for _, o in d.iterrows()]) if x]
    t = pd.DataFrame(rows, columns="mjd band flux_in_table err_in_table flux_again err_again comparison_stars comparison_scatter_mag".split()); t.to_csv(os.path.join(HERE, "photo_check.csv"), index=False); print(t.to_string(index=False))
if __name__ == "__main__":
    if "--photos" in sys.argv: photos()
    else: seasons(); infrared()
