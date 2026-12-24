#!/usr/bin/env python3
"""Star Hunter erupt hunt 3: helpers used after the card's own erupt.py. Public data only.
Search (step 3): patch() from erupt.py on the 12 seeded patches. This file: pictures, light curves, SPHEREx photometry."""
import io, re, time, threading, warnings, numpy as np, pandas as pd, requests
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
from scipy.interpolate import RegularGridInterpolator
warnings.filterwarnings("ignore")
IBE = "https://irsa.ipac.caltech.edu/ibe/"; LK = threading.Lock(); SES = threading.local()
SETS = {"2010": ("allsky/4band_p1bm_frm", 55200, 55500), "2014": ("neowiser/p1bm_frm", 56600, 57050), "2024": ("neowiser/p1bm_frm", 60200, 60700)}
def G(u, **k):
    for i in range(4):
        try: r = requests.get(u, timeout=90, **k); r.raise_for_status(); return r
        except Exception as e: err = e; time.sleep(2 + 2*i)
    raise err
def gator(cat, ra, dec, cols, rad=2.5):  # one cone from an IRSA table
    for k in range(6):  # the server often drops connections
        try:
            r = requests.get("https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query", params=dict(catalog=cat, spatial="cone", radius=rad, radunits="arcsec", objstr=f"{ra} {dec}", outfmt=1, selcols=cols), timeout=60); r.raise_for_status(); break
        except requests.RequestException:
            if k == 5: raise
            time.sleep(2 + 2*k)
    h = None; rows = []
    for l in r.text.splitlines():
        if l.startswith("|"): h = h or [x.strip() for x in l.strip("|").split("|")]
        elif l and l[0] != "\\": rows.append(dict(zip(h, l.split())))
    if h is None: raise RuntimeError(r.text[:200])
    d = pd.DataFrame(rows, columns=h)
    for c in d.columns:
        if c not in ("scan_id", "cc_flags", "clon", "clat"): d[c] = pd.to_numeric(d[c], errors="coerce")
    return d
def picture(ra, dec, key):  # median of 3 WISE exposures, north up, 180 arcsec wide, zero point 20.5
    s, a, b = SETS[key]; cat = "allsky_4band_p1bs_psd" if key == "2010" else "neowiser_p1bs_psd"
    L = gator(cat, ra, dec, "scan_id,frame_num,mjd", rad=60 if key == "2010" else 8)
    L = L[(L.mjd > a) & (L.mjd < b)].drop_duplicates(["scan_id", "frame_num"]).sort_values("mjd", ascending=key != "2024")
    off = (np.arange(91) - 45)*2/3600; DD = dec + off[:, None]*np.ones(91); RR = ra - off[None, :]*np.ones((91, 1))/np.cos(np.radians(DD)); ims = []
    for q in L.itertuples():
        if len(ims) >= 3: break
        fr = int(q.frame_num); u = IBE + f"data/wise/{s}/{q.scan_id[-2:]}/{q.scan_id}/{fr:03d}/{q.scan_id}{fr:03d}-w1-int-1b.fits?center={ra},{dec}&size=200arcsec&gzip=false"
        f = fits.open(io.BytesIO(G(u).content)); d = f[0].data.astype(float); hd = f[0].header
        d = d*10**(-0.4*(hd["MAGZP"] - 20.5)); d -= np.nanmedian(d)
        with LK: X, Y = WCS(hd).all_world2pix(RR, DD, 0)
        m = map_coordinates(np.nan_to_num(d), [Y, X], order=1, cval=np.nan)
        if np.isfinite(m).mean() > .9: ims.append(m)
    return np.nanmedian(ims, axis=0)
def spherex_list(ra, dec):  # every public SPHEREx image that covers the spot
    q = f"select a.uri,p.time_bounds_lower as t0,p.energy_bandpassname as band from spherex.artifact a join spherex.plane p on a.planeid=p.planeid where 1=contains(point('ICRS',{ra},{dec}),p.poly)"
    return pd.read_csv(io.StringIO(requests.get("https://irsa.ipac.caltech.edu/TAP/sync", params=dict(QUERY=q, FORMAT="csv"), timeout=110).text))
