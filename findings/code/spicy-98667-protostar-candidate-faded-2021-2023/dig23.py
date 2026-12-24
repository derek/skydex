"""Closer look at SPICY 98667: how much 3.4 um light is left, dust against cooling, frozen CO2, and earlier flickering.
Usage: python3 dig23.py <folder of tables> [st23.pkl]   (st23.pkl: WISE stacks on a 1 arcsec grid, made by stacks() from nw23.pkl)"""
import sys, pickle, numpy as np, pandas as pd
from scipy.optimize import brentq, least_squares
from scipy.ndimage import shift, distance_transform_edt as edt
T = sys.argv[1].rstrip("/") + "/"; rng = np.random.default_rng(3)
s = pd.read_csv(T+"star_spherex_by_image.csv"); w = pd.read_csv(T+"star_wise_pictures.csv")
lam = np.linspace(2.7, 5.4, 800); trap = getattr(np, "trapezoid", getattr(np, "trapz", None))
W1 = np.interp(lam, [2.75, 2.9, 3.1, 3.4, 3.75, 3.85, 3.95], [0, .5, .8, 1, 1, .5, 0]); W2 = np.interp(lam, [4.0, 4.15, 4.4, 4.6, 4.9, 5.1, 5.3], [0, .5, .8, 1, 1, .6, 0])   # rough WISE bands
band = lambda f, W: trap(f*W/lam, lam)/trap(W/lam, lam)
F1, F2, END = 309.54e3*10**(-.4*11.746), 171.79e3*10**(-.4*9.783), 171.79e3*10**(-.4*11.94)   # mJy before, and at 4.6 um after
idx = brentq(lambda n: band(lam**n, W2)/band(lam**n, W1) - F2/F1, -2, 10); pre = lam**idx; pre *= F2/band(pre, W2)
CONT = [(3.75, 4.15), (4.36, 4.64), (4.72, 5.02)]
def dust(beta, icy=False):
    def f(A):
        AV = A/(.026 if beta > 1 else .048); g = lambda c, sg: np.exp(-.5*((lam-c)/sg)**2)
        return pre*10**(-.4*A*(lam/4.6)**-beta)*np.exp(-icy*AV*(.05*(g(3.05, .16)+.25*g(3.35, .2))+.10*g(4.27, .018)+.04*g(4.67, .012)))
    return f(brentq(lambda A: band(f(A), W2)-END, .3, 8))
def cooling(T1):
    B = lambda t: 1/lam**3/(np.exp(14388/lam/t)-1); f = lambda t: pre/B(T1)*B(t); return f(brentq(lambda t: band(f(t), W2)-END, 80, T1))
MODELS = {"dust, steep law": dust(1.29), "dust, flat law": dust(.84), "dust with ice, steep law": dust(1.29, True), "dust with ice, flat law": dust(.84, True), "cooling from 700 K": cooling(700), "cooling from 1500 K": cooling(1500)}
def ice_fit(q, wid, t=None):
    X = np.linspace(-1.3, 1.3, 41); l = q.lam.values; R = np.where(l < 4.42, 110, 130)[:, None]; x = l[:, None]*(1+X/R); K = np.exp(-4*np.log(2)*X**2)*np.ones_like(x)
    e = np.hypot(q.star_e.clip(lower=.15), .12*q.star.abs().clip(lower=.5)).values
    m = lambda p: (p[0]*(x/4.3)**p[1]*np.exp(-p[2]*np.exp(-4*np.log(2)*((1e4/x-2341)/wid)**2))*K).sum(1)/K.sum(1)
    return min((least_squares(lambda p: (m(p)-q.star.values)/e, [2.2, 5, t0], bounds=([.1, -5, 0], [20, 15, 200]), loss="soft_l1") for t0 in (1., 5, 20)), key=lambda r: r.cost)
def flicker(n=3000):
    k = w[w.year.between(2014, 2021.4)]; o = []
    for _ in range(n):
        i = rng.integers(0, len(k), len(k)); x = k.w2_mag.values[i]+rng.normal(0, 1.0857*(k.w2_err/k.w2_above_final).values[i]); y = k.w1_mag.values[i]+rng.normal(0, 1.0857*(k.w1_err/k.w1_above_final).values[i])
        v = np.linalg.svd(np.c_[x-x.mean(), y-y.mean()])[2]; o.append(v[0][1]/v[0][0])
    return np.percentile(o, [5, 50, 95])
