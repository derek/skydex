"""Look for a better planet answer for KMT-2025-BLG-0539: put a caustic crossing exactly on each of the two flashes, for random lenses.
Usage: two_flashes.py SEED SECONDS. KMTNet only. Writes dig/flashes_SEED.json."""
import json, os, sys, time; os.environ["OPENBLAS_NUM_THREADS"] = "1"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.chdir(os.environ.get("LENS_DIR", ".")); os.makedirs("dig", exist_ok=True)
import numpy as np, pandas as pd, bumps, planetfit as pf
name = "KMT-2025-BLG-0539"; seed, lim = int(sys.argv[1]), float(sys.argv[2]); rng = np.random.default_rng(seed); tic = time.time()
r = pd.read_csv("masked_all.csv").set_index("name").loc[name]; D = pf.data(name, r.t0, r.te, r.tc, r.cut); T1, T2 = 10778.23, 10781.49
soft = lambda z: float(np.sum(18*(np.sqrt(1+(z/3)**2)-1)))
def small(D, w):   # every 45 minutes within 5 days, once a day outside
    o = []
    for l, t, f, e in D:
        g = np.unique(np.where(abs(t-10780) < 5, np.floor(t/w), 1e7+np.floor(t)), return_inverse=True)[1]; W = np.bincount(g, 1/e**2); a = [np.bincount(g, x/e**2)/W for x in (t, f)]+[1/np.sqrt(W)]; k = np.argsort(a[0]); o.append([l]+[x[k] for x in a])
    return o
C = small(D, .03); print(sum(len(d[1]) for d in C), "points in the quick set", flush=True)
def crossings(ls, lq, u0, al):
    cs = pf.V.Caustics(np.exp(ls), np.exp(lq)); _, y1, y2 = pf.V.BinaryLightCurve([ls, lq, u0, al, np.log(1e-3), 0., 0.], [0., 1.])[:3]; a = np.array([y1[0], y2[0]]); d = np.array([y1[1]-y1[0], y2[1]-y2[0]]); x = []
    for c in cs:
        P = np.array(c[:2]).T; n = np.array([-d[1], d[0]]); h = (P-a)@n; i = np.where(h[:-1]*h[1:] < 0)[0]
        i = i[np.hypot(*(P[i+1]-P[i]).T) < .2]; w = h[i]/(h[i]-h[i+1]); x += list(((P[i]+(P[i+1]-P[i])*w[:, None]-a)@d))
    return sorted(x)
lo = [T1-25, np.log(5), -2, -1.2, -11, -20, -10]; hi = [T2+25, np.log(200), 2, 1.2, 1.5, 20, -3]; st = [1, .1, .03, .03, .4, .05, .4]; S = []; n = 0
while time.time()-tic < .55*lim:
    ls, lq, u0, al = rng.normal(0, .25), np.log(10**rng.uniform(-4, 0)), rng.choice([-1, 1])*10**rng.uniform(-2.5, -.3), rng.uniform(0, 2*np.pi); x = crossings(ls, lq, u0, al)
    for i in range(len(x)):
        for j in range(i+1, len(x)):
            te = (T2-T1)/(x[j]-x[i]) if x[j] > x[i] else 0
            if not 8 < te < 160: continue
            p = [T1-x[i]*te, np.log(te), u0, ls, lq, al, np.log(1.3e-3*43/te)]; S.append((soft(pf.resid(pf.binary, p, C)[0]), p)); n += 1
S.sort(key=lambda z: z[0]); P = []; print("tried", n, "lenses, best", [round(s[0]) for s in S[:4]], flush=True); kept = []
for c, p in S:
    if any(abs(p[3]-k[3]) < .02 and abs(p[4]-k[4]) < .4 and abs(np.sin((p[5]-k[5])/2)) < .05 for k in kept): continue
    kept.append(p); z = pf.solve(pf.binary, p, C, st, lo, hi, 30)
    if z: P.append(z)
    if time.time()-tic > .85*lim: break
P.sort(key=lambda z: z.cost); F = [y for y in (pf.solve(pf.binary, z.x, D, st, lo, hi, 60) for z in P[:4]) if y]; F.sort(key=lambda z: z.cost)
json.dump([dict(cost=2*z.cost, p=z.x.tolist()) for z in F], open(f"dig/flashes_{seed}.json", "w")); print(seed, "refined", len(kept), [(round(2*z.cost), "s %.3f q %.4f tE %.1f u0 %.3f rho %.5f" % (*np.exp(z.x[[3, 4, 1]]), z.x[2], np.exp(z.x[6]))) for z in F], round(time.time()-tic), flush=True)
