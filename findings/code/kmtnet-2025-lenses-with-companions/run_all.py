"""Run the hunt from start to finish. Needs numpy, scipy, pandas, requests, numba and VBMicrolensing.

deep.py is the extra random-start search used on KMT-2025-BLG-0539.
Usage: LENS_DIR=some/empty/folder python3 run_all.py      (several hours on 4 cores)
Or only the final events: LENS_DIR=... python3 run_all.py events.csv   (after the downloads and masked_all.csv exist)
"""
import os, subprocess, sys
import pandas as pd
H = os.path.dirname(os.path.abspath(__file__)); W = os.environ.setdefault("LENS_DIR", os.getcwd()); os.chdir(W)
run = lambda f, *a: subprocess.run([sys.executable, f"{H}/{f}", *map(str, a)], check=True)
if len(sys.argv) < 2:
    run("fetch_season.py", "2025"); run("run_search.py", "2025")                      # 3,347 light curves, one score each
    s = pd.read_csv("search_2025.csv")
    # flagged: score over 10 and 1.3 times the control (at least 7), seen by two or more telescopes, signal over 400
    k = s[(s.score.abs() > 10) & (s.nsite >= 2) & (s.score.abs() > 1.3*s.control.abs().clip(lower=7)) & (s.signal > 400)].copy()
    for c, d in (("tl", "t0"), ("tel", "te"), ("ul", "u0")): k[c] = k[d]
    k.to_csv("flagged.csv", index=False); run("masked.py", "flagged.csv", "masked_all.csv")
names = pd.read_csv(sys.argv[1] if len(sys.argv) > 1 else f"{H}/all_fits.csv").name
m = pd.read_csv("masked_all.csv").set_index("name")
for n in names:
    r = m.loc[n]; run("planetfit.py", n, r.t0, r.te, r.u0, r.tc, r.cut); run("wide.py", n); run("refine.py", n); run("holdout.py", n)
run("wide_star.py", os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else f"{H}/events.csv")
