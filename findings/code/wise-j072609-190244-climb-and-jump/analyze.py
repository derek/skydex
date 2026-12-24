#!/usr/bin/env python3
"""Re-measure WISE J072609.63-190244.9 from public archives: NEOWISE history and position, neighbours, SPHEREx brightness.
Needs numpy, pandas, scipy, astropy, requests, and hunt3.py, sphx_get.py, s3cut.py beside this file. About 5 minutes, 450 MB of small downloads.
VISTA and ZTF values are in pick_history.csv; they were measured with force() in photometry.py on ESO VVVX and IRSA ZTF images."""
import os, sys, pathlib, shutil, tempfile
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
os.environ.setdefault("CS_WORKDIR", tempfile.mkdtemp()); OUT = pathlib.Path(os.environ["CS_WORKDIR"], ".cache", "spx"); OUT.mkdir(parents=True, exist_ok=True); shutil.copy(HERE/"s3cut.py", OUT)
import pickle, numpy as np, pandas as pd, hunt3 as h3
from astropy.io import fits
from astropy.wcs import WCS
from scipy.interpolate import RegularGridInterpolator as RGI
from scipy.ndimage import map_coordinates
RA, DEC = 111.540166, -19.045807; C = np.cos(np.radians(DEC))
year = lambda m: 2000 + (np.asarray(m) - 51544)/365.25
ne = h3.gator("neowiser_p1bs_psd", RA, DEC, "ra,dec,mjd,w1mpro,w2mpro", rad=45)
def visits(a, b, r=2.5):
    k = ne[np.hypot((ne.ra - a)*C, ne.dec - b)*3600 < r].copy(); k["v"] = ((k.mjd - 56650)/182.6).round()
    g = k.groupby("v").agg(mjd=("mjd", "median"), n=("mjd", "size"), w1=("w1mpro", "median"), w2=("w2mpro", "median"), ra=("ra", "median"), dec=("dec", "median")); return g[g.n >= 4]
print("NEOWISE: year, W1, W2, arcsec east and north of the 2010 position")
for r in visits(RA, DEC).itertuples(): print(f"{float(year(r.mjd)):.1f} {r.w1:.2f} {r.w2:.2f} {(r.ra - RA)*C*3600:+.2f} {(r.dec - DEC)*3600:+.2f}")
# neighbours fitted with the star (CatWISE2020), and two close ones held at their 2MASS and WISE brightness: (um, mJy)
NEAR = pd.DataFrame([(111.536519, -19.042722, 14.824, 14.831), (111.545895, -19.049598, 14.265, 14.34), (111.538908, -19.038154, 13.585, 13.722), (111.533832, -19.038856, 14.295, 14.374), (111.532777, -19.053473, 7.244, 7.394), (111.551025, -19.042141, 12.927, 12.965), (111.537312, -19.033672, 14.942, 15.014), (111.55239, -19.051897, 14.597, 14.626)], columns=["ra", "dec", "w1", "w2"])
FIXED = [(111.537928, -19.045576, [(0.755, 0.2148), (0.868, 0.2679), (0.963, 0.3192), (1.235, 0.3824), (1.662, 0.4269), (2.159, 0.3191), (3.35, 0.1781), (4.6, 0.0989)]), (111.53833727317, -19.04396361874, [(0.755, 0.3487), (0.868, 0.4116), (0.963, 0.4768), (1.235, 0.5021), (1.662, 0.5353), (2.159, 0.4002), (3.35, 0.2037), (4.6, 0.1131)])]
for q in NEAR.itertuples():
    z = visits(q.ra, q.dec)
    if len(z) > 5: print(f"neighbour W1 {q.w1:.2f}: NEOWISE range W1 {np.ptp(z.w1):.2f} W2 {np.ptp(z.w2):.2f}")
import sphx_get
R = sphx_get.grab("pick", RA, DEC, hw=9); DT = pickle.load(open(OUT/"detector_tables.pkl", "rb"))
II = {k: RGI((d["Y"], d["X"]), d["V"], bounds_error=False, fill_value=None) for k, d in DT.items()}
def one(r):
    ox, oy = r["oxy"]; r["lam"], r["bw"] = [float(v) for v in II[r["det"]]([(oy + 1, ox + 1)])[0]]; r["psf"] = DT[r["det"]]["psf"][r["j"]]
    w = WCS(fits.Header.fromstring(r["hdr"])); p = r["psf"]/r["psf"].sum()*25; n = (p.shape[0] - 1)/2; im = r["img"].copy(); ny, nx = im.shape; yy, xx = np.mgrid[:ny, :nx]
    e = .5/3600; h = w.all_world2pix(RA, DEC, 0); s = w.all_world2pix(RA + e/C, DEC, 0); m = w.all_world2pix(RA, DEC + e, 0)
    om = e*e*3600**2/abs((s[0] - h[0])*(m[1] - h[1]) - (s[1] - h[1])*(m[0] - h[0]))*2.350443e-11
    for a, b, sed in FIXED:
        x, y = [float(v) for v in w.all_world2pix(a, b, 0)]; f = np.exp(np.interp(np.log(r["lam"]), *np.log(np.array(sed).T)))
        im = im - map_coordinates(p, [(yy - y)*5 + n, (xx - x)*5 + n], order=1, cval=0)*f/(om*1e9)
    r["img"] = im; return h3.fit(r, RA, DEC, NEAR)
F = sorted((q for q in (one(r) for r in R if "err" not in r) if q), key=lambda q: q["lam"])
L, A, T = (np.array([q[k] for q in F]) for k in ("lam", "f", "t0")); print(len(F), "SPHEREx images used")
s = np.sort(np.unique(np.round(T))); cut = [0] + [(a + b)/2 for a, b in zip(s, s[1:]) if b - a > 45] + [1e6]
for a, b in zip(cut, cut[1:]):
    m = (T > a) & (T < b)
    if m.sum() > 12: print(f"{float(year(np.median(T[m]))):.2f}: W1 {h3.syn(L[m], A[m, 0], 'w1'):.2f} W2 {h3.syn(L[m], A[m, 0], 'w2'):.2f}")
