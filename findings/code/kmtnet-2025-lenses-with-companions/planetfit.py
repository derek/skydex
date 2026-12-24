"""Fit a two-body lens and a two-source single lens to one event, starting from the single lens that fits the rest.

Usage: planetfit.py NAME T0 TE U0 TC CUT   (from masked_all.csv). KMTNet I band only.
Parameters: t0, ln tE, u0, ln s, ln q, alpha, ln rho (VBMicrolensing conventions); fluxes are solved linearly per site.
"""
import json, os, sys, time; os.environ["OPENBLAS_NUM_THREADS"] = "1"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.chdir(os.environ.get("LENS_DIR", "."))
import numpy as np, bumps, masked
from scipy.optimize import least_squares
import VBMicrolensing
V = VBMicrolensing.VBMicrolensing(); V.Tol = 5e-3; V.RelTol = 2e-3

def data(name, t0, te, tc, cut):
    """Rescaled, clipped and binned: 15 min near the odd stretch, 3 h elsewhere in the event, 1.5 d far away."""
    out = []
    for l, t, f, e in masked.quiet_rescale(bumps.load(name), t0, te):
        near = abs(t-tc) < max(cut, 1.0); ev = abs(t-t0) < 3*te; far = abs(t-t0) < 10*te+40
        near |= abs(t-t0) < .15*te
        t, f, e, near, ev = (x[far] for x in (t, f, e, near, ev))
        k = np.where(near, np.floor(t/.0105), np.where(ev, 1e7+np.floor(t/.125), 2e7+np.floor(t/1.5)))
        g = np.unique(k, return_inverse=True)[1]
        # clip lone points more than 5 sigma from the median of their bin's neighbours far from the odd stretch
        w = 1/e**2; W = np.bincount(g, w); T, F, E = np.bincount(g, w*t)/W, np.bincount(g, w*f)/W, 1/np.sqrt(W); o = np.argsort(T)
        if len(T) > 8: out.append([l, T[o], F[o], E[o]])
    return out

def binary(p, t):
    x = np.clip(p, None, None); par = [x[3], x[4], x[2], x[5], x[6], x[1], x[0]]   # ln s, ln q, u0, alpha, ln rho, ln tE, t0
    return np.array(V.BinaryLightCurve(par, list(t))[0])

def single(p, t): return bumps.A(t, p[0], np.exp(p[1]), abs(p[2])+1e-5)

def two_src(p, t):   # t0, ln tE, u0, t02, u02, ln flux ratio
    r = np.exp(p[5]); return (bumps.A(t, p[0], np.exp(p[1]), abs(p[2])+1e-5) + r*bumps.A(t, p[3], np.exp(p[1]), abs(p[4])+1e-5))/(1+r)

def resid(model, p, D):
    T = np.concatenate([d[1] for d in D]); o = np.argsort(T); a = np.empty(len(T)); a[o] = model(p, T[o])
    a = np.nan_to_num(a, nan=1., posinf=1e4); i = 0; A = []
    for d in D: A.append(a[i:i+len(d[1])]); i += len(d[1])
    R, C = bumps.lin(D, A); return np.concatenate(R), C

def solve(model, p0, D, step, lo, hi, n=40):
    step, lo, hi = map(np.asarray, (step, lo, hi)); h = .01*step
    fun = lambda p: resid(model, p, D)[0]
    def jac(p):
        s = np.where(p+h < hi, h, -h); return np.array([(fun(p+np.eye(len(p))[i]*s[i])-fun(p-np.eye(len(p))[i]*s[i]*(p[i]-s[i] > lo[i])*(p[i]-s[i] < hi[i])))/(s[i]*(1+(p[i]-s[i] > lo[i])*(p[i]-s[i] < hi[i]))) for i in range(len(p))]).T
    try: r = least_squares(fun, np.clip(p0, lo+1e-6, hi-1e-6), jac=jac, x_scale=step, bounds=(lo, hi), loss="soft_l1", f_scale=3, max_nfev=n)
    except Exception: return None
    return r

