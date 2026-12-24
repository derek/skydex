"""Search the APOGEE DR17 spectrum of HD 220798 for hidden small stars.
Needs numpy, astropy, requests. Downloads about 220 public spectra (about 55 MB) into spectra/."""
import csv, io, json, os
from concurrent.futures import ThreadPoolExecutor
import numpy as np, requests
from astropy.io import fits

HERE = os.path.dirname(os.path.abspath(__file__)); CACHE = os.path.join(HERE, "spectra"); os.makedirs(CACHE, exist_ok=True)
rows = list(csv.DictReader(open(os.path.join(HERE, "spectra.csv"))))
KMS = 4.145                                   # one pixel in km/s

def load(r):
    p = os.path.join(CACHE, r["apogee_id"] + ".npy")
    if not os.path.exists(p):
        u = ("https://data.sdss.org/sas/dr17/apogee/spectro/aspcap/dr17/synspec_rev1/%s/%s/aspcapStar-dr17-%s.fits"
             % (r["telescope"], requests.utils.quote(r["field"], safe="+"), r["apogee_id"]))
        for _ in range(4):
            q = requests.get(u, timeout=60)
            if q.ok: break
        q.raise_for_status(); f = fits.open(io.BytesIO(q.content)); np.save(p, np.array([f[1].data, f[2].data], dtype="f4").reshape(2, -1))
    return np.load(p).astype(float)

with ThreadPoolExecutor(12) as ex: spec = list(ex.map(load, rows))
def role(k): s = [d for d, r in zip(spec, rows) if r["role"] == k]; return np.array([d[0] for d in s]), np.array([d[1] for d in s])
(ft, et), (fs, es), (fk, ek), (fm, em) = role("target"), role("lookalike"), role("k_dwarf"), role("m_dwarf")
ft, et = ft[0], et[0]
good = lambda f, e, lim: (f > .2) & (f < 1.3) & (e < lim)
use = good(ft, et, .05) & (good(fs, es, .06).mean(0) > .9) & (good(fk, ek, .06).mean(0) > .85)
med = np.median(fs, 0); fs = np.where(good(fs, es, .06), fs, med)
noise = np.sqrt(np.median((fs - med) ** 2, 0)) + .004; w = use / noise
px = np.arange(ft.size, dtype=float)
clean = lambda f: np.where((f > .2) & (f < 1.3), f, 1)
shift = lambda f, v: np.interp(px - v / KMS, px, clean(f))
def spin(f, vsini):
    if vsini < 4: return f
    n = int(vsini / KMS) + 1; v = np.arange(-n, n + 1) * KMS
    k = np.where(abs(v) < vsini, np.sqrt(np.clip(1 - (v / vsini) ** 2, 0, 1)), 0); return np.convolve(clean(f), k / k.sum(), "same")
def basis(x, n=14): mu = x.mean(0); return mu, np.linalg.svd((x - mu) * w, full_matrices=False)[2][:n]
def scan(f, tpl, vs, b):
    mu, v = b; r = (f - mu) * w; r = np.clip(r - v.T @ (v @ r), -5, 5); out = []
    for s in vs: t = (shift(tpl, s) - mu) * w; t = t - v.T @ (v @ t); out.append((t @ r) / (t @ t))
    return np.array(out)

vs = np.arange(-160, 161, 8.); rg = np.random.default_rng(4); full = basis(fs); ktpl, mtpl = np.median(fk, 0), np.median(clean(fm), 0)
bases = {i: basis(np.delete(fs, i, 0)) for i in range(0, len(fs), 4)}; res = {"pixels": int(use.sum()), "lookalikes": len(fs), "tested": len(bases)}
def test(name, tpl, planted):
    star = scan(ft, tpl, vs, full).max(); null = [scan(fs[i], tpl, vs, b).max() for i, b in bases.items()]; pl = [scan(planted(fs[i]), tpl, vs, b).max() for i, b in bases.items()]
    res[name] = dict(star_max=round(float(star), 4), lookalike_max_50_95_100=np.percentile(null, [50, 95, 100]).round(4).tolist(), planted_min_median=np.percentile(pl, [0, 50]).round(4).tolist(), planted_above_star=float(np.mean(np.array(pl) > star)))
    print(name, res[name], flush=True)
def pair(share, vsini=0):
    def f(s): v = rg.uniform(20, 120); a, b = fk[rg.integers(len(fk), size=2)]; return (1 - 2 * share) * s + share * shift(spin(a, vsini), v) + share * shift(spin(b, vsini), -v)
    return f
def trio(share): return lambda s: (1 - 3 * share) * s + share * sum(shift(fm[rg.integers(len(fm))], v) for v in rg.uniform(-100, 100, 3))
test("two K dwarfs, 6.5% of the light each", ktpl, pair(.065))
test("two K dwarfs, 6.5% each, spinning at 30 km/s", spin(ktpl, 30), pair(.065, 30))
test("three M dwarfs, 2% of the light each", mtpl, trio(.02))

# masses from Gaia DR4 (AstroSpectroSB1)
P, e, inc, K, a0, plx = 971.885617, .635, 117.368726, 17.521678, 6.706476, 4.877191
def m2(a1, m1):
    f = a1 ** 3 / (P / 365.25) ** 2; x = 1.3
    for _ in range(200): x = (f * (m1 + x) ** 2) ** (1 / 3)
    return round(x, 3)
a_speed = K * P * 86400 * np.sqrt(1 - e * e) / (2 * np.pi * np.sin(np.radians(inc))) / 1.495979e8
res["companion_mass_by_star_mass"] = {str(m): dict(speed=m2(a_speed, m), wobble=m2(a0 / plx, m)) for m in (1.152, 1.214, 1.275, 1.32)}
print(res["companion_mass_by_star_mass"]); json.dump(res, open(os.path.join(HERE, "results.json"), "w"), indent=1)
