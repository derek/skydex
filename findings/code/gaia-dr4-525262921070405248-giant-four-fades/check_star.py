"""Re-check Gaia DR4 525262921070405248 from public ZTF DR24 files. Needs fadelib.py beside it.
Prints the dimming on key nights for the star and for its neighbours, the green/red ratio,
and how many fades and flipped (upside-down) fades the search finds in the same patch."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from concurrent.futures import ThreadPoolExecutor
import fadelib as L
RA, DE, cd = 20.70691, 65.57533, np.cos(np.radians(65.57533))
ok = lambda o: (o[:, 0] > 0) & (o[:, 9] <= .03*o[:, 0]+1) & (o[:, 10] <= .02*o[:, 0]+1) & (o[:, 7] <= 12)
def nights(t, m):
    n = np.floor(t); u = np.unique(n); return u, np.array([np.median(m[n == k]) for k in u])
P, _ = L.load(6, 3732, ThreadPoolExecutor(10)); star = {1: [], 2: []}; near = {1: [], 2: []}; real = flip = ncurve = 0
for rb in P.iter_batches(batch_size=12000, columns=L.COL, use_threads=False):
    lc = rb.column('lightcurve'); H = [lc.field(k) for k in ('hmjd', 'mag', 'catflags')]
    off = np.asarray(H[0].offsets).astype(np.int64); v = [np.asarray(h.values) for h in H]
    flt, ra, de = [np.asarray(rb.column(c)) for c in ('filterid', 'objra', 'objdec')]
    a = np.zeros((len(flt), 11)); L.fade1(off, *v, flt, a); real += ok(a).sum()
    b = np.zeros((len(flt), 11)); L.fade1(off, v[0], np.where(v[1] > 0, 30-v[1], 0).astype(v[1].dtype), v[2], flt, b); flip += ok(b).sum()
    ncurve += ((flt == 2) & (np.diff(off) >= 60)).sum()
    r = np.hypot((ra-RA)*cd, de-DE)*3600
    for i in np.where(r < 420)[0]:
        f = int(flt[i]); s = slice(off[i], off[i+1]); t, m = L.prep(v[0][s], v[1][s], v[2][s])
        if f == 3 or len(t) < 15: continue
        u, y = nights(t, m); k = u < 59100
        if k.sum() < 5: continue
        q = np.median(y[k])
        if r[i] < 1.5: star[f].append((u, y-q))
        elif r[i] > 5 and abs(np.median(m)-(15.8 if f == 2 else 17.45)) < .35 and len(t) > 250: near[f].append((u, y-q))
print('red curves', ncurve, 'fades', real, 'flipped', flip)
J = {f: (np.concatenate([a for a, _ in star[f]]), np.concatenate([b for _, b in star[f]])) for f in star}
at = lambda c, n: np.median(c[1][c[0] == n]) if (c[0] == n).any() else np.nan
for n in (60204, 60214, 60221, 60665, 60932):
    for f, nm in ((2, 'red'), (1, 'green')):
        z = np.array([at(c, n) for c in near[f]]); print(n, nm, 'star %.2f' % at(J[f], n), 'neighbours %.3f' % np.nanmedian(z), 'n', np.isfinite(z).sum())
g = [(at(J[1], n), at(J[2], n)) for n in np.unique(J[2][0]) if 59300 < n < 61000]; g = np.array([p for p in g if np.isfinite(p).all() and p[1] > .05])
print('green/red dimming ratio %.2f from %d nights' % ((g[:, 0]*g[:, 1]).sum()/(g[:, 1]**2).sum(), len(g)))
