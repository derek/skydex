"""Numbers quoted on the page.
  python3 analyze.py            read the attached tables (standard library only)
  python3 analyze.py --images   also measure the path again on the public Euclid VIS mosaic
                                (needs numpy, requests, astropy; reads about 640 rows by byte range)
"""
import csv, math, os, sys
H = os.path.dirname(os.path.abspath(__file__))
rd = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
RA, DEC, Z = 59.0525061, -54.1345077, 0.57

def scale(z, h0=67.66, om=0.30966, ol=0.68885, n=4000):
    """light-years per arcsecond, flat Planck 2018 cosmology"""
    s = sum(1 / math.sqrt(om * (1 + (i + .5) / n * z) ** 3 + ol) for i in range(n)) * z / n
    return s * 299792.458 / h0 / (1 + z) * 1e6 * 3.26156 / 206264.806

path = rd('path_light.csv')
for b in ('VIS', 'NIR_Y', 'NIR_J', 'NIR_H', 'DECAM_g', 'DECAM_r', 'DECAM_i', 'DECAM_z'):
    v = [float(r[b]) for r in path]
    print(f'{b:8s} light / sky noise at 14 spots: {min(v):.1f} to {max(v):.1f}; above 3 at {sum(x > 3 for x in v)}')
ly = scale(Z); total = 42.1
print(f'{ly:.0f} light-years per arcsec at z = {Z}; path of {total} arcsec = {ly * total:,.0f} light-years')

d = rd('distances.csv')
inside = lambda r: .50 <= float(r['z']) <= .64
for kind in ('question mark', 'control, same brightness', 'control, nearby and fainter'):
    s = [r for r in d if r['kind'] == kind]
    print(kind, len(s), 'galaxies; z', sorted(float(r['z']) for r in s), '; in 0.50-0.64:', sum(map(inside, s)))

if '--images' in sys.argv:
    import numpy as np, requests
    from astropy.io import fits
    from astropy.wcs import WCS
    U = ('https://nasa-irsa-euclid-dr1.s3.amazonaws.com/dr1/MER/102016013/VIS/'
         'EUC_MER_BGSUB-MOSAIC-VIS_TILE102016013-1D6B75_20250812T000835.043470Z_00.00.fits')
    S = requests.Session()
    def get(a, b):
        for _ in range(5):
            try:
                r = S.get(U, headers={'Range': f'bytes={a}-{b}'}, timeout=30)
                if r.status_code == 206 and len(r.content) == b - a + 1: return r.content
            except requests.RequestException: pass
        raise SystemExit('download failed')
    raw = get(0, 28799); end = next(i for i in range(0, len(raw), 80) if raw[i:i + 80].rstrip() == b'END')
    h = fits.Header.fromstring(raw[:end + 80].decode()); off = -(-(end + 80) // 2880) * 2880; nx = h['NAXIS1']; w = WCS(h)
    cx, cy = [int(round(float(v))) for v in w.all_world2pix(RA - 3 / 3600 / math.cos(math.radians(DEC)), DEC + 11 / 3600, 0)]
    im = np.array([np.frombuffer(get(off + 4 * (y * nx + cx - 320), off + 4 * (y * nx + cx + 320) - 1), '>f4') for y in range(cy - 320, cy + 320)]).astype(float)
    yy, xx = np.mgrid[:640, :640]
    ap = lambda x, y: im[np.hypot(xx - x, yy - y) < 6].sum()
    med = np.median(im); sd = 1.4826 * np.median(abs(im - med)); bright = im > med + 4 * sd
    rng = np.random.default_rng(1); sky = []
    while len(sky) < 400:
        x, y = rng.uniform(10, 630, 2)
        if bright[np.hypot(xx - x, yy - y) < 6].sum() == 0 and math.hypot(x - 320, y - 320) > 230: sky.append(ap(x, y))
    m = np.median(sky); s = 1.4826 * np.median(abs(np.array(sky) - m)); out = []
    for r in path:
        x, y = w.all_world2pix(RA + float(r['east_arcsec']) / 3600 / math.cos(math.radians(DEC)), DEC + float(r['north_arcsec']) / 3600, 0)
        out.append((ap(float(x) - cx + 320, float(y) - cy + 320) - m) / s)
    print('VIS again:', np.round(out, 1), '| table:', [float(r['VIS']) for r in path])
