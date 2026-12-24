"""Which star of a close pair dims? Put the same dip on each star at quiet times in the same sector and compare where the fit lands."""
import io, numpy as np, locate as L, dipsearch as ds
from astropy.io import fits
from scipy.optimize import least_squares
def setup(f, t0, half, g0, g1):
    r = L.locate(f, t0, half, g0, g1); h = fits.open(io.BytesIO(L.S.get(ds.url(f).replace('_lc.fits', '_tp.fits'), timeout=120).content), memmap=False); m = h[0].header
    D = h[1].data; t = np.asarray(D['TIME'], float); F = np.nan_to_num(np.asarray(D['FLUX'], float)); Q = np.asarray(D['QUALITY']).astype(int)
    ok = ((Q & ~128) == 0) & np.isfinite(t) & (F.sum((1, 2)) != 0); b = h[1].header
    return r, t[ok], F[ok], L.prf(m['SECTOR'], m['CAMERA'], m['CCD'], b['2CRV5P'] + 5, b['1CRV5P'] + 5)
def fitpos(r, t, F, sp, tc, half, g0, g1, inj=None):
    """inj = (star index, counts lost) or None; returns fitted position and the misfit with the dip fixed on star 0 and star 1"""
    shp = F.shape[1:]; yy, xx = np.indices(shp); px = lambda a, c: sp.ev((yy - c).ravel(), (xx - a).ravel()) * ((abs(yy - c) < 6) & (abs(xx - a) < 6)).ravel()
    s = r['stars']; i = abs(t - tc) < half; o = (abs(t - tc) > g0) & (abs(t - tc) < g1)
    if i.sum() < 30 or o.sum() < 200: return None
    X = np.c_[np.ones(o.sum()), t[o] - tc, (t[o] - tc)**2]; Y = F[o].reshape(o.sum(), -1); co = np.linalg.lstsq(X, Y, rcond=None)[0]
    Xi = np.c_[np.ones(i.sum()), t[i] - tc, (t[i] - tc)**2]; d = (Xi @ co - F[i].reshape(i.sum(), -1)).mean(0); E = np.maximum(np.std(Y - X @ co, axis=0) * np.sqrt(1 / i.sum() + 1 / o.sum()), 1e-3)
    if inj: d = d + inj[1] * px(s.x[inj[0]], s.y[inj[0]])
    good = np.isfinite(r['base']).ravel() & (r['base'] != 0).ravel()
    def z(p, full=False):
        B = np.c_[px(*p), np.ones(d.size)]; c = np.linalg.lstsq(B[good] / E[good, None], d[good] / E[good], rcond=None)[0]; q = ((B @ c - d) / E)[good]; return (c, q) if full else q
    b = min((least_squares(z, [s.x[0] + u, s.y[0] + v], diff_step=.02) for u in (-.5, 0, .5) for v in (-.5, 0, .5)), key=lambda q: q.cost)
    c0, q0 = z((s.x[0], s.y[0]), True); c1, q1 = z((s.x[1], s.y[1]), True)
    return dict(tc=tc, x=b.x[0] - s.x[0], y=b.x[1] - s.y[0], chi=2 * b.cost, chi0=(q0**2).sum(), chi1=(q1**2).sum(), lost0=c0[0], lost1=c1[0])
