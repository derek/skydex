"""Light left at the star's place at 3.4 and 4.6 um while it was dark (NEOWISE).

Downloads about 520 public WISE exposures (about 2 GB, from Amazon), puts them on one grid, and
fits the star's place together with every neighbour seen by VISTA in the dark years.
The shape of a point of light is the star itself: bright years minus dark years.
Needs numpy, pandas, scipy, astropy, requests. Usage: python3 leftover_infrared.py [cache folder]
"""
import io, os, sys, warnings
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd, requests
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
from scipy.optimize import nnls
warnings.filterwarnings("ignore")
RA, DE = 271.178317, -18.305774
HERE = os.path.dirname(os.path.abspath(__file__)); CACHE = sys.argv[1] if len(sys.argv) > 1 else "wise_cutouts"
BUCKET = "https://nasa-irsa-wise.s3.amazonaws.com/wise/neowiser/images/p1bm_frm/"
STEP, N = 1.375, 30
AX = np.arange(-N, N + 1) * STEP; GX, GY = np.meshgrid(AX, AX); GR = np.hypot(GX, GY)

def cutout(r):
    name = f"{r.scan_id}{int(r.frame_num):03d}-w{int(r.band)}"; f = f"{CACHE}/{name}.npy"
    if os.path.exists(f): return np.load(f)
    q = requests.get(f"{BUCKET}{r.scan_id[-2:]}/{r.scan_id}/{int(r.frame_num):03d}/{name}-int-1b.fits", timeout=60)
    if q.status_code != 200: return None
    h = fits.open(io.BytesIO(q.content))[0]; w = WCS(h.header)
    x, y = w.all_world2pix(RA + GX / 3600 / np.cos(np.radians(DE)), DE + GY / 3600, 0)
    if x.min() < 1 or y.min() < 1 or x.max() > h.data.shape[1] - 2 or y.max() > h.data.shape[0] - 2: return None
    i0, j0 = int(x.min()) - 4, int(y.min()) - 4; i0, j0 = max(i0, 0), max(j0, 0)
    d = h.data[j0:int(y.max()) + 6, i0:int(x.max()) + 6].astype(float); bad = ~np.isfinite(d)
    o = map_coordinates(np.where(bad, np.nanmedian(d), d), [y - j0, x - i0], order=3)
    o[map_coordinates(bad.astype(float), [y - j0, x - i0], order=1) > .05] = np.nan
    o *= 10 ** (-.4 * (h.header["MAGZP"] - 20.5)); np.save(f, o); return o

def main():
    os.makedirs(CACHE, exist_ok=True)
    L = pd.read_csv(HERE + "/wise_images.csv", dtype={"scan_id": str}); nb = pd.read_csv(HERE + "/wise_neighbours.csv")
    with ThreadPoolExecutor(12) as ex: L["im"] = list(ex.map(cutout, [r for _, r in L.iterrows()]))
    L = L[[i is not None for i in L.im]].copy(); L["ep"] = ((2000 + (L.mjd_obs - 51544.5) / 365.25) * 2).round() / 2
    def mean(b, eps): return np.nanmedian(np.stack([i - np.nanmedian(i) for i in L[(L.band == b) & L.ep.isin(eps)].im]), 0)
    out = []
    for b, um in ((1, 3.4), (2, 4.6)):
        for half in (0, .5):
            P = np.nan_to_num(mean(b, [2021 + half, 2022 + half, 2023 + half]) - mean(b, [2017 + half, 2018 + half])); P -= np.median(P[GR > 36])
            for y in range(2014, 2021):
                d = mean(b, [y + half]); m = (GR < 17) & np.isfinite(d)
                sh = lambda x0, y0: map_coordinates(P, [(GY[m] - y0) / STEP + N, (GX[m] - x0) / STEP + N], order=3, cval=0)
                one = np.ones(m.sum())
                A = [sh(0, 0)] + [sh(q.x, q.y) for q in nb.itertuples()] + [one, -one, GX[m], -GX[m], GY[m], -GY[m]]
                out.append((um, y + half, round(100 * nnls(np.array(A).T, d[m])[0][0], 2)))
    t = pd.DataFrame(out, columns=["band_um", "half_year", "percent_of_normal"]).sort_values(["band_um", "half_year"])
    print(len(L), "exposures used"); print(t.to_string(index=False))

if __name__ == "__main__": main()
