"""Control: how far do known quasars fall within 90 days?

Takes random SDSS DR16 quasars of r 18.8-19.8 north of -20 degrees, reads their ZTF light curves (SNAD service),
averages them in 20-day steps (3 or more photos) and compares each step with the brightest step 10 to 90 days before.
A light curve lists only photos where the quasar was seen, so quasar_control.csv also gives the longest silence and,
for silences over 300 days, how many times a star within 1 arcmin was measured meanwhile.
Usage: python3 quasars.py [number of quasars, default 100; the table used 1500]
Needs numpy, pandas and requests. Writes quasars_rerun.csv in the current folder.
"""
import io, sys, time
import numpy as np, pandas as pd, requests
from concurrent.futures import ThreadPoolExecutor

def get(url, **p):
    for k in range(4):
        try:
            r = requests.get(url, params=p, timeout=200)
            if r.status_code == 200: return r
        except requests.RequestException: pass
        time.sleep(1 + k)
    return None

def vizier(**p):
    for host in ("vizier.cfa.harvard.edu", "vizier.cds.unistra.fr"):      # two mirrors, one is often down
        try: t = requests.get(f"https://{host}/viz-bin/asu-tsv", params=p, timeout=200).text
        except requests.RequestException: continue
        l = [q.split("\t") for q in t.split("\n") if q and q[0] != "#"]
        if len(l) > 3 and len(l[0]) > 1: return [c.strip() for c in l[0]], l[3:]
    raise IOError("VizieR")

def falls(q):
    r = get("https://db.ztf.snad.space/api/v3/data/latest/circle/full/json", ra=q._RAJ2000, dec=q._DEJ2000, radius_arcsec=2)
    if r is None: return None
    L = [np.array([(p["mjd"], p["mag"]) for p in o["lc"]]) for o in r.json().values()
         if o["meta"]["filter"] == "zr" and len(o["lc"]) >= 20]
    if not L: return None
    m0 = np.median(max(L, key=len)[:, 1]); a = np.vstack(L); a = a[np.argsort(a[:, 0])]
    t, f = a[:, 0], 10**(-.4*(a[:, 1] - m0)); b = np.floor(t/20).astype(int)
    B = np.array([(t[b == u].mean(), np.median(f[b == u])) for u in np.unique(b) if (b == u).sum() >= 3])
    if len(B) < 8: return None
    d = 1.
    for x, y in B:
        p = (B[:, 0] < x - 10) & (B[:, 0] > x - 90)
        if p.any(): d = min(d, y/B[p, 1].max())
    return q.SDSS, len(t), round(d, 3), round(B[:, 1].min()/np.median(B[:, 1]), 3), round(np.diff(t).max(), 1)

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    names, rows = vizier(**{"-source": "VII/289/dr16q", "-out.max": "unlimited",
                            "-out": "SDSS,_RAJ2000,_DEJ2000,z,rmag,gmag", "rmag": "18.8..19.8"})
    q = pd.DataFrame(rows, columns=names)
    for c in q.columns[1:]: q[c] = pd.to_numeric(q[c], errors="coerce")
    q = q[(q._DEJ2000 > -20) & (q.z > .05)].reset_index(drop=True).sample(3000, random_state=5).head(n)
    q = q.rename(columns={"_RAJ2000": "RAJ", "_DEJ2000": "DEJ"})
    q = [type("Q", (), dict(SDSS=x.SDSS, _RAJ2000=x.RAJ, _DEJ2000=x.DEJ)) for x in q.itertuples()]
    with ThreadPoolExecutor(4) as po: out = [o for o in po.map(falls, q) if o]
    out = pd.DataFrame(out, columns=["sdss", "photos", "deepest_within_90d", "deepest_vs_median", "longest_silence_days"])
    out.to_csv("quasars_rerun.csv", index=False)
    print(len(out), "quasars; brightness left after the deepest 90-day fall, five lowest:", sorted(out.deepest_within_90d)[:5])
