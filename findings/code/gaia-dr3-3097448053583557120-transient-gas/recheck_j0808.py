#!/usr/bin/env python3
"""Recheck of the gas lines that came and went at Gaia DR3 3097448053583557120.

Downloads six public spectra (about 6 MB, plus one row of a DESI coadd read by
HTTP range), measures each line at a fixed speed of +28 km/s, and prints a table.
Needs numpy, astropy, fsspec, aiohttp, requests.   python recheck_j0808.py [out.csv]
"""
import csv
import io
import sys

import numpy as np
import requests
from astropy.io import fits

C = 299792.458
TARGETID = 39627949585992201
DESI = ("https://desidata.s3.amazonaws.com/dr1/spectro/redux/iron/healpix/main/bright/"
        "220/22008/coadd-main-bright-22008.fits")
SDSS = "https://dr17.sdss.org/sas/dr17/sdss/spectro/redux/26/spectra/lite/{p}/spec-{p}-{m}-{f}.fits"
SDSSV = "https://dr20.sdss.org/sas/dr20/spectro/boss/redux/v6_2_1/spectra/daily/full/104XXX/104367/{m}/spec-104367-{m}-{c}.fits"
EPOCHS = [("2004-03-16", "SDSS", SDSS.format(p=1756, m=53080, f="0131")),
          ("2005-03-13", "SDSS", SDSS.format(p=2076, m=53442, f="0075")),
          ("2022-01-22", "DESI", DESI),
          ("2023-01-23", "SDSS-V", SDSSV.format(m=59967, c=27021598102215357)),
          ("2023-02-19", "SDSS-V", SDSSV.format(m=59994, c=27021598102215357)),
          ("2023-11-23", "SDSS-V", SDSSV.format(m=60271, c=63050395109410338))]
# name: vacuum wavelength, window start, window end, degree of the continuum
LINES = {"CaII_K": (3934.777, 3908, 3957, 4), "FeII_4925": (4925.301, 4890, 4958, 3),
         "FeII_5020": (5019.836, 4990, 5060, 3), "FeII_5170": (5170.468, 5135, 5205, 3),
         "SiII_6349": (6348.85, 6310, 6365, 3), "OI_7776": (7776.3, 7740, 7815, 3)}
IRON = ["FeII_4925", "FeII_5020", "FeII_5170"]


def desi_spectrum():
    import fsspec
    with fsspec.open(DESI, "rb", block_size=1 << 20) as handle:
        with fits.open(handle, lazy_load_hdus=True) as hdus:
            row = int(np.flatnonzero(hdus["FIBERMAP"].data["TARGETID"] == TARGETID)[0])
            parts = []
            for arm in "BRZ":
                wave = np.array(hdus[arm + "_WAVELENGTH"].data, float)
                parts.append((wave, np.array(hdus[arm + "_FLUX"].section[row], float),
                              np.array(hdus[arm + "_IVAR"].section[row], float)))
    return parts


def sdss_spectrum(url):
    reply = requests.get(url, timeout=90)
    reply.raise_for_status()
    with fits.open(io.BytesIO(reply.content)) as hdus:
        table = hdus["COADD"].data
        names = {n.lower(): n for n in table.names}
        return [tuple(np.array(x, float) for x in
                      (10 ** table[names["loglam"]].astype(float), table[names["flux"]], table[names["ivar"]]))]


def width(parts, line, sigma, speed=28.0):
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


def main():
    rows = []
    for date, survey, url in EPOCHS:
        parts = desi_spectrum() if survey == "DESI" else sdss_spectrum(url)
        got = {n: width(parts, n, 1.16 if survey == "DESI" else 1.3) for n in LINES}
        weight = np.array([1 / got[n][1] ** 2 for n in IRON])
        iron = np.sum(weight * [got[n][0] for n in IRON]) / weight.sum()
        row = {"date": date, "survey": survey, "iron_mean_mA": round(1e3 * iron),
               "iron_err_mA": round(1e3 * weight.sum() ** -0.5)}
        for n, (value, err) in got.items():
            row[n + "_mA"] = "" if np.isnan(value) else round(1e3 * value)
            row[n + "_err_mA"] = "" if np.isnan(err) else round(1e3 * err)
        rows.append(row)
        print(row, flush=True)
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w", newline="") as out:
            writer = csv.DictWriter(out, rows[0])
            writer.writeheader()
            writer.writerows(rows)


if __name__ == "__main__":
    main()
