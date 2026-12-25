"""Three-star model of TIC 259122614: recomputes the misfit of the best solution and of the rival
order, the pair's tidal ripple, and the next eclipses. Needs numpy, scipy, pandas. Run: python3 analysis.py"""
import json, os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import threestars as M

BEST = np.array([1.991939, 0.967168, 1.189800, -0.795130, 5.621422, 0.193702, 1.832857, 325.540076, 1641.928451, 0.015027, 2.366001, 2.227552, 1.520113, 0.103146, 0.407987, 0.240241, 0.000882, -15.637478, 0.294295])    # third star in front in June 2019
RIVAL = np.array([2.615285, 1.292030, 1.820705, -0.797814, 2.547023, 0.178111, 4.796624, 324.550201, 4072.912132, 0.014477, 2.446886, 2.255527, 1.863118, 0.179829, 0.132505, 0.037379, -0.006970, -8.740464, 0.927378])   # best solution found with the third star behind in June 2019 (three search rounds)
H = os.path.dirname(os.path.abspath(__file__)) + "/"

def eclipses(q, t0, t1, step=0.004):
    """Find drops deeper than 0.5% in the model light between t0 and t1; return (middle, depth %, length d)."""
    t = np.arange(t0, t1, step); f = M.light(q, t); f = f / np.median(f); low = f < 0.995; out = []
    edges = np.flatnonzero(np.diff(np.r_[0, low.astype(int), 0]))
    groups = [[a, b] for a, b in zip(edges[::2], edges[1::2])]
    merged = []
    for a, b in groups:                      # dips less than 0.8 d apart belong to one line-up
        if merged and t[a] - t[merged[-1][1] - 1] < 0.8: merged[-1][1] = b
        else: merged.append([a, b])
    for a, b in merged: out.append((float((t[a] + t[b - 1]) / 2), float(100 * (1 - f[a:b].min())), float(t[b - 1] - t[a])))
    return out

def misfit_rival(q):
    """Same misfit, but without the penalty on the orbit's direction itself, which the rival order turns round by design."""
    r1, r2, r3, r4 = M.parts(q); r4 = r4.copy(); r4[-3] = 0
    q0 = (((M.light(q, M.tq) - M.fq) / M.eq)**2 - ((1 - M.fq) / M.eq)**2).sum()
    return float(q0 + (r1**2).sum() + (r2**2).sum() + (r3**2 / (1 + r3**2 / 25)).sum() + (r4**2).sum())

parts_of = lambda q: dict(zip(("tess_2019", "tess_2026", "gaia_speeds", "priors"), [float((r**2).sum()) for r in M.parts(q)]))
res = dict(names=M.N, parts_best=parts_of(BEST), parts_rival=parts_of(RIVAL), best=dict(zip(M.N, map(float, BEST))), misfit_best=float(M.chi(BEST)), misfit_rival_order=misfit_rival(RIVAL),
           tide_model=float(M.tide(BEST)), tide_measured=M.TIDE, pair_speed_seen_kms=float(M.seen_swing(BEST)))
res["eclipses_2019"] = eclipses(BEST, 1640.5, 1643.5); res["eclipses_2026"] = eclipses(BEST, 4071.5, 4074.5)
res["next"] = [dict(btjd=round(m, 2), utc=str(np.datetime64("2014-12-08T12:00") + np.timedelta64(int(round(m * 1440)), "m")), depth_percent=round(d, 1), length_days=round(l, 2))
               for m, d, l in eclipses(BEST, 4560, 5710)]
json.dump(res, open(H + "results.json", "w"), indent=1)
for k in ("misfit_best", "misfit_rival_order", "tide_model", "tide_measured", "pair_speed_seen_kms"): print(k, round(res[k], 4))
print("best", res["parts_best"]); print("rival", res["parts_rival"])
for e in res["next"]: print(e)
