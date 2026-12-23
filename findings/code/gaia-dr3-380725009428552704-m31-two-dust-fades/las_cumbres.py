"""Second-telescope check of the 2024 fade of Gaia DR3 380725009428552704 with public Las Cumbres photos.

Measures the light at the star's fixed place on each photo, together with its Pan-STARRS neighbours,
and sets the scale with 14.3-17.3 mag Pan-STARRS stars on the same photo. 100% = the star's usual light
in ZTF (g 20.95, r 20.04). Error bars are the scatter of 120 empty places measured the same way.
Needs numpy, pandas, scipy, astropy, requests. Downloads about 1 GB. Writes las_cumbres.csv.
"""
import io, sys, warnings
import numpy as np, pandas as pd, requests
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import median_filter
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
warnings.filterwarnings("ignore")

RA, DE = 9.1885863, 40.0454743
R_NORMAL, COLOUR = 20.042, 0.911            # ZTF r, and ZTF g-r, when the star is at its usual light
NIGHTS = [("2023-10-25", "rp"), ("2024-06-13", "rp"), ("2024-10-22", "w")]
COS = np.cos(np.radians(DE))


def reference(band, r, colour):
    """Magnitude expected in a Las Cumbres filter; the per-photo colour term takes up what is left."""
    return r + (0.45 * colour if band == "w" else 0)


def photos(day, band):
    j = requests.get("https://archive-api.lco.global/frames/", timeout=60, params=dict(
        covers=f"POINT({RA} {DE})", start=day, end=f"{day}T23:59:59", public="true",
        reduction_level=91, primary_optical_element=band, limit=100)).json()
    return sorted(j["results"], key=lambda f: f["basename"])


def cutout(url, half=240):
    data = requests.get(url, timeout=180).content
    h = [x for x in fits.open(io.BytesIO(data)) if x.data is not None and x.data.ndim == 2][0]
    w = WCS(h.header)
    x, y = w.all_world2pix(RA, DE, 0)
    px = np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix))) * 3600
    n = int(half / px)
    x0, y0 = int(x) - n, int(y) - n
    if min(x0, y0) < 0 or x0 + 2 * n > h.data.shape[1] or y0 + 2 * n > h.data.shape[0]:
        return None
    return h.data[y0:y0 + 2 * n, x0:x0 + 2 * n].astype(float), w[y0:y0 + 2 * n, x0:x0 + 2 * n], px


def psf(dx, dy, s):
    return (1 + (dx**2 + dy**2) / s**2) ** -2.8


b = requests.get("https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/mean.csv", timeout=90, params=dict(
    ra=RA, dec=DE, radius=0.075, **{"nr.gte": 3}, pagesize=50000,
    columns="[objID,raMean,decMean,nr,gMeanPSFMag,rMeanPSFMag]")).content
cat = pd.read_csv(io.BytesIO(b))
cat = cat[(cat.rMeanPSFMag > 0) & ((cat.gMeanPSFMag > 0) | (cat.rMeanPSFMag < 21.5))].drop_duplicates("objID")
P = np.c_[(cat.raMean - RA) * COS, cat.decMean - DE] * 3600
other = np.hypot(*P.T) > 1                                    # the star itself is added by hand
P, cat = P[other], cat[other]
rmag = cat.rMeanPSFMag.values
colour = np.clip(np.where(cat.gMeanPSFMag > 0, cat.gMeanPSFMag - rmag, 0.7), -0.3, 1.6)
tree = cKDTree(P)
apart = tree.query(P, k=2)[0][:, 1]
inner = (abs(P) < 170).all(1)
scale = np.where((rmag > 14.3) & (rmag < 17.3) & (apart > 6) & inner)[0]
comparison = np.where((abs(rmag - 19.95) < 0.45) & (apart > 5) & inner)[0]
rng, empty = np.random.default_rng(7), []
while len(empty) < 120:
    q = rng.uniform(-170, 170, 2)
    d, i = tree.query(q, k=8)
    if d[0] > 3 and np.all(d > np.where(rmag[i] < 18, 10, 0) + np.where(rmag[i] < 16, 15, 0)) and np.hypot(*q) > 20:
        empty.append(q)


