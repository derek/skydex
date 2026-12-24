"""Did any star on Gaia DR4's microlensing list brighten a second time?

python3 repeat_audit.py [--cache FOLDER] [--out FOLDER]

Downloads (public, no login) Gaia DR4 vari_microlensing (ESA), ZTF light curves
(SNAD copy) and Gaia Science Alerts light curves, then applies one rule to all.
Time t is JD - 2455197.5 (days since 1 Jan 2010), as in Gaia DR4.
Needs numpy, pandas, scipy, requests. First run takes about 10 minutes.
"""
import argparse, io, json, os
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd, requests
from scipy.spatial import cKDTree

TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
SNAD = "https://db.ztf.snad.space/api/v3/data/latest/circle/full/json"
GSA = "http://gsaweb.ast.cam.ac.uk/alerts/"

def tap(q):
    r = requests.get(TAP, params=dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", QUERY=q), timeout=300)
    r.raise_for_status(); return pd.read_csv(io.StringIO(r.text))

def cached(path, make):
    if not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True); make().to_csv(path, index=False)
    return pd.read_csv(path)

def vec(ra, dec):
    ra, dec = np.radians(ra), np.radians(dec)
    return np.c_[np.cos(dec)*np.cos(ra), np.cos(dec)*np.sin(ra), np.sin(dec)]

def bins(t, m, e, nmin=2, floor=.008):
    """4-day bins: mean time, median magnitude, error."""
    k = np.floor(t/4).astype(int); o = []
    for b in np.unique(k):
        s = k == b
        if s.sum() >= nmin:
            o.append((t[s].mean(), np.median(m[s]), max(np.median(e[s])/np.sqrt(min(s.sum(), 4)), floor), s.sum()))
    return np.array(o)

def lens_dm(t, tm, te, u0):
    u2 = u0**2 + ((t-tm)/max(te, 10))**2
    return 2.5*np.log10((u2+2)/np.sqrt(u2*(u2+4)))

def rule(b, tm, te, u0, gap=60):
    """Repeat = two or more bins, two of them within `gap` days, brighter than the star's
    quiet level by 0.08 mag and 5 sigma, where Gaia's fitted lens adds < 0.02 mag.
    'fade' is the same rule turned upside down: the control."""
    out = lens_dm(b[:, 0], tm, te, u0) < .02
    if out.sum() < 8: return None
    base = np.median(b[out, 1]); sc = 1.48*np.median(abs(b[out, 1]-base)); r = {}
    for sg, n in ((-1, "bright"), (1, "fade")):
        z = sg*(b[:, 1]-base)
        ix = np.where(out & (z > np.maximum(.08, 5*np.hypot(b[:, 2], sc))))[0]
        if len(ix) > 1 and np.min(np.diff(b[ix, 0])) < gap:
            r[n] = (len(ix), round(b[ix, 0].min()), round(b[ix, 0].max()), round(z[ix].max(), 3))
    return r

def ztf(sid, ra, dec, cache):
    p = f"{cache}/ztf/{sid}.json"
    if not os.path.exists(p):
        os.makedirs(os.path.dirname(p), exist_ok=True)
        r = requests.get(SNAD, params=dict(ra=ra, dec=dec, radius_arcsec=1.2), timeout=120); r.raise_for_status()
        open(p, "w").write(r.text)
    for oid, v in json.load(open(p)).items():
        l = v["lc"]
        yield oid, v["meta"]["filter"], np.array([x["mjd"] for x in l])-55197, np.array([x["mag"] for x in l]), np.array([x["magerr"] for x in l])

def alert(name, cache):
    p = f"{cache}/gal/{name}.csv"
    if not os.path.exists(p):
        os.makedirs(os.path.dirname(p), exist_ok=True)
        r = requests.get(f"{GSA}alert/{name}/lightcurve.csv/", timeout=60); r.raise_for_status(); open(p, "w").write(r.text)
    t, m = [], []
    for l in open(p):
        c = l.strip().split(",")
        try: x, y = float(c[1])-2455197.5, float(c[2])
        except (ValueError, IndexError): continue
        t.append(x); m.append(y)
    return np.array(t), np.array(m)

