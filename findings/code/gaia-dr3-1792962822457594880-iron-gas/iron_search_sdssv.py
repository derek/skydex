"""Iron-line search used on the SDSS-V DR20 white dwarf spectra.

Input: .npy arrays holding [log10 wavelength, flux, inverse variance].
python iron_search_sdssv.py spec1.npy spec2.npy ...
"""
import sys

import numpy as np

C = 299792.458
LINES = [4925.301, 5019.836, 5170.468]
WINDOWS = [(4890, 4958), (4985, 5055), (5135, 5205)]
V = np.arange(-1500, 1501, 20.0)


def scan(a, line_sigma_kms=60.0):
    w, f, iv = 10 ** a[0].astype(float), a[1].astype(float), a[2].astype(float)
    score = []
    for rest, (lo, hi) in zip(LINES, WINDOWS):
        m = (w >= lo) & (w <= hi) & (iv > 0)
        if m.sum() < 45:
            return None
        x = (w[m] - (lo + hi) / 2) / ((hi - lo) / 2)
        poly, q, ff, keep = np.vander(x, 4), np.sqrt(iv[m]), f[m], np.ones(m.sum(), bool)
        for _ in range(4):
            co = np.linalg.lstsq(poly[keep] * q[keep, None], ff[keep] * q[keep], rcond=None)[0]
            r = (ff - poly @ co) * q
            s = max(1, 1.48 * np.median(abs(r)))
            keep = abs(r) < 2.5 * s
        cont, cen = poly @ co, rest * (1 + V / C)
        if np.median(cont) <= 0:
            return None
        sg = np.hypot(1.2, rest * line_sigma_kms / C)
        g = np.exp(-0.5 * ((w[m][:, None] - cen) / sg) ** 2) * cont[:, None]
        base, _ = np.linalg.qr(poly * q[:, None])
        y, t = ff * q, g * q[:, None]
        y, t = y - base @ (base.T @ y), t - base @ (base.T @ t)
        ok = (cen > lo + 3) & (cen < hi - 3)
        score.append(np.where(ok, -(t.T @ y) / np.sqrt((t * t).sum(0)) / s, np.nan))
    score = np.array(score)
    total = score.sum(0) / np.sqrt(3)
    near, far = abs(V) <= 300, (abs(V) > 600) & (abs(V) <= 1200)
    j = np.nanargmax(np.where(near, total, -99))
    return {"iron_sigma": total[j], "speed": V[j], "weakest_line_sigma": score[:, j].min(),
            "false_place_sigma": np.nanmax(np.where(far, total, -99))}


if __name__ == "__main__":
    for name in sys.argv[1:]:
        print(name, scan(np.load(name)))
