"""Re-check Gaia DR4 1823173248794338432 from public data. Needs fadelib.py beside it (numpy, numba, pyarrow, requests).
Prints the dimming on key nights for the star and its neighbours (ZTF DR24), the green/red ratio,
the fade count of the same patch the right way up and upside down, and the dimmed Gaia DR4 visits."""
import os, sys, csv, io
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, requests
from concurrent.futures import ThreadPoolExecutor
import fadelib as L
RA, DE, cd = 299.00908, 19.52923, np.cos(np.radians(19.52923))
ok = lambda o: (o[:, 0] > 0) & (o[:, 9] <= .03*o[:, 0]+1) & (o[:, 10] <= .02*o[:, 0]+1) & (o[:, 7] <= 12)
def nights(t, m):
    o = np.argsort(t); n, m = np.floor(t[o]), m[o]; u, k = np.unique(n, return_index=True)
    return u, np.array([np.median(x) for x in np.split(m, k[1:])])
P, _ = L.load(6, 12954, ThreadPoolExecutor(10)); star = {1: [], 2: []}; near = {1: [], 2: []}; real = flip = ncurve = 0
for rb in P.iter_batches(batch_size=12000, columns=L.COL, use_threads=False):
    lc = rb.column('lightcurve'); H = [lc.field(k) for k in ('hmjd', 'mag', 'catflags')]
    off = np.asarray(H[0].offsets).astype(np.int64); v = [np.asarray(h.values) for h in H]
    flt, ra, de = [np.asarray(rb.column(c)) for c in ('filterid', 'objra', 'objdec')]
    a = np.zeros((len(flt), 11)); L.fade1(off, *v, flt, a); real += ok(a).sum()
    b = np.zeros((len(flt), 11)); L.fade1(off, v[0], np.where(v[1] > 0, 30-v[1], 0).astype(v[1].dtype), v[2], flt, b); flip += ok(b).sum()
    ncurve += ((flt == 2) & (np.diff(off) >= 60)).sum()
    r = np.hypot((ra-RA)*cd, de-DE)*3600
    for i in np.where(r < 900)[0]:
        f = int(flt[i]); s = slice(off[i], off[i+1]); t, m = L.prep(v[0][s], v[1][s], v[2][s])
        if f == 3 or len(t) < 40 or (r[i] > 1.5 and not 12.8 < np.median(m) < 15): continue
        u, y = nights(t, m); y = y-np.median(y)
        if r[i] < 1.5: star[f].append((u, y))
        elif r[i] > 4 and 12.8 < np.median(m) < 15 and 1.48*np.median(abs(y)) < .05: near[f].append((u, y))
print('red curves', ncurve, 'fades', real, 'flipped', flip)
J = {f: (np.concatenate([a for a, _ in star[f]]), np.concatenate([b for _, b in star[f]])) for f in star}
at = lambda c, n: np.median(c[1][c[0] == n]) if (c[0] == n).any() else np.nan
for n in (58360, 58361, 58362, 58641, 58642, 58647, 58649, 59400):
    for f, nm in ((2, 'red'), (1, 'green')):
        z = np.array([at(c, n) for c in near[f]]); z = z[np.isfinite(z)]
        print(n, nm, 'star %.2f' % at(J[f], n), 'neighbours %.3f, 95%% within %.3f, n %d' % ((np.median(z), np.percentile(abs(z), 95), len(z)) if len(z) else (np.nan, np.nan, 0)))
g = np.array([(at(J[1], n), at(J[2], n)) for n in np.unique(J[2][0])]); g = g[np.isfinite(g).all(1) & (g[:, 1] > .06)]
print('green/red dimming ratio %.2f from %d nights' % ((g[:, 0]*g[:, 1]).sum()/(g[:, 1]**2).sum(), len(g)))
r = requests.get('https://gea.esac.esa.int/data-server/data', params={'RETRIEVAL_TYPE': 'EPOCH_PHOTOMETRY', 'ID': 'Gaia DR4 1823173248794338432', 'RELEASE': 'Gaia DR4', 'FORMAT': 'csv'}, timeout=90)
e = [(float(x['g_obs_time'])+55197, float(x['g_mag'])) for x in csv.DictReader(io.StringIO(r.text)) if x['g_mag'] not in ('', 'null')]
q = np.median([m for _, m in e]); print('Gaia visits', len(e), 'dimmed by more than 0.05 mag:', [(round(t, 2), round(m-q, 3)) for t, m in sorted(e) if m-q > .05])
