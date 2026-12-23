"""Gaia DR3 369276138450478336 on Las Cumbres (red, green) and CFHT CaHK (2017-2025) photos, independent of ZTF.
Needs numpy, pandas, scipy, astropy, requests. Run: python3 other_telescopes.py   (downloads public photos, up to 140 MB each)
Las Cumbres: public red (rp) and green (gp) photos of 30 s or longer that cover the star, up to 15 of the longest in each time slot. Each photo's sky position is
corrected with bright Pan-STARRS stars, its scale is set with steady stars, and the light in a fixed aperture is added up by period.
The error is the scatter of 60 empty places treated the same way. 100% = Pan-STARRS mean magnitude, 2010 to 2014.
CFHT: each photo is scaled to the middle value of the three photos of 26 July 2022 with steady neighbours. Photo 2540975 has a cosmic-ray hit on the star."""
import io, os, sys, warnings, numpy as np, pandas as pd, requests
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from scipy.ndimage import maximum_filter, gaussian_filter
from scipy.spatial import cKDTree
from astropy.io import fits
from astropy.wcs import WCS
warnings.filterwarnings("ignore")
RA, DEC = 11.485234640791338, 41.51700414858574
HERE = os.path.dirname(os.path.abspath(__file__)); CACHE = os.environ.get("PHOTO_CACHE", os.path.join(HERE, "photos")); os.makedirs(CACHE, exist_ok=True)

def get(url, **kw):
    for k in range(4):
        try:
            r = requests.get(url, timeout=120, **kw)
            if r.ok: return r.content
        except requests.RequestException: pass
    return None

def stars(rad=0.12):
    c = pd.read_csv(io.BytesIO(get(f"https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/mean.csv?ra={RA}&dec={DEC}&radius={rad}&nr.gte=3&rMeanPSFMag.lt=21.3&pagesize=20000&columns=[objID,raMean,decMean,gMeanPSFMag,rMeanPSFMag]")))
    c = c[(c.rMeanPSFMag > 12) & (c.gMeanPSFMag > 0)].drop_duplicates("objID").sort_values("objID").reset_index(drop=True)   # the archive returns rows in any order
    c["X"] = (c.raMean-RA)*np.cos(np.radians(DEC))*3600; c["Y"] = (c.decMean-DEC)*3600
    return c

def ap(im, x, y, r, r1, r2):
    i, j = int(round(x)), int(round(y)); h = int(r2)+2
    if not (h < i < im.shape[1]-h and h < j < im.shape[0]-h): return np.nan
    c = im[j-h:j+h+1, i-h:i+h+1]; yy, xx = np.mgrid[j-h:j+h+1, i-h:i+h+1]; q = np.hypot(xx-x, yy-y)
    f = np.clip(r-q+.5, 0, 1); s = np.median(c[(q > r1) & (q < r2)]); return ((c-s)*f).sum()

def frames():
    u = f"https://archive-api.lco.global/frames/?covers=POINT({RA}%20{DEC})&public=true&reduction_level=91&limit=100"; o = []; off = 0
    while True:
        r = requests.get(u+f"&offset={off}", timeout=90).json()["results"]; o += r; off += 100
        if len(r) < 100: break
    d = pd.DataFrame([dict(name=x["basename"], date=x["observation_date"][:19], filt=x["primary_optical_element"], exp=x["exposure_time"], tel=x["telescope_id"], url=x["url"]) for x in o])
    return d.drop_duplicates("name").sort_values("date").reset_index(drop=True)

