"""Remeasure the calcium glow of three white dwarfs in their public SDSS-V DR20 spectra.

    python3 recheck_rings.py [folder for downloads]

Keep recheck_j0005.py (the fourth star) in the same folder: it holds the download and reading functions. Needs numpy, scipy,
astropy and requests. Writes ring-strengths.csv, ring-exposures.csv, ring-profiles.csv and ring-control-positions.csv.
Equivalent widths are in Angstrom; positive means light added (emission). Dates are given as modified Julian dates (MJD).
"""
import csv, os, sys
import numpy as np
from scipy.optimize import least_squares
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from recheck_j0005 import C, TRIPLET, arrays, fetch, mean

STARS = {   # star: (first guess of the two peak speeds and the width, spectra)
    "WDJ003934.14-035647.20": ((-135, 65, 2.2), [(104661, 59905, "spec-104661-59905-27021597933165321.fits"),
        (104661, 60225, "spec-104661-60225-63050395066622186.fits"), (104661, 60285, "spec-104661-60285-63050395066622186.fits"),
        (104661, 60530, "spec-104661-60530-63050395066622186.fits")]),
    "WDJ195913.04+220852.31": ((-260, 380, 4.2), [(102402, 60532, "spec-102402-60532-63050394885826092.fits"),
        (102402, 60533, "spec-102402-60533-63050394885826092.fits")]),
    "WDJ174234.09+005824.24": ((-240, 296, 3.4), [(15343, 59326, "spec-015343-59326-5176978375.fits")])}
LINES = {"Ca II triplet": (TRIPLET, (8380, 8800)), "Ca II 8500": (TRIPLET[:1], (8380, 8800)), "Ca II 8544": (TRIPLET[1:2], (8380, 8800)),
         "Ca II 8664": (TRIPLET[2:], (8380, 8800)), "H alpha": ([6564.6], (6440, 6655)), "Fe II 5317": ([5318.1], (5260, 5400)),
         "Fe II 5169": ([5170.47], (5100, 5250)), "O I 7774": ([7775.97], (7690, 7860)), "O I 8446": ([8448.68], (8380, 8490))}


def two_peaks(spec, shape, lines=TRIPLET, window=(8380, 8800), offset=0.0, sky_term=True):
    """Two Gaussians per line (blue and red peak), a quartic continuum, and the sky spectrum as leftovers."""
    v1, v2, sigma = shape; wave, flux, ivar, sky = spec
    use = (wave > window[0]) & (wave < window[1]) & (ivar > 0)
    w = wave[use]; level = np.median(flux[use]); y = flux[use] / level; s = np.sqrt(ivar[use]) * level; x = (w - np.mean(window)) / 200
    columns = [sum(np.exp(-0.5 * ((w - (l * (1 + v / C) + offset)) / sigma) ** 2) for l in lines) for v in (v1, v2)]
    if sky_term:
        q = sky[use] / np.median(sky[use]); columns += [q, np.gradient(q)]
    design = np.column_stack(columns + [np.vander(x, 5)])
    a = np.linalg.lstsq(design * s[:, None], y * s, rcond=None)[0]; left = (y - design @ a) * s
    scatter = max(1.0, 1.4826 * np.median(np.abs(left)))
    cov = np.linalg.inv((design * s[:, None]).T @ (design * s[:, None])) * scatter ** 2; area = sigma * np.sqrt(2 * np.pi) * len(lines)
    return [area * a[0], area * np.sqrt(cov[0, 0]), area * a[1], area * np.sqrt(cov[1, 1]), area * (a[0] + a[1]),
            area * np.sqrt(cov[0, 0] + cov[1, 1] + 2 * cov[0, 1]), left]


def fit_shape(spectra, start):
    best = least_squares(lambda p: np.concatenate([two_peaks(s, p)[-1] for s in spectra]), start, x_scale=[50, 50, 1], diff_step=1e-2)
    return best.x, np.sqrt(np.diag(np.linalg.inv(best.jac.T @ best.jac)))


def centre(spec, shape):
    """Speed of the middle of the pattern when it may slide but not change shape."""
    half = (shape[1] - shape[0]) / 2; grid = np.arange(-250, 251, 10); chi = []
    for v in grid:
        r = two_peaks(spec, (v - half, v + half, shape[2]), sky_term=False); chi.append(np.sum(r[-1] ** 2) if r[4] > 0 else np.inf)
    chi = np.array(chi); near = grid[chi < chi.min() + 1]
    return int(grid[chi.argmin()]), max(5.0, (near.max() - near.min()) / 2)


