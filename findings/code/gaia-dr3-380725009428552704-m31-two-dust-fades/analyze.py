"""Gaia DR3 380725009428552704: two deep fades in visible light, and more infrared light during the first.
Needs numpy, pandas, astropy, requests. Run: python3 analyze.py   (add --wise to redo the infrared step: about 200 MB)
1. Averages the ZTF brightness measurements in brightness_history.csv by period (100 = mean of 2019 to 2023).
2. Downloads Gaia DR3 epoch photometry from VizieR and prints the 2015-2016 fade.
3. With --wise, downloads the unTimely WISE catalogues of tile 0096p393 and compares 2016-2017 with the other
   years for the star and for its neighbours."""
import gzip, io, os, sys, numpy as np, pandas as pd, requests
RA, DEC = 9.188586, 40.045474
HERE = os.path.dirname(os.path.abspath(__file__))

def get(url):
    for _ in range(3):
        r = requests.get(url, timeout=120)
        if r.ok: return r.content
    r.raise_for_status()

def ztf():
    d = pd.read_csv(os.path.join(HERE, "brightness_history.csv"), low_memory=False)
    d = d[d.source.str.startswith("ZTF")]; d["yr"] = 2000 + (d.mjd - 51544.5)/365.25
    for name, a, z in [("2019 to 2023", 2019, 2023.97), ("2 to 17 Jan 2024", 2024, 2024.05), ("31 Jan to 18 Feb 2024", 2024.07, 2024.2),
                       ("May to Aug 2024", 2024.3, 2024.62), ("Jun to early Sep 2025", 2025.4, 2025.685), ("Dec 2025 to Jun 2026", 2025.91, 2026.6)]:
        for b in "gr":
            q = d[(d.band == b) & (d.yr >= a) & (d.yr < z)]
            if len(q):
                w = 1/q.percent_error**2; print(f"ZTF {b} {name}: {(q.percent_of_normal*w).sum()/w.sum():.1f} +- {w.sum()**-.5:.1f} % ({len(q)} photos)")

def gaia():
    t = get(f"https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=I/355/epphot&-c={RA}%2B{DEC}&-c.rs=1&-out=TimeG,Gmag,FG,e_FG&-out.max=100").decode()
    r = [l.split("\t") for l in t.splitlines() if l[:1].isdigit()]
    d = pd.DataFrame([[float(x) for x in l] for l in r], columns=["day", "mag", "flux", "err"]); d["year"] = 2010 + d.day/365.25
    n = d[d.year < 2015.64].flux.median(); d["percent"] = 100*d.flux/n; print(d.round(2).to_string(index=False))

def wise():
    from astropy.io import fits
    U = "https://portal.nersc.gov/project/cosmo/data/unwise/neo7/untimely-catalog/009/0096p393/0096p393_%s_e%03d.cat.fits.gz"
    dark, rest = [7, 8, 9, 10, 11], [3, 4, 5, 6, 12, 13, 14, 15, 16]; c = np.cos(np.radians(DEC))
    for band, lo, hi, l2, h2 in (("w1", 200, 3000, 150, 600), ("w2", 300, 6000, 350, 1100)):
        T = []
        for e in range(17):
            t = fits.open(gzip.open(io.BytesIO(get(U % (band, e)))))[1].data
            k = np.hypot((t["ra"]-RA)*c, t["dec"]-DEC)*3600 < 420; T.append(np.c_[t["ra"][k], t["dec"][k], t["flux"][k]].astype(float))
        ref = T[5]; F = np.full((len(ref), 17), np.nan); star = np.zeros(17)
        for e, q in enumerate(T):
            D = np.hypot((ref[:, None, 0]-q[None, :, 0])*c, ref[:, None, 1]-q[None, :, 1])*3600; j = D.argmin(1)
            F[:, e] = np.where(D.min(1) < 3, q[j, 2], np.nan); star[e] = q[np.hypot((q[:, 0]-RA)*c, q[:, 1]-DEC).argmin(), 2]
        ok = np.isfinite(F).sum(1) >= 15; b = ok & (ref[:, 2] > lo) & (ref[:, 2] < hi); zp = np.nanmedian(F[b]/np.nanmedian(F[b], 1)[:, None], 0); F /= zp; star /= zp
        n = ok & (ref[:, 2] > l2) & (ref[:, 2] < h2); r = np.nanmean(F[n][:, dark], 1)/np.nanmean(F[n][:, rest], 1); s = star[dark].mean()/star[rest].mean()
        print(f"WISE {band.upper()}: 2016-2017 over other years = {s:.2f}; {n.sum()} neighbours: median {np.median(r):.2f}, {(r >= s).sum()} as high as the star")

if __name__ == "__main__":
    ztf(); gaia()
    if "--wise" in sys.argv: wise()