BADB = sum(1 << b for b in (0, 1, 2, 6, 7, 9, 10, 11, 14, 15, 17, 19, 20, 22, 25, 26, 27, 28, 29))
def spx(a):  # one SPHEREx cut-out with its point-spread function and wavelength
    u, ra, de = a; er = None
    for k in range(4):
        try:
            if not hasattr(SES, "s"): SES.s = requests.Session()
            b = SES.s.get(f"https://irsa.ipac.caltech.edu/{u}?center={ra},{de}d&size=0.03", timeout=25); b.raise_for_status()
            h = fits.open(io.BytesIO(b.content)); hd = h[1].header; x0 = 1 - hd["CRPIX1A"]; y0 = 1 - hd["CRPIX2A"]
            with LK: cx, cy = [float(v) for v in WCS(hd).all_world2pix(ra, de, 0)]
            ox, oy = cx + x0, cy + y0; t = h[5].data; j = int(np.argmin((t["XCENTER"] - ox)**2 + (t["YCENTER"] - oy)**2)); W = h[6].data
            I = RegularGridInterpolator((np.array(W["Y"][0]), np.array(W["X"][0])), np.array(W["VALUES"][0]), bounds_error=False, fill_value=None); lam, bw = I([(oy + 1, ox + 1)])[0]
            return dict(uri=u, img=h[1].data.astype("f4"), fl=h[2].data.astype("i4"), var=h[3].data.astype("f4"), zodi=h[4].data.astype("f4"), psf=np.array(t["EPSF"][j], dtype="f4"), lam=float(lam), bw=float(bw), hdr=hd.tostring())
        except Exception as e: er = repr(e)[:120]; time.sleep(1 + k)
    return dict(uri=u, err=er)
def field(ra, de, rad):  # CatWISE2020 neighbours brighter than W1 = 14, fitted together with the star
    x = G("https://vizier.cfa.harvard.edu/viz-bin/asu-tsv", params={"-source": "II/365/catwise", "-c": f"{ra:.6f}{de:+.6f}", "-c.rs": str(rad), "-out": "RA_ICRS,DE_ICRS,W1mproPM,W2mproPM", "-out.max": "900"}).text
    R = [l.split("\t") for l in x.splitlines() if l and l[0] != "#"]; R = [r for r in R if re.match(r"\s*\d", r[0])]
    c = pd.DataFrame([[float(v) if v.strip() else np.nan for v in r[:4]] for r in R], columns=["ra", "dec", "w1", "w2"]); c["sep"] = np.hypot((c.ra - ra)*np.cos(np.radians(de)), c.dec - de)*3600
    return c[(c.sep > 4.5) & (c.w1 < 14)].sort_values("sep").reset_index(drop=True)
def fit(r, ra, de, cw):  # brightness of the star and its neighbours in one image, in mJy
    w = WCS(fits.Header.fromstring(r["hdr"])); im = r["img"] - r["zodi"]; ny, nx = im.shape; yy, xx = np.mgrid[:ny, :nx]
    p = r["psf"]/r["psf"].sum()*25; n = (p.shape[0] - 1)/2; T = []; pp = []
    for a, b in [(ra, de)] + list(zip(cw.ra, cw.dec)):
        x, y = [float(v) for v in w.all_world2pix(a, b, 0)]; pp.append((x, y)); T.append(map_coordinates(p, [(yy - y)*5 + n, (xx - x)*5 + n], order=1, cval=0))
    e = .5/3600; h = pp[0]; s = w.all_world2pix(ra + e/np.cos(np.radians(de)), de, 0); m = w.all_world2pix(ra, de + e, 0)
    om = e*e*3600**2/abs((s[0] - h[0])*(m[1] - h[1]) - (s[1] - h[1])*(m[0] - h[0]))*2.350443e-11
    bad = ((r["fl"] & BADB) != 0) | ~np.isfinite(im) | ~(r["var"] > 0)
    if (T[0]*bad).sum() > .1*T[0].sum() or T[0].sum() < .9: return None
    A = np.array(T + [np.ones_like(im), (xx - h[0])/8, (yy - h[1])/8]); g = ~bad; S = np.sqrt(r["var"])[g]; M = (A[:, g]/S).T; Y = im[g]/S
    kc = np.ones(M.shape[1], bool)
    for i in range(1, len(T)): kc[i] = T[i][g].sum() > .5
    co = np.linalg.lstsq(M[:, kc], Y, rcond=None)[0]; ch = ((Y - M[:, kc]@co)**2).mean(); cov = np.linalg.inv(M[:, kc].T@M[:, kc])*max(ch, 1)
    f = np.full(M.shape[1], np.nan); f[kc] = co; er = np.full(M.shape[1], np.nan); er[kc] = np.sqrt(np.diag(cov))
    return dict(lam=r["lam"], t0=r["t0"], f=f[:len(T)]*om*1e9, e=er[:len(T)]*om*1e9)
def syn(l, f, band):  # SPHEREx brightness averaged over a WISE band (flat band 2.9-3.8 or 4.1-5.0 um), as a magnitude
    a, b, z = (2.9, 3.8, 306.68) if band == "w1" else (4.1, 5.0, 170.66); m = (l > a) & (l < b) & np.isfinite(f)
    v = [np.median(f[m & (l >= q) & (l < q + .1)]) for q in np.arange(a, b, .1) if (m & (l >= q) & (l < q + .1)).any()]
    return -2.5*np.log10(np.mean(v)/1000/z) if len(v) and np.mean(v) > 0 else np.nan