def measure(url, band):
    c = cutout(url)
    if c is None:
        return None
    a, w, px = c
    bg = np.kron(median_filter(a[::2, ::2], size=31), np.ones((2, 2)))
    a = a - bg[:a.shape[0], :a.shape[1]]
    noise = 1.4826 * np.median(abs(a - np.median(a)))
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    pix = lambda Q: np.array(w.all_world2pix(RA + Q[:, 0] / 3600 / COS, DE + Q[:, 1] / 3600, 0)).T
    X, shape = pix(P), []
    for k in scale:                                           # sharpness and small pointing offset
        i, j = np.round(X[k]).astype(int)
        s = np.s_[j - 9:j + 10, i - 9:i + 10]
        z, dx, dy = a[s], xx[s] - X[k][0], yy[s] - X[k][1]
        if z.shape != (19, 19):
            continue
        f = least_squares(lambda p: (p[0] * psf(dx - p[1], dy - p[2], p[3]) + p[4] - z).ravel(), [z.max(), 0, 0, 2.5, 0]).x
        if f[0] > 8 * noise:
            shape.append((f[1], f[2], abs(f[3])))
    if len(shape) < 8:
        return None
    ox, oy, s0 = np.median(shape, 0)
    total = psf(*np.mgrid[-15:16, -15:16], s0).sum()

    def light(q, skip=None):
        x, y = pix(q[None])[0] + [ox, oy]
        m, i, j = int(9 / px), int(round(x)), int(round(y))
        s = np.s_[j - m:j + m + 1, i - m:i + m + 1]
        near = [n for n in tree.query_ball_point(q, 14) if n != skip and rmag[n] < 21.3 and np.hypot(*(P[n] - q)) > 1.2]
        gx, gy = xx[s].ravel(), yy[s].ravel()
        M = np.array([psf(gx - x, gy - y, s0) / total, np.ones(gx.size)]
                     + [psf(gx - X[n, 0] - ox, gy - X[n, 1] - oy, s0) / total for n in near]).T
        return np.linalg.solve(M.T @ M + 1e-6 * np.diag(np.arange(M.shape[1]) > 1), M.T @ a[s].ravel())[0]

    f = np.array([light(P[k], k) for k in scale])
    ok = f > 0
    if ok.sum() < 12:
        return None
    x, z = colour[scale][ok] - 0.7, reference(band, rmag, colour)[scale][ok] + 2.5 * np.log10(f[ok])
    use = np.ones(len(z), bool)
    for _ in range(4):
        fit = np.polyfit(x[use], z[use], 1)
        left = abs(z - np.polyval(fit, x))
        use = left < max(3 * 1.48 * np.median(left[use]), 0.03)
    percent = lambda flux, r, col: 100 * flux / 10 ** (0.4 * (np.polyval(fit, col - 0.7) - reference(band, r, col)))
    sharp = 2 * s0 * np.sqrt(2 ** (1 / 2.8) - 1) * px
    return dict(sharp=sharp, scatter=np.std(z[use] - np.polyval(fit, x[use])), n=use.sum(),
                star=percent(light(np.zeros(2)), R_NORMAL, COLOUR),
                empty=percent(np.array([light(q) for q in empty]), R_NORMAL, COLOUR),
                comp=percent(np.array([light(P[k], k) for k in comparison]), rmag[comparison], colour[comparison]))


mad = lambda v: 1.4826 * np.nanmedian(abs(v - np.nanmedian(v)))
rows = []
for day, band in NIGHTS:
    found = photos(day, band)
    M = [measure(f["url"], band) for f in found]
    # leave out photos that are trailed, blurred or badly scaled
    good = [(f, m) for f, m in zip(found, M) if m and m["scatter"] < 0.16 and 1.3 < m["sharp"] < 3.3 and m["n"] >= 12]
    if not good:
        print(day, band, "no usable photo of", len(found)); continue
    wt = np.array([1 / mad(m["empty"]) ** 2 for _, m in good]); wt /= wt.sum()
    e, c = wt @ np.array([m["empty"] for _, m in good]), wt @ np.array([m["comp"] for _, m in good])
    rows.append(dict(date=day, filter=band, photos_used=len(good), photos_found=len(found),
                     seconds=round(sum(f["exposure_time"] for f, _ in good)),
                     percent_of_normal=round(wt @ np.array([m["star"] for _, m in good]), 1), error=round(mad(e), 1),
                     empty_places_median=round(np.median(e), 1), comparison_stars=len(c),
                     comparison_median=round(np.median(c), 1), comparison_lowest=round(c.min(), 1),
                     comparison_scatter=round(mad(c), 1), first_photo=good[0][0]["basename"]))
    print(rows[-1], flush=True)
pd.DataFrame(rows).to_csv("las_cumbres.csv", index=False)
