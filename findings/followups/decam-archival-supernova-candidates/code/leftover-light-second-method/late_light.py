"""Is light left at DGB01-001 in December 2015 and February 2016? And is the 30 September 2014 g photo off near the chip edge?

Downloads whole DECam chips and one source catalogue of the Legacy Surveys DR10 (public), then:
1. puts every photo on one sky grid and scales it to the catalogue stars on the same chip;
2. subtracts a photo of a quiet year after blurring each photo with the star shape of the other (no fitted kernel);
3. fits a star shape at the light's position, at blank spots, and at the same distance from similar galaxies;
4. treats every quiet-year photo the same way;
5. compares faint sources near the chip edge on 30 September 2014 with four other photos.
Run: python3 late_light.py [folder for downloads]     needs numpy, scipy, pandas, astropy, requests; about 1.5 GB of memory
"""
import gzip, io, math, os, sys, warnings
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd, requests
from astropy.io import fits
from astropy.time import Time
from astropy.wcs import WCS
from scipy import ndimage as ndi
from scipy.signal import fftconvolve
warnings.filterwarnings("ignore")
DIR = sys.argv[1] if len(sys.argv) > 1 else "dgb01_001_photos"; os.makedirs(DIR, exist_ok=True)
RA0, DE0, PIX, NX, NY, HP = 60.090765, -17.409656, .262, 1150, 760, 20
COS = math.cos(math.radians(DE0)); SPOT = (.052, -.131); GALAXY = (-.25, 1.83)      # arcsec east, north
LATE = {"r": 502745, "i": 502744, "g": 502746, "z": 516760}
REFS = {"r": [699289, 703922, 799298], "i": [699288, 703532, 796798], "g": [699290, 710713, 799299], "z": [700692, 703921, 786287]}
QUIET = {"r": [355460, 599856], "i": [591572], "g": [599857], "z": [602664]}
EDGE = {"g": (363940, [361706, 502746, 699290, 710713]), "r": (363941, [361707, 502745, 699289, 703922]), "i": (363942, [502744, 699288, 703532])}
CCD = {502745:"N3",502744:"N3",502746:"N3",516760:"N3",699289:"S17",699288:"S17",699290:"S17",700692:"S17",703922:"N22",703532:"N22",710713:"N22",703921:"N22",
       799298:"N4",796798:"N4",799299:"N4",786287:"N4",355460:"N21",599856:"S31",591572:"S31",599857:"S31",602664:"S31",363940:"N25",363941:"N25",363942:"N25",361706:"S5",361707:"S5"}

def get(url, name):
    f = os.path.join(DIR, name)
    if not os.path.exists(f):
        r = requests.get(url, timeout=300); r.raise_for_status(); open(f, "wb").write(r.content)
    return f
def chip(ex, kind):
    b = open(get(f"https://www.legacysurvey.org/viewer/{kind}-data/ls-dr10/decam-{ex}-{CCD[ex]}", f"{ex}_{CCD[ex]}_{kind}.fits.gz"), "rb").read()
    return fits.open(io.BytesIO(gzip.decompress(b)))[1]
T = fits.open(get("https://portal.nersc.gov/cfs/cosmo/data/legacysurvey/dr10/south/tractor/060/tractor-0600m175.fits", "tractor-0600m175.fits"))[1].data
E, N = (T["ra"] - RA0) * 3600 * COS, (T["dec"] - DE0) * 3600
STAR = T["type"] == "PSF"; F = {b: np.asarray(T["flux_" + b], float) for b in "griz"}; SIZE = np.asarray(T["shape_r"])
GE, GN = np.meshgrid(np.arange(-NX, NX + 1) * PIX, np.arange(-NY, NY + 1) * PIX)

def lanczos(im, X, Y, a=3):
    x0, y0 = np.floor(X).astype(int), np.floor(Y).astype(int); k = np.arange(-a + 1, a + 1)
    L = lambda d: np.where(abs(d) < a, np.sinc(d) * np.sinc(d / a), 0)
    wx, wy = (np.array([L(f - i) for i in k]) for f in (X - x0, Y - y0)); wx /= wx.sum(0); wy /= wy.sum(0)
    p = np.pad(im, a + 2); H, W = p.shape; o = np.zeros(X.shape, "f4")
    for j, kj in enumerate(k):
        yy = np.clip(y0 + kj + a + 2, 0, H - 1)
        o += wy[j] * sum(wx[i] * p[yy, np.clip(x0 + ki + a + 2, 0, W - 1)] for i, ki in enumerate(k))
    return o
def aperture(im, x, y, r=13, h=24):
    xi, yi = int(round(x)), int(round(y)); s = im[yi-h:yi+h+1, xi-h:xi+h+1]; Y, X = np.mgrid[-h:h+1, -h:h+1]; R = np.hypot(X-(x-xi), Y-(y-yi))
    return s[R < r].sum() - np.median(s[(R > 17) & (R < 23)]) * (R < r).sum()