def main():
    a = argparse.ArgumentParser(); a.add_argument("--cache", default="cache"); a.add_argument("--out", default="."); a = a.parse_args()
    C = a.cache
    ml = cached(f"{C}/ml.csv", lambda: tap("SELECT * FROM gaiadr4.vari_microlensing"))
    pos = cached(f"{C}/pos.csv", lambda: tap("SELECT g.source_id, g.ra, g.dec, g.phot_g_mean_mag FROM gaiadr4.gaia_source AS g JOIN gaiadr4.vari_microlensing AS m ON g.source_id = m.source_id"))
    d = pos.merge(ml, on="source_id").rename(columns=dict(paczynski0_te="te", paczynski0_u0="u0", paczynski0_tmax="tmax", phot_g_mean_mag="G"))
    print("events on Gaia's list:", len(d))

    north = d[d.dec > -29.5]
    if not os.path.isdir(f"{C}/ztf"):
        with ThreadPoolExecutor(4) as ex: list(ex.map(lambda r: list(ztf(r.source_id, r.ra, r.dec, C)), north.itertuples()))
    cov, hits = [], []
    for r in north.itertuples():
        n = 0; kinds = set()
        for oid, f, t, m, e in ztf(r.source_id, r.ra, r.dec, C):
            if len(t) < 10: continue
            b = bins(t, m, e)
            if len(b) < 8: continue
            q = rule(b, r.tmax, r.te, r.u0)
            if q is None: continue
            n = max(n, len(b))
            for k, v in q.items(): hits.append((r.source_id, "ZTF " + f[1], oid, k)+v); kinds.add(k)
        if n: cov.append((r.source_id, r.ra, r.dec, r.G, r.te, r.u0, r.tmax, "ZTF", n, "+".join(sorted(kinds)) or "steady"))
    nz = len(cov); print("ZTF: asked", len(north), "usable", nz)

    al = cached(f"{C}/alerts.csv", lambda: pd.read_csv(io.StringIO(requests.get(GSA+"alerts.csv", timeout=120).text), skipinitialspace=True))
    al.columns = [c.strip(" #") for c in al.columns]
    q, j = cKDTree(vec(al.RaDeg.values, al.DecDeg.values)).query(vec(d.ra.values, d.dec.values))
    names = np.where(q < np.radians(1.5/3600), al.Name.values[j], ""); nal = nused = 0
    for r, nm in zip(d.itertuples(), names):
        if not nm: continue
        nal += 1; t, m = alert(nm, C)
        if len(t) < 10: continue
        b = bins(t, m, np.full(len(t), .02), nmin=1, floor=.02)
        k = rule(b, r.tmax, r.te, r.u0, gap=120)
        if k is None: continue
        nused += 1
        for n, v in k.items(): hits.append((r.source_id, "Gaia alerts G", nm, n)+v)
        cov.append((r.source_id, r.ra, r.dec, r.G, r.te, r.u0, r.tmax, "Gaia alerts", len(b), "+".join(sorted(k)) or "steady"))
    print("Gaia alerts: matched", nal, "usable", nused)
    cov = pd.DataFrame(cov, columns="source_id ra dec G te_days u0 tmax light_curve bins_4d result".split())
    hits = pd.DataFrame(hits, columns="source_id light_curve id kind n_bins t_first t_last max_change_mag".split())
    cov.to_csv(f"{a.out}/checked_stars.csv", index=False); hits.to_csv(f"{a.out}/flagged_light_curves.csv", index=False)
    print("different stars with a usable light curve:", cov.source_id.nunique())
    print(hits.to_string())
    for lc in ("ZTF", "Gaia alerts"):
        c = cov[cov.light_curve == lc]; print(lc, "bright:", c.result.str.contains("bright").sum(), "fade control:", c.result.str.contains("fade").sum())
    s = cov.drop_duplicates("source_id").copy(); s["rep"] = s.source_id.isin(hits[hits.kind == "bright"].source_id)
    s["u0bin"] = pd.cut(s.u0, [0, .7, .9, 1.1, 1.5, 9]); print(s.groupby("u0bin", observed=True).rep.agg(["sum", "count"]))

if __name__ == "__main__":
    main()
