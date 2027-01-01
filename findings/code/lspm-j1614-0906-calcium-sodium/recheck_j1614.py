#!/usr/bin/env python3
"""Recheck the metal lines of WDJ161424.60+090603.91 (LSPM J1614+0906) from public data.

Downloads the DESI DR1 spectrum (Warwick repository, Swan et al. 2026), two older spectra
(Limoges et al. 2015, from the Montreal White Dwarf Database) and the CALSPEC model of the
Sun-like star 18 Sco, then
  1. fits Ca K, Ca H, Ca I 4227, Mg b and Na D together with a free share of Sun-like light;
  2. repeats the DESI fit with the line list moved to wrong places;
  3. fits the fixed DESI line pattern to the 2011 and 2012 spectra, at the right and at wrong places.
Needs numpy and astropy. Run: python3 recheck_j1614.py
"""
import io
import tarfile
import urllib.request

import numpy as np
from astropy.io import fits

C = 299792.458
WARWICK = ("https://cygnus.astro.warwick.ac.uk/phsdaj/WhiteDwarfs/J1614/WDJ161424.60%2B090603.91/"
           "WDJ161424.60%2B090603.91_DESI_DR1_spectra.tar.gz")
MWDD = ("https://montrealwhitedwarfdatabase.org/WDs/LSPM%20J1614+0906/"
        "spect.LSPM%20J1614+0906.{}.txt")
SUN = "https://archive.stsci.edu/hlsps/reference-atlases/cdbs/current_calspec/18sco_mod_006.fits"
WINDOWS = {"Ca": (3800, 4060, 4), "CaI": (4100, 4460, 4), "Mgb": (5040, 5300, 3), "Na": (5770, 6010, 3)}
LINES = {"CaK": ("Ca", [3934.8]), "CaH": ("Ca", [3969.6]), "CaI": ("CaI", [4227.9]),
         "Mgb": ("Mgb", [5168.7, 5174.1, 5185.0]), "NaD": ("Na", [5891.58, 5897.56])}


def get(url):
    with urllib.request.urlopen(url, timeout=120) as r:
        return r.read()


