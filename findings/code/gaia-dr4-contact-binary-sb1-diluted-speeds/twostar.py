"""Two-star fit to Gaia DR4 RVS visit spectra of a contact pair on a known circular period.
Each visit = 1 + s1*T(v1,rot1) + s2*T(v2,rot2), with T a slow-spinning star's line pattern widened by rotation."""
import io, zipfile
import numpy as np, pandas as pd, astropy.units as u
from astropy.time import Time
from astropy.coordinates import SkyCoord, EarthLocation
C, DV = 299792.458, 4.0
grid = np.exp(np.arange(np.log(8475), np.log(8690), DV / C)); fq = 2 * np.pi * np.fft.rfftfreq(len(grid))


def norm(w, fl, e):
    x = (w - 8580) / 100; g = np.ones(len(w), bool)
    for _ in range(6):
        k = np.polyval(np.polyfit(x[g], fl[g], 2, w=1 / e[g]), x); r = (fl - k) / e; g = (r > -0.7) & (r < 4)
    return k


def load(zp, tr, ra, dec):
    """visit spectra on a log grid, and barycentric mid-times (JD) from the on-board times"""
    z = zipfile.ZipFile(zp); T = tr.set_index("transit_id"); out = []
    for n in z.namelist():
        tid = n.split("-")[-1][:-4]
        if tid not in T.index: continue
        ob = np.mean([float(q) for q in T.loc[tid, "ccd_obs_times"].strip("()").split(",") if q.strip() not in ("", "null", "NaN")]) / 21600e9
        jd = 2457023.5 - 0.0 + (ob - 1717.6256) * 0.25 + 0.5 - 0.5  # J2015.0 = JD 2457023.5 (TCB)
        d = pd.read_csv(io.BytesIO(z.read(n))).dropna(subset=["flux", "flux_error"])
        w, fl, e = d.wavelength.values * 10, d.flux.values, d.flux_error.values
        if len(w) < 300: continue
        k = norm(w, fl, e); F = np.interp(grid, w, fl / k); step = grid * DV / C / .25
        iv = step / np.interp(grid, w, e / k)**2; iv[(grid < w.min() + 1) | (grid > w.max() - 1)] = 0
        out.append((jd, F, iv, tid))
    out.sort(key=lambda q: q[0]); jd = np.array([o[0] for o in out])
    s = SkyCoord(ra * u.deg, dec * u.deg); loc = EarthLocation.from_geocentric(0, 0, 0, unit="m")
    t = Time(jd, format="jd", scale="tdb", location=loc); jd = jd + t.light_travel_time(s).to_value("day")
    return jd, np.array([o[1] for o in out]), np.array([o[2] for o in out])


def template(zp, rv):
    """line pattern (flux - 1) of a slow rotator, shifted to rest"""
    z = zipfile.ZipFile(zp); a = b = 0
    for n in z.namelist():
        d = pd.read_csv(io.BytesIO(z.read(n))).dropna(subset=["flux", "flux_error"])
        if len(d) < 300: continue
        w, fl, e = d.wavelength.values * 10, d.flux.values, d.flux_error.values; k = norm(w, fl, e); w = w / (1 + rv / C)
        iv = 1 / np.interp(grid, w, e / k)**2; a = a + np.interp(grid, w, fl / k) * iv; b = b + iv
    t = a / b - 1; t[(grid < 8479) | (grid > 8686)] = 0; return t


def rotft(v):
    """Fourier transform of a rotation profile, limb darkening 0.5"""
    n = max(int(np.ceil(v / DV * 4)), 8); x = (np.arange(-n, n + 1)) / n * .9999; e = .5
    g = 2 * (1 - e) * np.sqrt(1 - x**2) + .5 * np.pi * e * (1 - x**2); g /= g.sum(); return np.cos(np.outer(fq, x * v / DV)) @ g


class Fit:
    def __init__(s, jd, F, I, T, P):
        s.jd, s.F, s.I, s.P, s.TF = jd, F - 1, I, P, np.fft.rfft(T); s.use = (grid > 8482) & (grid < 8683)
        s.I = s.I * s.use; s.cache = {}

    def comp(s, v, rot):
        r = round(rot / 5) * 5
        if r not in s.cache: s.cache[r] = s.TF * rotft(max(r, 5))
        return np.fft.irfft(s.cache[r][None] * np.exp(-1j * np.outer(np.atleast_1d(v) / DV, fq)), len(grid), axis=1)

    def solve(s, t0, k1, k2, g, r1, r2, lmin=0.02, full=False):
        """star 1 (heavier) recedes after t0 = its superior conjunction behind... v1 = g + k1 sin(phi)"""
        ph = np.sin(2 * np.pi * (s.jd - t0) / s.P); A = s.comp(g + k1 * ph, r1)
        cols = [A] + ([s.comp(g - k2 * ph, r2)] if k2 is not None else [])
        n = len(cols); N = np.zeros((n + 1,) * 2); b = np.zeros(n + 1); cols.append(np.ones_like(A))
        for i in range(n + 1):
            b[i] = (cols[i] * s.F * s.I).sum()
            for j in range(n + 1): N[i, j] = (cols[i] * cols[j] * s.I).sum()
        x = np.linalg.solve(N, b)
        if n == 2 and x[1] < lmin * x[0]: x = np.r_[np.linalg.solve(N[np.ix_([0, 2], [0, 2])], b[[0, 2]]), 0][[0, 2, 1]]
        m = sum(c * q for c, q in zip(cols, x)); c2 = ((s.F - m)**2 * s.I).sum()
        return (c2, x, m) if full else c2
