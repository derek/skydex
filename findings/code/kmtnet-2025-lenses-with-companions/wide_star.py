"""Could a single lens crossing the face of a wide background star explain the events instead? KMTNet data only.

Fits one lens and a star of finite size to every event named in the given table, from sixteen starting points.
Usage: LENS_DIR=... python3 wide_star.py events.csv      Writes wide_star_test.csv. Lower misfit is better."""
import json, os, sys; os.environ["OPENBLAS_NUM_THREADS"] = "1"
names = [os.path.abspath(a) for a in sys.argv[1:]]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.chdir(os.environ.get("LENS_DIR", "."))
import numpy as np, pandas as pd, bumps, planetfit as pf, VBMicrolensing
v = VBMicrolensing.VBMicrolensing(); v.Tol = 1e-3; v.LoadESPLTable(os.path.dirname(VBMicrolensing.__file__)+"/data/ESPL.tbl")
star = lambda p, t: np.array(v.ESPLLightCurve([np.log(abs(p[2])+1e-6), p[1], p[0], p[3]], list(t))[0])   # t0, log tE, u0, log star size
M = pd.read_csv("masked_all.csv").set_index("name"); out = []
for n in pd.concat([pd.read_csv(f) for f in names]).name:
    r = M.loc[n]; D = pf.data(n, r.t0, r.te, r.tc, r.cut); p = json.load(open(f"fits/{n}.json"))["PS"]["p"]; best = 1e99
    for t0 in (p[0], r.t0):
        for rho in (.003, .03, .2, .6):
            for u in (abs(p[2]), rho*.4):
                z = pf.solve(star, [t0, p[1], u, np.log(rho)], D, [.1*r.te, .2, .05, .5], [t0-3*r.te, 0, 0, -9], [t0+3*r.te, 6, 3, .7], 40)
                if z: best = min(best, 2*z.cost)
    out.append((n, round(best))); print(*out[-1], flush=True)
pd.DataFrame(out, columns=["name", "misfit_one_lens_wide_star"]).to_csv("wide_star_test.csv", index=False)
