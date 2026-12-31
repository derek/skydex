"""Cut the 1000 rows around OGLE-III BLG103.3.25608 out of the public Euclid Q2 VIS files at IRSA (7.3 GB each) by byte range.
Usage: python fetch_euclid.py urls.txt EU.pkl      (urls.txt: one EUC_VIS_SWL-DET-067070-NNN-1__*.fits address per line)"""
import sys, pickle, warnings, urllib.request, numpy as np
from concurrent.futures import ThreadPoolExecutor
warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
RA, DE = 269.22852239499156, -30.096169124403776       # the near star in March 2025
H0, QUAD, BLOCK, NX, NY = 17280, 50803200, 16934400, 2048, 2066   # first header, bytes per quadrant, bytes from SCI to RMS to FLG
def get(u, a, n):
    for k in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={'Range': f'bytes={a}-{a+n-1}'}), timeout=90) as r:
                if r.status != 206: raise IOError('no byte ranges')
                return r.read()
        except Exception:
            if k == 3: raise
def header(u, k): return fits.Header.fromstring(get(u, H0+k*QUAD, 8640).decode('latin1'))
def one(u):
    u = u.strip()
    with ThreadPoolExecutor(8) as p: hs = list(p.map(lambda k: header(u, k), range(144)))
    for k, h in enumerate(hs):
        if abs(h['CRVAL1']-RA) > .3 or abs(h['CRVAL2']-DE) > .3: continue
        x, y = map(float, WCS(h).all_world2pix(RA, DE, 0, quiet=True))
        if 10 < x < NX-10 and 10 < y < NY-10:
            y0 = int(max(0, min(NY-1000, round(y)-500))); a = H0+k*QUAD+8640+y0*NX*4; d = {}
            for i, n in enumerate(('sci', 'rms', 'flg')): d[n] = np.frombuffer(get(u, a+i*BLOCK, 1000*NX*4), '>i4' if n == 'flg' else '>f4').reshape(1000, NX).astype('i4' if n == 'flg' else 'f4')
            return dict(u=u, k=k, ext=h['EXTNAME'], h=h, x=x, y=y-y0, y0=y0, **d)
if __name__ == '__main__':
    out = [one(u) for u in open(sys.argv[1]) if u.strip()]; pickle.dump(out, open(sys.argv[2], 'wb')); print(sum(o is not None for o in out), 'of', len(out), 'exposures cover the star')