def shift(im, dx, dy): return ndi.shift(im, (dy, dx), order=3, mode="nearest")
YY, XX = np.mgrid[-HP:HP+1, -HP:HP+1]; RR = np.hypot(XX, YY) * PIX

def photo(ex, band):
    h = chip(ex, "image"); im = h.data.astype("f4"); bad = chip(ex, "dq").data != 0; w = WCS(h.header); H, W = im.shape; fl = F[band]
    ok = STAR & (fl > 25) & (fl < 900) & (np.hypot(E, N) < 900); x, y = w.all_world2pix(T["ra"][ok], T["dec"][ok], 0); f = fl[ok]
    m = (x > 30) & (y > 30) & (x < W-30) & (y < H-30); x, y, f = x[m], y[m], f[m]
    m = np.array([not bad[int(round(q))-8:int(round(q))+9, int(round(p))-8:int(round(p))+9].any() for p, q in zip(x, y)]); x, y, f = x[m], y[m], f[m]
    z = np.array([aperture(im, p, q) for p, q in zip(x, y)]) / f; g = z > 0; md = np.median(z[g])
    for lim in (.15, .08): g &= abs(z/md - 1) < lim; md = np.median(z[g])
    X, Y = w.all_world2pix(RA0 + GE/3600/COS, DE0 + GN/3600, 0); inside = (X > 3) & (Y > 3) & (X < W-4) & (Y < H-4)
    area = (PIX / (abs(np.linalg.det(w.pixel_scale_matrix))**.5 * 3600))**2; area = area if abs(area - 1) > .05 else 1      # cameras with other pixel sizes
    S = lanczos(im, X, Y) / md * area; B = (ndi.map_coordinates(bad.astype("f4"), [Y, X], order=1, cval=1) > .02) | ~inside
    S = np.where(B, 0, S - np.median(S[~B][::5])).astype("f4"); q = dict(ex=ex, band=band, S=S, bad=B, stars=int(g.sum())); q["P"] = star_shape(q)
    px, py = w.all_world2pix(RA0, DE0, 0); q["xy"] = float(px), float(py); return q
def star_shape(q, fmin=8):
    fl = F[q["band"]]; out, wt = [], []
    for i in np.where(STAR & (fl > fmin) & (fl < 900) & (abs(E) < NX*PIX-7) & (abs(N) < NY*PIX-7))[0]:
        d = np.hypot(E-E[i], N-N[i]); X, Y = E[i]/PIX+NX, N[i]/PIX+NY; xi, yi = int(round(X)), int(round(Y))
        if fl[(d < 6) & (d > .5)].sum() > .05*fl[i] or xi < 23 or yi < 23 or xi > 2*NX-23 or yi > 2*NY-23: continue
        c = np.s_[yi-HP-2:yi+HP+3, xi-HP-2:xi+HP+3]
        if q["bad"][c][2:-2, 2:-2][RR < 4].any(): continue
        s = shift(q["S"][c], xi-X, yi-Y)[2:-2, 2:-2]; s = s - np.median(s[RR > 4.6]); f = s[RR < 4].sum()
        if .8 < f/fl[i] < 1.25: out.append(s/f); wt.append(f)
    o, w = np.array(out), np.array(wt); med = np.median(o[w > np.median(w)], 0); r = np.sqrt(((o-med)[:, RR < 2.5]**2).mean(1)); k = r < 3*np.median(r)
    P = np.average(o[k], 0, np.minimum(w[k], 150)); P = np.where(RR > 5, 0, np.where(RR > 3.2, np.maximum(P, 0), P)); return P/P.sum()
def subtract(t, n):
    P = fftconvolve(t["P"], n["P"], mode="same"); bad = ndi.binary_dilation(t["bad"] | n["bad"], iterations=3)
    return np.where(bad, np.nan, fftconvolve(t["S"], n["P"], mode="same") - fftconvolve(n["S"], t["P"], mode="same")).astype("f4"), P
def fit(D, P, e, n, r=3.2, h=16):
    X, Y = e/PIX+NX, n/PIX+NY; xi, yi = int(round(X)), int(round(Y))
    if xi < h or yi < h or xi > 2*NX-h or yi > 2*NY-h: return np.nan
    s = D[yi-h:yi+h+1, xi-h:xi+h+1]; p = shift(P, X-xi, Y-yi)[HP-h:HP+h+1, HP-h:HP+h+1]; yy, xx = np.mgrid[-h:h+1, -h:h+1]; m = np.hypot(xx-(X-xi), yy-(Y-yi))*PIX < r
    return np.nan if not np.isfinite(s[m]).all() else np.linalg.lstsq(np.c_[p[m], np.ones(m.sum())], s[m], rcond=None)[0][0]

