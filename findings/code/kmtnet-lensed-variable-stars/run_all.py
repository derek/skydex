"""Lens hunt 10: is the star that a lens magnified itself a known variable star?

  LENS_DIR=/tmp/lens python3 run_all.py

1. reads KMTNet's public event lists, 2015 to 2025, and the OGLE Collection of Variable Stars (positions, classes, periods)
2. pairs events with variable stars inside 0.8 arcsec, and takes those 0.8 to 2.2 arcsec away as a control
3. fits every light curve with the star's rhythm growing with the flare (k = 1) or not (k = 0)
4. refits the ones that care with k free (and Earth's motion if the event is longer than 60 days), and applies the pass rule
5. measures, for the passes, how the rhythm grew, k at each observatory, and the period inside the flare alone
Writes CSV tables into LENS_DIR/tables. About 15 minutes on 4 cores. Needs numpy, scipy, pandas, requests.
OGLE's alert photometry is not used. Credit: Kim et al. 2016 (KMTNet); the OGLE variable-star papers named in the README.
"""
import os, re, sys, time
from concurrent.futures import ThreadPoolExecutor
from multiprocessing import get_context
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
W = os.path.abspath(os.environ.get("LENS_DIR", "lens_work"))
os.environ["KMTDIR"] = W + "/kmt"
import numpy as np, pandas as pd, requests
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import varlens as VL
OCVS = "https://www.astrouw.edu.pl/ogle/ogle4/OCVS/blg/"
FILES = {"cep": ["ident.dat", "cepF.dat"], "dsct": ["ident.dat", "dsct.dat"], "ecl": ["ident.dat", "ecl.dat", "ell.dat"], "hb": ["ident.dat"],
         "lpv": ["ident.dat", "Miras.dat"], "rot": ["ident.dat", "rot.dat"], "rrlyr": ["ident.dat", "RRab.dat", "RRc.dat"], "t2cep": ["ident.dat", "t2cep.dat"], "transits": ["ident.dat"]}


def num(x):
    try: return float(x)
    except ValueError: return np.nan


def fetch(url, path, n=4):
    if os.path.exists(path): return 1
    for _ in range(n):
        try:
            r = requests.get(url, timeout=300)
            if r.status_code == 200 and len(r.content) > 500: open(path, "wb").write(r.content); return 1
            if r.status_code == 404: return 0
        except requests.RequestException: pass
        time.sleep(3)
    return 0


