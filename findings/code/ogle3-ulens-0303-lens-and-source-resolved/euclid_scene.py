"""Star-shape (PSF) model and many-exposure scene fit for the Euclid Q2 VIS pictures of OGLE BLG103.3.25608.
Needs EU.pkl, the cut-outs that fetch_euclid.py saves (byte-range reads of the public files at IRSA)."""
import os, pickle, warnings, numpy as np
warnings.filterwarnings('ignore')
from astropy.wcs import WCS
from scipy.interpolate import RectBivariateSpline
from scipy.ndimage import maximum_filter
from scipy.optimize import least_squares
raL, deL = 269.22852239499156, -30.096169124403776   # Gaia DR4 4056229516111352064 moved to 2025.23
OS, R = 4, 9; gr = np.arange(-R*OS, R*OS+1)/OS

def load(path):
    out = []
    for e in pickle.load(open(path, 'rb')):
        if not e: continue
        e['w'] = w = WCS(e['h'])
        def p(E, N, w=w, e=e):
            x, y = w.all_world2pix(raL+E/3600/np.cos(np.radians(deL)), deL+N/3600, 0); return np.array([float(x), float(y)-e['y0']])
        e['J'] = np.array([p(1, 0)-p(-1, 0), p(0, 1)-p(0, -1)]).T/2      # pixels per arcsec East, North
        e['c'] = cent(e, e['x'], e['y'])[1:3]; out.append(e)
    return out

def cent(e, x, y):
    yy, xx = np.mgrid[int(round(y))-3:int(round(y))+4, int(round(x))-3:int(round(x))+4]; im = e['sci'][yy, xx]
    f = lambda p: ((p[0]*np.exp(-((xx-p[1])**2+(yy-p[2])**2)/2/p[3]**2)+p[4])-im).ravel()
    return least_squares(f, [im.max()-np.median(im), x, y, .75, np.median(im)], max_nfev=30).x

def stars(e, lo, hi):
    im = e['sci']; by, bx = np.where((im == maximum_filter(im, 5)) & (im > lo) & (im < hi))
    m = (bx > 15) & (bx < 2032) & (by > 15) & (by < im.shape[0]-15); return bx[m], by[m]

def isolated(e, bx, by, frac=.12, r=7):
    im = e['sci']; b = np.percentile(im, 20); ok = []
    for x, y in zip(bx, by):
        s = im[y-r:y+r+1, x-r:x+r+1]; pk = (maximum_filter(s, 3) == s) & (s-b > frac*(im[y, x]-b)); pk[r-2:r+3, r-2:r+3] = False
        ok.append(pk.sum() == 0 and not (e['flg'][y-3:y+4, x-3:x+4] & 1).any())
    return bx[np.array(ok)], by[np.array(ok)]

