"""Leave one observatory out. Usage: holdout.py NAME. KMTNet data only.

For each of the three KMTNet observatories (A = SSO, Australia; C = CTIO, Chile; S = SAAO, South Africa): refit the single lens,
the two-source and the two-body models without that observatory, then score them on it. Each model only gets
a brightness scale and offset for the unseen data. Writes hold/NAME.json."""
import json, os, sys; os.environ["OPENBLAS_NUM_THREADS"] = "1"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.chdir(os.environ.get("LENS_DIR", "."))
import numpy as np, pandas as pd, bumps, planetfit as pf
name = sys.argv[1]; J = json.load(open(f"fits/{name}.json")); r = pd.read_csv("masked_all.csv").set_index("name").loc[name]
if os.path.exists(f"fine/{name}.json"): J["LS"] = json.load(open(f"fine/{name}.json"))["LS"]
soft = lambda z: np.sum(18*(np.sqrt(1+(z/3)**2)-1)); t0, te = r.t0, r.te; D = pf.data(name, t0, te, r.tc, r.cut)
lo = [t0-te, np.log(te)-2, -3, -2.5, -16, -20, -13]; hi = [t0+te, np.log(te)+2, 3, 2.5, 3, 20, -1.2]; st = [.02*te, .1, .03, .03, .5, .05, .5]; out = {}
# the odd stretch: where the two-body curve and the single lens differ by over 5%
for site in "ACS":
    a = [d for d in D if d[0][0] != site]; b = [d for d in D if d[0][0] == site]
    if not a or not b: continue
    ps = pf.solve(pf.single, J["PS"]["p"], a, [.1*te, .2, .1], [t0-3*te, 0, 0], [t0+3*te, 6, 3], 200)
    bs = pf.solve(pf.two_src, J["BS"]["p"], a, [.1*te, .2, .1, .1*r.cut, .05, .5], [t0-3*te, 0, 0, r.tc-30, 0, -14], [t0+3*te, 6, 3, r.tc+30, 3, 5], 200)
    L = [z for z in (pf.solve(pf.binary, f["p"], a, st, lo, hi, 40) for f in J["LS"][:2]) if z]; ls = min(L, key=lambda z: z.cost)
    s = {k: float(sum(soft(x) for x in bumps.lin(b, [m(z.x, d[1]) for d in b])[0])) for k, m, z in (("one", pf.single, ps), ("two_src", pf.two_src, bs), ("two_body", pf.binary, ls))}
    s["n"] = int(sum(len(d[1]) for d in b)); s["s"], s["q"] = float(np.exp(ls.x[3])), float(np.exp(ls.x[4])); out[site] = s
os.makedirs("hold", exist_ok=True); json.dump(out, open(f"hold/{name}.json", "w"))
print(name, *[f"| {k} n={v['n']} one {v['one']:.0f} two_src {v['two_src']:.0f} two_body {v['two_body']:.0f} (s {v['s']:.2f} q {v['q']:.2g})" for k, v in out.items()], flush=True)
