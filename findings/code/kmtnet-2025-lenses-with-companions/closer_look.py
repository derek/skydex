
"""Closer look at one event: does a planet still win once an extra background star, or Earth's motion, is allowed?
Usage: closer_look.py NAME MODEL (three_src | planet_src | parallax). KMTNet only. Writes dig/NAME_MODEL.json."""
import json, os, sys, time; os.environ["OPENBLAS_NUM_THREADS"] = "1"
W = os.environ.get("LENS_DIR", "."); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.chdir(W); os.makedirs("dig", exist_ok=True)
import numpy as np, pandas as pd, bumps, planetfit as pf, VBMicrolensing
name, model = sys.argv[1:3]; tic = time.time(); LIM = float(sys.argv[3]) if len(sys.argv) > 3 else 420
r = pd.read_csv("masked_all.csv").set_index("name").loc[name]; D = pf.data(name, r.t0, r.te, r.tc, r.cut)
FL = json.load(open(f"fine/{name}.json"))["LS"]; J = json.load(open(f"fits/{name}.json")); te = r.te
soft = lambda z: float(np.sum(18*(np.sqrt(1+(z/3)**2)-1)))
v = VBMicrolensing.VBMicrolensing(); v.Tol = 1e-3; v.LoadESPLTable(os.path.dirname(VBMicrolensing.__file__)+"/data/ESPL.tbl")
star = lambda t, t0, lte, u0, lr: np.array(v.ESPLLightCurve([np.log(abs(u0)+1e-6), lte, t0, lr], list(t))[0])
def three_src(p, t):   # t0 lnte u0 | t2 u2 lnr2 rho2 | t3 u3 lnr3 rho3
    a = np.exp(p[5]); b = np.exp(p[9])
    return (bumps.A(t, p[0], np.exp(p[1]), abs(p[2])+1e-5)+a*star(t, p[3], p[1], p[4], p[6])+b*star(t, p[7], p[1], p[8], p[10]))/(1+a+b)
def planet_src(p, t):  # two-body lens + second source seen through the same lens: t2 u2 lnr
    a = np.exp(p[9]); q = np.array(p[:7]); q[0] = p[7]; q[2] = p[8]; q[6] = np.log(1e-3)
    return (pf.binary(p[:7], t)+a*pf.binary(q, t))/(1+a)
S = []; go = lambda f, x, st, lo, hi, n: pf.solve(f, x, D, st, lo, hi, n)
if model == "three_src":
    t1, t2 = (10780.55-2.1, 10780.55+1.2) if "0539" in name else (10738.6, 10742.6)
    # spike times read from the two-body curve itself
    p = FL[0]["p"]; g = np.linspace(p[0]-6, p[0]+6, 6000); y = pf.binary(p, g); k = [i for i in range(1, len(g)-1) if y[i] > y[i-1] and y[i] >= y[i+1]]; k = sorted(k, key=lambda i: -y[i])
    pk = [g[k[0]]];  [pk.append(g[i]) for i in k if all(abs(g[i]-z) > 1 for z in pk)]; pk = pk[:2] if len(pk) > 1 else pk+[t1]; print(name, "bumps at", np.round(pk, 2), flush=True)
    f = three_src; st = [.05*te, .15, .05]+[.05, .01, .4, .4]*2; lo = [r.t0-te, 1, 0]+[pk[0]-2, 0, -14, -9]+[pk[1]-2, 0, -14, -9]; hi = [r.t0+te, 6, 2]+[pk[0]+2, 1, 6, -1]+[pk[1]+2, 1, 6, -1]
    starts = [[t0, lt, u0, pk[0], w, lr, -6, pk[1], w, lr, -6] for t0 in (J["PS"]["p"][0], sum(pk)/2) for lt, u0 in ((np.log(te), .05), (np.log(te)-.5, .15)) for w in (.001, .005, .03) for lr in (-5, -2.5)]
elif model == "planet_src":
    f = planet_src; te1 = np.exp(FL[0]["p"][1]); st = [.02*te, .1, .03, .03, .5, .05, .5, .5, .05, .5]
    lo = [r.t0-te, np.log(te)-1.5, -3, -2.5, -12, -20, -11, r.t0-te, -2, -10]; hi = [r.t0+te, np.log(te)+1.5, 3, 2.5, 1.5, 20, -1.2, r.t0+te, 2, 3]
    starts = [L["p"]+[L["p"][0]+dt, u2, lr] for L in FL[:2] for dt in (-3, -.8, .8, 3) for u2 in (.02, -.02, .15, -.15) for lr in (-2.5,)]
else:
    ra, de = float(r.get("ra", np.nan)), 0
    ev = pd.read_csv("out/events.csv").set_index("name").loc[name]; h = ev.ra_deg/15; d = abs(ev.dec_deg)
    open(f"dig/{name}.coord", "w").write(f"{int(h):02d}:{int(h*60%60):02d}:{h*3600%60:.2f} -{int(d):02d}:{int(d*60%60):02d}:{d*3600%60:.1f}")
    V = VBMicrolensing.VBMicrolensing(); V.Tol = 5e-3; V.RelTol = 2e-3; V.SetObjectCoordinates(f"dig/{name}.coord", "."); V.parallaxsystem = 1; V.t0_par_fixed = 1; V.t0_par = FL[0]["p"][0]
    f = lambda x, t: np.array(V.BinaryLightCurveParallax([x[3], x[4], x[2], x[5], x[6], x[1], x[0], x[7], x[8]], list(t))[0])
    st = [.02*te, .1, .03, .03, .5, .05, .5, .2, .2]; lo = [r.t0-te, np.log(te)-1.5, -3, -2.5, -12, -20, -11, -3, -3]; hi = [r.t0+te, np.log(te)+1.5, 3, 2.5, 1.5, 20, -1.2, 3, 3]
    starts = [L["p"]+[a, b] for L in FL[:2] for a, b in ((0, 0), (.5, 0), (-.5, 0), (0, .3))]
    starts += [[p[0], p[1], -p[2], p[3], p[4], -p[5], p[6], 0, 0] for p in (L["p"] for L in FL[:2])]
t = time.time(); c = sorted(((soft(pf.resid(f, x, D)[0]), i) for i, x in enumerate(starts))); print(name, model, len(starts), "starts, best at start", round(c[0][0]), f"{(time.time()-t)/len(starts):.3f}s each", flush=True)
for n_, i in c:
    z = go(f, starts[i], st, lo, hi, 14)
    if z: S.append(z)
    if time.time()-tic > .6*LIM: break
S.sort(key=lambda z: z.cost); F = []
for z in S[:4]:
    y = go(f, z.x, st, lo, hi, 40); F.append(y if y and y.cost < z.cost else z)
    if time.time()-tic > LIM: break
F.sort(key=lambda z: z.cost)
out = []
for z in F:
    try: sd = np.sqrt(np.diag(np.linalg.pinv(z.jac.T@z.jac))).tolist()
    except Exception: sd = None
    out.append(dict(cost=2*z.cost, p=z.x.tolist(), sd=sd))
json.dump(dict(name=name, model=model, tried=len(S), fits=out), open(f"dig/{name}_{model}.json", "w"))
print(name, model, "tried", len(S), "| two-body alone", round(FL[0]["cost"]), "| two stars", round(J["BS"]["cost"]), [(round(o["cost"]), np.round(o["p"], 3).tolist()) for o in out[:3]], round(time.time()-tic), "s", flush=True)