def profile(spectra, edges):
    top = np.zeros(len(edges) - 1); weight = top.copy()
    for wave, flux, ivar, sky in spectra:
        for l in TRIPLET:
            v = (wave / l - 1) * C; use = (np.abs(v) < 1300) & (ivar > 0); clear = np.ones(len(wave), bool); others = np.ones(use.sum(), bool)
            for m in TRIPLET:                                   # keep every calcium line out of the level beside it
                clear &= np.abs((wave / m - 1) * C - 60) > 650
                if m != l: others &= np.abs((wave[use] / m - 1) * C - 60) > 600
            side = (np.abs(v) < 2600) & (ivar > 0) & clear
            level = np.polyval(np.polyfit(v[side], flux[side], 1, w=np.sqrt(ivar[side])), v[use])
            k = np.digitize(v[use], edges) - 1; good = (k >= 0) & (k < len(top)) & others
            np.add.at(top, k[good], (flux[use] * ivar[use] * level)[good]); np.add.at(weight, k[good], (ivar[use] * level ** 2)[good])
    return top / np.maximum(weight, 1e-30), 1 / np.sqrt(np.maximum(weight, 1e-30)), weight > 0


def main():
    folder = sys.argv[1] if len(sys.argv) > 1 else "."
    names = ["strengths", "exposures", "profiles", "control-positions"]; files = [open(f"ring-{n}.csv", "w", newline="") for n in names]
    strengths, exposures, profiles, controls = [csv.writer(f) for f in files]
    strengths.writerow(["star", "mjd", "line", "blue_peak_A", "blue_error_A", "red_peak_A", "red_error_A", "total_A", "total_error_A"])
    exposures.writerow(["star", "mjd", "exposure", "total_A", "total_error_A", "centre_km_s", "centre_error_km_s"])
    profiles.writerow(["star", "speed_km_s", "relative_flux", "error"]); controls.writerow(["star", "offset_A", "total_A", "error_A", "sigma"])
    for star, (start, visits) in STARS.items():
        opened = [(m, fetch(f, m, n, folder)) for f, m, n in visits]; data = [(m, arrays(h[1].data)) for m, h in opened]
        shape, error = fit_shape([s for _, s in data], start)
        print("%s: peaks at %.0f +- %.0f and %.0f +- %.0f km/s, width %.2f A" % (star, shape[0], error[0], shape[1], error[1], shape[2]))
        for name, (lines, window) in LINES.items():
            got = [two_peaks(s, shape, lines, window, sky_term=window[0] > 7000)[:6] for _, s in data]
            for (m, _), r in zip(data, got): strengths.writerow([star, m, name] + [round(float(q), 2) for q in r])
            e = mean([r[4:6] for r in got]); strengths.writerow([star, "all", name, "", "", "", "", round(e[0], 2), round(e[1], 2)])
            print("   %-14s %6.2f +- %.2f A" % (name, *e), [("%d: %.1f +- %.1f" % (m, r[4], r[5])) for (m, _), r in zip(data, got)])
        for m, h in opened:
            for hdu in h[5:]:
                s = arrays(hdu.data); r = two_peaks(s, shape, sky_term=False); v = centre(s, shape)
                exposures.writerow([star, m, hdu.name[-2:], round(r[4], 2), round(r[5], 2), v[0], round(float(v[1]), 1)])
        edges = np.arange(-1200, 1201, 60); y, e, ok = profile([s for _, s in data], edges)
        for a, q, r, g in zip(edges[:-1] + 30, y, e, ok):
            if g: profiles.writerow([star, int(a), round(q, 4), round(r, 4)])
        for offset in range(-140, 141, 4):                      # the same pattern moved to wrong places
            if 0 < abs(offset) <= 18: continue
            e = mean([two_peaks(s, shape, offset=float(offset))[4:6] for _, s in data]); controls.writerow([star, offset, round(e[0], 2), round(e[1], 2), round(e[0] / e[1], 1)])
    for f in files: f.close()


if __name__ == "__main__":
    main()
