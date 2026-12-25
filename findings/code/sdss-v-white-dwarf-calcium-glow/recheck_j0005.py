"""Remeasure the glowing calcium and oxygen lines of WDJ000545.13+580538.24 in six public SDSS-V DR20 spectra.

    python3 recheck_j0005.py [folder for downloads]

Needs numpy, astropy and requests. Writes line-strengths.csv, exposures.csv, line-profiles.csv and control-positions.csv
to the current folder. Equivalent widths are in Angstrom; positive means light added (emission).
"""
import csv, os, sys, time
import numpy as np, requests
from astropy.io import fits

VISITS = [  # field, MJD, file, date
    (15078, 59187, "spec-015078-59187-4293287268.fits", "2020-12-04"),
    (15078, 59188, "spec-015078-59188-4293287268.fits", "2020-12-05"),
    (15078, 59204, "spec-015078-59204-4293287268.fits", "2020-12-21"),
    (15076, 59207, "spec-015076-59207-4293287268.fits", "2020-12-24"),
    (100582, 60222, "spec-100582-60222-63050394783639809.fits", "2023-10-05"),
    (100582, 60251, "spec-100582-60251-63050394783639809.fits", "2023-11-03")]
HOSTS = ["dr20.sdss.org", "data.sdss.org"]
C = 299792.458
TRIPLET = [8500.35, 8544.44, 8664.52]      # Ca II, vacuum
SPEED, SIGMA = 155.0, 2.75                 # km/s and Angstrom, from a free fit to the four December 2020 visits together
WINDOW = {"Ca II triplet": (8440, 8740), "O I 7774": (7700, 7850), "O I 8446": (8400, 8490)}
LINES = {"Ca II triplet": TRIPLET, "O I 7774": [7775.97], "O I 8446": [8448.68]}


def fetch(field, mjd, name, folder):
    path = os.path.join(folder, name)
    if not os.path.exists(path):
        for attempt in range(8):
            host = HOSTS[attempt % 2]
            url = f"https://{host}/sas/dr20/spectro/boss/redux/v6_2_1/spectra/daily/full/{field//1000:03d}XXX/{field:06d}/{mjd}/{name}"
            try:
                reply = requests.get(url, timeout=120); reply.raise_for_status()
                open(path, "wb").write(reply.content); break
            except requests.RequestException:
                time.sleep(2 + attempt)
        else:
            raise SystemExit("could not download " + name)
    return fits.open(path)


def arrays(table):
    return (10 ** np.array(table["LOGLAM"], float), np.array(table["FLUX"], float), np.array(table["IVAR"], float), np.array(table["SKY"], float))


def strength(spec, lines, window, speed=SPEED, sigma=SIGMA, offset=0.0, sky_term=True):
    """Equal-strength Gaussians at one speed, a quartic continuum, and the sky spectrum (and its slope) as leftovers."""
    wave, flux, ivar, sky = spec
    use = (wave > window[0]) & (wave < window[1]) & (ivar > 0)
    w = wave[use]; level = np.median(flux[use]); y = flux[use] / level; s = np.sqrt(ivar[use]) * level
    x = (w - np.mean(window)) / 150
    glow = sum(np.exp(-0.5 * ((w - (l * (1 + speed / C) + offset)) / sigma) ** 2) for l in lines)
    columns = [glow]
    if sky_term:
        q = sky[use] / np.median(sky[use]); columns += [q, np.gradient(q)]
    design = np.column_stack(columns + [np.vander(x, 5)])
    fit = np.linalg.lstsq(design * s[:, None], y * s, rcond=None)[0]
    left = (y - design @ fit) * s
    scatter = max(1.0, 1.4826 * np.median(np.abs(left)))
    error = np.sqrt(np.linalg.inv((design * s[:, None]).T @ (design * s[:, None]))[0, 0]) * scatter
    area = sigma * np.sqrt(2 * np.pi) * len(lines)
    return fit[0] * area, error * area, float(np.sum(left ** 2))


def mean(pairs):
    a = np.array([p[:2] for p in pairs]); w = 1 / a[:, 1] ** 2
    return float((a[:, 0] * w).sum() / w.sum()), float(1 / np.sqrt(w.sum()))


