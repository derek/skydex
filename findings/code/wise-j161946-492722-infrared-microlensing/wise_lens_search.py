"""Which of the 278 lights that came and went in erupt hunt 13 have the shape of one gravity lens?
Downloads every NEOWISE reading, averages per visit, fits one lens to 3.4 and 4.6 micron together."""
import os, sys, time, requests, numpy as np, pandas as pd
from concurrent.futures import ThreadPoolExecutor
from scipy.optimize import least_squares
def cone(ra, de):
    for i in range(5):
        try:
            t = requests.get("https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query", params=dict(catalog="neowiser_p1bs_psd", spatial="cone", radius=2.5, radunits="arcsec", objstr=f"{ra:.6f} {de:.6f}", outfmt=1, selcols="mjd,w1mpro,w1sigmpro,w2mpro,w2sigmpro,cc_flags,qual_frame"), timeout=60).text
            h = None; R = []
            for l in t.splitlines():
                if l.startswith('|'): h = h or [c.strip() for c in l.strip('|').split('|')]
                elif l and l[0] != '\\': R.append(l.split())
            d = pd.DataFrame([r[:len(h)] for r in R], columns=h); return d.assign(**{c: pd.to_numeric(d[c], errors='coerce') for c in ('mjd', 'w1mpro', 'w2mpro', 'qual_frame')})
        except Exception: time.sleep(1+2*i)
A = lambda u2: (u2+2)/np.sqrt(u2*(u2+4)+1e-12)
def visits(d):
    d = d[d.qual_frame > 0].sort_values('mjd'); r = (d.mjd.diff() > 20).cumsum(); o = []
    for b in ('w1', 'w2'):
        for _, g in d.groupby(r):
            m = g[b+'mpro'].dropna()
            if len(m) >= 4: o.append((g.mjd.mean()+.5-50000, b, m.median(), np.hypot(max(1.48*np.median(abs(m-m.median())), .03)/np.sqrt(len(m))*1.25, .025), len(m)))
    return pd.DataFrame(o, columns=['t', 'band', 'mag', 'err', 'n'])
def fit(v):
    t, y, e = v.t.values, v.mag.values, v.err.values; I = [np.where(v.band == b)[0] for b in ('w1', 'w2')]; I = [i for i in I if len(i) > 5]
    def res(p):
        m = -2.5*np.log10(A(((t-p[0])/np.exp(p[1]))**2+p[2]**2)); o = np.zeros(len(t))
        for i in I: z = y[i]-m[i]; w = 1/e[i]**2; o[i] = (z-(z*w).sum()/w.sum())/e[i]
        return o
    k = I[0][np.argmin(y[I[0]])]; best = None; dm = max(np.median(y[I[0]])-y[k], .1); u = min(1/10**(.4*dm), .9)
    for te in (50, 100, 200, 400):
        for dt in (-40, 0, 40):
            q = least_squares(res, (t[k]+dt, np.log(te), u), bounds=([4000, 2.3, 0], [12000, 7, 2]), max_nfev=200)
            if best is None or q.cost < best.cost: best = q
    return best, dm
if __name__ == '__main__':
    c = pd.read_csv(sys.argv[1])  # table with object, ra, dec, result, shape
    c = c[c['shape'].isin(['flare', 'appear'])].reset_index(drop=True); os.makedirs('data/wise', exist_ok=True)
    def job(q):
        f = f"data/wise/{q.object.replace(' ', '_')}.csv"
        if not os.path.exists(f):
            d = cone(float(q.ra), float(q.dec))
            if d is not None and len(d): d.to_csv(f, index=False)
    with ThreadPoolExecutor(12) as ex: list(ex.map(job, c.itertuples()))
    R = []
    for q in c.itertuples():
        f = f"data/wise/{q.object.replace(' ', '_')}.csv"
        if not os.path.exists(f): R.append(dict(object=q.object, status='no data')); continue
        v = visits(pd.read_csv(f))
        if (v.band == 'w1').sum() < 10 or (v.band == 'w2').sum() < 10: R.append(dict(object=q.object, status='few visits')); continue
        b, dm = fit(v); w1 = v[v.band == 'w1']; w2 = v[v.band == 'w2']; k = w1.mag.idxmin(); j = (w2.t-w1.t[k]).abs().idxmin()
        R.append(dict(object=q.object, ra=q.ra, dec=q.dec, earlier=q.result, status='fitted', usual_w1=w1.mag.median(), rise_w1=w1.mag.median()-w1.mag[k], rise_w2=w2.mag.median()-w2.mag[j], peak=w1.t[k], chi_dof=2*b.cost/(len(v)-5), rms=np.sqrt(np.mean(b.fun**2*v.err.values**2)), t0=b.x[0], tE=np.exp(b.x[1]), u0=b.x[2], bright_visits=int((w1.mag.median()-w1.mag > .08).sum())))
    R = pd.DataFrame(R); R.to_csv('data/wise_lens_fits.csv', index=False)
