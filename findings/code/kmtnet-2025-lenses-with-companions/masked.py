"""Planet-like test: can one short stretch be cut out so that a plain single lens fits everything else?

For each flagged event, cut trial stretches (0.4 to 12 days) around the places where the single lens fails most, refit the
single lens without the stretch, and keep the shortest cut that brings the rest close to the quiet-time scatter.
"""
import os, sys; os.environ["OPENBLAS_NUM_THREADS"] = "1"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import bumps, numpy as np, pandas as pd
from multiprocessing import Pool

def binned(D, w=.04):
    out = []
    for l, t, f, e in D:
        k = np.floor(t/w).astype(int); wt = 1/e**2; g = np.unique(k, return_inverse=True)[1]
        W = np.bincount(g, wt); out.append([l, np.bincount(g, wt*t)/W, np.bincount(g, wt*f)/W, 1/np.sqrt(W)])
    return out

def quiet_rescale(D, t0, te):
    """Scale errors on the scatter about a running level far from the event (or everywhere if there is none)."""
    out = []
    for l, t, f, e in D:
        far = abs(t-t0) > max(2.5*te, 15)
        if far.sum() < 25: far = np.ones(len(t), bool)
        o = np.argsort(t[far]); y, s = f[far][o], e[far][o]; d = np.diff(y)/np.hypot(s[1:], s[:-1])
        k = max(1.4826*np.median(abs(d-np.median(d))), 1); out.append([l, t, f, np.hypot(e*k, .003*abs(f-np.median(f)))])
    return out

def cut(D, a, b): 
    r = []
    for l, t, f, e in D:
        m = (t < a) | (t > b)
        if m.sum() > 8: r.append([l, t[m], f[m], e[m]])
    return r

def chi(D, p): return sum((np.clip(r, -8, 8)**2).sum() for r in bumps.lin(D, [bumps.A(t, *p) for _, t, _, _ in D])[0])/sum(len(d[1]) for d in D)

def one(a):
    n, t0, te, u0, tl, tel, ul, tw = a
    try:
        D = binned(quiet_rescale(bumps.load(n), t0, min(te, 60))); te = min(te, 80); best = []
        N = sum(len(d[1]) for d in D)
        for h in (.4, .8, 1.5, 3, 5, 8, 12):
            cand = []
            for c in {round(tw+x*h, 3) for x in (-.5, 0, .5)}:
                E = cut(D, c-h/2, c+h/2)
                for s in ((t0, te, max(u0, .02)), (tl, tel, max(ul, .02)), (t0, 20, .3)):
                    b = bumps.fit1(E, *s, False)
                    if b is not None: cand.append((b.cost*2/sum(len(d[1]) for d in E), c, h, b.x[0], np.exp(b.x[1]), np.exp(b.x[2])))
            if not cand: continue
            cand.sort(); k = cand[0]; E = cut(D, k[1]-h/2, k[1]+h/2); best.append((*k, chi(E, k[3:]), N-sum(len(d[1]) for d in E)))
        full = bumps.fit1(D, t0, te, max(u0, .02)); cf = chi(D, (full.x[0], np.exp(full.x[1]), np.exp(full.x[2])))
        o = dict(name=n, chi_all=cf, N=N); lo = min(b[6] for b in best)
        for b in best:
            if b[6] < max(1.12*lo, lo+.08): break
        E = cut(D, b[1]-b[2]/2, b[1]+b[2]/2); p = b[3:6]
        # how far does the cut stretch stand off the single lens, and is the rest clean?
        R, C = bumps.lin(E, [bumps.A(t, *p) for _, t, _, _ in E]); x = [(t, r*e/c[0], e/c[0], np.full(len(t), i)) for i, ((l, t, f, e), r, c) in enumerate(zip(E, R, C)) if c[0] > 0]
        t, r, e, s = (np.concatenate(v) for v in zip(*x)); q = np.argsort(t); w = bumps.windows(t[q], r[q], e[q], s[q], p[0]-max(3*p[1], 8), p[0]+max(3*p[1], 8))
        o.update(tc=b[1], cut=b[2], t0=p[0], te=p[1], u0=p[2], chi_cut=b[6], left=w[0], tleft=w[1], ncut=b[7]); return o
    except Exception as ex: return dict(name=n, err=repr(ex)[:80])

if __name__ == "__main__":
    os.chdir(os.environ.get("LENS_DIR", ".")); a = pd.read_csv(sys.argv[1]); 
    with Pool(3) as p: r = p.map(one, a[["name", "t0", "te", "u0", "tl", "tel", "ul", "tw"]].values.tolist(), chunksize=2)
    pd.DataFrame(r).to_csv(sys.argv[2], index=False)
