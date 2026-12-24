"""Which star loses the light? Difference picture of a dip, fitted with the official TESS star-shape model (PRF)."""
import io, re, time, numpy as np, pandas as pd, requests, dipsearch as ds
from astropy.io import fits
from astropy.wcs import WCS
from scipy.interpolate import RectBivariateSpline
from scipy.optimize import least_squares
S = ds.S; _p = {}
def neigh(ra, dec, rad=.03):
    r = None
    for k in range(4):
        try:
            r = S.get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv', params={'-source': 'I/355/gaiadr3', '-c': f'{ra:.6f}{dec:+.6f}', '-c.rm': rad * 60,
                  '-out': 'Source,RA_ICRS,DE_ICRS,Gmag,RPmag,BP-RP,Plx,pmRA,pmDE,RUWE,_r', '-out.max': 2000}, timeout=60)
            L = [x for x in r.text.split('\n') if x and x[0] != '#']; h = L[0].split('\t'); rows = [x.split('\t') for x in L[3:]]
            g = pd.DataFrame(rows, columns=h).apply(pd.to_numeric, errors='coerce'); g['Source'] = [x[h.index('Source')] for x in rows]
            return g.sort_values('_r')
        except Exception as e: err = e; time.sleep(1 + k)
    raise RuntimeError('gaia lookup ' + repr(err)[:40])
def prf(sector, cam, ccd, row, col):
    base = f"https://archive.stsci.edu/missions/tess/models/prf_fitsfiles/start_s{'0004' if sector >= 4 else '0001'}/cam{cam}_ccd{ccd}/"
    if base not in _p: _p[base] = sorted(set(re.findall(r'(tess[\w-]+row(\d+)-col(\d+)\.fits)', S.get(base, timeout=60).text)))
    tot = ws = 0
    k = 0
    for n, a, b in sorted(_p[base], key=lambda x: (int(x[1]) - row)**2 + (int(x[2]) - col)**2):
        if k == 4: break
        if n not in _p: _p[n] = fits.open(io.BytesIO(S.get(base + n, timeout=60).content))[0].data.astype(float)
        if _p[n].shape != (117, 117): continue
        k += 1
        w = 1 / (1 + np.hypot(int(a) - row, int(b) - col)**2); tot = tot + w * _p[n]; ws += w
    c = (np.arange(117) - 58) / 9; return RectBivariateSpline(c, c, tot / ws)
