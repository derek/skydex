"""Weigh the lens: star size from its brightness, lens reach from the star's size in the fit, then a simple Milky Way model.
Writes dig/weights.json. KMTNet light curves; I = 28 - 2.5 log10(flux), the zero point in the pySIS files."""
import json, os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.chdir(os.environ.get("LENS_DIR", ".")); os.makedirs("dig", exist_ok=True)
import numpy as np, pandas as pd, bumps, planetfit as pf, glob
rng = np.random.default_rng(6); M = pd.read_csv("masked_all.csv").set_index("name")
# dwarf and turn-off stars: I-band absolute brightness -> radius in Suns (main-sequence tables, Pecaut & Mamajek style; my interpolation)
MI = [2.7, 3.2, 3.6, 4.06, 4.9, 5.5, 6.0, 6.95, 8.0, 9.9]; RR = [2.6, 1.8, 1.35, 1.0, .82, .75, .70, .59, .45, .27]
AI = {"KMT-2025-BLG-0539": 3.13, "KMT-2025-BLG-0073": 3.42}; LB = {"KMT-2025-BLG-0539": (268.049708, -28.387569), "KMT-2025-BLG-0073": (266.620625, -24.75355)}
def galactic(ra, de):
    ra, de = np.radians([ra, de]); a, d, l0 = np.radians([192.85948, 27.12825, 122.93192]); b = np.arcsin(np.sin(de)*np.sin(d)+np.cos(de)*np.cos(d)*np.cos(ra-a))
    return np.degrees(l0-np.arctan2(np.cos(de)*np.sin(ra-a), np.sin(de)*np.cos(d)-np.cos(de)*np.sin(d)*np.cos(ra-a)))%360, np.degrees(b)
def dens(D, l, b):
    x = 8.2-D*np.cos(b)*np.cos(l); y = D*np.cos(b)*np.sin(l); z = D*np.sin(b); a = np.radians(30); xb, yb = x*np.cos(a)+y*np.sin(a), -x*np.sin(a)+y*np.cos(a)
    r = (((xb/1.58)**2+(yb/.62)**2)**2+(z/.43)**4)**.25; R = np.hypot(x, y); return 2.0*np.exp(-r**2/2), .06*np.exp(-(R-8.2)/2.6)*(.9*np.exp(-abs(z)/.3)+.1*np.exp(-abs(z)/.9))*(R > .5)
out = {}
for n in AI:
    r = M.loc[n]; D = pf.data(n, r.t0, r.te, r.tc, r.cut); F = json.load(open(f"fine/{n}.json"))["LS"]; l, b = map(np.radians, galactic(*LB[n]))
    for k, f in enumerate(F[:2]):
        p = f["p"]; C = bumps.lin(D, [pf.binary(p, d[1]) for d in D])[1]; fs = np.array([c[0] for c in C]); I = 28-2.5*np.log10(np.median(fs)*1e3); ps = np.array(f["pct"])
        rho = ps[1:3, 6].mean() if ps.shape[1] > 6 else np.exp(p[6]); rlo, rhi = ps[:, 6].min(), ps[:, 6].max(); te = np.exp(p[1]); q = np.exp(p[4]); s = np.exp(p[3])
        # V band: is the star seen at all?
        v = []
        for l_, t, fl, e in bumps.load(n, "V"):
            a = pf.binary(p, t[np.argsort(t)]); o = np.argsort(t); w = 1/e[o]; X = np.c_[a-1, np.ones(len(a))]*w[:, None]; c, *_ = np.linalg.lstsq(X, fl[o]*w, rcond=None); cov = np.linalg.inv(X.T@X); v.append((l_, round(c[0]*1e3, 1), round(np.sqrt(cov[0, 0])*1e3, 1), round(a.max(), 1)))
        N = 3_000_000; Ds = rng.uniform(5, 11, N); Dl = rng.uniform(.3, 1, N)*Ds; bS, dS = dens(Ds, l, b); bL, dL = dens(Dl, l, b); ws = (bS+dS)*Ds**2; ib = rng.random(N) < bL/(bL+dL)
        # lens masses: broken power law 0.01 to 1.1 Suns, plus white dwarfs (12%) and neutron stars (1%)
        m = np.exp(rng.uniform(np.log(.01), np.log(1.1), N)); xi = np.where(m < .08, (m/.08)**-.3, np.where(m < .5, (m/.08)**-1.3, (.5/.08)**-1.3*(m/.5)**-2.3))*m
        tot = xi.mean(); u = rng.random(N); wd = u < .12; ns = (u >= .12) & (u < .13); m = np.where(wd, rng.normal(.6, .08, N), np.where(ns, 1.35, m)); xi = np.where(wd | ns, tot, xi)
        thE = np.sqrt(8.144*m*np.clip(1/Dl-1/Ds, 1e-6, None)); K = 4.74
        sb = rng.random(N) < bS/(bS+dS); sig = lambda c, isb, d1, b1: rng.normal(0, 1, N)*np.where(isb, b1, d1)
        vlS = np.where(sb, 0, 0)+sig(0, sb, 35, 110)+np.where(sb, 0, 220); vlL = np.where(ib, 0, 220)+sig(0, ib, 35, 110); vbS, vbL = sig(0, sb, 20, 100), sig(0, ib, 20, 100)
        mul = (vlL-232)/(K*Dl)-(vlS-232)/(K*Ds); mub = (vbL-7)/(K*Dl)-(vbS-7)/(K*Ds); mu = np.hypot(mul, mub); tE = thE/mu*365.25
        mi = I-AI[n]-5*np.log10(Ds*100)+rng.normal(0, .3, N); ts = np.interp(mi, MI, RR)*rng.normal(1, .12, N)*4.65/Ds   # micro-arcsec
        w0 = ws*(bL+dL)*Dl**2*thE*mu*xi*np.exp(-.5*((np.log(tE/te))/.08)**2)
        rh = rng.normal(rho, max((rhi-rlo)/3, .07*rho), N); w = w0*np.exp(-.5*((np.log(thE*1e3/(ts/np.abs(rh))))/.08)**2)
        def pc(x, w): o = np.argsort(x); c = np.cumsum(w[o])/w.sum(); return [float(np.round(x[o][np.searchsorted(c, z)], 3)) for z in (.05, .16, .5, .84, .95)]
        a = s*thE*Dl; host = m/(1+q); mp = q*host*1047.6
        g = dict(solution=k+1, I_source=round(I, 2), q=round(q, 5), s=round(s, 3), tE=round(te, 1), rho=[round(x, 5) for x in (rlo, rho, rhi)], star_uas=pc(ts, w0), reach_mas=pc(ts/rh/1e3, w0), V=v, neff=int(w.sum()**2/(w**2).sum()),
                 host=pc(host, w), companion_MJ=pc(mp, w), dist_kpc=pc(Dl, w), sep_au=pc(a, w), host_norho=pc(host, w0), companion_norho=pc(mp, w0), under13=round(float(w[mp < 13].sum()/w.sum()), 4), bulge=round(float(w[ib].sum()/w.sum()), 2))
        out[f"{n}_{k+1}"] = g; print(n, k+1, json.dumps(g), flush=True)
json.dump(out, open("dig/weights.json", "w"), indent=1)
