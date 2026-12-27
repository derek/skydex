"""The strongest planet-free rival: one lens and three background stars, from many random starts, plus the hidden-observatory test.
Usage: three_stars_any.py NAME SEED SECONDS. KMTNet only. Writes dig/NAME_rival3_SEED.json."""
import json, os, sys, time; os.environ["OPENBLAS_NUM_THREADS"] = "1"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.chdir(os.environ.get("LENS_DIR", ".")); os.makedirs("dig", exist_ok=True)
import numpy as np, pandas as pd, bumps, planetfit as pf, VBMicrolensing
name, seed, lim = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]); rng = np.random.default_rng(seed); tic = time.time()
r = pd.read_csv("masked_all.csv").set_index("name").loc[name]; D = pf.data(name, r.t0, r.te, r.tc, r.cut); te = r.te; L = json.load(open(f"fine/{name}.json"))["LS"]
soft = lambda z: float(np.sum(18*(np.sqrt(1+(z/3)**2)-1)))
v = VBMicrolensing.VBMicrolensing(); v.Tol = 1e-3; v.LoadESPLTable(os.path.dirname(VBMicrolensing.__file__)+"/data/ESPL.tbl")
star = lambda t, t0, lte, u0, lr: np.array(v.ESPLLightCurve([np.log(abs(u0)+1e-6), lte, t0, lr], list(t))[0])
def three(p, t):
    a, b = np.exp(p[5]), np.exp(p[9]); return (bumps.A(t, p[0], np.exp(p[1]), abs(p[2])+1e-5)+a*star(t, p[3], p[1], p[4], p[6])+b*star(t, p[7], p[1], p[8], p[10]))/(1+a+b)
pk = (10781.49, 10778.24) if "0539" in name else (10742.65, 10738.6)
st = [.05*te, .15, .05]+[.05, .01, .4, .4]*2; lo = [r.t0-te, 1.6, 0]+[pk[0]-2, 0, -14, -9]+[pk[1]-2, 0, -14, -9]; hi = [r.t0+te, 5.5, 2]+[pk[0]+2, 1, 6, -1]+[pk[1]+2, 1, 6, -1]
S = []; n = 0
while time.time()-tic < lim:
    x = [np.mean(pk)+rng.normal(0, 3), np.log(10**rng.uniform(1, 2)), 10**rng.uniform(-2, .1), pk[0]+rng.normal(0, .1), 10**rng.uniform(-4, -1.3), rng.uniform(-7, 2), rng.uniform(-7.5, -3), pk[1]+rng.normal(0, .15), 10**rng.uniform(-4, -1.3), rng.uniform(-7, 2), rng.uniform(-7.5, -3)]
    z = pf.solve(three, x, D, st, lo, hi, 30); n += 1
    if z: S.append(z); S.sort(key=lambda z: z.cost); S = S[:4]
S = sorted([y for y in (pf.solve(three, z.x, D, st, lo, hi, 150) for z in S) if y], key=lambda z: z.cost); b = S[0]
out = dict(name=name, starts=n, cost=2*b.cost, p=b.x.tolist(), two_body=L[0]["cost"], hidden={})
f2 = lambda D: min((z for z in (pf.solve(pf.binary, f["p"], D, [.02*te, .1, .03, .03, .5, .05, .5], [r.t0-te, np.log(te)-2, -3, -2.5, -16, -20, -13], [r.t0+te, np.log(te)+2, 3, 2.5, 3, 20, -1.2], 40) for f in L[:2]) if z), key=lambda z: z.cost)
for s in "ACS":
    a = [d for d in D if d[0][0] != s]; h = [d for d in D if d[0][0] == s]; sc = lambda m, p: sum(soft(q) for q in bumps.lin(h, [m(p, d[1]) for d in h])[0])
    y = min((z for z in (pf.solve(three, k.x, a, st, lo, hi, 80) for k in S[:3]) if z), key=lambda z: z.cost); out["hidden"][s] = [round(sc(three, y.x)), round(sc(pf.binary, f2(a).x))]
json.dump(out, open(f"dig/{name}_rival3_{seed}.json", "w")); print(name, seed, n, "starts: three stars", round(2*b.cost), "planet", round(L[0]["cost"]), np.round(b.x, 4).tolist(), "hidden [stars, planet]", out["hidden"], round(time.time()-tic), flush=True)
