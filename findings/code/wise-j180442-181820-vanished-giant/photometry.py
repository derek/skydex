"""Downloads the VISTA cut-outs from ESO again and measures the star against nearby 2MASS stars.
Needs numpy, pandas, requests, astropy. Usage: python3 photometry.py"""
import io, requests, numpy as np, pandas as pd
from pathlib import Path
from astropy.io import fits
from astropy.wcs import WCS
RA, DEC = 271.178317, -18.305774
COLUMN = {"J": "Jmag", "H": "Hmag", "Ks": "Kmag"}

def twomass():
    r = requests.get("https://vizier.cfa.harvard.edu/viz-bin/asu-tsv", params={"-source": "II/246/out", "-c": f"{RA}{DEC:+}", "-c.rs": 75, "-out.max": 2000}, timeout=60)
    lines = [l for l in r.text.splitlines() if l and l[0] != "#"]
    t = pd.DataFrame([l.split("\t") for l in lines[3:]], columns=lines[0].split("\t"))
    for c in ["RAJ2000", "DEJ2000", "Jmag", "Hmag", "Kmag"]: t[c] = pd.to_numeric(t[c], errors="coerce")
    return t[t.Qflg.str.startswith("AAA")]

def aperture(d, x, y, r):  # light within r pixels, local background taken off
    x0, y0, k = int(round(x)), int(round(y)), int(r*4) + 3
    ya, xa = max(0, y0 - k), max(0, x0 - k); s = d[ya:y0 + k + 1, xa:x0 + k + 1]
    yy, xx = np.mgrid[ya:ya + s.shape[0], xa:xa + s.shape[1]]; q = np.hypot(xx - x, yy - y)
    ring = s[(q > 2.5*r) & (q < 4*r)]; bg = np.nanmedian(ring); noise = 1.48*np.nanmedian(abs(ring - bg))
    return np.nansum(s[q <= r] - bg), noise*np.sqrt((q <= r).sum())

stars = twomass()
for im in pd.read_csv(Path(__file__).parent/"vista_images.csv").sort_values("t_min").itertuples():
    r = requests.get("https://dataportal.eso.org/dataPortal/soda/sync", params={"ID": im.dp_id, "CIRCLE": f"{RA} {DEC} 0.02"}, timeout=90); r.raise_for_status()
    h = [x for x in fits.open(io.BytesIO(r.content)) if x.data is not None and x.data.ndim == 2][0]
    d, w = h.data.astype(float), WCS(h.header); rad = 1/(np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3600)
    col = COLUMN[im.band]; ref = stars[stars[col].between(11.8, 14.2)]; zero = []
    for x, y, m in zip(*w.all_world2pix(ref.RAJ2000, ref.DEJ2000, 0), ref[col]):
        if 10 < x < d.shape[1] - 10 and 10 < y < d.shape[0] - 10:
            f, e = aperture(d, x, y, rad)
            if f > 20*e: zero.append(m + 2.5*np.log10(f))
    f, e = aperture(d, *[float(v) for v in w.all_world2pix(RA, DEC, 0)], rad)
    print(f"{2000 + (im.t_min - 51544)/365.25:.3f} {im.band} {np.median(zero) - 2.5*np.log10(f):.2f} ({len(zero)} reference stars, signal to noise {f/e:.0f})")
