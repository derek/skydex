#!/usr/bin/env python3
"""TIC 242380878 / Gaia DR4 6092742513356857728: TESS eclipses against the Gaia DR4 astrometric orbit.
Downloads public data (ESA Gaia TAP; MAST QLP light curves and TESScut stamps) into CACHE, writes result tables next to this file.
Needs numpy scipy pandas astropy requests.   Usage: python3 analyze.py   (CACHE=<dir> keeps the downloads)"""
import io, os, json, time, zipfile, tempfile, warnings
import numpy as np, pandas as pd, requests
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits
from astropy.time import Time
from astropy.wcs import WCS
from scipy.optimize import least_squares
warnings.filterwarnings("ignore")
OUT = os.path.dirname(os.path.abspath(__file__)); CACHE = os.environ.get("CACHE") or tempfile.mkdtemp()
TIC, GAIA = 242380878, "6092742513356857728"
REF = 936.875            # Gaia DR4 t_periastron counts from J2017.5 = BTJD 936.875
rng = np.random.default_rng(242380878)

def get(url, name, tries=5, **kw):
    p = os.path.join(CACHE, name)
    if os.path.exists(p): return open(p, "rb").read()
    for k in range(tries):
        try:
            r = requests.get(url, timeout=(20, 150), **kw)
            if r.status_code == 200: open(p, "wb").write(r.content); return r.content
            if r.status_code == 404: return None
        except requests.RequestException: pass
        time.sleep(3 * (k + 1))
    raise RuntimeError("download failed: " + name)