def run(name, t0, te, u0, tc, cut):
    D = data(name, t0, te, tc, cut); N = sum(len(d[1]) for d in D); out = dict(name=name, N=N); tic = time.time()
    b = [solve(single, [t0+d, np.log(te*f), max(u, .005)], D, [.1*te, .2, .1], [t0-3*te, 0, 0], [t0+3*te, 6, 3], 80) for d in (0, tc-t0) for f in (.5, 1, 1.5) for u in (u0, .3)]
    b = min([x for x in b if x], key=lambda r: r.cost); out["PS"] = dict(cost=2*b.cost, p=b.x.tolist())
    b = []
    for f in (1, .7):
        for u2 in (.003, .03, .2):
            for r in (.003, .03, .3):
                for tt in (tc, tc-cut/4, tc+cut/4):
                    z = solve(two_src, [t0, np.log(te*f), u0, tt, u2, np.log(r)], D, [.1*te, .2, .1, .1*cut, .05, .5], [t0-3*te, 0, 0, tc-30, 0, -14], [t0+3*te, 6, 3, tc+30, 3, 5], 60)
                    if z: b.append(z)
    b = min(b, key=lambda r: r.cost); out["BS"] = dict(cost=2*b.cost, p=b.x.tolist())
    # two-body lens: planet image position from the time of the odd stretch
    tau = (tc-t0)/te; ua = max(np.hypot(tau, u0), 1e-3); cand = []
    ang = np.arctan2(u0, tau)
    sp, sm = (np.sqrt(ua**2+4)+ua)/2, (np.sqrt(ua**2+4)-ua)/2
    starts = []
    for s in [sp, sm, sp*1.04, sp*.96, sm*1.04, sm*.96, 1.0] + ([1.5, .66, 1.25, .8] if ua < .15 else []):
        for q in (1e-4, 1e-3, 1e-2, .1):
            for da in (0, .06, -.06) if ua > .15 else (0, 1.05, 2.1, 3.14, 4.2, 5.25):
                for sg in (1, -1): starts.append([t0, np.log(te), sg*u0, np.log(s), np.log(q), None, np.log(3e-3), ang, da, s])
    # cheap ranking: fix the event shape, score each start (and its mirror angles), then refine the best
    sc = []
    for st in starts:
        for base in (ang, np.pi-ang, -ang, np.pi+ang):
            p = st[:7]; p[5] = base+st[8]
            try: r = resid(binary, p, D)[0]; sc.append((np.sum(2*9*(np.sqrt(1+(r/3)**2)-1)), list(p)))
            except Exception: pass
    sc.sort(key=lambda x: x[0]); picked = []
    for c, p in sc:
        if all(abs(p[3]-k[3]) > .01 or abs(p[4]-k[4]) > .5 or abs(np.sin(p[5]-k[5])) > .02 or p[2]*k[2] < 0 for k in picked): picked.append(p)
        if len(picked) >= 22: break
    L = [t0-te, np.log(te)-1.5, -3, -2.5, -16, -20, -11]; H = [t0+te, np.log(te)+1.5, 3, 2.5, 1.5, 20, -1.2]
    step = [.02*te, .1, .03, .03, .5, .05, .5]; sol = []
    for p in picked:
        z = solve(binary, p, D, step, L, H, 14)
        if z: sol.append(z)
        if time.time()-tic > 420: break
    sol.sort(key=lambda r: r.cost); fin = []
    for z in sol[:6]:
        y = solve(binary, z.x, D, step, L, H, 40); fin.append(y if y and y.cost < z.cost else z)
        if time.time()-tic > 700: break
    fin.sort(key=lambda r: r.cost); out["LS"] = [dict(cost=2*y.cost, p=y.x.tolist()) for y in fin]
    out["sec"] = time.time()-tic; return out

if __name__ == "__main__":
    a = sys.argv; o = run(a[1], *map(float, a[2:7])); os.makedirs("fits", exist_ok=True); json.dump(o, open(f"fits/{a[1]}.json", "w"))
    b = o["LS"][0]; p = b["p"]; print(o["name"], f"N={o['N']} PS {o['PS']['cost']:.0f} BS {o['BS']['cost']:.0f} LS {b['cost']:.0f} s={np.exp(p[3]):.3f} q={np.exp(p[4]):.2e} tE={np.exp(p[1]):.1f} u0={p[2]:.3f} rho={np.exp(p[6]):.4f} ({o['sec']:.0f}s)")
