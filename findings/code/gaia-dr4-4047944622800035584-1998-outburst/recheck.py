"""Recheck of the 1998 outburst of Gaia DR4 4047944622800035584. Needs only numpy and the internet.
Asks VizieR for the 2MASS, Gaia DR3 and VVV rows, winds the star back to 1998 and prints the brightness change."""
import urllib.request
import numpy as np
RA, DEC = 276.519391, -30.126614          # 2MASS J18260465-3007358, 1 August 1998
SITES = ["https://vizier.cds.unistra.fr", "https://vizier.cfa.harvard.edu"]

def rows(cat, cols, radius):
    q = f"/viz-bin/asu-tsv?-source={cat}&-c={RA:.6f}{DEC:+.6f}&-c.rs={radius}&-out.max=50&-out=" + "&-out=".join(cols)
    for site in SITES:
        try:
            text = urllib.request.urlopen(site + q, timeout=40).read().decode("utf8", "replace")
        except Exception as e:
            print("  no answer from", site, type(e).__name__); continue
        t = [l.split("\t") for l in text.splitlines() if l.strip() and not l.startswith("#")]
        if len(t) > 3:
            return [dict(zip(t[0], (x.strip() for x in r))) for r in t[3:]]
    return []

def off(ra, dec):
    return np.array([(float(ra) - RA)*np.cos(np.radians(DEC)), float(dec) - DEC])*3600

for r in rows("II/246/out", ["2MASS", "Jmag", "e_Jmag", "Hmag", "Kmag", "Qflg", "Cflg", "Date"], 2):
    print("2MASS:", r); j98 = float(r["Jmag"])
print("Gaia DR3 stars within 3 arcsec, distance from the 1998 light now and wound back to 1998.58:")
for r in rows("I/355/gaiadr3", ["RA_ICRS", "DE_ICRS", "Source", "pmRA", "pmDE", "Gmag", "Plx"], 3):
    now = off(r["RA_ICRS"], r["DE_ICRS"])
    pm = np.array([float(r["pmRA"] or "nan"), float(r["pmDE"] or "nan")])/1000
    print("  ", r["Source"], "G", r["Gmag"], "now %.2f, then %.2f arcsec" % (np.hypot(*now), np.hypot(*(now - pm*(2016 - 1998.582)))))
g = np.array([-39.07, -46.76])/1000       # Gaia DR4 motion, arcsec a year; DR4 place is for 2017.5
print("Gaia DR4 place wound back: %.3f arcsec from the 1998 light" % np.hypot(*(off(276.51913596, -30.12684818) - g*(2017.5 - 1998.582))))
j10 = None
for r in rows("II/376/vvv4", ["RAJ2000", "DEJ2000", "J1ap3", "e_J1ap3", "H1ap3", "pGal"], 2):
    d = off(r["RAJ2000"], r["DEJ2000"]) - g*(2010.3 - 1998.582)
    print("VVV:", r, "%.2f arcsec from the star in 2010" % np.hypot(*d))
    if r.get("J1ap3") and np.hypot(*d) < 0.6: j10 = float(r["J1ap3"])
if j10:
    print("J: %.2f in 1998, %.2f in 2010: at least %.0f times brighter in 1998" % (j98, j10, 10**(0.4*(j10 - j98))))
    print("(a floor: the 2010 VVV entry is the blend of the star and the neighbour south-east of it)")
