"""Gaia DR3 387313180021884288: is it on the old Palomar plates, and how has its red light changed?
Needs numpy, pandas, scipy, astropy, requests. Downloads public data only. Run: python3 analyze.py
1. Plate check: aperture signal-to-noise at the star's place on four digitised plates, next to isolated Pan-STARRS stars of known brightness.
2. Season medians of the measurements in brightness_history.csv.
3. Control: ZTF red season medians of the nearest steady star, about 9 arcsec away."""
import io, os, numpy as np, pandas as pd, requests
from astropy.io import fits
from astropy.wcs import WCS
from scipy.spatial import cKDTree
RA, DEC = 11.1466488, 42.0164563
HERE = os.path.dirname(os.path.abspath(__file__))
def get(u):
    for k in range(3):
        r = requests.get(u, timeout=60)
        if r.ok: return r.content
    r.raise_for_status()
def aper(a, x, y, r):
    x0, y0, h = int(round(x)), int(round(y)), int(5*r)+2
    if min(x0-h, y0-h) < 0 or x0+h >= a.shape[1] or y0+h >= a.shape[0]: return np.nan
    yy, xx = np.mgrid[y0-h:y0+h+1, x0-h:x0+h+1]; s = a[y0-h:y0+h+1, x0-h:x0+h+1]; q = np.hypot(xx-x, yy-y)
    an = s[(q > 2.5*r) & (q < 4.5*r)]; bg = np.median(an); sd = 1.4826*np.median(abs(an-bg)); w = q < r
    return (s[w]-bg).sum()/(sd*np.sqrt(w.sum()))
def plates():
    c = pd.read_csv(io.BytesIO(get(f"https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/mean.csv?ra={RA}&dec={DEC}&radius=0.035&rMeanPSFMag.lt=21.5&nr.gte=3&pagesize=5000&columns=[objID,raMean,decMean,nr,gMeanPSFMag,rMeanPSFMag]")))
    c = c[(c.rMeanPSFMag > 0) & (c.gMeanPSFMag > 0)].drop_duplicates("objID").reset_index(drop=True)
    P = np.c_[(c.raMean-RA)*np.cos(np.radians(DEC)), c.decMean-DEC]*3600; m = c.rMeanPSFMag.values
    iso = np.array([not any(k != i and m[k] < m[i]+1 for k in j) for i, j in enumerate(cKDTree(P).query_ball_point(P, 6))]) & (np.hypot(*P.T) > 3)
    out = []
    for name, col, lo in (("poss2ukstu_red", "rMeanPSFMag", 19.5), ("poss2ukstu_blue", "gMeanPSFMag", 20.0), ("poss1_blue", "gMeanPSFMag", 19.5), ("poss1_red", "rMeanPSFMag", 19.0)):
        h = fits.open(io.BytesIO(get(f"https://archive.stsci.edu/cgi-bin/dss_search?v={name}&r={RA}&d={DEC}&e=J2000&h=4&w=4&f=fits&c=none")))[0]
        w = WCS(h.header); a = h.data.astype(float); r = 2.5/(w.proj_plane_pixel_scales()[0].value*3600)
        k = iso & (c[col] > lo) & (c[col] <= lo+.5)
        X, Y = w.all_world2pix(c.raMean[k].values, c.decMean[k].values, 0); sn = np.array([aper(a, x, y, r) for x, y in zip(X, Y)]); sn = sn[np.isfinite(sn)]
        t = aper(a, *[float(v) for v in w.all_world2pix(RA, DEC, 0)], r)
        out.append(dict(plate=name, date=h.header["DATE-OBS"][:10], star_signal_to_noise=round(t, 1), comparison_band=col[0], comparison_from=lo, comparison_to=lo+.5, comparison_stars=len(sn), lowest_comparison_s2n=round(sn.min(), 1), median_comparison_s2n=round(np.median(sn), 1)))
    d = pd.DataFrame(out); d.to_csv(os.path.join(HERE, "plate_check.csv"), index=False); print(d.to_string())
def seasons():
    d = pd.read_csv(os.path.join(HERE, "brightness_history.csv")); d["season"] = np.floor(d.year-.45).astype(int)
    s = d.groupby(["telescope", "band", "season"]).agg(year=("year", "median"), mag=("mag", "median"), n=("mag", "size"), sd=("mag", "std")).reset_index()
    s["err"] = (1.2533*s.sd/np.sqrt(s.n)); s = s.drop(columns="sd").round(3); s.to_csv(os.path.join(HERE, "season_medians.csv"), index=False)
    print(s[s.band == "r"].to_string())
    f = pd.read_csv(os.path.join(HERE, "ztf_photo_measurements.csv")); print(f.groupby("season").ap.agg(["median", "size"]).round(1).to_string())
def control():
    j = requests.get(f"https://db.ztf.snad.space/api/v3/data/latest/circle/full/json?ra={RA}&dec={DEC}&radius_arcsec=14", timeout=60).json(); rows = []
    for o, v in j.items():
        ra, de = v["meta"]["coord"]["ra"], v["meta"]["coord"]["dec"]; sep = np.hypot((ra-RA)*np.cos(np.radians(DEC)), de-DEC)*3600
        if v["meta"]["filter"] != "zr" or sep < 3: continue
        for p in v["lc"]: rows.append((round(ra, 4), round(de, 4), round(sep, 1), 2000+(p["mjd"]-51544.5)/365.25, p["mag"]))
    d = pd.DataFrame(rows, columns="ra dec sep_arcsec year mag".split()); 
    if len(d) == 0: print("no control star"); return
    d["star"] = d.sep_arcsec.round(0); d["season"] = np.floor(d.year-.45).astype(int)
    t = d.groupby(["star", "season"]).mag.agg(["median", "size"]).round(3).reset_index(); t.to_csv(os.path.join(HERE, "control_star.csv"), index=False); print(t.to_string())
if __name__ == "__main__": plates(); seasons(); control()
