"""Look for the object in the public DECaPS2 stacked pictures (i, z, Y) from CDS hips2fits.
Finds the highest smoothed peak within 5 arcsec of the VISTA place and counts how many peaks as high lie in the 60 arcsec picture.
Needs numpy, scipy, astropy, requests. Prints offsets in arcsec east and north of the VISTA place, to the nearest pixel (0.33 arcsec); the numbers in the entry come from a Gaussian fit around that pixel."""
import io, sys, numpy as np, requests
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter, maximum_filter
RA, DEC = 162.575633, -68.515228  # VISTA VHS DR5 J place, MJD 57145.17
for band in "izY":
    if len(sys.argv) > 1:  # folder with img_decaps_<band>.fits saved earlier
        h = fits.open(f"{sys.argv[1]}/img_decaps_{band}.fits")[0]
    else:
        r = requests.get("https://alasky.cds.unistra.fr/hips-image-services/hips2fits", params=dict(hips=f"CDS/P/DECaPS/DR2/{band}", ra=RA, dec=DEC, fov=60 / 3600, width=180, height=180, projection="TAN", format="fits"), timeout=120)
        h = fits.open(io.BytesIO(r.content))[0]
    d = np.array(h.data, float); w = WCS(h.header); pix = abs(h.header["CDELT1"]) * 3600
    d = d - np.nanmedian(d); s = gaussian_filter(d, 1.0 / pix / 2.355 * 1.0)  # smooth with about 1 arcsec FWHM
    sig = 1.4826 * np.nanmedian(abs(s - np.nanmedian(s))); sn = s / sig
    x0, y0 = [float(v) for v in w.all_world2pix(RA, DEC, 0)]
    yy, xx = np.mgrid[:d.shape[0], :d.shape[1]]; east, north = -(xx - x0) * pix, (yy - y0) * pix
    peaks = (sn == maximum_filter(sn, 5))
    near = peaks & (np.hypot(east, north) < 5) & (np.hypot(east - 2.2, north + 4.9) > 2.5)  # leave out the star 5 arcsec south-east
    j = np.argmax(np.where(near, sn, -9)); iy, ix = np.unravel_index(j, sn.shape)
    print(band, "peak %.1f sigma at %.2f east, %.2f north; peaks as high in the picture: %d" % (sn[iy, ix], east[iy, ix], north[iy, ix], (peaks & (sn >= sn[iy, ix])).sum()))
