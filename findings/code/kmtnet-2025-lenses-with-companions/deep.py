"""Random-start two-body search for one event with two sharp spikes. Usage: deep.py NAME SEED TMIN TMAX. Writes deep/NAME_SEED.json."""
import json, os, sys, time; os.environ["OPENBLAS_NUM_THREADS"] = "1"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.chdir(os.environ.get("LENS_DIR", "."))
import numpy as np, pandas as pd, planetfit as pf
name, seed, a, b = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]); tic = time.time(); rng = np.random.default_rng(seed)
r = pd.read_csv("masked_all.csv").set_index("name").loc[name]; D = pf.data(name, r.t0, r.te, r.tc, r.cut); soft = lambda z: np.sum(18*(np.sqrt(1+(z/3)**2)-1))
def coarse(D, w):
    o = []
    for l, t, f, e in D:
        s = abs(t-(a+b)/2) < 60; t, f, e = t[s], f[s], e[s]; g = np.unique(np.floor(t/w), return_inverse=True)[1]; W = np.bincount(g, 1/e**2)
        o.append([l, np.bincount(g, t/e**2)/W, np.bincount(g, f/e**2)/W, np.maximum(1/np.sqrt(W), .01*np.ptp(f))])
    return o
D1 = coarse(D, .08); lo = [a-3, np.log(5), -3, -2.5, -11, -20, -11]; hi = [b+3, np.log(250), 3, 2.5, 3, 20, -1.2]; st = [.5, .1, .03, .03, .5, .05, .5]; S = []
while time.time()-tic < 170:
    x = [rng.uniform(a, b), np.log(rng.uniform(15, 90)), rng.choice([-1, 1])*10**rng.uniform(-2.3, -.4), rng.normal(0, .22), np.log(10**rng.uniform(-4, 0)), rng.uniform(0, 2*np.pi), np.log(2e-3)]
    S.append((soft(pf.resid(pf.binary, x, D1)[0]), x))
n = len(S); S.sort(key=lambda x: x[0]); P = []
for c, x in S[:60]:
    z = pf.solve(pf.binary, x, D1, st, lo, hi, 30)
    if z: P.append((2*z.cost, z.x))
    if time.time()-tic > 380: break
P.sort(key=lambda x: x[0]); F = []
for c, x in P[:4]:
    y = pf.solve(pf.binary, x, D, st, lo, hi, 50)
    if y: F.append(dict(cost=2*y.cost, p=y.x.tolist()))
F.sort(key=lambda x: x["cost"]); os.makedirs("deep", exist_ok=True); json.dump(F, open(f"deep/{name}_{seed}.json", "w"))
print(name, seed, n, [(round(f["cost"]), *np.round(np.exp([f["p"][3], f["p"][4], f["p"][1]]), 4), round(f["p"][2], 4), round(np.exp(f["p"][6]), 5)) for f in F], round(time.time()-tic), flush=True)
