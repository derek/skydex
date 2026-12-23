"""Infrared light (WISE 3.4 and 4.6 micron) at the position of Gaia DR3 369276138450478336, visit by visit.

Downloads small cut-outs of every NEOWISE single photo (2014-2024) from IRSA, subtracts the average of the
other visits of the same season (the telescope is turned half a circle between seasons, so the glare of
bright neighbours only cancels within a season), stacks each visit and measures what is left at the star.
Errors are the scatter of the same measurement at 500 other places in the same pictures.
Needs numpy, scipy, astropy, pandas and requests. About 700 small downloads, a few minutes.
Writes infrared_visits.csv next to this file.
"""
import io, os, time, warnings
import numpy as np, pandas as pd, requests
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
warnings.filterwarnings("ignore")
RA, DE = 11.485235, 41.517004
MEAN = {1: 40.9, 2: 51.3}             # unWISE catalogue brightness of the source, microjansky
UJY = {1: 0.3067, 2: 0.1707}          # microjansky per Vega nanomaggy
FWHM = {1: 6.3, 2: 6.8}               # arcsec, blur shape used for the fit
CAL = 0.81                            # measured / catalogue brightness of bright neighbours with this shape
BAD = sum(1 << b for b in (0,1,2,3,4,5,6,7,9,10,11,12,13,14,15,16,17,18,21,26,27,28))
N, PX = 121, 1.375                    # output grid, arcsec per pixel (WISE single photos: 2.75)
COS = np.cos(np.radians(DE))
yy, xx = np.mgrid[:N, :N]
gra, gde = -(xx - N//2)*PX/3600/COS + RA, (yy - N//2)*PX/3600 + DE

def get(url, **p):
    for k in range(4):
        try:
            r = requests.get(url, params=p, timeout=90)
            if r.status_code == 200: return r
        except requests.RequestException: pass
        time.sleep(1 + k)
    raise IOError(url)

def vizier(**p):
    for host in ("vizier.cfa.harvard.edu", "vizier.cds.unistra.fr"):      # two mirrors, one is often down
        try: t = requests.get(f"https://{host}/viz-bin/asu-tsv", params=p, timeout=200).text
        except requests.RequestException: continue
        l = [q.split("\t") for q in t.split("\n") if q and q[0] != "#"]
        if len(l) > 3 and len(l[0]) > 1: return [c.strip() for c in l[0]], l[3:]
    raise IOError("VizieR")

def cut(x):
    u = (f"https://irsa.ipac.caltech.edu/ibe/data/wise/neowiser/p1bm_frm/{x.scan_id[-2:]}/{x.scan_id}/"
         f"{int(x.frame_num):03d}/{x.scan_id}{int(x.frame_num):03d}-w{int(x.band)}-")
    a = [fits.open(io.BytesIO(get(u + f, center=f"{RA},{DE}", size="200arcsec", gzip="false").content))[0]
         for f in ("int-1b.fits", "msk-1b.fits.gz")]
    im, h = np.array(a[0].data, float), a[0].header
    bad = ((np.array(a[1].data).astype(int) & BAD) != 0) | ~np.isfinite(im)
    x_, y_ = WCS(h).all_world2pix(gra, gde, 0)
    s = map_coordinates(np.where(bad, 0, im), [y_, x_], order=1, cval=np.nan)
    s[map_coordinates(bad.astype(float), [y_, x_], order=1, cval=1) > .05] = np.nan
    return int(x.band), x.mjd_obs, s*10**(-.4*(h["MAGZP"] - 22.5))*(PX/2.75)**2*UJY[int(x.band)]/CAL

def flat(d):
    "take out a smooth sky, ignoring stars"
    g = np.isfinite(d); m = np.nanmedian(d); g &= np.abs(d - m) < 4*1.48*np.nanmedian(np.abs(d - m))
    u, w = (xx - 60)/60, (yy - 60)/60; A = np.stack([np.ones_like(u), u, w, u*u, w*w, u*w], -1)
    return d - A @ np.linalg.lstsq(A[g], d[g], rcond=None)[0]

def light(img, b, x, y):
    s = FWHM[b]/2.355/PX; p = np.exp(-.5*((xx - N//2 + x/PX)**2 + (yy - N//2 - y/PX)**2)/s**2); p /= p.sum()
    g = np.isfinite(img) & (p > p.max()*.02)
    return np.sum(img[g]*p[g])/np.sum(p[g]**2) if g.sum() > 30 else np.nan

def main():
    t = get("https://irsa.ipac.caltech.edu/ibe/search/wise/neowiser/p1bm_frm", POS=f"{RA},{DE}", ct="csv",
            columns="scan_id,frame_num,band,mjd_obs").text
    L = pd.read_csv(io.StringIO(t)); L = L[L.band.isin([1, 2])]
    with ThreadPoolExecutor(8) as po: F = list(po.map(cut, list(L.itertuples())))
    T = np.unique([f[1] for f in F]); V = np.r_[0, np.cumsum(np.diff(T) > 30)]; vis = dict(zip(T, V)); n = V.max() + 1
    l = vizier(**{"-source": "II/363/unwise", "-c": f"{RA} {DE:+}", "-c.rs": 90,
                  "-out": "RAJ2000,DEJ2000,FW1", "-out.max": 9999})[1]
    W = np.array([[float(v) if v.strip() else 0 for v in q] for q in l]); W = W[W[:, 2] > 1500]
    bx, by = (W[:, 0] - RA)*COS*3600, (W[:, 1] - DE)*3600
    rng, P = np.random.default_rng(4), []
    while len(P) < 500:               # other places: not on the source, not on a bright star
        x, y = rng.uniform(-50, 50, 2)
        if 12 < np.hypot(x, y) < 60 and np.hypot(bx - x, by - y).min() > 18: P.append((x, y))
    out = pd.DataFrame(dict(visit=np.arange(1, n + 1), mjd=[T[V == v].mean().round(2) for v in range(n)]))
    for b in (1, 2):
        al = [(vis[m], s) for k, m, s in F if k == b and np.isfinite(s).mean() > .5]; M = np.full((n, 501), np.nan)
        for season in (0, 1):
            A = [a for a in al if a[0] % 2 == season]
            ref = np.nanmedian([a[1] - np.nanmedian(a[1]) for a in A if a[0] < 20], 0)
            for v in sorted({a[0] for a in A}):
                st = np.nanmean([flat(a[1] - ref) for a in A if a[0] == v], 0)
                M[v] = [light(st, b, 0, 0)] + [light(st, b, *p) for p in P]
            k = np.arange(n) % 2 == season; M[k] -= np.nanmean(M[k & (np.arange(n) < 21)], 0)
        c = np.nanmedian(M[:, 1:], 1); out[f"w{b}_uJy"] = (MEAN[b] + M[:, 0] - c).round(1)
        out[f"w{b}_error"] = (1.48*np.nanmedian(np.abs(M[:, 1:] - c[:, None]), 1)).round(1)
    out.to_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), "infrared_visits.csv"), index=False)
    print(out.to_string(index=False))

if __name__ == "__main__": main()