def floor34(path):   # 3.4 um light left in 2023-24: source shape plus all Spitzer neighbours, and the same fit at empty places
    ST, late, bri = pickle.load(open(path, "rb")); g = np.arange(-60, 61.); XX, YY = np.meshgrid(-g, g); rr = np.hypot(XX, YY); C = np.cos(np.radians(8.767))
    fill = lambda D: D[tuple(edt(~np.isfinite(D), return_distances=False, return_indices=True))]; P = fill(bri[1])-fill(late[1]); P = np.where(rr < 20, P-np.median(P[(rr > 15) & (rr < 24)]), 0); P /= P[rr < 8.25].sum()
    n = pd.read_csv(T+"spherex_neighbours.csv"); E, N = (n.ra.values-287.1502)*3600*C, (n.dec.values-8.767)*3600; h = np.hypot(E, N); ok = (h > 1.5) & (h < 50) & (n.m1.values < 16.5); E, N, m1 = E[ok], N[ok], n.m1.values[ok]
    tp = lambda e, k: shift(P, (k, -e), order=1); TT = np.array([tp(a, b) for a, b in zip(E, N)]); f0 = 10**(.4*(20.278-m1))*2.75**2; D = late[1]; sc = []
    for a, b, f in zip(E, N, f0):
        if f > 10**(.4*(20.278-12.8))*2.75**2: m = (np.hypot(XX-a, YY-b) < 6) & np.isfinite(D); sc.append(np.linalg.lstsq(np.c_[tp(a, b)[m], np.ones(m.sum())], D[m], rcond=None)[0][0]/f)
    k0 = np.median(sc)
    def fit(e, k):
        m = (np.hypot(XX-e, YY-k) < 15) & np.isfinite(D); near = np.hypot(E-e, N-k) < 25; A = np.c_[tp(e, k)[m], np.ones(m.sum()), (XX-e)[m]/10, (YY-k)[m]/10, TT[near][:, m].T]
        wt = np.r_[np.zeros(4), 1/(.12*f0[near]*k0+3)]; pr = np.r_[np.zeros(4), f0[near]*k0]; return np.linalg.solve(A.T@A/4+np.diag(wt**2), A.T@D[m]/4+wt**2*pr)[0]
    t = np.array([fit(a, b) for a in np.arange(-38, 39, 3.) for b in np.arange(-38, 39, 3.) if np.hypot(a, b) >= 9 and np.hypot(E-a, N-b).min() >= 4.5]); sd = 1.4826*np.median(abs(t-np.median(t))); f = fit(0, 0)
    mag = lambda f: 20.278-2.5*np.log10(f/k0/2.75**2); print(f"3.4 um light left in 2023-24: magnitude {mag(f):.1f}, at most {mag(f+2*sd):.1f} (2 sigma, from {len(t)} empty places)")
if __name__ == "__main__":
    med = lambda a, b: s.star[s.lam.between(a, b)].median()
    print("Light left, mJy, at", CONT, [round(med(*c), 2) for c in CONT])
    for k, f in MODELS.items(): print(f"  {k:26s}", [round(f[(lam > a) & (lam < b)].mean(), 2) for a, b in CONT], f"3.4 um magnitude {-2.5*np.log10(band(f, W1)/309.54e3):.1f}")
    q = s[s.lam.between(3.95, 4.62) & s.star.notna()]
    for wid in (25, 35): r = ice_fit(q, wid); print(f"Frozen CO2, band {wid} per cm wide: depth {r.x[2]:.1f}, {r.x[2]*1.064*wid/1.1e-16:.1e} molecules per square cm")
    print("Fade at 3.4 um over fade at 4.6 um in the flickering of 2014 to 2021: %.2f (90%% range %.2f to %.2f)" % (lambda p: (p[1], p[0], p[2]))(flicker()))
    p = pd.read_csv(T+"position_ukidss_minus_spitzer.csv"); o = p[~p.is_source]; m = o[["east_arcsec", "north_arcsec"]].median(); d = lambda a: np.hypot(a.east_arcsec-m.iloc[0], a.north_arcsec-m.iloc[1])
    print(f"Near-infrared light of 2008 against Spitzer 2004: {d(p[p.is_source]).iloc[0]:.2f} arcsec apart; {int((d(o) >= d(p[p.is_source]).iloc[0]).sum())} of {len(o)} other stars are as far off")
    if len(sys.argv) > 2: floor34(sys.argv[2])
