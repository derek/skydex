"""Gaia DR3 369276138450478336: how far did it fade, and is it on the CFHT photos?
Needs numpy, pandas, astropy, requests. Run: python3 analyze.py
1. Averages the ZTF brightness measurements in brightness_history.csv in time steps.
2. Downloads four public CFHT CaHK photos and measures the star before (2022) and during (2025) the fade,
   scaling the 2025 photo with nearby steady stars. The middle value of the three 2022 photos rejects cosmic-ray hits.
3. Checks the comparison stars in comparison_stars.csv."""
import io, os, numpy as np, pandas as pd, requests
from astropy.io import fits
from astropy.wcs import WCS
RA, DEC = 11.485234640791338, 41.51700414858574
HERE = os.path.dirname(os.path.abspath(__file__))

def get(url, **kw):
    for _ in range(3):
        r = requests.get(url, timeout=60, **kw)
        if r.ok: return r.content
    r.raise_for_status()

def mean(q):
    w = 1/q.flux_error**2
    return (q.flux_zp25*w).sum()/w.sum(), w.sum()**-.5, len(q)

def fade():
    d = pd.read_csv(os.path.join(HERE, "brightness_history.csv"), dtype={"ztf_photo": str})
    d = d[(d.source == "ZTF photo, measured here") & (d.flux_error < 30)]
    steps = [2023.8, 2023.98, 2024.03, 2024.1, 2024.2, 2024.4, 2024.55, 2024.7, 2024.85, 2025.1, 2025.5, 2025.72, 2025.87, 2026.15, 2026.4]
    out = []
    for b in "gri":
        q = d[d.band == b]; normal = mean(q[q.year < 2024.02])[0]
        for name, lo, hi in [("dark, Feb 2024 to Jan 2026", 2024.06, 2026.2)] + [("step", *x) for x in zip(steps[:-1], steps[1:])]:
            s = q[(q.year >= lo) & (q.year < hi)]
            if len(s):
                f, e, n = mean(s); out.append(dict(band=b, what=name, year=round(np.average(s.year, weights=1/s.flux_error**2), 3), photos=n, percent_of_normal=round(100*f/normal, 1), error=round(100*e/normal, 1)))
    t = pd.DataFrame(out); t.to_csv(os.path.join(HERE, "fade_steps.csv"), index=False); print(t.to_string())

def aperture(im, x, y):
    i, j = int(round(x)), int(round(y))
    if not (25 < i < im.shape[1]-25 and 25 < j < im.shape[0]-25): return np.nan, np.nan
    c = im[j-22:j+23, i-22:i+23]; yy, xx = np.mgrid[j-22:j+23, i-22:i+23]; r = np.hypot(xx-x, yy-y)
    sky = c[(r > 13) & (r < 21)]; s = np.median(sky); sd = 1.4826*np.median(abs(sky-s)); m = r < 5
    return (c[m]-s).sum(), sd*np.sqrt(m.sum())

def cfht():
    c = pd.read_csv(io.BytesIO(get(f"https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/mean.csv?ra={RA}&dec={DEC}&radius=0.039&nr.gte=3&rMeanPSFMag.lt=20.8&pagesize=5000&columns=[objID,raMean,decMean,rMeanPSFMag]")))
    c = c[c.rMeanPSFMag > 14].drop_duplicates("objID").reset_index(drop=True)
    k0 = int(np.argmin(np.hypot((c.raMean-RA)*np.cos(np.radians(DEC)), c.decMean-DEC)))
    m = {}
    for o in ("2772099", "2772100", "2772101", "3253810"):
        b = get("https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/caom2ops/sync", params=dict(ID=f"cadc:CFHT/{o}p.fits.fz", CIRCLE=f"{RA} {DEC} 0.03"))
        for h in fits.open(io.BytesIO(b)):
            if h.data is None or h.data.ndim != 2: continue
            w = WCS(h.header); x, y = w.all_world2pix(c.raMean.values, c.decMean.values, 0); im = np.array(h.data, float)
            if 0 < x[k0] < im.shape[1] and 0 < y[k0] < im.shape[0] and np.median(im) > 0: m[o] = np.array([aperture(im, *p) for p in zip(x, y)])
    old = np.nanmedian([m[o][:, 0] for o in ("2772099", "2772100", "2772101")], 0); err = m["2772099"][:, 1]/3**.5; new, ne = m["3253810"].T
    good = (old/err > 25) & np.isfinite(new) & (np.arange(len(c)) != k0); sc = np.median(new[good]/old[good])
    print(f"CFHT CaHK: {good.sum()} comparison stars; star in 2025 at {100*new[k0]/sc/old[k0]:.1f} +- {100*ne[k0]/sc/old[k0]:.1f} % of its 2022 light")
    pd.DataFrame(dict(PS1_objID=c.objID.astype(str), r_mag=c.rMeanPSFMag, percent_of_2022=100*new/sc/old, error=100*ne/sc/old, is_the_star=np.arange(len(c)) == k0))[good | (np.arange(len(c)) == k0)].round(2).to_csv(os.path.join(HERE, "cfht_check.csv"), index=False)

def comparison():
    d = pd.read_csv(os.path.join(HERE, "comparison_stars.csv"), dtype={"PS1_objID": str}); r = d.flux_may2026/d.flux_late2023*100
    print(f"Comparison stars in May 2026: {r[~d.is_the_star].min():.0f} to {r[~d.is_the_star].max():.0f} % of late 2023; the star {r[d.is_the_star].iloc[0]:.0f} %")

if __name__ == "__main__": fade(); cfht(); comparison()
