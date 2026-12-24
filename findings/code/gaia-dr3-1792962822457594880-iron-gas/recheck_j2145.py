#!/usr/bin/env python3
"""Recheck of the lasting iron gas lines at Gaia DR3 1792962822457594880.

Downloads one DESI DR1 coadd row (by HTTP range) and two SDSS-V DR20 spectra,
measures each line at a fixed speed of +20 km/s, and prints a table.
Needs numpy, astropy, fsspec, aiohttp, requests.   python recheck_j2145.py [out.csv]
"""
import csv
import io
import sys
import time

import numpy as np
import requests
from astropy.io import fits

C = 299792.458
SPEED = 20.0
TARGETID = 39628297901968932
DESI = ("https://desidata.s3.amazonaws.com/dr1/spectro/redux/iron/healpix/main/bright/"
        "127/12739/coadd-main-bright-12739.fits")
SDSSV = ("https://data.sdss.org/sas/dr20/spectro/boss/redux/v6_2_1/spectra/daily/full/"
         "102XXX/102475/{m}/spec-102475-{m}-63050394863126904.fits")
# name, survey, address, line sigma in angstrom (instrument plus a narrow line)
EPOCHS = [("2021-07-07", "DESI", DESI, 1.16), ("2024-09-25", "SDSS-V", SDSSV.format(m=60578), 1.3),
          ("2024-09-26", "SDSS-V", SDSSV.format(m=60579), 1.3)]
# vacuum wavelength, window start, window end, degree of the continuum
LINES = {"FeII_4925": (4925.301, 4890, 4958, 3), "FeII_5020": (5019.836, 4990, 5060, 3),
         "FeII_5170": (5170.468, 5135, 5205, 3), "FeII_4234": (4234.36, 4200, 4275, 4),
         "FeII_4585": (4585.12, 4566, 4620, 3), "FeII_5318": (5318.09, 5295, 5345, 3),
         "CaII_K": (3934.777, 3908, 3957, 4), "CaII_8544": (8544.4, 8510, 8580, 3),
         "NaI_5891": (5891.58, 5860, 5925, 3), "MgII_4482": (4482.383, 4435, 4525, 3),
         "SiII_6349": (6348.85, 6310, 6365, 3), "MgI_5185": (5185.05, 5150, 5225, 3)}
IRON = ["FeII_4925", "FeII_5020", "FeII_5170"]


def desi_spectrum(url):
    import fsspec
    with fsspec.open(url, "rb", block_size=1 << 20) as handle:
        with fits.open(handle, lazy_load_hdus=True) as hdus:
            row = int(np.flatnonzero(hdus["FIBERMAP"].data["TARGETID"] == TARGETID)[0])
            return [(np.array(hdus[a + "_WAVELENGTH"].data, float),
                     np.array(hdus[a + "_FLUX"].section[row], float),
                     np.array(hdus[a + "_IVAR"].section[row], float)) for a in "BRZ"]


def sdss_spectrum(url):
    for attempt in range(20):  # the server often drops connections
        try:
            host = ("data", "dr20")[attempt % 2]  # two copies of the same files
            reply = requests.get(url.replace("//data.", f"//{host}."), timeout=90)
            reply.raise_for_status()
            break
        except requests.RequestException:
            if attempt == 19:
                raise
            time.sleep(3)
    with fits.open(io.BytesIO(reply.content)) as hdus:
        table = hdus["COADD"].data
        names = {n.lower(): n for n in table.names}
        return [(10 ** table[names["loglam"]].astype(float), table[names["flux"]].astype(float),
                 table[names["ivar"]].astype(float))]


def width(parts, line, sigma, speed=SPEED):
    """Equivalent width and error (angstrom): Gaussian dip times a smooth continuum."""
    rest, lo, hi, degree = LINES[line]
    for wave, flux, ivar in parts:
        inside = (wave >= lo) & (wave <= hi)
        use = inside & (ivar > 0) & np.isfinite(flux)
        if inside.sum() < 15 or use.sum() < 0.75 * inside.sum():
            continue
        w, f, s = wave[use], flux[use], np.sqrt(ivar[use])
        x = (w - (lo + hi) / 2) / ((hi - lo) / 2)
        poly = np.vander(x, degree + 1)
        centre = rest * (1 + speed / C)
        away = np.abs(w - centre) > 3.2 * sigma
        cont = poly @ np.linalg.lstsq(poly[away] * s[away, None], f[away] * s[away], rcond=None)[0]
        dip = np.exp(-0.5 * ((w - centre) / sigma) ** 2) * cont
        model = np.column_stack([poly, -dip]) * s[:, None]
        good = np.ones(len(w), bool)
        for _ in range(2):
            fit = np.linalg.lstsq(model[good], (f * s)[good], rcond=None)[0]
            resid = f * s - model @ fit
            scale = max(1.0, 1.4826 * np.median(np.abs(resid)))
            good = (np.abs(resid) <= 5 * scale) | ~away
        chi2 = np.sum(resid[good] ** 2) / (good.sum() - degree - 2)
        err = np.sqrt(np.linalg.inv(model[good].T @ model[good])[-1, -1] * max(1.0, chi2))
        area = np.sqrt(2 * np.pi) * sigma
        if err * area > 2:  # the line falls in masked pixels
            return np.nan, np.nan
        return fit[-1] * area, err * area
    return np.nan, np.nan


def mean(pairs):
    a = np.array([p for p in pairs if np.isfinite(p[0])])
    w = 1 / a[:, 1] ** 2
    return np.sum(w * a[:, 0]) / w.sum(), w.sum() ** -0.5


def main():
    rows, all_epochs = [], {n: [] for n in LINES}
    for date, survey, url, sigma in EPOCHS:
        parts = desi_spectrum(url) if survey == "DESI" else sdss_spectrum(url)
        got = {n: width(parts, n, sigma) for n in LINES}
        for n in LINES:
            all_epochs[n].append(got[n])
        rows.append((date, survey, got))
    rows.append(("all three", "mean", {n: mean(v) for n, v in all_epochs.items()}))
    table = []
    for date, survey, got in rows:
        iron = mean([got[n] for n in IRON])
        row = {"date": date, "survey": survey, "iron_mean_mA": round(1e3 * iron[0]), "iron_err_mA": round(1e3 * iron[1])}
        for n, (value, err) in got.items():
            row[n + "_mA"] = "" if np.isnan(value) else round(1e3 * value)
            row[n + "_err_mA"] = "" if np.isnan(err) else round(1e3 * err)
        table.append(row)
        print(row, flush=True)
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w", newline="") as out:
            writer = csv.DictWriter(out, table[0])
            writer.writeheader()
            writer.writerows(table)


if __name__ == "__main__":
    main()