def main():
    folder = sys.argv[1] if len(sys.argv) > 1 else "."
    data = [(f, m, day, fetch(f, m, n, folder)) for f, m, n, day in VISITS]
    spectra = [(f, m, day, arrays(h[1].data)) for f, m, day, h in data]
    early = [s for f, m, d, s in spectra if m < 60000]; late = [s for f, m, d, s in spectra if m > 60000]

    with open("line-strengths.csv", "w", newline="") as out:
        table = csv.writer(out); table.writerow(["date", "field", "mjd", "line", "equivalent_width_A", "error_A"])
        for name in LINES:
            for f, m, day, s in spectra:
                e = strength(s, LINES[name], WINDOW[name]); table.writerow([day, f, m, name, round(e[0], 2), round(e[1], 2)])
                print(f"{name:14s} {day}  {e[0]:5.2f} +- {e[1]:.2f} A")
            for label, group in (("December 2020 together", early), ("2023 together", late)):
                e = mean([strength(s, LINES[name], WINDOW[name]) for s in group]); table.writerow([label, "", "", name, round(e[0], 2), round(e[1], 2)])
                print(f"{name:14s} {label}  {e[0]:.2f} +- {e[1]:.2f} A")

    with open("exposures.csv", "w", newline="") as out:
        table = csv.writer(out); table.writerow(["date", "field", "mjd", "exposure", "equivalent_width_A", "error_A", "speed_km_s", "speed_error_km_s"])
        grid = np.arange(-100, 401, 5)
        for f, m, day, h in data:
            for hdu in h[5:]:
                s = arrays(hdu.data); e = strength(s, TRIPLET, WINDOW["Ca II triplet"], sky_term=False)
                tries = [strength(s, TRIPLET, WINDOW["Ca II triplet"], speed=v, sky_term=False) for v in grid]
                chi = np.array([t[2] if t[0] > 0 else np.inf for t in tries]); ok = grid[chi < chi.min() + 1]
                table.writerow([day, f, m, hdu.name[-2:], round(e[0], 2), round(e[1], 2), int(grid[chi.argmin()]), round((ok.max() - ok.min()) / 2 or 5, 1)])

    with open("control-positions.csv", "w", newline="") as out:   # the same three-line pattern moved to wrong places
        table = csv.writer(out); table.writerow(["offset_A", "equivalent_width_A", "error_A", "sigma"])
        for offset in np.arange(-140, 141, 5):
            if 0 < abs(offset) <= 10: continue
            e = mean([strength(s, TRIPLET, (8300, 8900), offset=float(offset)) for s in early]); table.writerow([int(offset), round(e[0], 2), round(e[1], 2), round(e[0] / e[1], 1)])

    with open("line-profiles.csv", "w", newline="") as out:   # mean profile of the three calcium lines and of O I 7774
        table = csv.writer(out); table.writerow(["when", "line", "speed_km_s", "relative_flux", "error"])
        edges = np.arange(-900, 1021, 60)
        for label, group in (("December 2020", early), ("October and November 2023", late)):
            for name, lines in (("Ca II triplet", TRIPLET), ("O I 7774", [7775.97])):
                top = np.zeros(len(edges) - 1); weight = top.copy()
                for wave, flux, ivar, sky in group:
                    for l in lines:
                        v = (wave / l - 1) * C; use = (np.abs(v) < 1100) & (ivar > 0); side = use & ((v < -250) | (v > 500))
                        slope = np.polyfit(v[side], flux[side], 1, w=np.sqrt(ivar[side])); level = np.polyval(slope, v[use])
                        k = np.digitize(v[use], edges) - 1; good = (k >= 0) & (k < len(top))
                        np.add.at(top, k[good], (flux[use] * ivar[use] * level)[good]); np.add.at(weight, k[good], (ivar[use] * level ** 2)[good])
                for a, t, q in zip(edges[:-1] + 30, top, weight):
                    if q > 0: table.writerow([label, name, int(a), round(t / q, 4), round(1 / np.sqrt(q), 4)])


if __name__ == "__main__":
    main()
