"""Brightness of a star too bright for VISTA: compare its outer rings of light with those of about 90 2MASS neighbours, night by night.
Usage: python vista_rings.py <folder with the VVVX Ks tile photos (.fits.fz) from dataportal.eso.org>. Writes data/vista_rise.csv."""
import sys, glob, requests, numpy as np, pandas as pd
from astropy.io import fits; from astropy.wcs import WCS
A0, D0 = 244.943737, -49.456186; PIX = .34; RINGS = [(1.4, 3.4), (1.7, 4.1)]
def two_mass():
    t = requests.get(f"https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=II/246/out&-c={A0}{D0}&-c.rm=7&-out=RAJ2000,DEJ2000,Kmag,Qflg&-out.max=20000", timeout=80).text
    l = [x for x in t.splitlines() if x and x[0] != '#']; d = pd.DataFrame([x.split('\t') for x in l[3:]], columns=[c.strip() for c in l[0].split('\t')])
    for c in ('RAJ2000', 'DEJ2000', 'Kmag'): d[c] = pd.to_numeric(d[c], errors='coerce')
    c = d[d.Kmag.between(7.6, 11.8) & d.Qflg.str.endswith('A')]; sep = lambda q: np.hypot((d.RAJ2000-q.RAJ2000)*np.cos(np.radians(D0)), d.DEJ2000-q.DEJ2000)*3600
    c = c[[not ((sep(q) > .5) & (sep(q) < 9) & (d.Kmag < q.Kmag+2.5)).any() for q in c.itertuples()]]; return c[np.hypot((c.RAJ2000-A0)*np.cos(np.radians(D0)), c.DEJ2000-D0)*3600 < 420]
def rings(im, x, y, r1, r2, k=50):
    xi, yi = int(round(float(x))), int(round(float(y)))
    if xi < k or yi < k or xi >= im.shape[1]-k or yi >= im.shape[0]-k: return np.nan
    s = im[yi-k:yi+k+1, xi-k:xi+k+1]; Y, X = np.mgrid[-k:k+1, -k:k+1]; R = np.hypot(X-(x-xi), Y-(y-yi))*PIX
    b = s[(R > 10) & (R < 15)]; sky = np.median(b); sg = 1.48*np.median(abs(b-sky)); sky = np.median(b[b < sky+2*sg]); F = 0
    for q in np.arange(r1, r2, PIX): F += np.median(s[(R >= q) & (R < q+PIX)]-sky)*((q+PIX)**2-q**2)
    return F
if __name__ == '__main__':
    c = two_mass(); M = {}
    for f in sorted(glob.glob(sys.argv[1]+'/*.fz')):
        with fits.open(f) as h:
            for e in h[1:]:
                w = WCS(e.header); x, y = w.all_world2pix(A0, D0, 0)
                if 60 < x < e.header['NAXIS1']-60 and 60 < y < e.header['NAXIS2']-60: im = e.data.astype('f4'); mjd = h[0].header.get('MJD-OBS') or e.header.get('MJD-OBS'); break
            X, Y = w.all_world2pix(np.r_[A0, c.RAJ2000], np.r_[D0, c.DEJ2000], 0); M[e.name[-2:], mjd] = np.array([[rings(im, X[i], Y[i], *r) for r in RINGS] for i in range(len(X))])
    out = []; K = np.r_[10.42, c.Kmag]
    for chip in sorted({k[0] for k in M}):
        ks = sorted(k for k in M if k[0] == chip and k[1] > 57600)  # the 2016 pair is left out: its neighbours are smeared
        F = np.stack([M[k] for k in ks]); mag = -2.5*np.log10(np.where(F > 0, F, np.nan)); quiet = [i for i, k in enumerate(ks) if k[1] > 58600]
        for j, r in enumerate(RINGS):
            m = mag[:, :, j]-np.nanmean(mag[quiet][:, :, j], axis=0)
            for i, k in enumerate(ks):
                g = np.isfinite(m[i]) & (abs(K-10) < 1.3); g[0] = False; z = np.median(m[i][g]); out.append(dict(chip=chip, mjd=k[1], ap=f'{r[0]}-{r[1]}', rise=z-m[i][0], scatter=1.48*np.median(abs(m[i][g]-z)), n=int(g.sum())))
    R = pd.DataFrame(out); R.to_csv('data/vista_rise.csv', index=False); R['night'] = R.mjd.astype(int); print(R.groupby('night').agg(rise=('rise', 'mean'), neighbours=('n', 'median')).round(3))
