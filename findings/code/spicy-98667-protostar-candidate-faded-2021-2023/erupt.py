import io, time, collections, numpy as np, pandas as pd, requests, healpy as hp, pyarrow.parquet as pq
from scipy.spatial import cKDTree
S3 = "https://nasa-irsa-wise.s3.us-west-2.amazonaws.com/wise/neowiser/catalogs/p1bs_psd/healpix_k5/"
class Web(io.RawIOBase):  # reads parts of a file over the web
    def __init__(s, u): s.u, s.p = u, 0; s.n = int(s.get(0, 0).headers["Content-Range"].split("/")[-1])
    def get(s, a, b):
        for i in range(4):
            try: r = requests.get(s.u, headers={"Range": f"bytes={a}-{b}"}, timeout=60); r.raise_for_status(); return r
            except Exception as e: err = e; time.sleep(1 + i)
        raise err
    def seekable(s): return True
    def readable(s): return True
    def tell(s): return s.p
    def seek(s, o, w=0): s.p = o + (0, s.p, s.n)[w]; return s.p
    def readinto(s, b):
        k = min(len(b), s.n - s.p)
        if k <= 0: return 0
        b[:k] = s.get(s.p, s.p + k - 1).content; s.p += k; return k
def year(pix, y):  # every star in one patch in one year of the survey: middle brightness and number of readings
    f = pq.ParquetFile(Web(S3 + f"year{y}/neowiser-healpix_k5-year{y}.parquet/healpix_k0={pix >> 10}/healpix_k5={pix}/part0.snappy.parquet"))
    d = f.read(columns=["ra", "dec", "w1mpro", "w2mpro", "cc_flags", "qual_frame"], use_threads=False).to_pandas()
    d = d[(d.qual_frame > 0) & ~d.cc_flags.str[:2].str.contains("[DPHO]")]
    d["spot"] = hp.ang2pix(2**16, d.ra, d.dec, lonlat=True)
    g = d.groupby("spot").agg(n=("ra", "size"), ra=("ra", "median"), dec=("dec", "median"), w1=("w1mpro", "median"), w2=("w2mpro", "median"))
    return g, d
def sky(d): return hp.ang2vec(d.ra.values, d.dec.values, lonlat=True)
ARC = np.pi/180/3600
def patch(ra, dec):  # number of stars compared, and the ones at least 1 magnitude brighter in 2024 than in 2014
    pix = int(hp.ang2pix(32, ra, dec, nest=True, lonlat=True)); (_, old), (g, now) = year(pix, 1), year(pix, 11)
    g = g[(g.n >= 4) & (g.w1 < 13)]; g = g[g.w2.notna()]
    near = cKDTree(sky(old)).query_ball_point(sky(g), 3*ARC); w = old.w1mpro.values; w2 = old.w2mpro.values
    g["n14"] = [len(k) for k in near]; g["old1"] = [np.median(w[k]) if len(k) >= 3 else np.nan for k in near]; g["old2"] = [np.nanmedian(w2[k]) if len(k) >= 3 else np.nan for k in near]
    g["new"] = g.n14 == 0; g["rise"] = np.where(g.new, 15.5, g.old1) - g.w1
    red = g[g.w1 - g.w2 > 0.6]
    c = g[(g.w1 > 7) & (((g.rise >= 1) & (g.old2 - g.w2 >= 0.7)) | (g.new & (g.n >= 8) & (g.w1 > 8) & (g.w1 < 12) & (g.w1 - g.w2 > 0.4)))].sort_values("w1")
    keep = []  # one row per star
    for x in c.itertuples():
        if all(np.hypot((x.ra - k.ra)*np.cos(np.radians(x.dec)), x.dec - k.dec)*3600 > 6 for k in keep): keep.append(x)
    c = pd.DataFrame(keep, columns=["spot", *g.columns])
    c["red_neighbours"] = [(np.hypot((red.ra - x.ra)*np.cos(np.radians(x.dec)), red.dec - x.dec) < 0.15).sum() - 1 for x in keep]; c["patch"] = pix
    return len(g), len(red), c.sort_values("rise", ascending=False)
def half_years(rows):  # (mjd, W1, W2) readings to half-yearly middle values: year, W1, W2, readings
    v = collections.defaultdict(list)
    for m, a, b in rows: v[round((m - 56650)/182.6)].append((2000 + (m - 51544)/365.25, a, b))
    return [(*np.nanmedian(x, axis=0).round(2).tolist(), len(x)) for _, x in sorted(v.items()) if len(x) >= 4]
def history(ra, dec):  # one star's brightness, 2014 to 2024, from IRSA
    r = requests.get("https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query", params=dict(catalog="neowiser_p1bs_psd", spatial="cone", radius=2.5, radunits="arcsec", objstr=f"{ra} {dec}", outfmt=1, selcols="mjd,w1mpro,w2mpro"), timeout=60); r.raise_for_status()
    h, rows = None, []
    for l in r.text.splitlines():
        if l.startswith("|"): h = h or [x.strip() for x in l.strip("|").split("|")]
        elif l and l[0] != "\\":
            q = dict(zip(h, l.split()))
            try: rows.append((float(q["mjd"]), float(q["w1mpro"]), float(q["w2mpro"])))
            except ValueError: pass
    return half_years(rows)
def histories(stars, years=(1, 3, 5, 7, 9, 11)):  # the same from the star lists, for all the listed stars of ONE patch, when IRSA is slow
    out = [[] for _ in range(len(stars))]; pix = int(stars.patch.iloc[0])
    for y in years:
        f = pq.ParquetFile(Web(S3 + f"year{y}/neowiser-healpix_k5-year{y}.parquet/healpix_k0={pix >> 10}/healpix_k5={pix}/part0.snappy.parquet"))
        d = f.read(columns=["ra", "dec", "w1mpro", "w2mpro", "mjd"], use_threads=False).to_pandas()
        for o, x in zip(out, stars.itertuples()):
            k = d[(abs(d.dec - x.dec) < 2.5/3600) & (np.hypot((d.ra - x.ra)*np.cos(np.radians(x.dec)), d.dec - x.dec)*3600 < 2.5)].dropna()
            o.extend(zip(k.mjd, k.w1mpro, k.w2mpro))
    return [half_years(o) for o in out]
def label(h):
    w = np.array([x[1] for x in h])
    if len(w) < 6: return "too few"
    if np.ptp(w) < 0.35: return "flat"
    return "climbed" if w[:2].min() - w[-3:].max() >= 0.5 else "up and down"
