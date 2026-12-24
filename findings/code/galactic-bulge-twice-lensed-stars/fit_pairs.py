"""Download the KMTNet light curves at every repeat place and fit a single-lens curve to each peak.

Run repeat_search.py first. Writes all_peak_fits.csv, prints how many places have two lens-like peaks, then fits
the first peak of the giant (KMT-2016-BLG-0336) again with Gaia's G points, taking all of Gaia's light to be the lensed star.
"""
import io, os, sys, tarfile
from concurrent.futures import ThreadPoolExecutor
from multiprocessing import Pool
import numpy as np, pandas as pd, requests
from scipy.optimize import least_squares
os.environ.setdefault("LENS_LC", "lc"); os.environ["OMP_NUM_THREADS"] = "1"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lensfit
from repeat_search import read_lists

LC, GIANT = os.environ["LENS_LC"], "4044193364007000448"


def fetch(name):
    y, n = name.split("-")[1], name.split("-")[3]
    if y == "2015" or os.path.isdir(f"{LC}/{name}"):           # no pySIS files for 2015
        return
    r = requests.get(f"https://kmtnet.kasi.re.kr/ulens/event/{y}/data/KB{y[2:]}{n}/pysis/pysis.tar.gz", timeout=90)
    if r.status_code != 200:
        return print(name, "has no light curve file")
    os.makedirs(f"{LC}/{name}")
    with tarfile.open(fileobj=io.BytesIO(r.content)) as tar:
        for m in tar.getmembers():
            if m.isfile() and m.name.endswith(".pysis"):       # write by base name only
                open(f"{LC}/{name}/{os.path.basename(m.name)}", "wb").write(tar.extractfile(m).read())


def places():
    """Join pairs that share an event into places; split each place into peaks more than 200 days apart."""
    e = read_lists().set_index("name"); home = {}
    for a, b in pd.read_csv("repeat_pairs.csv")[["first", "second"]].values:
        s = home.get(a, {a}) | home.get(b, {b})
        home.update({n: s for n in s})
    out = []
    for s in {id(s): s for s in home.values()}.values():
        x = e.loc[sorted(s)]
        near = e[(np.hypot((e.ra - x.ra.mean()) * np.cos(np.radians(x.dec.mean())), e.dec - x.dec.mean()) < 2 / 3600)]
        x = pd.concat([x, near]).pipe(lambda d: d[~d.index.duplicated()]).sort_values("t")
        out.append((x.ra.mean(), [p for _, p in x.groupby((x.t.diff() > 200).cumsum())]))
    return [p for _, p in sorted(out, key=lambda z: z[0])]


def lens_like(q):
    """Clearly beats a flat line and a bell curve, is not lopsided, and has data on both sides of the peak."""
    return q["dflat"] > 300 and q["dbell"] > 12 and q["dskew"] < max(12, .03 * q["dbell"]) and min(q["before"], q["after"]) >= 5


def gaia():
    f = f"{LC}/gaia_{GIANT}.csv"
    if not os.path.exists(f):
        r = requests.get("https://gea.esac.esa.int/data-server/data", timeout=150, params=dict(
            RETRIEVAL_TYPE="EPOCH_PHOTOMETRY", ID=GIANT, FORMAT="csv", RELEASE="Gaia DR4", DATA_STRUCTURE="DATAMODEL_STANDARD"))
        r.raise_for_status(); open(f, "wb").write(r.content)
    g = pd.read_csv(f)[["g_obs_time", "g_flux", "g_flux_error"]].dropna(); g.columns = ["t", "f", "ef"]
    g = g[(g.f > 0) & (g.ef > 0)].sort_values("t")
    m = g.f.median()
    return pd.DataFrame(dict(t=g.t + 5197, f=g.f / m * 40, ef=np.maximum(g.ef, .006 * g.f) / m * 40)).reset_index(drop=True)


def giant_first_peak():
    D = [(f"{n} {l}", b) for n in ("KMT-2016-BLG-0336", "KMT-2017-BLG-1499") for l, b in lensfit.load(n) if not l.endswith("V")]
    D = lensfit.rescale(D + [("Gaia G", gaia())], lensfit.lens([7729, np.log(47), np.log(.75)]))
    free = lensfit.fit(D, lensfit.lens, [(7729, np.log(47), np.log(.7)), (7729, np.log(80), np.log(.2))])

    def res(p):
        a = lambda t: lensfit.magnification(t, p[0], np.exp(p[1]), np.exp(p[2])); z = []
        for l, b in D:
            m = a(b.t.values); M = np.c_[m] if l == "Gaia G" else np.c_[m - 1, np.ones(len(m))]
            M = M / b.ef.values[:, None]; y = b.f.values / b.ef.values
            z.append(y - M @ np.linalg.lstsq(M, y, rcond=None)[0])
        return np.concatenate(z)
    one = min((least_squares(res, (7729, np.log(te), np.log(u)), loss="soft_l1", f_scale=3, x_scale=[2, .2, .2])
               for te, u in ((47, .75), (60, .5))), key=lambda r: r.cost)
    for lab, r in (("no blended light in Gaia", one), ("any blended light", free)):
        e = np.sqrt(np.diag(np.linalg.pinv(r.jac.T @ r.jac))); te, u = np.exp(r.x[1:3])
        print(f"giant, first peak, {lab}: t0 {r.x[0]:.1f} +- {e[0]:.1f}  tE {te:.1f} +- {te * e[1]:.1f}  u0 {u:.2f} +- {u * e[2]:.2f}  cost {2 * r.cost:.1f}")
    return D, one, free


if __name__ == "__main__":
    os.makedirs(LC, exist_ok=True); P = places()
    with ThreadPoolExecutor(3) as ex:
        list(ex.map(fetch, {n for p in P for x in p for n in x.index}))
    jobs = []
    for g, p in enumerate(P):
        for c, x in enumerate(p):
            n = [i for i in x.index if not i.startswith("KMT-2015")]
            if n and all(os.path.isdir(f"{LC}/{i}") for i in n):
                z = x.loc[n[0]]; te, u0 = np.nan_to_num([z.te, z.u0], nan=0)
                jobs.append((g, c, n, (z.t, te or 10, u0 or .5)))
    with Pool() as pool:
        F = {(a[0], a[1]): q for a, q in pool.imap_unordered(lensfit.job, jobs) if isinstance(q, dict)}
    pd.DataFrame([dict(place=g + 1, peak=c + 1, names=" ".join(q["names"]), t0=round(q["t0"], 3), tE=round(q["te"], 2), tE_err=round(q["ete"], 2),
                       u0=round(q["u0"], 3), u0_err=round(q["eu0"], 3), chi2_per_point=round(q["chi"], 2), n_points=q["n"], dchi2_vs_flat=round(q["dflat"], 1),
                       dchi2_vs_bell_curve=round(q["dbell"], 1), dchi2_lopsided=round(q["dskew"], 1), rise_fall_ratio=round(q["rf"], 2),
                       lens_like=lens_like(q)) for (g, c), q in sorted(F.items())]).to_csv("all_peak_fits.csv", index=False)
    n = pd.Series([g for g, _ in F]).value_counts(); ok = pd.Series([g for (g, _), q in F.items() if lens_like(q)]).value_counts()
    print(len(P), "places;", len(F), "peaks fitted;", (n > 1).sum(), "places with two or more fitted peaks;", (ok > 1).sum(), "with two lens-like peaks")
    giant_first_peak()
