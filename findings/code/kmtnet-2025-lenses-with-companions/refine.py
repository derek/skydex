"""Second round for chosen events: polish the best two-body fits, get error bars, and run the tests.

Usage: refine.py NAME. Reads fits/NAME.json and masked_all.csv, writes fine/NAME.json.
Tests: (1) which KMTNet telescopes see the odd stretch; (2) V-band/I-band ratio of the extra light inside and
outside the odd stretch. The test on an observatory the fit never saw is in holdout.py.
"""
import json, os, sys; os.environ["OPENBLAS_NUM_THREADS"] = "1"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.chdir(os.environ.get("LENS_DIR", "."))
import numpy as np, pandas as pd, bumps, planetfit as pf

name = sys.argv[1]; J = json.load(open(f"fits/{name}.json")); r = pd.read_csv("masked_all.csv").set_index("name").loc[name]
rng = np.random.default_rng(6); soft = lambda z: np.sum(18*(np.sqrt(1+(z/3)**2)-1))

def chain(model, p, D, step, lo, hi, n):
    """Affine-invariant sampler (emcee's stretch move) started in a small ball."""
    k = 4*len(p); c0 = soft(pf.resid(model, p, D)[0]); X = p+rng.normal(size=(k, len(p)))*np.array(step)*.05; X = np.clip(X, np.array(lo)+1e-6, np.array(hi)-1e-6)
    L = np.array([soft(pf.resid(model, x, D)[0]) for x in X]); keep = []; best = (c0, np.array(p))
    for i in range(n):
        for h in (0, 1):
            a = np.arange(h, k, 2); b = np.arange(1-h, k, 2); z = (1+rng.random(len(a)))**2/2; o = X[rng.choice(b, len(a))]; Y = o+z[:, None]*(X[a]-o)
            for j, y, zz in zip(a, Y, z):
                if (y < lo).any() or (y > hi).any(): continue
                l = soft(pf.resid(model, y, D)[0])
                if np.log(rng.random()) < (len(p)-1)*np.log(zz)-(l-L[j])/2: X[j], L[j] = y, l
                if l < best[0]: best = (l, y.copy())
        if i > n//2: keep.append(X.copy())
    return best, np.concatenate(keep)

t0, te, u0 = r.t0, r.te, r.u0; D = pf.data(name, t0, te, r.tc, r.cut)
lo = [t0-te, np.log(te)-1.5, -3, -2.5, -16, -20, -11]; hi = [t0+te, np.log(te)+1.5, 3, 2.5, 1.5, 20, -1.2]; st = [.02*te, .1, .03, .03, .5, .05, .5]
sol = []
for f in J["LS"][:4]:          # polish, plus the close/wide twin of the best one
    z = pf.solve(pf.binary, f["p"], D, st, lo, hi, 60); sol.append((soft(z.fun) if z else 1e99, z.x if z else np.array(f["p"])))
b = min(sol, key=lambda x: x[0]); m = b[1].copy(); m[3] = -m[3]; z = pf.solve(pf.binary, m, D, st, lo, hi, 60)
if z: sol.append((soft(z.fun), z.x))
sol.sort(key=lambda x: x[0]); uniq = []
for c, p in sol:
    if all(abs(p[3]-q[3]) > .02 or abs(p[4]-q[4]) > .3 for _, q in uniq): uniq.append((c, p))
bs = pf.solve(pf.two_src, J["BS"]["p"], D, [.1*te, .2, .1, .1*r.cut, .05, .5], [t0-3*te, 0, 0, r.tc-30, 0, -14], [t0+3*te, 6, 3, r.tc+30, 3, 5], 200)
ps = pf.solve(pf.single, J["PS"]["p"], D, [.1*te, .2, .1], [t0-3*te, 0, 0], [t0+3*te, 6, 3], 200)
nstep = int(os.environ.get("NSTEP", 150)); out = dict(name=name, N=sum(len(d[1]) for d in D), PS=dict(cost=2*ps.cost, p=ps.x.tolist()), BS=dict(cost=2*bs.cost, p=bs.x.tolist()), LS=[])
for c, p in uniq[:2]:
    (c1, p1), S = chain(pf.binary, p, D, st, lo, hi, nstep); q = np.percentile(np.c_[S[:, 0], np.exp(S[:, 1]), S[:, 2], np.exp(S[:, 3]), np.exp(S[:, 4]), S[:, 5], np.exp(S[:, 6])], [16, 50, 84, 97.7], axis=0)
    out["LS"].append(dict(cost=float(c1), p=p1.tolist(), pct=q.tolist()))
out["LS"].sort(key=lambda x: x["cost"])
models = dict(PS=lambda t: pf.single(ps.x, t), BS=lambda t: pf.two_src(bs.x, t), LS=lambda t: pf.binary(out["LS"][0]["p"], t))
if len(out["LS"]) > 1: models["LS2"] = lambda t: pf.binary(out["LS"][1]["p"], t)
# per telescope improvement
out["site"] = {}
R = {k: pf.bumps.lin(D, [v(d[1]) for d in D])[0] for k, v in models.items()}
for i, d in enumerate(D): out["site"][d[0]] = {k: float(soft(R[k][i])) for k in R}
# colour of the extra light: V flux against the I-band model, inside and outside the odd stretch
V = bumps.load(name, "V"); C = []
for l, t, F, E in V:
    s = (abs(t-t0) < 10*te+40); t, F, E = t[s], F[s], E[s]
    if len(t) < 10: continue
    m = models["LS"](t) if len(t) else []; w = abs(t-r.tc) < r.cut/2
    if (~w).sum() < 8 or w.sum() < 1: continue
    z, c = bumps.lin([[l, t[~w], F[~w], E[~w]]], [m[~w]])
    c = c[0]; k = max(1, 1.4826*np.median(abs(z[0])))
    if c[0] <= 0: continue
    x = m[w]-1; y = F[w]-c[1]; W = (1/(E[w]*k))**2; sl = (W*x*y).sum()/(W*x*x).sum(); es = 1/np.sqrt((W*x*x).sum())
    X = np.c_[m[~w]-1, np.ones((~w).sum())]/(E[~w]*k)[:, None]; e2 = np.sqrt(np.linalg.inv(X.T@X)[0, 0]); C.append((l, float(sl/c[0]), float(np.hypot(es, e2*sl/c[0])/c[0]), int(w.sum())))
out["colour"] = C
os.makedirs("fine", exist_ok=True); json.dump(out, open(f"fine/{name}.json", "w"))
g = lambda q, i: f"{q[1][i]:.3g} (+{q[2][i]-q[1][i]:.2g} -{q[1][i]-q[0][i]:.2g})"
print(name, f"N={out['N']} PS {2*ps.cost:.0f} BS {2*bs.cost:.0f}", *[f"\n   LS {x['cost']:.0f} tE {g(x['pct'],1)} u0 {g(x['pct'],2)} s {g(x['pct'],3)} q {g(x['pct'],4)} rho {g(x['pct'],6)}" for x in out["LS"]],
      "\n   V/I inside over outside", [(a, round(b, 2), round(c, 2), n) for a, b, c, n in C],
      "\n   site gain over PS", {k: round(v["PS"]-v["LS"]) for k, v in out["site"].items()}, "over BS", {k: round(v["BS"]-v["LS"]) for k, v in out["site"].items()}, flush=True)
