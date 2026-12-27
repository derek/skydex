"""Is the pull toward an Earth-motion (parallax) fit real? Refit with each observatory left out. Usage: earth_motion.py NAME. Writes dig/NAME_earth.json."""
import json, os, sys; os.environ["OPENBLAS_NUM_THREADS"] = "1"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.chdir(os.environ.get("LENS_DIR", ".")); os.makedirs("dig", exist_ok=True)
import numpy as np, pandas as pd, bumps, planetfit as pf, VBMicrolensing
name = sys.argv[1]; r = pd.read_csv("masked_all.csv").set_index("name").loc[name]; D = pf.data(name, r.t0, r.te, r.tc, r.cut); te = r.te
FL = json.load(open(f"fine/{name}.json"))["LS"]; P = json.load(open(f"dig/{name}_parallax.json"))["fits"]
V = VBMicrolensing.VBMicrolensing(); V.Tol = 5e-3; V.RelTol = 2e-3; V.SetObjectCoordinates(f"dig/{name}.coord", "."); V.parallaxsystem = 1; V.t0_par_fixed = 1; V.t0_par = FL[0]["p"][0]
f = lambda x, t: np.array(V.BinaryLightCurveParallax([x[3], x[4], x[2], x[5], x[6], x[1], x[0], x[7], x[8]], list(t))[0])
st = [.02*te, .1, .03, .03, .5, .05, .5, .2, .2]; lo = [r.t0-te, np.log(te)-1.5, -3, -2.5, -12, -20, -11, -3, -3]; hi = [r.t0+te, np.log(te)+1.5, 3, 2.5, 1.5, 20, -1.2, 3, 3]
soft = lambda z: float(np.sum(18*(np.sqrt(1+(z/3)**2)-1))); out = {}
a = bumps.lin(D, [pf.binary(FL[0]["p"], d[1]) for d in D])[0]; b = bumps.lin(D, [f(P[0]["p"], d[1]) for d in D])[0]
out["gain_by_series"] = {d[0]: round(soft(x)-soft(y), 1) for d, x, y in zip(D, a, b)}; g = {}
for d, x, y in zip(D, a, b):
    w = 18*(np.sqrt(1+(x/3)**2)-1)-18*(np.sqrt(1+(y/3)**2)-1)
    for k, m in (("before -30", d[1] < r.t0-30), ("-30 to -5", (d[1] >= r.t0-30) & (d[1] < r.t0-5)), ("-5 to 5", abs(d[1]-r.t0) <= 5), ("5 to 30", (d[1] > r.t0+5) & (d[1] <= r.t0+30)), ("after 30", d[1] > r.t0+30)): g[k] = round(g.get(k, 0)+float(w[m].sum()), 1)
out["gain_by_time"] = g; out["fits"] = [dict(cost=round(k["cost"], 1), piN=round(k["p"][7], 3), piE=round(k["p"][8], 3), sd=np.round(k["sd"][7:], 3).tolist() if k["sd"] else None, q=round(float(np.exp(k["p"][4])), 5), s=round(float(np.exp(k["p"][3])), 3), rho=round(float(np.exp(k["p"][6])), 5), tE=round(float(np.exp(k["p"][1])), 1)) for k in P]
for s in "ACS":
    E = [d for d in D if d[0][0] != s]
    x = min((z for z in (pf.solve(pf.binary, k["p"], E, st[:7], lo[:7], hi[:7], 40) for k in FL[:2]) if z), key=lambda z: z.cost); y = min((z for z in (pf.solve(f, k["p"], E, st, lo, hi, 40) for k in P[:3]) if z), key=lambda z: z.cost)
    out["without "+s] = dict(gain=round(2*x.cost-2*y.cost, 1), piN=round(y.x[7], 3), piE=round(y.x[8], 3), q=round(float(np.exp(y.x[4])), 5))
json.dump(out, open(f"dig/{name}_earth.json", "w"), indent=1); print(name, json.dumps(out), flush=True)