def build(es, seed=0, cap=30, lo=12000, hi=70000):
    """Empirical star shape on a quarter-pixel grid from isolated stars."""
    rg = np.random.default_rng(seed); L = []
    for e in es:
        bx, by = isolated(e, *stars(e, lo, hi)); o = rg.permutation(len(bx))[:cap]
        for x, y in zip(bx[o], by[o]):
            c = cent(e, x, y)
            if abs(c[1]-x) < 1 and abs(c[2]-y) < 1: L.append([e, c[1], c[2], 1.])
    P = None; H = []
    for it in range(5):
        X = []; Y = []; V = []
        for s in L:
            e, cx, cy, _ = s; x0, y0 = int(round(cx)), int(round(cy)); yy, xx = np.mgrid[y0-R:y0+R+1, x0-R:x0+R+1]
            if y0-R < 0 or x0-R < 0 or y0+R+1 > e['sci'].shape[0] or x0+R+1 > 2048: continue
            im = e['sci'][yy, xx]
            if P is not None:
                m = np.hypot(xx-cx, yy-cy) < 3.5; X1, Y1, I1 = xx[m], yy[m], im[m]; sg = np.sqrt(np.abs(I1)/3.48+100+(.01*I1)**2)
                for _ in range(3):
                    p = P.ev(Y1-cy, X1-cx); A = np.array([p, -P.ev(Y1-cy, X1-cx, dy=1), -P.ev(Y1-cy, X1-cx, dx=1), np.ones(len(p))]).T/sg[:, None]
                    q = np.linalg.lstsq(A, I1/sg, rcond=None)[0]; cx += np.clip(q[1]/q[0], -.3, .3); cy += np.clip(q[2]/q[0], -.3, .3)
                fl, bg = q[0], q[3]; s[1:] = [cx, cy, fl]
            else:
                bg = np.percentile(im, 10); fl = (im[R-3:R+4, R-3:R+4]-bg).sum()
            X.append((xx-cx).ravel()); Y.append((yy-cy).ravel()); V.append(((im-bg)/fl).ravel())
        X, Y, V = map(np.concatenate, (X, Y, V)); n = len(gr)
        ix = np.round((X+R)*OS).astype(int); iy = np.round((Y+R)*OS).astype(int); k = (ix >= 0) & (iy >= 0) & (ix < n) & (iy < n)
        D = (V-(0 if P is None else P.ev(Y, X)))[k]; idx = (iy*n+ix)[k]; o = np.argsort(idx, kind='stable'); idx = idx[o]; D = D[o]
        u, st = np.unique(idx, return_index=True); en = np.r_[st[1:], len(D)]; med = np.zeros(n*n)
        for a, b, uu in zip(st, en, u): med[uu] = np.percentile(D[a:b], 45)
        G = med.reshape(n, n)
        if P is not None: G = G*.8+P(gr, gr)
        rr = np.hypot(*np.meshgrid(gr, gr)); G = np.where(rr < R, G-np.median(G[(rr > 8) & (rr < 9)]), 0); G /= G.sum()/OS**2
        P = RectBivariateSpline(gr, gr, G); H.append(float(P.ev(0, 0)))
    return P, len(L), H

def setup(es, PS, cs=None, rad=6.5):
    out = []
    for i, e in enumerate(es):
        c = e['c'] if cs is None else cs[i]; x0, y0 = int(round(c[0])), int(round(c[1])); yy, xx = np.mgrid[y0-8:y0+9, x0-8:x0+9]
        im = e['sci'][yy, xx]; k = np.hypot(xx-c[0], yy-c[1]) < rad; sg = np.sqrt(np.abs(im)/3.48+80+(.012*np.clip(im-1500, 0, None))**2)
        out.append(dict(P=PS[e['ext']], J=e['J'], xx=xx[k], yy=yy[k], im=im[k], sg=sg[k], c=list(c)))
    return out

def fit(S, pos, r0=.05, nit=12, hold=False):
    """Main star: free centre, flux, sky per exposure. Neighbours: one sky offset (arcsec) and one flux ratio for all exposures."""
    n = len(pos); po = np.array(pos, float).reshape(n, 2); ra = np.full(n, r0) if np.isscalar(r0) else np.array(r0, float)
    ce = np.array([o['c'] for o in S], float); m = len(S); F = np.ones(m); N = 3*n
    for it in range(nit):
        AtA = np.zeros((N+4*m,)*2); Atb = np.zeros(N+4*m); rs = []; c2 = 0
        for i, o in enumerate(S):
            P, J, xx, yy, sg = o['P'], o['J'], o['xx'], o['yy'], o['sg']; D = J@po.T if n else np.zeros((2, 0))
            def T(dx, dy):
                X, Y = xx-ce[i, 0]-dx, yy-ce[i, 1]-dy; return P.ev(Y, X), -P.ev(Y, X, dy=1), -P.ev(Y, X, dx=1)
            p = T(0, 0); q = [T(*D[:, j]) for j in range(n)]
            t0, tx, ty = (p[k]+sum(ra[j]*q[j][k] for j in range(n)) for k in range(3))
            B = np.array([t0, np.ones(len(xx))]).T/sg[:, None]; y = o['im']/sg; s = np.linalg.lstsq(B, y, rcond=None)[0]; F[i] = s[0]; r = y-B@s; rs.append(r); c2 += r@r
            A = np.zeros((len(xx), N+4*m))
            for j in range(n):
                if not hold:
                    A[:, 3*j] = s[0]*ra[j]*(q[j][1]*J[0, 0]+q[j][2]*J[1, 0]); A[:, 3*j+1] = s[0]*ra[j]*(q[j][1]*J[0, 1]+q[j][2]*J[1, 1])
                A[:, 3*j+2] = s[0]*q[j][0]
            A[:, N+4*i] = t0; A[:, N+4*i+1] = 1; A[:, N+4*i+2] = s[0]*tx; A[:, N+4*i+3] = s[0]*ty; A /= sg[:, None]; AtA += A.T@A; Atb += A.T@r
        if it == nit-1: break
        d = np.linalg.solve(AtA+np.diag(1e-9*np.diag(AtA)+1e-9), Atb)
        for j in range(n): po[j] += np.clip(d[3*j:3*j+2], -.04, .04); ra[j] += np.clip(d[3*j+2], -.05, .05)
        ce += np.clip(d[N:].reshape(m, 4)[:, 2:], -.2, .2)
    sd = np.sqrt(np.abs(np.diag(np.linalg.pinv(AtA))[:N])).reshape(n, 3)
    return dict(chi2=c2, n=sum(len(o['xx']) for o in S), pos=po, ratio=ra, sd=sd, ce=ce, F=F.copy(), r=rs)

