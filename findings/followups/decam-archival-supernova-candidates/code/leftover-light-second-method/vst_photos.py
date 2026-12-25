"""DGB01-001 in two public VST ATLAS photos: g on 16 February 2015 (not used before) and r on 20 September 2014 (a check).
Run: python3 vst_photos.py [folder for downloads]     needs late_light.py beside it"""
import os, sys
from types import SimpleNamespace
import numpy as np, pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import late_light as L
FILES = {"g": "ADP.2019-04-26T08:20:41.532", "r": "ADP.2019-04-26T08:20:39.309"}; rows = []; decam_chip = L.chip
def vst(ex, kind):
    if not isinstance(ex, str): return decam_chip(ex, kind)
    H = fits.open(L.get("https://dataportal.eso.org/dataPortal/file/" + FILES[ex], f"vst_{ex}.fits"), memmap=False, lazy_load_hdus=True)
    for h in H:
        nx, ny = h.header.get("ZNAXIS1", h.header.get("NAXIS1")), h.header.get("ZNAXIS2", h.header.get("NAXIS2"))
        if not nx or not ny: continue
        x, y = WCS(h.header).all_world2pix(L.RA0, L.DE0, 0, quiet=True)
        if 0 <= x < nx and 0 <= y < ny:
            d = np.nan_to_num(h.data.astype("f4")); return SimpleNamespace(data=d if kind == "image" else (d == 0).astype(int), header=h.header)
L.chip = vst
for b, mjd in (("g", 57069.06099), ("r", 56920.39065)):
    PH = {x: L.photo(x, b) for x in L.REFS[b]}; PH[b] = L.photo(b, b); L.MJD[b] = mjd; r = L.test(b, b, PH); r.update(exposure="VST " + FILES[b], role="new" if b == "g" else "check"); rows.append(r)
pd.DataFrame(rows).to_csv("vst_photos.csv", index=False); print(pd.DataFrame(rows).T.to_string())