def lco_one(a):
    f, c, empt = a
    p = os.path.join(CACHE, f["name"]+".npz")
    if os.path.exists(p): z = np.load(p); return z["f"], z["e"], float(z["zp"]), int(z["n"]), float(z["fw"])
    b = get(f["url"])
    if b is None: return None
    try:
        h = [h for h in fits.open(io.BytesIO(b)) if h.data is not None and np.ndim(h.data) == 2 and min(h.data.shape) > 500][0]
        im = np.array(h.data, "f4"); w = WCS(h.header); px = 3600*np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))
        x0, y0 = map(float, w.all_world2pix(RA, DEC, 0)); H = int(460/px); i0, j0 = max(0, int(x0)-H), max(0, int(y0)-H)
        im = im[j0:int(y0)+H, i0:int(x0)+H]
        if min(im.shape) < 250/px: return None
        im = np.where(np.isfinite(im), im, np.nanmedian(im)); sd = 1.48*np.median(abs(im-np.median(im)))
        g = gaussian_filter(im, 1.0/px); pk = np.argwhere((g == maximum_filter(g, int(8/px))) & (g > np.median(g)+6*sd*.4))
        v = g[pk[:, 0], pk[:, 1]]; pk = pk[np.argsort(-v)[:250]][:, ::-1].astype(float)
        X, Y = w.all_world2pix(c.raMean.values, c.decMean.values, 0); X = X-i0; Y = Y-j0
        bs = np.where((c.rMeanPSFMag < 17.5) & (X > 0) & (Y > 0) & (X < im.shape[1]) & (Y < im.shape[0]))[0]
        D = (pk[:, None]-np.c_[X, Y][bs][None]).reshape(-1, 2); D = D[np.abs(D).max(1) < 25/px]
        if len(D) < 8: return None
        n = cKDTree(D).query_ball_point(D, 1.5/px, return_length=True); s = np.median(D[cKDTree(D).query_ball_point(D[n.argmax()], 1.5/px)], 0)
        P = np.c_[X, Y]+s                                          # then a linear correction from centroids
        d, k = cKDTree(pk).query(P[bs]); ok = d < 2/px
        if ok.sum() < 8: return None
        A = np.c_[np.ones(ok.sum()), P[bs][ok]-P[bs].mean(0)]; T = pk[k[ok]]
        for _ in range(4):
            m = np.linalg.lstsq(A, T, rcond=None)[0]; res = np.hypot(*(T-A@m).T); g2 = res < max(3*np.median(res), .3); A, T = A[g2], T[g2]
        lin = lambda q: np.c_[np.ones(len(q)), q-P[bs].mean(0)]@m
        Q = lin(P); xe, ye = w.all_world2pix(empt[:, 0], empt[:, 1], 0); E = lin(np.c_[xe-i0, ye-j0]+s)
        r = 2.2/px; F = np.array([ap(im, *q, r, 6/px, 11/px) for q in Q]); Fe = np.array([ap(im, *q, r, 6/px, 11/px) for q in E])
        mag = c["rMeanPSFMag" if f["filt"] == "rp" else "gMeanPSFMag"].values
        u = c.iso.values & (mag > 14.5) & (mag < 18) & np.isfinite(F) & (F > 0) & (c.gMeanPSFMag-c.rMeanPSFMag < 1.1).values
        zp = np.median(mag[u]+2.5*np.log10(F[u])); np.savez(p, f=F*10**(.4*(25-zp)), e=Fe*10**(.4*(25-zp)), zp=zp, n=u.sum(), fw=np.median(res)*px)
        return F*10**(.4*(25-zp)), Fe*10**(.4*(25-zp)), zp, int(u.sum()), np.median(res)*px
    except Exception as e: return repr(e)[:80]