rng = np.random.default_rng(4); BLANK = []
while len(BLANK) < 250:
    e, n = rng.uniform(-290, 290), rng.uniform(-190, 190)
    if np.hypot(E-e, N-n).min() > 4.5: BLANK.append((e, n))
R = F["r"]; GAL = np.where(~STAR & (R > 9) & (R < 70) & (SIZE > .35) & (abs(E) < NX*PIX-8) & (abs(N) < NY*PIX-8) & (np.hypot(E, N) > 8))[0]
GAL = [i for i in GAL if R[(np.hypot(E-E[i], N-N[i]) > .7) & (np.hypot(E-E[i], N-N[i]) < 4)].sum() < .6]
RAD = math.hypot(SPOT[0]-GALAXY[0], SPOT[1]-GALAXY[1]); ANG = np.radians(np.arange(0, 360, 45))
PLACES = [SPOT, GALAXY] + BLANK + [(E[i]+RAD*math.cos(a), N[i]+RAD*math.sin(a)) for i in GAL for a in ANG]
def test(ex, band, PH):
    V = np.array([[fit(*DP, *p) for p in PLACES] for DP in (subtract(PH[ex], PH[x]) for x in REFS[band] if x != ex)]); M = V.mean(0)
    b = M[2:2+len(BLANK)]; g = M[2+len(BLANK):]; b, g = b[np.isfinite(b)], g[np.isfinite(g)]; mjd = Time(MJD[ex], format="mjd")
    return dict(exposure=ex, band=band, date=mjd.iso[:10], role="late photo" if ex == LATE[band] else "quiet photo", reference_photos=len(V), flux_nmgy=round(M[0], 3), scatter_blank_sky=round(b.std(), 3),
                scatter_similar_galaxies=round(1.483*np.median(abs(g-np.median(g))), 3), control_positions=len(g), controls_as_bright=int((g >= M[0]).sum()), flux_at_galaxy_centre=round(M[1], 3))
MJD = {502745:57373.24751,502744:57373.24613,502746:57373.24888,516760:57431.08569,699289:58081.30062,699288:58081.29925,699290:58081.30199,700692:58085.2326,703922:58098.25744,703532:58097.19723,710713:58127.17442,703921:58098.25604,
       799298:58456.05205,796798:58449.25301,799299:58456.05345,786287:58413.33706,355460:56904.40746,599856:57727.27815,591572:57701.34319,599857:57727.27952,602664:57742.24364}
def main():
    jobs = sorted({(x, b) for b in "griz" for x in [LATE[b]] + REFS[b] + QUIET[b]} | {(x, b) for b, (y, o) in EDGE.items() for x in [y] + o})
    with ThreadPoolExecutor(4) as p: PH = {q["ex"]: q for q in p.map(lambda a: photo(*a), jobs)}
    todo = [(x, b) for b in "griz" for x in [LATE[b]] + QUIET[b] + REFS[b]]
    with ThreadPoolExecutor(4) as p: out = pd.DataFrame(list(p.map(lambda a: test(*a, PH), todo)))
    out.to_csv("leftover_light.csv", index=False); print(out.to_string(index=False)); rows = []
    for b, (ex, oth) in EDGE.items():
        fl = F[b]; q = PH[ex]; row = q["xy"][1] + E/PIX; col = q["xy"][0] - N/PIX
        for lo, hi in ((2500, 3400), (3400, 3800), (3800, 4060)):
            A = []
            for i in np.where((row > lo) & (row < hi) & (col > 30) & (col < 2015) & (fl > .25) & (fl < 700) & (np.hypot(E, N) > 6) & (SIZE < .8))[0]:
                one = lambda z: fit(np.where(z["bad"], np.nan, z["S"]), z["P"], E[i], N[i], r=2.4); a = one(q); o = np.array([one(PH[x]) for x in oth]); o = o[np.isfinite(o)]
                if np.isfinite(a) and len(o) > 1: A.append((a, o.mean(), math.sqrt(.055**2*(1+1/len(o)) + (.012*o.mean())**2)))
            A = np.array(A)
            for _ in range(3): k = (A[:, 0]*A[:, 1]/A[:, 2]**2).sum()/(A[:, 1]**2/A[:, 2]**2).sum(); A = A[abs(A[:, 0]-k*A[:, 1]) < 4*A[:, 2]]
            rows.append(dict(exposure=ex, band=b, chip_rows=f"{lo}-{hi}", light_at_row=round(q["xy"][1]), sources=len(A), brightness_ratio=round(k, 3), error=round((A[:, 1]**2/A[:, 2]**2).sum()**-.5, 3)))
    e = pd.DataFrame(rows); e.to_csv("chip_edge_test.csv", index=False); print(e.to_string(index=False))
if __name__ == "__main__": main()
