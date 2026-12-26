"""Red-light (r band) brightness of WISE J180442.80-181820.8 in public Dark Energy Camera
pictures of 6 May 2013 and 28-29 June 2014, with two neighbours as controls.

Pictures: NOIRLab Community Pipeline images, fetched chip by chip from the Data Lab cut-out
service (no login). Calibration: Pan-STARRS DR1 r magnitudes of stars within 50 arcsec (VizieR
II/349). Brightness: matched filter with a Gaussian of the picture's own seeing.
Writes decam_red_light_2013_2014.csv next to this file. Needs numpy, pandas, scipy, astropy, requests.
"""
import io, os, sys, warnings
import numpy as np, pandas as pd, requests
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter
warnings.filterwarnings("ignore")

RA, DE = 271.178317, -18.305774
# exposure, chip (CCDNUM) that holds the star. Four more exposures of the same nights
# (c4d_130506_065609, c4d_130506_070121, c4d_140628_060504, c4d_140629_033633, c4d_140629_053136)
# put the star in a gap between chips.
EXPOSURES = [("c4d_130506_065755_ooi_r_v1", 22), ("c4d_130506_065938_ooi_r_v1", 22),
             ("c4d_140628_060617_ooi_r_v1", 21), ("c4d_140629_033747_ooi_r_v1", 21),
             ("c4d_140629_053253_ooi_r_v1", 21)]
NEIGHBOURS = {"nb1": (271.1791, -18.3066), "nb2": (271.1771, -18.3051)}  # Pan-STARRS r 21.64 and 21.97
OUT = os.path.dirname(os.path.abspath(__file__))


def chip(name, ccd):
    for _ in range(4):
        try:
            r = requests.get("https://datalab.noirlab.edu/svc/cutout", timeout=60,
                             params=dict(col="", siaRef=name + ".fits.fz", extn=ccd, POS=f"{RA},{DE}", SIZE=0.03))
            if r.status_code == 200 and r.content[:6] == b"SIMPLE":
                return fits.open(io.BytesIO(r.content))[0]
        except requests.RequestException:
            pass
    sys.exit("could not fetch " + name)


def main():
    t = requests.get("https://vizier.cfa.harvard.edu/viz-bin/asu-tsv", timeout=60,
                     params={"-source": "II/349/ps1", "-c": f"{RA} {DE}", "-c.rs": "50",
                             "-out": "RAJ2000,DEJ2000,rmag,e_rmag,Nd", "-out.max": "2000"}).text
    ps = pd.read_csv(io.StringIO(t), sep="\t", comment="#")
    ps = ps[pd.to_numeric(ps.RAJ2000, errors="coerce").notna()].apply(pd.to_numeric, errors="coerce")
    cal = ps[(ps.rmag > 16.5) & (ps.rmag < 20.5) & (ps.e_rmag < 0.05) & (ps.Nd > 8)]
    rows = []
    for name, ccd in EXPOSURES:
        im = chip(name, ccd)
        dq = chip(name.replace("_ooi_", "_ood_"), ccd)
        w = WCS(im.header)
        x0, y0 = [int(round(float(v))) for v in w.all_world2pix(RA, DE, 0)]
        sl = (slice(y0 - 200, y0 + 200), slice(max(x0 - 200, 0), min(x0 + 200, im.data.shape[1])))
        d = im.data[sl].astype(float)
        bad = dq.data[sl] > 0
        d -= np.nanmedian(d)
        sig = im.header["FWHM"] / 2.355
        g = gaussian_filter(d, sig) * (4 * np.pi * sig ** 2)   # flux of a point source centred on each pixel

        def at(ra, de, peak=False):
            x, y = w.all_world2pix(ra, de, 0)
            x, y = int(round(float(x))) - sl[1].start, int(round(float(y))) - sl[0].start
            if not (8 < x < g.shape[1] - 8 and 8 < y < g.shape[0] - 8) or bad[y - 2:y + 3, x - 2:x + 3].any():
                return np.nan
            return g[y - 1:y + 2, x - 1:x + 2].max() if peak else g[y, x]

        fc = np.array([at(a, b, True) for a, b in zip(cal.RAJ2000, cal.DEJ2000)])
        ok = np.isfinite(fc) & (fc > 0)
        zp = np.median(cal.rmag.values[ok] + 2.5 * np.log10(fc[ok]))
        pix = 1.4826 * np.median(abs(d[~bad] - np.median(d[~bad])))
        noise = pix * np.sqrt(4 * np.pi * sig ** 2)
        mjd = im.header["MJD-OBS"]
        row = dict(exposure=name, mjd=round(mjd, 4), year=round(2000 + (mjd - 51544.5) / 365.25, 3),
                   exptime_s=im.header["EXPTIME"], seeing_arcsec=round(im.header["FWHM"] * 0.263, 2),
                   zero_point=round(zp, 3), n_calibrators=int(ok.sum()))
        for key, (a, b) in dict(star=(RA, DE), **NEIGHBOURS).items():
            f = at(a, b)
            row[key + "_flux"] = round(f, 1)
            row[key + "_mag"] = round(zp - 2.5 * np.log10(f), 2) if f > 0 else np.nan
        row["noise_sky"] = round(noise, 1)
        row["limit3_mag"] = round(zp - 2.5 * np.log10(3 * noise), 2)
        rows.append(row)
    T = pd.DataFrame(rows)
    T.to_csv(os.path.join(OUT, "decam_red_light_2013_2014.csv"), index=False)
    print(T.drop(columns="exposure").to_string())
    a = T[T.year < 2014]
    f = a.star_flux * 10 ** (-0.4 * (a.zero_point - 30)); e = a.noise_sky * 10 ** (-0.4 * (a.zero_point - 30))
    fm = (f / e ** 2).sum() / (1 / e ** 2).sum(); em = (1 / e ** 2).sum() ** -0.5
    print("6 May 2013, two pictures together: r = %.2f (%.2f to %.2f from sky noise alone)" %
          (30 - 2.5 * np.log10(fm), 30 - 2.5 * np.log10(fm + em), 30 - 2.5 * np.log10(fm - em)))
    print("normal r (Pan-STARRS mean): 21.25 +- 0.18")


if __name__ == "__main__":
    main()