def las_cumbres():
    c = stars(); t = cKDTree(c[["X", "Y"]]); c["iso"] = t.query(c[["X", "Y"]], k=2)[0][:, 1] > 6
    rng = np.random.default_rng(3); e = []
    while len(e) < 60:
        x, y = rng.uniform(-150, 150, 2); d = np.hypot(c.X-x, c.Y-y)
        if (d > 5).all() and (d > np.where(c.rMeanPSFMag < 17, 20, 0)).all() and np.hypot(x, y) > 8: e.append((RA+x/3600/np.cos(np.radians(DEC)), DEC+y/3600))
    e = np.array(e); k0 = int(np.hypot(c.X, c.Y).argmin()); d = frames(); print(d.groupby(["filt", d.date.str[:4]]).exp.agg(["size", "sum"]).unstack(0).to_string())
    d = d[d.filt.isin(["rp", "gp"]) & (d.exp >= 30)]; edges = ["2014", "2023", "2023-09", "2023-11", "2024-01", "2024-04", "2025", "2026", "2026-06", "2027"]
    d["part"] = np.searchsorted(edges, d.date.values.astype(str), side="right"); d = d[d.part > 0].sort_values("exp", ascending=False, kind="stable").groupby(["filt", "part"]).head(15).sort_values("date").reset_index(drop=True); print(len(d), "photos to read", d.groupby(["filt", "part"]).size().to_dict(), flush=True)
    with ProcessPoolExecutor(6) as ex: R = list(ex.map(lco_one, [(f, c, e) for _, f in d.iterrows()]))
    ok = [isinstance(r, tuple) and np.isfinite(r[0][k0]) for r in R]; print("measured", sum(ok), "failed", pd.Series([str(r)[:60] for r, o in zip(R, ok) if not o]).value_counts().to_dict())
    d = d[ok].reset_index(drop=True); R = [r for r, o in zip(R, ok) if o]; F = np.array([r[0] for r in R]); E = np.array([r[1] for r in R]); sd = 1.48*np.nanmedian(abs(E-np.nanmedian(E, 1)[:, None]), 1)
    d["flux"] = F[:, k0]; d["empty_scatter"] = sd; out = []
    P = [("before the fade, to Oct 2023", "2014", "2023-11"), ("Sep to Oct 2023", "2023-09", "2023-11"), ("Nov to Dec 2023", "2023-11", "2024-01"), ("Jan to Mar 2024", "2024-01", "2024-04"), ("Apr to Dec 2024", "2024-04", "2025"), ("2025", "2025", "2026"), ("dark, Apr 2024 to Dec 2025", "2024-04", "2026"), ("2026 to May", "2026", "2026-06"), ("Jun 2026 on", "2026-06", "2027")]
    for b in ("rp", "gp"):
        mag = c["rMeanPSFMag" if b == "rp" else "gMeanPSFMag"].values; ref = 10**(.4*(25-mag)); cmp_ = np.where(c.iso & (abs(mag-mag[k0]) < .5) & (np.hypot(c.X, c.Y) < 250) & (np.arange(len(c)) != k0))[0]
        for nm, a, z in P:
            q = np.where((d.filt == b) & (d.date >= a) & (d.date < z))[0]
            if not len(q): continue
            q = q[sd[q] < 4*np.quantile(sd[q], .2)]; w = 1/sd[q]**2
            def av(G): 
                g = G[q]; md = np.nanmedian(g, 0); g = np.where(abs(g-md) > 6*sd[q][:, None]+.3*abs(md), np.nan, g); W = np.where(np.isfinite(g), w[:, None], 0); return np.nansum(g*W, 0)/W.sum(0)
            f = av(F); em = av(E); er = 1.48*np.nanmedian(abs(em-np.nanmedian(em))); co = 100*f[cmp_]/ref[cmp_]
            out.append(dict(telescope="Las Cumbres", band=b, period=nm, first=d.date[q[0]][:10], last=d.date[q[-1]][:10], photos=len(q), seconds=int(d.exp[q].sum()), percent_of_normal=round(100*(f[k0]-np.nanmedian(em))/ref[k0], 1), error=round(100*er/ref[k0], 1), comparison_median=round(np.nanmedian(co), 1), comparison_stars=int(np.isfinite(co).sum())))
    return out, d.drop(columns="url")