def addmap(S, f, g):
    """Best extra-star flux ratio, and its strength in sigma, at each trial offset (East columns, North rows)."""
    M = np.zeros((len(g), len(g))); Q = M.copy()
    for i, N in enumerate(g):
        for j, E in enumerate(g):
            num = den = 0
            for o, c, r, F in zip(S, f['ce'], f['r'], f['F']):
                d = o['J']@np.array([E, N]); q = o['P'].ev(o['yy']-c[1]-d[1], o['xx']-c[0]-d[0])/o['sg']*F; num += q@r; den += q@q
            M[i, j] = num/den; Q[i, j] = num/np.sqrt(den)
    return M, Q

def show(f):
    print('chi2', round(f['chi2']), 'of', f['n'], '| E,N mas', np.round(f['pos']*1000, 1).tolist(), '| mag fainter', np.round(-2.5*np.log10(np.abs(f['ratio'])), 2).tolist(), '| ratio', f['ratio'].round(4).tolist(), '| sd', (f['sd']*[1000, 1000, 1]).round(4).tolist())

G_MAP = np.arange(-.6, .6001, .04)
def find(S, rmin=.17, rmax=.56, mmin=.012, nmax=6):
    """Blind search: keep adding the strongest leftover star until nothing brighter than mmin of the main star is left."""
    ee, nn = np.meshgrid(G_MAP, G_MAP); rr = np.hypot(ee, nn); ring = (rr > rmin) & (rr < rmax); pos = []; ra = []
    f = fit(S, [])
    for _ in range(nmax):
        M, Q = addmap(S, f, G_MAP); sc = np.where(ring & (M > mmin), Q, -1)
        i, j = np.unravel_index(np.argmax(sc), sc.shape)
        if sc[i, j] <= 0: break
        pos = [tuple(p) for p in f['pos']]+[(G_MAP[j], G_MAP[i])]; ra = list(f['ratio'])+[max(M[i, j], mmin)]
        g = fit(S, pos, r0=ra, nit=12)
        if not np.isfinite(g['chi2']) or g['chi2'] > f['chi2']: break
        f = g
    return f

def control(args):
    es, P, ra, de = args        # one ordinary star, found by its sky place in each exposure of one detector piece
    try:
        cs = []
        for e in es:
            x, y = e['w'].all_world2pix(ra, de, 0); y -= e['y0']
            if not (15 < x < 2032 and 15 < y < e['sci'].shape[0]-15): return None
            c = cent(e, float(x), float(y))
            if np.hypot(c[1]-x, c[2]-y) > 1: return None
            cs.append(c[1:3])
        f = find(setup(es, P, cs)); return ra, de, float(f['F'].mean()), f['pos'].copy(), f['ratio'].copy(), f['chi2']/f['n']
    except Exception as ex: return None