def smooth(y, s):
    k = np.arange(-int(4 * s), int(4 * s) + 1)
    g = np.exp(-.5 * (k / s) ** 2)
    return np.convolve(np.pad(y, len(k) // 2, mode="edge"), g / g.sum(), "valid")


def air2vac(w):
    s = 1e4 / w
    return w * (1 + 8.34254e-5 + 2.406147e-2 / (130 - s ** 2) + 1.5998e-4 / (38.9 - s ** 2))


def joint(w, f, iv, gw, sun, shift=0.):
    """Fit smooth curves, five metal lines and a share of Sun-like light, all at once."""
    zone = np.full(len(w), -1)
    base = []
    for j, (a, b, o) in enumerate(WINDOWS.values()):
        m = (w > a) & (w < b) & (iv > 0)
        zone[m] = j
        u = (w - (a + b) / 2) / ((b - a) / 2)
        base += [np.where(m, u ** p, 0) for p in range(o + 1)]
    g = zone >= 0
    w, f, iv, zone, P = w[g], f[g], iv[g], zone[g], np.array(base).T[g]
    s = np.sqrt(iv)

    def fit(X):
        c = np.linalg.lstsq(X * s[:, None], f * s, rcond=None)[0]
        r = (f - X @ c) * s
        return c, (r * r).sum(), r

    r = fit(P)[2]
    s = s / np.maximum(1, [1.48 * np.median(abs(r[zone == j])) for j in range(4)])[zone]
    cont = P @ fit(P)[0]

    def line(k, sg, v):
        z = sum(np.exp(-.5 * ((w - (x + shift) * (1 + v / C)) / sg) ** 2) for x in LINES[k][1])
        return z * cont * (zone == list(WINDOWS).index(LINES[k][0]))

    def sunlight(v):
        return np.interp(w, gw * (1 + v / C), sun)

    chi_s, vs = min((fit(np.c_[P, sunlight(v)])[1], v) for v in (-60, -30, 0, 30, 60))
    best = None
    for sg in (2, 4, 8):
        for v in range(-150, 201, 50):
            X = np.c_[P, sunlight(vs), np.array([line(k, sg, v) for k in LINES]).T]
            c, x2, _ = fit(X)
            if best is None or x2 < best[0]:
                best = (x2, sg, v, c, X)
    x2, sg, v, c, X = best
    e = np.sqrt(np.diag(np.linalg.pinv((X * s[:, None]).T @ (X * s[:, None]))))
    n = P.shape[1]
    mid = np.median(f[(w > 5100) & (w < 5250)])
    k = sg * np.sqrt(2 * np.pi)
    ew = {q: (-c[n + 1 + i] * k * len(LINES[q][1]), e[n + 1 + i] * k * len(LINES[q][1])) for i, q in enumerate(LINES)}
    return chi_s - x2, sg, v, c[n] / mid, e[n] / mid, ew


# line pattern measured in DESI: wavelength, strength (A), speed (km/s)
PATTERN = [(3934.8, 2.0, -55), (3969.6, 1.7, -55), (4227.9, .7, 0), (5891.58, .5, 0), (5897.56, .5, 0)]


def pattern_strength(w, f, iv, shift, sig=2.6):
    num = den = 0.
    for (lo, hi), ls in (((3880, 4040), PATTERN[:2]), ((4150, 4300), PATTERN[2:3]), ((5820, 5970), PATTERN[3:])):
        m = (w > lo + min(shift, 0)) & (w < hi + max(shift, 0)) & (iv > 0)
        x, y, s = w[m], f[m], np.sqrt(iv[m])
        P = np.vander((x - x.mean()) / np.ptp(x) * 2, 4)
        ct = P @ np.linalg.lstsq(P * s[:, None], y * s, rcond=None)[0]
        s = s / max(1, 1.48 * np.median(abs((y - ct) * s)))
        t = -sum(a / (sig * 2.507) * np.exp(-.5 * ((x - l * (1 + v / C) - shift) / sig) ** 2) for l, a, v in ls) * ct
        Q = np.linalg.qr(P * s[:, None])[0]
        Y, T = y * s, t * s
        Y, T = Y - Q @ (Q.T @ Y), T - Q @ (Q.T @ T)
        num, den = num + T @ Y, den + T @ T
    return num / den, den ** -.5


def main():
    tf = tarfile.open(fileobj=io.BytesIO(get(WARWICK)))
    parts = [np.array(tf.extractfile(m).read().split(), float).reshape(-1, 5) for m in tf if "coadd-" in m.name]
    d = np.concatenate(sorted(parts, key=lambda x: x[0, 0]))
    w, f, iv = d[:, 0], d[:, 1], np.where(d[:, 4] == 0, d[:, 3], 0)
    h = fits.open(io.BytesIO(get(SUN)))[1].data
    gw = np.arange(3650, 7000, .2)
    sun = smooth(np.interp(gw, np.array(h["WAVELENGTH"], float), np.array(h["FLUX"], float)), 5)
    sun /= np.median(sun[(gw > 5500) & (gw < 5600)])

    gain, sg, v, share, eshare, ew = joint(w, f, iv, gw, sun)
    print(f"DESI: metal lines improve chi2 by {gain:.0f} after allowing Sun-like light "
          f"(its share {share:.2f} +- {eshare:.2f})")
    for k, (a, e) in ew.items():
        print(f"   {k}: {a:5.2f} +- {e:.2f} A  ({a / e:.1f} sigma)")
    print("   at wrong places:", *(f"{joint(w, f, iv, gw, sun, x)[0]:.0f}" for x in (-45, 60)))

    old = []
    for name in ("LimogesB", "LimogesC"):
        x = np.genfromtxt(io.BytesIO(get(MWDD.format(name))), delimiter=",", skip_header=2)
        ow, of = air2vac(x[:, 0]), x[:, 1]
        of = of / np.median(of[(ow > 5000) & (ow < 5500)])
        rough = abs(of - smooth(of, 6))[:len(of)]
        pad = np.pad(rough, 30, mode="reflect")
        err = 1.48 * np.array([np.median(pad[i:i + 61]) for i in range(len(of))])
        old.append((ow, of, 1 / np.maximum(err, 1e-4) ** 2))

    def stack(shift):
        z = [pattern_strength(*o, shift) for o in old]
        return sum(a / e ** 2 for a, e in z) / sum(1 / e ** 2 for a, e in z)

    wrong = np.array([stack(x) for x in range(-120, 121, 6) if abs(x) > 12 and abs(abs(x) - 35) > 10])
    print(f"2011 + 2012: pattern strength {stack(0):.2f} (1 = same as DESI); {len(wrong)} wrong places: "
          f"scatter {wrong.std():.2f}, largest {wrong.max():.2f}")


if __name__ == "__main__":
    main()
