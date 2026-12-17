"""Track A imaging measurements (frozen 17 Dec 2026 before any candidate cutout was opened).

For every frozen target and every public JWST NIRCam/MIRI stage-3 image (i2d) covering it:
  - read a 12" cutout (SCI, ERR) straight from the public STScI S3 copy (range requests)
  - forced aperture photometry at the target (r=0.15" NIRCam, r=0.35" MIRI), local annulus background,
    empirical noise from 300 random source-free apertures in the same cutout
  - same photometry at 8 "null" positions 3" from the target (blank-sky control for false detections)
  - windowed centroid of the target and of bright neighbours (for proper motion)
Writes trackA/phot.csv (one row per target x observation) and trackA/centroids.parquet-like csv.
"""
import os, sys, time, json, warnings, traceback
import numpy as np, pandas as pd
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits
from astropy.wcs import WCS
from astropy.coordinates import SkyCoord
import astropy.units as u
import sep
warnings.filterwarnings("ignore")
W = os.environ.get("WORKDIR", ".")
CUT = 12.0  # arcsec box
OUT = W + "/trackA/"
CACHE = W + "/.cache/cutouts/"
os.makedirs(CACHE, exist_ok=True)

def s3_url(obs_id, prop):
    o = obs_id.split("-o")[1][:3]
    return f"https://stpubdata.s3.amazonaws.com/jwst/public/jw{int(prop):05d}/L3/t/o{o}/{obs_id}_i2d.fits"

def get_cutout(obs_id, prop, ra, dec):
    fn = CACHE + f"{obs_id}__{ra:.5f}_{dec:.5f}.fits"
    if os.path.exists(fn):
        return fits.open(fn)
    url = s3_url(obs_id, prop)
    with fits.open(url, use_fsspec=True, fsspec_kwargs={"block_size": 2**20}) as h:
        hd = h["SCI"].header
        w = WCS(hd)
        x, y = w.world_to_pixel(SkyCoord(ra * u.deg, dec * u.deg))
        x, y = int(round(float(x))), int(round(float(y)))
        scale = np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix))) * 3600
        hw = int(CUT / 2 / scale)
        ny, nx = hd["NAXIS2"], hd["NAXIS1"]
        if not (0 <= x < nx and 0 <= y < ny):
            return None
        y0, y1, x0, x1 = max(0, y - hw), min(ny, y + hw + 1), max(0, x - hw), min(nx, x + hw + 1)
        sci = np.array(h["SCI"].section[y0:y1, x0:x1], dtype=np.float32)
        err = np.array(h["ERR"].section[y0:y1, x0:x1], dtype=np.float32)
        wc = w[y0:y1, x0:x1]
        nh = wc.to_header()
        for k in ["BUNIT", "PHOTMJSR", "PIXAR_SR"]:
            if k in hd: nh[k] = hd[k]
        ph = h[0].header
        for k in ["DATE-BEG", "MJD-BEG", "MJD-AVG", "FILTER", "PUPIL", "INSTRUME", "PROGRAM"]:
            if k in ph: nh[k] = ph[k]
            elif k in hd: nh[k] = hd[k]
    hl = fits.HDUList([fits.PrimaryHDU(), fits.ImageHDU(sci, nh, name="SCI"), fits.ImageHDU(err, nh, name="ERR")])
    hl.writeto(fn, overwrite=True)
    return fits.open(fn)

