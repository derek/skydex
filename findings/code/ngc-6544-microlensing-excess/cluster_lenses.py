"""Do microlensing flares pile up behind the globular cluster NGC 6544?

Run in an empty folder: python3 cluster_lenses.py        (about 2 minutes; numpy, pandas, scipy, requests; weigh.py beside it)
Downloads the KMTNet (2015-2025) and OGLE EWS (2011-2025) event lists, Baumgardt's globular cluster table, VISTA (VIRAC2)
stars around the cluster and one KMTNet light curve. Only names, places and dates of OGLE events are used, no OGLE brightness data.
"""
import io, os, re, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd, requests
from scipy.spatial import cKDTree
from scipy.stats import poisson

def get(name, url, **k):
    if not os.path.exists(name):
        r = requests.post(url, data=k["data"], timeout=170) if "data" in k else requests.get(url, timeout=120)
        r.raise_for_status(); open(name, "wb").write(r.content)
    return open(name, errors="ignore").read()

def deg(s, m): return (-1 if s[0] == "-" else 1)*sum(abs(float(x))/60**i for i, x in enumerate(s.split(":")))*m
def num(x):
    try: return float(x)
    except ValueError: return np.nan
def jd(t): return t - 2450000 if t > 2.4e6 else (t - 50000 if t > 5e4 else t)