def kmt_lists():
    ev = []; deg = lambda s, h: (-1 if s[0] == "-" else 1)*sum(abs(float(x))/60**i for i, x in enumerate(s.split(":")))*h
    for y in range(2015, 2026):
        p = f"{W}/lists/k{y}"; fetch(f"https://kmtnet.kasi.re.kr/ulens/event/{y}/", p)
        for tr in re.findall(r"<tr align=center>(.*?)</tr>", open(p, errors="ignore").read(), re.S):
            c = [re.sub(r"<[^>]*>|&nbsp;", "", x).strip() for x in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
            q = [i for i, x in enumerate(c) if re.match(r"^\d\d:\d\d:\d\d", x)]
            if c and c[0].startswith("KMT-") and q:
                j = 4 if y == 2015 else q[0] + 2; ev.append((c[0], deg(c[q[0]], 15), deg(c[q[0] + 1], 1), *map(num, c[j:j + 3])))
    e = pd.DataFrame(ev, columns=["name", "ra", "dec", "t", "te", "u0"])
    e["t"] = [t - 2450000 if t > 2.4e6 else (t - 50000 if t > 5e4 else t) for t in e.t]
    return e.dropna(subset=["t"]).drop_duplicates("name").reset_index(drop=True)


def variables():
    rx = re.compile(r"(\d\d)[: ]([ \d]\d)[: ]([ \d]\d\.\d+)\s+([-+])(\d\d)[: ]([ \d]\d)[: ]([ \d]\d\.\d)"); V, P = [], {}
    for c, fs in FILES.items():
        for f in fs:
            p = f"{W}/ocvs/{c}_{f}"
            if not fetch(OCVS + c + "/" + f, p): print("could not fetch", c, f); continue
            for l in open(p, errors="ignore"):
                w = l.split()
                if f == "ident.dat":
                    m = rx.search(l)
                    if m:
                        h, mi, s, g, d, am, a = m.groups(); pre = l[:m.start()].split()
                        V.append((w[0], pre[1] if len(pre) > 1 else "", (int(h) + int(mi)/60 + float(s)/3600)*15, (1 if g == "+" else -1)*(int(d) + int(am)/60 + float(a)/3600)))
                elif len(w) > 5:
                    i, j, k = (3, 5, 4) if c == "rot" else (1, 3, 4) if c == "lpv" else (1, 3, 5) if c == "ecl" else (1, 3, 6)
                    P[w[0]] = (num(w[i]), num(w[j]), num(w[k]) if len(w) > k else np.nan)
    V = pd.DataFrame(V, columns=["vid", "sub", "vra", "vdec"]); q = np.array([P.get(v, (np.nan,)*3) for v in V.vid])
    V["I"], V["per"], V["amp"] = q.T; return V


def vec(ra, dec):
    a, d = np.radians(ra), np.radians(dec); return np.c_[np.cos(d)*np.cos(a), np.cos(d)*np.sin(a), np.sin(d)]


def growth(n, o, D, q, per, k, nb=7):
    """size of the rhythm, in slices of magnification, against its fitted quiet size"""
    nh = o["nh"]; _, CO = VL.lin2(D, q, per, nh, k, True); hi = max(VL.AP(d, q).max() for d in D.values()); out = []
    ed = np.unique(np.r_[1, 1.02, np.geomspace(1.1, hi*1.0001, nb)])
    for a, b in zip(ed[:-1], ed[1:]):
        X, Y, M = [], [], []
        for s, d in D.items():
            A = VL.AP(d, q); g = (A >= a) & (A < b)
            if g.sum() < 12: continue
            c = CO[s]; w = 2*np.pi*d["t"][g]/per; e = d["e"][g]
            x = sum(c[2*j]*np.sin(j*w) + c[2*j + 1]*np.cos(j*w) for j in range(1, nh + 1))/e; y = (d["f"][g] - c[0]*(A[g] - 1) - c[1])/e; m = 1/e
            X.append(x - m*(x @ m)/(m @ m)); Y.append(y - m*(y @ m)/(m @ m)); M.append(A[g])
        if X:
            x, y = np.concatenate(X), np.concatenate(Y); s = (x @ y)/(x @ x); r = y - s*x
            out.append((n, np.median(np.concatenate(M)), s, np.sqrt((r @ r)/max(len(y) - 2, 1)/(x @ x)), len(y)))
    return out


def by_site(n, o, D, q, per):
    out = []
    for s, lab in (("A", "Australia"), ("C", "Chile"), ("S", "South Africa")):
        d = {x: v for x, v in D.items() if x[0] == s}
        if not d: continue
        ks = np.linspace(-1, 4, 101); c = np.array([(VL.lin2(d, q, per, o["nh"], k)**2).sum() for k in ks]); i = min(max(c.argmin(), 1), 99)
        p = np.polyfit(ks[i - 1:i + 2], c[i - 1:i + 2], 2); out.append((n, lab, -p[1]/2/p[0], 1/np.sqrt(p[0]), sum(len(v["t"]) for v in d.values())))
    return out


def period_in_flare(n, o, D, q, per):
    H = {}
    for s, d in D.items():
        A = VL.AP(d, q); g = A > 1 + .25*(A.max() - 1)
        if g.sum() > 40: H[s] = dict(t=d["t"][g], f=d["f"][g], e=d["e"][g], sh=tuple(z[g] for z in d["sh"]))
    if not H: return []
    T = max(np.ptp(d["t"]) for d in H.values()); fr = np.arange(.3/per, 1.7/per, .2/T)[:6000]
    c = np.array([(VL.lin2(H, q, 1/f, 2, 1.)**2).sum() for f in np.r_[1/per, fr]])
    return [(n, sum(len(d["t"]) for d in H.values()), per, 1/fr[c[1:].argmin()], len(fr), int((c[1:] < c[0]).sum()))]


if __name__ == "__main__":
    for d in ("lists", "ocvs", "kmt", "tables"): os.makedirs(f"{W}/{d}", exist_ok=True)
    ev, V = kmt_lists(), variables(); T = cKDTree(vec(V.vra, V.vdec)); d, i = T.query(vec(ev.ra, ev.dec)); ev["sep"] = np.degrees(d)*3600
    for c in ("vid", "sub", "I", "per", "amp"): ev[c] = V[c].values[i]
    sh = [np.degrees(T.query(vec(ev.ra + x/3600, ev.dec + x/3600))[0])*3600 for x in (10, 15, -12)]
    print(len(ev), "events,", len(V), "variable stars"); print("pairs inside 0.2, 0.5, 0.8 arcsec, then after shifting the sky:", [(int((d*206264.8 < r).sum()), [int((x < r).sum()) for x in sh]) for r in (.2, .5, .8)])
    C = ev[(ev.sep < 2.2) & ev.per.notna() & ~ev.vid.str.contains("LPV")].copy()
    url = lambda n: f"https://kmtnet.kasi.re.kr/ulens/event/{n[4:8]}/data/KB{n[6:8]}{n[13:]}/pysis/pysis.tar.gz"
    with ThreadPoolExecutor(6) as ex: ok = list(ex.map(lambda n: fetch(url(n), f"{W}/kmt/{n}.tgz"), C.name))
    print(len(C), "events near a variable star with a period;", sum(ok), "have light curves"); C = C[np.array(ok) == 1]
    with get_context("fork").Pool(4) as p: R = pd.DataFrame(p.map(VL.tt, [tuple(x) for x in C[["name", "t", "te", "u0", "per"]].values], chunksize=1))
    A = R.merge(C[["name", "vid", "sub", "I", "per", "amp", "sep", "ra", "dec"]], on="name"); A.to_csv(W + "/tables/all_tested.csv", index=False, float_format="%.6g")
    Z = A[(A.k0_minus_k1.abs() > 12) & (A.per_gain > 60)]; e = ev.set_index("name")
    te1 = A.set_index("name").te  # Earth's motion only matters, and is only fitted, for events longer than 60 days
    job = lambda n: ((n, *e.loc[n, ["ra", "dec", "t", "te", "u0", "per"]]), dict(par=bool(te1[n] > 60)))
    with get_context("fork").Pool(4) as p: F = pd.DataFrame(p.map(VL.rr, [job(n) for n in Z.name], chunksize=1))
    F = F.merge(Z[["name", "vid", "sub", "I", "per", "amp", "sep"]], on="name")
    F["pass"] = (F.d01 > 100) & (F.d1best < 25) & F.k.between(.5, 1.5) & (F.n_hot >= 20) & (F.Amax_seen < 12)
    F.sort_values("d01", ascending=False).to_csv(W + "/tables/refined_fits.csv", index=False, float_format="%.6g")
    print(F[F["pass"]].sort_values("d01", ascending=False)[["name", "vid", "sep", "k", "sk", "d01", "d1best"]].to_string(index=False))
    G, S, Q = [], [], []
    for n in F[F["pass"]].name:
        a, kw = job(n); x = VL.refine(*a, **kw); G += growth(n, *x, a[6], 1.); S += by_site(n, *x, a[6]); Q += period_in_flare(n, *x, a[6])
    pd.DataFrame(G, columns=["event", "light_growth", "rhythm_growth", "error", "n_points"]).to_csv(W + "/tables/rhythm_growth.csv", index=False, float_format="%.5g")
    pd.DataFrame(S, columns=["event", "observatory", "k", "error", "n_points"]).to_csv(W + "/tables/k_by_observatory.csv", index=False, float_format="%.4g")
    pd.DataFrame(Q, columns=["event", "n_points", "catalogue_period", "best_period_in_flare", "trials", "trials_better"]).to_csv(W + "/tables/period_in_flare.csv", index=False, float_format="%.8g")
