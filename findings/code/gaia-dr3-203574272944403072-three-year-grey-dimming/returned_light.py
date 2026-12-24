#!/usr/bin/env python3
"""Which light came back in August and September 2026? Takes 'hidden' from 'returning' in the SPHEREx table and ZTF r,
fits it with grey cover, ordinary thin dust, and part cover plus thin dust, and looks for the 3 um dip in each part."""
import os, numpy as np, pandas as pd; from scipy.optimize import curve_fit
H = os.path.dirname(os.path.abspath(__file__)); s = pd.read_csv(os.path.join(H, "spherex_by_image.csv")); z = pd.read_csv(os.path.join(H, "brightness.csv"))
r = z[z.band == "r"]; low = r[r.year.between(2023.55, 2026.2)].percent.median(); rows = [(.64, r[r.year > 2026.4].percent.median() - low, 2.0)]
edges = [.75, .95, 1.15, 1.4, 1.7, 2.0, 2.35, 2.85, 2.95, 3.2, 3.45, 3.8, 4.1, 4.4, 4.75, 5.0]; s["bin"] = np.digitize(s.lam, edges); f, b = s[s.year < 2026.4], s[s.year > 2026.4]
err = lambda q: 1.25 * q.star.std() / np.sqrt(len(q))
for k in sorted(s.bin.unique()):
    p, q = f[f.bin == k], b[b.bin == k]
    if len(p) > 1 and len(q) > 1:
        B = s[s.bin == k].before_mJy.median(); rows.append((s[s.bin == k].lam.median(), 100 * (q.star.median() - p.star.median()) / B, 100 * np.hypot(err(p), err(q)) / B))
R = pd.DataFrame(rows, columns=["micron", "returned_percent", "err"]); R["err"] = np.hypot(R.err, .05 * R.returned_percent + 1)
law = lambda l: np.exp(np.interp(np.log(l), np.log([.365, .44, .55, .66, .81, 1.25, 1.65, 2.17, 3.55, 4.49, 5.7]), np.log([1.53, 1.32, 1, .82, .60, .282, .175, .112, .063, .055, .045])))
for name, fn, p0 in (("same at every colour", lambda l, a: a + 0 * l, [40]), ("thin ordinary dust only", lambda l, A: 100 * 10 ** (-.4 * A * law(l)), [2]), ("part cover plus thin ordinary dust", lambda l, a, A: a * 10 ** (-.4 * A * law(l)), [50, 1])):
    p, c = curve_fit(fn, R.micron, R.returned_percent, p0, sigma=R.err, absolute_sigma=True); print(f"{name}: {np.round(p,2)} +- {np.round(np.sqrt(np.diag(c)),2)}, chi2 {(((R.returned_percent-fn(R.micron,*p))/R.err)**2).sum():.0f} for {len(R)-len(p)} free points")
def trio(d, rng=None):
    o = []
    for a, c in ((2.35, 2.8), (2.9, 3.2), (3.45, 4.0)):
        v = d.star[d.lam.between(a, c)].values; o.append(np.median(rng.choice(v, len(v)) if rng else v))
    return np.array(o)
dip = lambda k: 100 * (1 - k[1] / (k[0] + .42 * (k[2] - k[0]))); rng = np.random.default_rng(2)
for name, g in (("light left while hidden", lambda q: trio(f, q)), ("light that came back", lambda q: trio(b, q) - trio(f, q))):
    d = [dip(g(rng)) for _ in range(2000)]; print(f"3 um dip in the {name}: {dip(g(None)):.0f}% (95% range {np.percentile(d,2.5):.0f} to {np.percentile(d,97.5):.0f}%)")
print(R.round(2).to_string(index=False))