def events():
    with ThreadPoolExecutor(5) as ex:
        kt = list(ex.map(lambda y: (y, get(f"kmt{y}.html", f"https://kmtnet.kasi.re.kr/ulens/event/{y}/")), range(2015, 2026)))
        ot = list(ex.map(lambda y: get(f"ogle{y}.par", f"https://www.astrouw.edu.pl/ogle/ogle4/ews/{y}/lenses.par"), [y for y in range(2011, 2026) if y not in (2020, 2021)]))      # OGLE has no list for 2020 and 2021
    k = []
    for y, text in kt:
        for tr in re.findall(r"<tr align=center>(.*?)</tr>", text, re.S):
            c = [re.sub(r"<[^>]*>|&nbsp;", "", x).strip() for x in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
            p = [i for i, x in enumerate(c) if re.match(r"^\d\d:\d\d:\d\d", x)]
            if c and c[0].startswith("KMT-") and p:
                q = 4 if y == 2015 else p[0] + 2; k.append((c[0], deg(c[p[0]], 15), deg(c[p[0]+1], 1), jd(num(c[q])), num(c[q+1]), num(c[q+2])))
    o = [("OGLE-"+c[0], deg(c[3], 15), deg(c[4], 1), num(c[5])-2450000, num(c[7]), num(c[8])) for t in ot for c in map(str.split, t.splitlines()) if len(c) > 9 and re.match(r"20\d\d-", c[0])]
    N = ["name", "ra", "dec", "t", "te", "u0"]
    k = pd.DataFrame(k, columns=N).dropna(subset=["t"]).drop_duplicates("name").reset_index(drop=True); o = pd.DataFrame(o, columns=N)
    xy = lambda d: np.c_[d.ra*np.cos(np.radians(-29)), d.dec]*3600
    d, i = cKDTree(xy(k)).query(xy(o)); same = (d < 2.5) & (abs(k.t.values[i] - o.t) < np.maximum(20, o.te.fillna(0)))
    k["ogle"] = k.name.map(dict(zip(k.name.values[i][same], o.name[same]))).fillna(""); k["kmt"] = k.name; o["ogle"] = o.name; o["kmt"] = ""
    print(len(k), "KMTNet events,", len(o), "OGLE events,", same.sum(), "in both")
    u = pd.concat([k, o[~same]], ignore_index=True)
    bad = u.name.str.startswith("KMT-2019") & (abs(u.ra - 267.942) < .02) & (u.u0 > .95)       # one bad camera column in 2019
    print(bad.sum(), "false alerts on one KMTNet camera column of 2019 left out"); return u[~bad].reset_index(drop=True)

def dist(d, ra, dec): return np.hypot((d.ra - ra)*np.cos(np.radians(dec)), d.dec - dec)*60
def excess(s): n = (s < 3).sum(); b = ((s > 5) & (s < 25)).sum()/600*9; return n, b, poisson.sf(n-1, b)

if __name__ == "__main__":
    u = events()
    base = "https://people.smp.uq.edu.au/HolgerBaumgardt/globular/"
    g = pd.DataFrame([(r[0], *map(float, (r[1], r[2], r[3], r[9]))) for r in (l.split() for l in get("clusters.txt", base+"combined_table.txt").splitlines()) if r and r[0][0] != "#"], columns=["cluster", "ra", "dec", "kpc", "mass"])
    T = []
    for r in g.itertuples():
        n, b, p = excess(dist(u, r.ra, r.dec))
        if b > .3: T.append((r.cluster, r.kpc, n, round(b, 2), p))
    T = pd.DataFrame(T, columns=["cluster", "kpc", "flares_within_3_arcmin", "expected", "chance"]).sort_values("chance"); T.to_csv("all_clusters.csv", index=False); print(T.to_string(index=False))
    c = g.set_index("cluster").loc["NGC_6544"]; u["arcmin"] = dist(u, c.ra, c.dec)
    print("\nNGC 6544"); 
    for lab, m in (("both lists", u.ra > 0), ("OGLE list alone", u.ogle != ""), ("KMTNet list alone", u.kmt != ""), ("without weak flares (closest approach over 1 Einstein radius)", u.u0 < 1)):
        print("  %s: %d flares, %.2f expected, chance %.1e" % (lab, *excess(u.arcmin[m])))
    b = np.array([0, 1, 2, 3, 4, 6, 8, 10, 13, 16, 20, 25]); n = np.histogram(u.arcmin, b)[0]
    pd.DataFrame(dict(from_arcmin=b[:-1], to_arcmin=b[1:], flares=n, per_square_arcmin=(n/np.pi/np.diff(b**2)).round(4))).to_csv("radius_profile.csv", index=False)
    x = u[u.arcmin < 10].sort_values("arcmin"); x[["name", "ogle", "ra", "dec", "arcmin"]].round(5).to_csv("flares_near_ngc6544.csv", index=False); print(x[["name", "ogle", "arcmin"]].to_string(index=False))
    # the same count at random places inside the surveys, away from known clusters
    f = lambda d: np.c_[d.ra*np.cos(np.radians(-28)), d.dec]*60; X = f(u); t = cKDTree(X); r = np.random.default_rng(179111056)
    P = X[r.integers(0, len(X), 60000)] + r.uniform(-20, 20, (60000, 2)); P = P[cKDTree(f(g)).query(P)[0] > 12]
    cnt = lambda q: np.array([len(v) for v in t.query_ball_point(P, q)]); n3, ring = cnt(3), (cnt(25) - cnt(5))/600*9; ok = ring > .3; pv = poisson.sf(n3-1, ring); p0 = excess(u.arcmin)[2]
    like = (ring > .7) & (ring < 1.6); print("\nrandom places at least as unusual: %d of %d; most flares at the %d places with a similar background: %d" % ((pv[ok] <= p0).sum(), ok.sum(), like.sum(), n3[like].max()))
    pd.DataFrame(dict(flares=range(n3[like].max()+1), places=np.bincount(n3[like]))).to_csv("random_places.csv", index=False)
    # are there simply more stars behind the cluster?  VISTA, split by motion
    E = np.linspace(-25.30, -24.70, 21); Q = "SELECT ra,de,pmra,pmde,phot_ks_mean_mag FROM safcat.VVVX_VIRAC_V2_SOURCES WHERE ra BETWEEN 271.5 AND 272.17 AND de>=%.4f AND de<%.4f AND phot_ks_mean_mag<16.2 AND duplicate=0"
    with ThreadPoolExecutor(8) as ex: v = pd.concat(ex.map(lambda i: pd.read_csv(io.StringIO(get(f"vista{i}.csv", "https://archive.eso.org/tap_cat/sync", data=dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", QUERY=Q % (E[i], E[i+1]))))), range(20)))
    v = v.rename(columns={"de": "dec"}); v = v[v.phot_ks_mean_mag.between(13, 16)]; s = dist(v, c.ra, c.dec); far = np.hypot(v.pmra + 2.27, v.pmde + 18.6) > 7
    q = lambda m: ((m & (s < 3)).sum()/9)/((m & (s > 5) & (s < 17.5)).sum()/(17.5**2 - 25)); al, bk = q(s >= 0), q(far); b = excess(u.arcmin)[1]
    print("stars per area inside 3 arcmin against outside: %.2f all, %.2f moving like the background; chance of 10 flares if they followed all stars: %.1e" % (al, bk, poisson.sf(9, b*al)))
    # weight of the lens of KMT-2019-BLG-0083 if it moves with the cluster
    os.makedirs("kmt", exist_ok=True); n = "KMT-2019-BLG-0083"
    if not os.path.exists(f"kmt/{n}.tgz"): open(f"kmt/{n}.tgz", "wb").write(requests.get("https://kmtnet.kasi.re.kr/ulens/event/2019/data/KB190083/pysis/pysis.tar.gz", timeout=120).content)
    os.environ["LENS4"] = os.getcwd(); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import weigh as W; W.C = os.getcwd()
    t0 = 8566.6; ev = W.Event(271.7985, -24.9849, t0, W.load_kmt(n)); st = [[t0, np.log(20*k), w] for k in (.7, 1, 1.5) for w in (.3, .5)]; F = ev.fit(st, joint=False, par=False)
    for _ in range(2): ev.scale_phot(F.q); F = ev.fit([F.q]+st[:2], joint=False, par=False)
    te = np.exp(F.q[1]); ete = te*np.linalg.pinv(F.jac.T @ F.jac)[1, 1]**.5; r = np.random.default_rng(1); N = 40000
    a, d = np.radians(271.7985), np.radians(-24.9849); vs = (W.sun(np.array([t0+2450001.]))[0] - W.sun(np.array([t0+2449999.]))[0])/2*365.25
    ve = np.array([vs @ np.array([-np.sin(d)*np.cos(a), -np.sin(d)*np.sin(a), np.cos(d)]), vs @ np.array([-np.sin(a), np.cos(a), 0])])      # Earth, north and east
    pr = 1/r.normal(2.58, .06, N) - 1/np.clip(r.normal(8.3, 1, N), 6, 12); mu = np.array([-18.6, -2.27]) + r.normal(size=(N, 2))*.45 - np.array([-8.39, -4.43]) - r.normal(size=(N, 2))*.5 - pr[:, None]*ve
    th = np.hypot(*mu.T)*r.normal(te, ete, N)/365.25; M = th**2/8.144/pr
    print("\n%s: crossing time %.1f +- %.1f days; if the lens is a cluster star: Einstein radius %.2f mas, weight %.2f Suns (%.2f to %.2f)" % (n, te, ete, np.median(th), *np.percentile(M, [50, 16, 84])))
    base0 = (ev.phot(F.q)**2).sum(); pv2 = (mu*(pr/(mu**2).sum(1))[:, None]).mean(0)*365.25; from scipy.optimize import least_squares
    for rot in range(0, 360, 45):
        co, si = np.cos(np.radians(rot)), np.sin(np.radians(rot)); w = (pv2[0]*co - pv2[1]*si, pv2[0]*si + pv2[1]*co)
        m = min(2*least_squares(lambda z: ev.phot([z[0], z[1], z[2], *(np.array(w)/np.exp(z[1]))]), [F.q[0], F.q[1], s*F.q[2]], x_scale=[.5, .1, .05]).cost for s in (1, -1)); print("   Earth-motion test, cluster direction turned by %3d deg: misfit %+.1f" % (rot, m - base0))