def measure(row):
    t, obs_id, prop, ra, dec, inst = row
    res = dict(target=t, obs_id=obs_id, proposal_id=prop, instrument=inst)
    try:
        h = get_cutout(obs_id, prop, ra, dec)
        if h is None:
            res["status"] = "outside"; return res, []
        sci = h["SCI"].data.astype(np.float64); err = h["ERR"].data.astype(np.float64)
        hd = h["SCI"].header; w = WCS(hd)
        scale = np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix))) * 3600
        res.update(mjd=hd.get("MJD-AVG", np.nan), pixscale=scale, filter=hd.get("FILTER"), pupil=hd.get("PUPIL"))
        # convert MJy/sr -> nJy per pixel
        conv = float(hd.get("PIXAR_SR", (scale / 206265) ** 2)) * 1e6 * 1e9 * 1e-6 * 1e6  # MJy/sr * sr -> MJy ; MJy -> nJy = 1e15
        conv = float(hd.get("PIXAR_SR", (scale / 206265) ** 2)) * 1e15
        img = np.nan_to_num(sci, nan=0.0) * conv
        bad = ~np.isfinite(sci) | (err <= 0) | ~np.isfinite(err)
        res["frac_bad_center"] = None
        x, y = [float(v) for v in w.world_to_pixel(SkyCoord(ra * u.deg, dec * u.deg))]
        rap = (0.35 if inst.startswith("MIRI") else 0.15) / scale
        # background-subtracted image
        bkg = sep.Background(np.ascontiguousarray(img), mask=bad, bw=32, bh=32)
        sub = np.ascontiguousarray(img - bkg.back())
        # detect sources for masking and neighbours
        objs, segm = sep.extract(sub, 2.0, err=bkg.globalrms, mask=bad, segmentation_map=True, minarea=5)
        # empirical aperture noise from random source-free apertures
        rng = np.random.default_rng(1)
        ny, nx = sub.shape
        srcmask = (segm > 0) | bad
        from scipy.ndimage import distance_transform_edt
        dist = distance_transform_edt(~srcmask)
        edge = int(np.ceil(rap + 2))
        dist[:edge, :] = 0; dist[-edge:, :] = 0; dist[:, :edge] = 0; dist[:, -edge:] = 0
        cy_ok, cx_ok = np.nonzero(dist > rap + 2)
        if len(cy_ok) > 0:
            pick = rng.choice(len(cy_ok), size=min(300, len(cy_ok)), replace=False)
            f, _, _ = sep.sum_circle(sub, cx_ok[pick].astype(float), cy_ok[pick].astype(float), rap)
            fl = np.array(f)
        else:
            fl = np.array([])
        sig = 1.4826 * np.median(np.abs(fl - np.median(fl))) if len(fl) > 30 else np.nan
        res["n_empty_ap"] = len(fl); res["ap_sigma_nJy"] = sig
        cy, cx = int(round(y)), int(round(x))
        res["center_bad"] = bool(bad[max(0, cy - 2):cy + 3, max(0, cx - 2):cx + 3].mean() > 0.2) if (0 <= cy < ny and 0 <= cx < nx) else True
        f, _, _ = sep.sum_circle(sub, [x], [y], rap)
        res["flux_nJy"] = f[0]; res["snr"] = f[0] / sig if sig > 0 else np.nan
        # null positions: 8 points at 3" radius
        nf = []
        for k in range(8):
            a = 2 * np.pi * k / 8
            xx, yy = x + 3.0 / scale * np.cos(a), y + 3.0 / scale * np.sin(a)
            if rap + 2 < xx < nx - rap - 2 and rap + 2 < yy < ny - rap - 2:
                ff, _, _ = sep.sum_circle(sub, [xx], [yy], rap); nf.append(ff[0] / sig)
        res["null_snr_json"] = json.dumps([round(v, 2) for v in nf])
        # centroid of target (windowed) if detected
        if np.isfinite(res["snr"]) and res["snr"] >= 5:
            xw, yw, fl2 = sep.winpos(sub, [x], [y], [max(1.0, 0.06 / scale)])
            sky = w.pixel_to_world(xw[0], yw[0])
            res["cen_ra"], res["cen_dec"] = sky.ra.deg, sky.dec.deg
        # neighbours for relative astrometry: bright compact sources
        nb = []
        for o in objs:
            snr_o = o["flux"] / (bkg.globalrms * np.sqrt(o["npix"]))
            if snr_o < 30 or o["flag"] != 0: continue
            if np.hypot(o["x"] - x, o["y"] - y) * scale < 0.5: continue
            xw, yw, _ = sep.winpos(sub, [o["x"]], [o["y"]], [max(1.0, 0.06 / scale)])
            sk = w.pixel_to_world(xw[0], yw[0])
            nb.append(dict(target=t, obs_id=obs_id, ra=sk.ra.deg, dec=sk.dec.deg, snr=snr_o, a=o["a"] * scale))
        res["status"] = "ok"
        return res, nb
    except Exception as e:
        res["status"] = "error:" + str(e)[:120]
        return res, []

if __name__ == "__main__":
    obs = pd.read_csv(OUT + "mast_jwst_obs.csv")
    L = pd.read_csv(OUT + "frozen_list_v1_dedup.csv").set_index("name")
    obs = obs[(obs.calib_level == 3) & (obs.dataRights == "PUBLIC") & obs.instrument_name.isin(["NIRCAM/IMAGE", "MIRI/IMAGE"])]
    obs = obs[obs.obs_id.str.contains("-o") & obs.obs_id.str.contains("_t")]
    jobs = [(r.target, r.obs_id, r.proposal_id, L.loc[r.target, "ra"], L.loc[r.target, "dec"], r.instrument_name) for _, r in obs.drop_duplicates(["target", "obs_id"]).iterrows()]
    print("jobs", len(jobs), flush=True)
    rows, nbs = [], []
    t0 = time.time()
    with ThreadPoolExecutor(int(os.environ.get("NTHREADS","24"))) as ex:
        for i, (r, nb) in enumerate(ex.map(measure, jobs)):
            rows.append(r); nbs += nb
            if i % 50 == 0:
                print(i, round(time.time() - t0), flush=True)
                pd.DataFrame(rows).to_csv(OUT + "phot.csv", index=False)
    pd.DataFrame(rows).to_csv(OUT + "phot.csv", index=False)
    pd.DataFrame(nbs).to_csv(OUT + "neighbours.csv", index=False)
    print("done", round(time.time() - t0), flush=True)
