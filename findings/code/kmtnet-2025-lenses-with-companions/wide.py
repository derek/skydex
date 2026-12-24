"""Wide second search for the two-body lens: s, q and angle grid, no planet assumption. Usage: wide.py NAME. Adds to fits/NAME.json."""
import json, os, sys, time; os.environ["OPENBLAS_NUM_THREADS"] = "1"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.chdir(os.environ.get("LENS_DIR", "."))
import numpy as np, pandas as pd, planetfit as pf, bumps
name = sys.argv[1]; J = json.load(open(f"fits/{name}.json")); r = pd.read_csv("masked_all.csv").set_index("name").loc[name]; tic = time.time()
D = pf.data(name, r.t0, r.te, r.tc, r.cut)
def coarse(D, w):      # thin copy of the data for ranking
    o = []
    for l, t, f, e in D:
        k = np.floor(t/w); g = np.unique(k, return_inverse=True)[1]; W = np.bincount(g, 1/e**2); o.append([l, np.bincount(g, t/e**2)/W, np.bincount(g, f/e**2)/W, np.maximum(1/np.sqrt(W), .01*np.ptp(f))])
    return o
NA = int(os.environ.get("NA", 16)); D1 = coarse(D, float(os.environ.get("BIN", .08))); soft = lambda z: np.sum(18*(np.sqrt(1+(z/3)**2)-1))
SG = eval(os.environ.get("SG", "(.35, .55, .75, .88, .96, 1.04, 1.14, 1.33, 1.8, 2.8)")); QG = eval(os.environ.get("QG", "(3e-4, 3e-3, 2e-2, .1, .5)"))   # separations and mass ratios on the grid
base = [(r.t0, r.te, max(r.u0, .003))]; p = J["PS"]["p"]; base.append((p[0], np.exp(p[1]), max(abs(p[2]), .003)))
for b in J["LS"][:2]: base.append((b["p"][0], np.exp(b["p"][1]), abs(b["p"][2])))
uniq = []
for b in base:
    if all(abs(np.log(b[1]/c[1])) > .15 or abs(np.log(b[2]/c[2])) > .3 or abs(b[0]-c[0]) > .05*b[1] for c in uniq) and b[1] < 300: uniq.append(b)
sc = []
for t0, te, u0 in uniq[:int(os.environ.get("NB", 3))]:
    for s in SG:
        for q in QG:
            for a in np.arange(NA)*2*np.pi/NA:
                x = [t0, np.log(te), u0, np.log(s), np.log(q), a, np.log(3e-3)]; sc.append((soft(pf.resid(pf.binary, x, D1)[0]), x))
    if time.time()-tic > 150: break
sc.sort(key=lambda x: x[0]); pick = []; seen = {}
for c, x in sc:
    k = (round(x[3], 2), round(x[4], 1))
    if seen.get(k, 0) < 2: pick.append(x); seen[k] = seen.get(k, 0)+1
    if len(pick) >= 36: break
lo = [r.t0-r.te, np.log(r.te)-2, -3, -2.5, -16, -20, -11]; hi = [r.t0+r.te, np.log(r.te)+2, 3, 2.5, 3, 20, -1.2]; st = [.02*r.te, .1, .03, .03, .5, .05, .5]; S = []
for x in pick:
    z = pf.solve(pf.binary, x, D1, st, lo, hi, 25)
    if z: S.append(z)
    if time.time()-tic > 330: break
S.sort(key=lambda z: z.cost); F = []
for z in S[:7]:
    y = pf.solve(pf.binary, z.x, D, st, lo, hi, 50)
    if y: F.append(dict(cost=2*y.cost, p=y.x.tolist()))
    if time.time()-tic > 480: break
old = J["LS"][0]["cost"]; J["LS"] = sorted(J["LS"]+F, key=lambda x: x["cost"])[:8]; json.dump(J, open(f"fits/{name}.json", "w"))
b = J["LS"][0]; p = b["p"]; print(name, f"N={J['N']} PS {J['PS']['cost']:.0f} BS {J['BS']['cost']:.0f} LS {old:.0f} -> {b['cost']:.0f} s={np.exp(p[3]):.3f} q={np.exp(p[4]):.2e} tE={np.exp(p[1]):.1f} u0={p[2]:.3f} rho={np.exp(p[6]):.4f} ({time.time()-tic:.0f}s)")