def settle(im, x, y, rad=9):
    """Shift predicted positions by the usual offset of the stars' centres (the sky positions of single photos can be off by 1 arcsec)."""
    bg = np.nanmedian(im); sd = 1.48*np.nanmedian(abs(im-bg)); D = []
    for a, b in zip(x, y):
        if not (rad+1 < a < im.shape[1]-rad-2 and rad+1 < b < im.shape[0]-rad-2): continue
        i, j = int(round(a)), int(round(b)); t = gaussian_filter(im[j-rad:j+rad+1, i-rad:i+rad+1]-bg, 1.5); q = np.unravel_index(t.argmax(), t.shape)
        if t.max() > 4*sd and 0 < q[0] < 2*rad and 0 < q[1] < 2*rad: D.append((i-rad+q[1]-a, j-rad+q[0]-b))
    if len(D) < 5: return x, y, 0
    D = np.array(D); n = cKDTree(D).query_ball_point(D, 2.5); k = max(n, key=len); s = np.median(D[k], 0); return x+s[0], y+s[1], len(k)

def cfht():
    c = stars(.04); k0 = int(np.hypot(c.X, c.Y).argmin()); m = {}
    ids = ["2237003", "2237004", "2240937", "2240938", "2514931", "2515089", "2539176", "2540975", "2541284", "2772099", "2772100", "2772101", "3253810"]
    def one(o):
        p = os.path.join(CACHE, f"cfht_{o}.fits")
        if not os.path.exists(p):
            b = get("https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/caom2ops/sync", params=dict(ID=f"cadc:CFHT/{o}p.fits.fz", CIRCLE=f"{RA} {DEC} 0.03"))
            if b is None or b[:6] != b"SIMPLE": return o, None
            open(p, "wb").write(b)
        H = fits.open(p)
        for h in H:
            if h.data is None or h.data.ndim != 2: continue
            w = WCS(h.header); x, y = w.all_world2pix(c.raMean.values, c.decMean.values, 0); im = np.array(h.data, float)
            x, y, ns = settle(im, x, y)
            if 25 < x[k0] < im.shape[1]-25 and 25 < y[k0] < im.shape[0]-25 and np.median(im) > 0:
                hd = {**dict(H[0].header), **dict(h.header)}; rng = np.random.default_rng(1); b = np.array([ap(im, x[k0]+u, y[k0]+v, 5, 13, 21) for u, v in rng.uniform(-90, 90, (300, 2)) if np.hypot(u, v) > 15])
                sg = 1.48*np.nanmedian(abs(b-np.nanmedian(b))); return o, (np.array([ap(im, *q, 5, 13, 21) for q in zip(x, y)]), sg, hd.get("DATE-OBS"), str(hd.get("FILTER")), ns, hd.get("EXPTIME"), hd.get("IQFINAL") or hd.get("IQELIXIR"))
        return o, None
    with ThreadPoolExecutor(6) as ex: m = dict(ex.map(one, ids))
    print("no CFHT photo of the spot:", [o for o in m if m[o] is None]); m = {o: v for o, v in m.items() if v is not None}
    print("too few stars found to place the photo:", [o for o in m if m[o][4] == 0]); m = {o: v for o, v in m.items() if v[4] > 0}
    old = np.nanmedian([m[o][0] for o in ("2772099", "2772100", "2772101")], 0); s0 = m["2772099"][1]; out = []
    for o, (f, sg, dt, fl, ns, ex, iq) in m.items():
        g = (old > 15*s0) & np.isfinite(f) & (np.arange(len(c)) != k0); r = f[g]/old[g]; sc = np.median(r)
        out.append(dict(telescope="CFHT", band=fl, period=o, first=dt, last=dt, photos=1, seconds=ex, percent_of_normal=round(100*f[k0]/sc/old[k0], 1), error=round(100*sg/sc/old[k0], 1), comparison_stars=int(g.sum()), comparison_scatter=round(148*np.median(abs(r/sc-1)), 1), note="cosmic-ray hit on the star, not used" if o == "2540975" else ""))
    return out

if __name__ == "__main__":
    b = cfht(); print(pd.DataFrame(b).to_string(), flush=True); a, d = las_cumbres(); t = pd.DataFrame(a+b); print(t.to_string())
    t.to_csv(os.path.join(HERE, "other_telescopes.csv"), index=False)