def locate(f, t0, half, g0, g1, rad=.03, dmag=7):
    r = S.get(ds.url(f).replace('_lc.fits', '_tp.fits'), timeout=120); h = fits.open(io.BytesIO(r.content), memmap=False); m = h[0].header
    g = neigh(m['RA_OBJ'], m['DEC_OBJ'], rad); dt = (t0 - 389) / 365.25
    g['ra'] = g.RA_ICRS + g.pmRA.fillna(0) * dt / 3.6e6 / np.cos(np.radians(m['DEC_OBJ'])); g['de'] = g.DE_ICRS + g.pmDE.fillna(0) * dt / 3.6e6
    tm = m['TESSMAG']; i0 = (g[g._r < .35].RPmag.fillna(99) + .0 - tm).abs().idxmin(); g = g[(g.Gmag < tm + dmag)]; g = pd.concat([g.loc[[i0]], g.drop(i0)]).head(16)
    D = h[1].data; t = np.asarray(D['TIME'], float); F = np.asarray(D['FLUX'], float); Q = np.asarray(D['QUALITY']).astype(int)
    ok = ((Q & ~128) == 0) & np.isfinite(t) & (np.nansum(F, axis=(1, 2)) != 0); i = ok & (abs(t - t0) < half); o = ok & (abs(t - t0) > g0) & (abs(t - t0) < g1); shp = F.shape[1:]
    X = np.c_[np.ones(o.sum()), t[o] - t0, (t[o] - t0)**2]; co = np.linalg.lstsq(X, np.nan_to_num(F[o]).reshape(o.sum(), -1), rcond=None)[0]
    Xi = np.c_[np.ones(i.sum()), t[i] - t0, (t[i] - t0)**2]; base = co[0].reshape(shp); dif = (Xi @ co - np.nan_to_num(F[i]).reshape(i.sum(), -1)).mean(0).reshape(shp)
    er = np.std(np.nan_to_num(F[o]).reshape(o.sum(), -1) - X @ co, axis=0).reshape(shp) * np.sqrt(1 / i.sum() + 1 / o.sum())
    x, y = WCS(h[2].header).all_world2pix(g.ra, g.de, 0); yy, xx = np.indices(shp); b = h[1].header; sp = prf(m['SECTOR'], m['CAMERA'], m['CCD'], b['2CRV5P'] + 5, b['1CRV5P'] + 5)
    px = lambda a, c: sp.ev((yy - c).ravel(), (xx - a).ravel()) * ((abs(yy - c) < 6) & (abs(xx - a) < 6)).ravel()
    good = (np.isfinite(base) & (base != 0)).ravel(); Y = base.ravel(); w = 1 / np.sqrt(np.maximum(Y, 50) + (.02 * Y)**2 + 100)
    inn = (x > -2) & (x < shp[1] + 1) & (y > -2) & (y < shp[0] + 1); g = g[inn].reset_index(drop=True); x, y = x[inn], y[inn]
    rel = 10**(-.4 * (g.RPmag.fillna(g.Gmag) - g.RPmag.fillna(g.Gmag)[0])).values
    def scene(p): # star brightness ratios held to Gaia's red magnitudes
        A = np.c_[sum(rel[k] * px(x[k] + p[0], y[k] + p[1]) for k in range(len(x))), np.ones(Y.size), xx.ravel() - 5, yy.ravel() - 5]
        c = np.linalg.lstsq(A[good] * w[good, None], Y[good] * w[good], rcond=None)[0]; return c, ((A @ c - Y) * w)[good]
    s = least_squares(lambda p: scene(p)[1], [0, 0], diff_step=.01).x; c0 = scene(s)[0][0]
    E = np.maximum(er.ravel(), 1e-3); d = dif.ravel()
    def dm(p, full=False):
        B = np.c_[px(*p), np.ones(Y.size)]; c = np.linalg.lstsq(B[good] / E[good, None], d[good] / E[good], rcond=None)[0]; z = ((B @ c - d) / E)[good]
        return (c, z) if full else z
    best = min((least_squares(dm, [x[0] + s[0] + a, y[0] + s[1] + e], diff_step=.02) for a in (-1, 0, 1) for e in (-1, 0, 1)), key=lambda q: q.cost)
    n = good.sum(); sc = max(1, 2 * best.cost / (n - 4)); ep = np.sqrt(np.diag(np.linalg.pinv(best.jac.T @ best.jac)) * sc); st = []
    for k in range(len(g)):
        c, z = dm((x[k] + s[0], y[k] + s[1]), True)
        st.append(dict(source=g.Source[k], G=g.Gmag[k], RP=g.RPmag[k], plx=g.Plx[k], sep=g._r[k] * 60, dchi=((z**2).sum() - 2 * best.cost) / sc, depth=c[0] / (c0 * rel[k]), off=np.hypot(best.x[0] - x[k] - s[0], best.x[1] - y[k] - s[1]), x=x[k] + s[0], y=y[k] + s[1]))
    return dict(base=base, dif=dif, er=er, stars=pd.DataFrame(st), pos=best.x, epos=ep, redchi=2 * best.cost / (n - 4), shift=s, meta=dict(m), n=(int(i.sum()), int(o.sum())))
def auto(a):
    tic, f, t0, dur = a
    try:
        r = locate(f, t0, max(dur / 48 * .7, .03), max(.2, dur / 48 + .08), .7); s = r['stars']; j = s.dchi.idxmin(); q = s[(s.depth > 0) & (s.depth < .9)]; j = q.dchi.idxmin() if len(q) else j
        return dict(tic=tic, t0=t0, src=s.source[0], G=s.G[0], tdepth=s.depth[0], toff=s.off[0], tdchi=s.dchi[0], epos=float(np.hypot(*r['epos'])), redchi=r['redchi'], best=s.source[j], bG=s.G[j], bdepth=s.depth[j], bsep=s.sep[j], bdchi=s.dchi[j])
    except Exception as e: return dict(tic=tic, t0=t0, err=repr(e)[:90])