def tap(q, name):
    raw = get("https://gea.esac.esa.int/tap-server/tap/sync", name, tries=9, params=dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", QUERY=q))
    return pd.read_csv(io.BytesIO(raw), dtype={"source_id": str})

# ---------------------------------------------------------------- Gaia
star = tap(f"select source_id,ra,dec,parallax,parallax_error,pmra,pmdec,phot_g_mean_mag,bp_rp from gaiadr4.gaia_source where source_id={GAIA}", "star.csv").iloc[0]
o = tap("select source_id,solution_type,period,period_error,t_periastron,t_periastron_error,eccentricity,eccentricity_error,inclination,inclination_error,"
        "arg_periastron,arg_periastron_error,semi_major_axis,semi_major_axis_error,parallax,parallax_error,significance "
        f"from gaiadr4.nss_two_body_orbit where source_id={GAIA}", "orbit.csv").iloc[0]
near = tap(f"select source_id,phot_g_mean_mag,phot_rp_mean_mag,parallax,pmra,pmdec,ra,dec,distance(point(ra,dec),point({star.ra},{star.dec}))*3600 as sep_arcsec "
           f"from gaiadr4.gaia_source where 1=contains(point(ra,dec),circle({star.ra},{star.dec},0.0175)) order by phot_g_mean_mag", "near.csv")
print("STAR", star.to_dict()); print("ORBIT", o.to_dict())

def conj(P, T, e, w):      # times when true anomaly + omega = 90 and 270 deg
    r = []
    for x in (90, 270):
        nu = np.radians(x - w); E = 2 * np.arctan2(np.sqrt(1 - e) * np.sin(nu / 2), np.sqrt(1 + e) * np.cos(nu / 2))
        r.append(REF + T + (E - e * np.sin(E)) / (2 * np.pi) * P)
    return np.array(r)
N = 4000
mc = dict(P=rng.normal(o.period, o.period_error, N), T=rng.normal(o.t_periastron, o.t_periastron_error, N),
          e=np.clip(rng.normal(o.eccentricity, o.eccentricity_error, N), 0, .95), w=rng.normal(o.arg_periastron, o.arg_periastron_error, N))
C = conj(mc["P"], mc["T"], mc["e"], mc["w"]); gap = ((C[1] - C[0]) / mc["P"]) % 1
print("Gaia spacing 90->270 of the orbit: median %.3f, 68%% %.3f-%.3f" % (np.median(gap), *np.percentile(gap, [16, 84])))

# ---------------------------------------------------------------- TESS
sec = json.loads(get("https://mast.stsci.edu/tesscut/api/v0.1/sector", "sectors.json", params=dict(ra=star.ra, dec=star.dec)))["results"]
sectors = sorted(int(s["sector"]) for s in sec); print("sectors with images", sectors)
t16 = f"{TIC:016d}"; q4 = "/".join(t16[i:i + 4] for i in range(0, 16, 4))
def qlp(s):
    b = get(f"https://archive.stsci.edu/hlsps/qlp/s{s:04d}/{q4}/hlsp_qlp_tess_ffi_s{s:04d}-{t16}_tess_v01_llc.fits", f"qlp{s}.fits", tries=3)
    if b is None: return None
    d = fits.open(io.BytesIO(b))[1].data; g = (d["QUALITY"] == 0) & np.isfinite(d["SAP_FLUX"])
    return pd.DataFrame(dict(sector=s, btjd=d["TIME"][g].astype(float), flux=(d["SAP_FLUX"][g] / np.nanmedian(d["SAP_FLUX"][g])).astype(float)))
def cut(s):
    b = get("https://mast.stsci.edu/tesscut/api/v0.1/astrocut", f"cut{s}.zip", params=dict(ra=star.ra, dec=star.dec, y=15, x=15, sector=s))
    z = zipfile.ZipFile(io.BytesIO(b)); return fits.open(io.BytesIO(z.read(z.namelist()[0])))
with ThreadPoolExecutor(5) as ex: L = dict(zip(sectors, ex.map(qlp, sectors))); X = dict(zip(sectors, ex.map(cut, sectors)))
print("QLP files", [s for s in sectors if L[s] is not None])
stamp = {}
for s in sectors:         # own aperture photometry on the image stamps: 3x3 pixels, background from the faintest quarter of the stamp
    h = X[s]; d = h[1].data; f = d["FLUX"].astype(float); ok = (d["QUALITY"] == 0) & np.isfinite(f).all(axis=(1, 2)) & (f.sum(axis=(1, 2)) != 0)
    med = np.nanmedian(f[ok], 0); low = med <= np.percentile(med, 25); f = f - np.median(f[:, low], axis=1)[:, None, None]
    w = WCS(h[2].header); px = w.all_world2pix([[star.ra, star.dec]], 0)[0]; yy, xx = np.mgrid[:15, :15]; ap = (abs(xx - round(px[0])) <= 1) & (abs(yy - round(px[1])) <= 1)
    y = f[:, ap].sum(1); y = y / np.median(y[ok]); stamp[s] = dict(t=d["TIME"][ok].astype(float), y=y[ok], f=f[ok], w=w, px=px)

def trap(p, t):            # t0, depth, total duration, ingress time, level, slope
    t0, dep, dur, ing, a, b = p; x = np.clip((dur / 2 - abs(t - t0)) / max(ing, 1e-4), 0, 1); return (a + b * (t - t0)) * (1 - dep * x)
def fit(t, y, c, hw=.4):
    m = abs(t - c) < hw; t, y = t[m], y[m]; best = None
    for dur in (.12, .2, .28):
        q = least_squares(lambda p: (trap(p, t) - y) / .005, [t[np.argmin(y)] if len(t) else c, max(1 - y.min(), .01), dur, .07, np.median(y), 0], loss="soft_l1",
                          bounds=([c - hw, 0, .03, .003, .5, -1], [c + hw, .9, .7, .35, 1.5, 1]))
        if best is None or q.cost < best.cost: best = q
    r = trap(best.x, t) - y; cov = np.linalg.pinv(best.jac.T @ best.jac) * (.005 ** -2) * np.var(r); return best.x, np.sqrt(np.diag(cov)), np.std(r)

def smooth_dips(t, y, win=1.0, need=.03):   # every place where a 2-hour median falls >3% below its surroundings
    out = []; i = 0
    b = np.array([np.median(y[abs(t - c) < 1 / 24]) if (abs(t - c) < 1 / 24).sum() > 1 else np.nan for c in t])
    r = np.array([np.median(y[(abs(t - c) < win) & (abs(t - c) > .2)]) if ((abs(t - c) < win) & (abs(t - c) > .2)).sum() > 10 else np.nan for c in t]); d = 1 - b / r
    while np.nanmax(d) > need:
        k = np.nanargmax(d); out.append((t[k], d[k])); d[abs(t - t[k]) < .5] = np.nan
        if np.isnan(d).all(): break
    return sorted(out)
rows = []
for s in sectors:
    for src, t, y in ([("QLP", L[s].btjd.values, L[s].flux.values)] if L[s] is not None else []) + [("stamp 3x3", stamp[s]["t"], stamp[s]["y"])]:
        g = np.where(np.diff(t) > .3)[0]; print("S%d %-9s span %.2f-%.2f gaps %s, 30-min scatter %.2f%%" % (s, src, t[0], t[-1], [(round(t[i], 2), round(t[i + 1], 2)) for i in g], 100 * 1.4826 * np.median(abs(np.diff(y))) / 2 ** .5))
        for c, d in smooth_dips(t, y):
            p, e, sc = fit(t, y, c); rows.append(dict(sector=s, source=src, t0_btjd=p[0], t0_err=e[0], depth=p[1], depth_err=e[1], duration_h=p[2] * 24, ingress_h=p[3] * 24, found_depth=d, rms=sc))
E = pd.DataFrame(rows); print(E.round(4).to_string()); E.to_csv(os.path.join(OUT, "all_dips_over_3pct.csv"), index=False)
near.to_csv(os.path.join(OUT, "gaia_neighbours_63arcsec.csv"), index=False)
lc = [pd.DataFrame(dict(source=n, sector=s, btjd=t, flux=y)) for s in sectors for n, t, y in (("QLP", L[s].btjd.values, L[s].flux.values), ("stamp 3x3", stamp[s]["t"], stamp[s]["y"]))]
lc = pd.concat(lc); lc["b"] = (lc.btjd * 48).round(); lc.groupby(["source", "sector", "b"], as_index=False).mean().drop(columns="b").round(5).to_csv(os.path.join(OUT, "light_curves_30min.csv"), index=False)

# ==== PART 2: one period for all dips (times from the stamps, which cover every eclipse) ====
S = E[E.source == "stamp 3x3"].copy(); S["kind"] = np.where(S.depth > .12, "deep", "shallow")
Q = E[E.source == "QLP"]
S["qlp_depth"] = [next((q.depth for q in Q.itertuples() if abs(q.t0_btjd - r.t0_btjd) < .1), np.nan) for r in S.itertuples()]
S["err"] = np.hypot(S.t0_err, 0.002)                     # adds 3 minutes for red noise and the 30-min sampling of sector 11
def lin(p): return ((S.t0_btjd - np.where(S.kind == "deep", p[0], p[1]) - p[2] * S.n) / S.err).values
P0 = 30.462; Td, Ts = S[S.kind == "deep"].t0_btjd.iloc[0], S[S.kind == "shallow"].t0_btjd.iloc[0]
S["n"] = [round((r.t0_btjd - (Td if r.kind == "deep" else Ts)) / P0) for r in S.itertuples()]
q = least_squares(lin, [Td, Ts, P0]); cv = np.linalg.inv(q.jac.T @ q.jac); sd = np.sqrt(np.diag(cv)); Td, Ts, P = q.x
S["oc_min"] = lin(q.x) * S.err * 1440; print(S.round(4).to_string()); print("P %.5f +- %.5f d, chi2 %.1f for %d dof; Gaia P %.4f +- %.4f: %.2f sigma" % (P, sd[2], 2 * q.cost, len(S) - 3, o.period, o.period_error, (o.period - P) / o.period_error))
sp = ((Td - Ts) / P) % 1; print("spacing shallow->deep %.4f of an orbit" % sp, "deep epoch %.4f +- %.4f shallow epoch %.4f +- %.4f" % (Td, sd[0], Ts, sd[1]))
print("other whole numbers of orbits:"); dn = S[S.kind == "deep"].n
for name, k in (("deep", "deep"), ("shallow", "shallow")):
    g = S[S.kind == k]; span = g.t0_btjd.iloc[-1] - g.t0_btjd.iloc[0]; m = g.n.iloc[-1] - g.n.iloc[0]; print("  ", name, {int(j): "%.4f (%.1f sigma from Gaia)" % (span / j, abs(span / j - o.period) / o.period_error) for j in (m - 1, m, m + 1)})
# Gaia prediction for each eclipse; omega of a pure astrometric orbit is ambiguous by 180 deg, so both labelings are shown
pred = []
for r in S.itertuples():
    b = []
    for x in (0, 1):
        t = C[x] + np.round((r.t0_btjd - np.median(C[x])) / o.period) * mc["P"]; lo, md, hi = np.percentile(t, [16, 50, 84]); b.append((md, lo, hi))
    k = int(np.argmin([abs(v[0] - r.t0_btjd) for v in b])); pred.append(dict(sector=r.sector, kind=r.kind, conj=(90, 270)[k], predicted=b[k][0], lo68=b[k][1], hi68=b[k][2], seen_minus_predicted_d=r.t0_btjd - b[k][0], half_width_68=(b[k][2] - b[k][1]) / 2))
PR = pd.DataFrame(pred); print(PR.round(3).to_string())
S.drop(columns=["found_depth", "err"]).round(5).to_csv(os.path.join(OUT, "eclipse_times.csv"), index=False); PR.round(4).to_csv(os.path.join(OUT, "gaia_predictions.csv"), index=False)
print("eccentricity needed by the spacing and the two durations:")
def se(p):
    e, w = p; c = conj(P, 0, e, w, ); g = ((c[1] - c[0]) / P) % 1; r = (1 + e * np.sin(np.radians(w))) / (1 - e * np.sin(np.radians(w))); return g, r     # r = duration(270)/duration(90)
ds, dd = S[S.kind == "shallow"].duration_h.mean(), S[S.kind == "deep"].duration_h.mean()
for lab, G, R in (("shallow at 90", sp, dd / ds), ("deep at 90", 1 - sp, ds / dd)):
    f = lambda p: [se(p)[0] - G, se(p)[1] - R]; b = min((least_squares(f, [.35, w0], bounds=([0, -10], [.9, 370])) for w0 in (10, 100, 190, 280, 350)), key=lambda z: z.cost); print("   ", lab, "e %.3f omega %.1f" % tuple(b.x), "resid", b.cost)
print("durations h: shallow %.2f deep %.2f" % (ds, dd))

# every eclipse expected in the images
exp = []
for s in sectors:
    t, y = stamp[s]["t"], stamp[s]["y"]
    for k, T0 in (("deep", Td), ("shallow", Ts)):
        for n in range(int((t[0] - T0) // P), int((t[-1] - T0) // P) + 2):
            c = T0 + n * P
            if t[0] < c < t[-1]:
                m = abs(t - c) < 1 / 24; b = (abs(t - c) < .8) & (abs(t - c) > .15); exp.append(dict(sector=s, kind=k, expected=c, points_in_core=int(m.sum()), depth_seen=1 - np.median(y[m]) / np.median(y[b]) if m.sum() else np.nan))
XP = pd.DataFrame(exp); print(XP.round(4).to_string())
# control: same period and spacing, random starting time
dep = {}
def core(c):
    for s in sectors:
        t, y = stamp[s]["t"], stamp[s]["y"]
        if t[0] < c < t[-1]:
            m = abs(t - c) < 1 / 24; b = (abs(t - c) < .8) & (abs(t - c) > .15)
            return 1 - np.median(y[m]) / np.median(y[b]) if m.sum() > 1 and b.sum() > 10 else np.nan
    return np.nan
real = np.array([core(c) for c in XP.expected]); rnd = []
for i in range(1000):
    u = rng.uniform(0, P); v = [core(T0 + u + n * P) for T0 in (Td, Ts) for n in range(-26, 62)]; v = np.array(v); v = v[np.isfinite(v)]; rnd.append((len(v), np.median(v), v.min(), (v > .05).sum()))
rnd = np.array(rnd); print("real: %d windows, all depths > %.3f" % (np.isfinite(real).sum(), np.nanmin(real)), "| random starts: 1000, windows median %d, most windows with a >5%% dip %d of %d, starts with every window dipping: %d" % (np.median(rnd[:, 0]), rnd[:, 3].max(), rnd[np.argmax(rnd[:, 3]), 0], (rnd[:, 3] == rnd[:, 0]).sum()))

# pixel check: light lost in the dip, pixel by pixel
pix = []
for r in S.itertuples():
    h = stamp[r.sector]; t, f, px = h["t"], h["f"], h["px"]; i = abs(t - r.t0_btjd) < .04; j = (abs(t - r.t0_btjd) > .13) & (abs(t - r.t0_btjd) < .5)
    a, b = np.mean(f[j], 0), np.mean(f[i], 0); d = a - b; err = np.sqrt(np.var(f[j], 0) / j.sum() + np.var(f[j], 0) / i.sum())
    yy, xx = np.mgrid[:15, :15]; m = np.hypot(xx - px[0], yy - px[1]) < 2.2
    c = np.array([(xx * d)[m].sum() / d[m].sum(), (yy * d)[m].sum() / d[m].sum()])
    # Gaussian fit to the difference image, position free
    g = least_squares(lambda p: ((p[0] * np.exp(-((xx - p[1]) ** 2 + (yy - p[2]) ** 2) / 2 / p[3] ** 2) + p[4] - d) / err)[np.hypot(xx - px[0], yy - px[1]) < 3.2], [d.max(), px[0], px[1], .8, 0])
    sc = np.sqrt(2 * g.cost / 26); e2 = np.sqrt(np.diag(np.linalg.pinv(g.jac.T @ g.jac)))[1:3] * max(1, sc)
    sky = h["w"].all_pix2world([[g.x[1], g.x[2]]], 0)[0]; off = np.array([(sky[0] - star.ra) * np.cos(np.radians(star.dec)), sky[1] - star.dec]) * 3600
    nb = near[near.phot_rp_mean_mag < 18]; dist = np.hypot((nb.ra - sky[0]) * np.cos(np.radians(star.dec)), nb.dec - sky[1]) * 3600; k = np.argsort(dist.values)[:2]
    pix.append(dict(sector=r.sector, kind=r.kind, offset_east_arcsec=off[0], offset_north_arcsec=off[1], offset_arcsec=np.hypot(*off), err_arcsec=21 * np.hypot(*e2) / 2 ** .5, nearest=str(nb.source_id.iloc[k[0]]), nearest_dist=dist.iloc[k[0]], second=str(nb.source_id.iloc[k[1]]), second_dist=dist.iloc[k[1]]))
PX = pd.DataFrame(pix); print(PX.round(2).to_string()); print("mean offset east %.1f north %.1f arcsec, scatter %.1f %.1f" % (PX.offset_east_arcsec.mean(), PX.offset_north_arcsec.mean(), PX.offset_east_arcsec.std(), PX.offset_north_arcsec.std())); PX.round(3).to_csv(os.path.join(OUT, "pixel_check.csv"), index=False)
near["rp_flux"] = 10 ** (-.4 * (near.phot_rp_mean_mag - star.phot_g_mean_mag)); tf = near.rp_flux.iloc[np.argmin(near.sep_arcsec)]
for rr in (21, 32, 42, 63): m = (near.sep_arcsec > 1) & (near.sep_arcsec < rr); print("neighbours within %d arcsec: %d, together %.3f of the star's RP light, brightest %.3f" % (rr, m.sum(), near.rp_flux[m].sum() / tf, near.rp_flux[m].max() / tf))
nx = []
for k, T0 in (("deep", Td), ("shallow", Ts)):
    for n in range(0, 100):
        c = T0 + n * P; e_ = np.sqrt((sd[0] if k == "deep" else sd[1]) ** 2 + (n * sd[2]) ** 2)
        if 2457000 + c > 2461397.4 and 2457000 + c < 2461560: nx.append(dict(kind=k, mid_btjd=c, mid_utc=Time(2457000 + c, format="jd", scale="tdb").utc.iso[:16], err_min=e_ * 1440))
NX = pd.DataFrame(nx).sort_values("mid_btjd"); print(NX.to_string()); NX.round(4).to_csv(os.path.join(OUT, "next_eclipses.csv"), index=False)
pts = {}
for r in S.itertuples():
    t, y = stamp[r.sector]["t"], stamp[r.sector]["y"]; m = abs(t - r.t0_btjd) < .29; b = (abs(t - r.t0_btjd) > .13) & (abs(t - r.t0_btjd) < .6); cc = np.polyfit(t[b] - r.t0_btjd, y[b], 1)
    z = pd.DataFrame(dict(h=(t[m] - r.t0_btjd) * 24, y=y[m] / np.polyval(cc, t[m] - r.t0_btjd))); z = z.groupby((z.h * 2).round() / 2).agg(h=("h", "mean"), y=("y", "mean")); pts[f"{r.kind} S{r.sector}"] = [[round(a, 2), round(b_, 4)] for a, b_ in z.values.tolist()]
json.dump(pts, open(os.path.join(OUT, "plot_points.json"), "w")); print({k: len(v) for k, v in pts.items()})
