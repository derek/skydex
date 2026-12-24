"""Is the red dwarf Gaia DR4 4050790021483486592 the lens of KMT-2018-BLG-1807 (OGLE-2018-BLG-0413)?
Downloads the public KMTNet light curve and the Gaia DR4 visits, then prints every number in the write-up (about 1 minute).
Run: python3 red_dwarf_lens.py      needs numpy, scipy, pandas"""
import copy, os, urllib.request
os.environ.setdefault("LENS4", os.path.abspath("data"))
import numpy as np
from scipy.optimize import least_squares
from lumlens import *
SID, EVENT = "4050790021483486592", "KMT-2018-BLG-1807"
RA, DEC, PLX, EPLX, PM = 271.8375558, -28.6947758, 4.7038, .0866, (18.2138, 1.4924)      # Gaia DR4
T0, MASS, BULGE = 8189.846, .313, (-2.754, -5.189, 2.69, 2.44)   # list peak; Mann et al. 2019 from Ks 13.46; median motion and spread of 453 stars within 2'

def get(url, path):
    if not os.path.exists(path): os.makedirs(os.path.dirname(path), exist_ok=True); open(path, "wb").write(urllib.request.urlopen(url, timeout=120).read())
get("https://kmtnet.kasi.re.kr/ulens/event/2018/data/KB181807/pysis/pysis.tar.gz", f"data/kmt/{EVENT}.tgz")
for kind, d in (("EPOCH_PHOTOMETRY", "ep"), ("EPOCH_ASTROMETRY", "ea")):
    get(f"https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE={kind}&ID={SID}&FORMAT=csv&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD", f"data/{d}/{SID}.csv")

class Drift(Lens):
    """same, with a slow polynomial drift allowed for each telescope"""
    deg = 0
    def phot(s, q):
        R, fs = [], []
        for (l, t, f, e), S in zip(s.P, s.S):
            A, _ = mag(*s.track(q, S, t)); X = np.stack([A-1, np.ones(len(A))] + [((t-8290)/100)**k for k in range(1, s.deg+1)], 1)/e[:, None]
            c = np.linalg.lstsq(X, f/e, rcond=None)[0]; R.append(f/e - X@c); fs.append(c[0]/c[1])
        return R, fs

def part(L, keep): M = copy.copy(L); M.P = [L.P[i] for i in keep]; M.S = [L.S[i] for i in keep]; return M
def compare(L):
    B = min((least_squares(lambda z: np.concatenate(L.phot([z[0], z[1], z[2]*np.exp(3.87-z[1]), 0, 0])[0]), [T0, np.log(te), .03], x_scale=[.3, .2, .01], bounds=([T0-5, 1, 0], [T0+5, 6.2, .8])) for te in (25, 47, 100, 200)), key=lambda s: s.cost)
    F = min(((least_squares(lambda z: np.concatenate(L.phot([z[0], np.log(te), z[1], *z[2:]])[0]), [T0, u*47/te, a*47/te, b*47/te], x_scale=[.3, .01, .1, .1]), te) for te in (30, 47, 90) for u in (.03, -.03) for a, b in ((.2, 1.2), (0, .3), (-.5, -.5), (.6, -.6), (-.6, .6), (0, -1.2))), key=lambda s: s[0].cost)
    S = starlens(L, T0, .03, PLX, EPLX, PM, MASS, sM=.1, pmprior=BULGE)[0]; e = np.sqrt(np.diag(np.linalg.pinv(F[0].jac.T@F[0].jac)))[2:]*F[1]
    return f"chi2: no Earth motion {2*B.cost:.1f}, free {2*F[0].cost:.1f}, red dwarf {2*S.cost:.1f}; signal (N,E) {np.round(F[0].x[2:]*F[1],1)} +- {np.round(e,1)} days"

if __name__ == "__main__":
    W4.C = os.path.abspath("data"); L = Lens(SID, RA, DEC, T0, EVENT, cache="data"); L.__class__ = Drift
    for _ in range(2): L.scale([8189.85, np.log(45), .031, .2, 1.33])
    print("points", [(p[0], len(p[1])) for p in L.P])
    vg = geo(L)*4.74047; rng = np.random.default_rng(1); n = 20000; p = rng.normal(PLX, EPLX, n) - rng.normal(.13, .03, n)
    vN, vE = (PM[1]-rng.normal(BULGE[1], BULGE[3], n))/p*4.74047 + vg[0], (PM[0]-rng.normal(BULGE[0], BULGE[2], n))/p*4.74047 + vg[1]; P = 1731.457/(vN**2+vE**2)
    print("signal predicted from Gaia alone (N,E): %.1f +- %.1f, %.1f +- %.1f days" % (np.median(P*vN), (P*vN).std(), np.median(P*vE), (P*vE).std()))
    for deg in (0, 1, 2):
        L.deg = deg; print("drift order", deg, compare(L))
        for lab, keep in (("Australia + South Africa only", (0, 2)), ("Chile only", (1,))): print("   ", lab, compare(part(L, keep)))
    L.deg = 0; s = starlens(L, T0, .03, PLX, EPLX, PM, MASS, sM=.1, pmprior=BULGE)[0]; q, th, _ = track_of(L, s.x, PM)
    print("red dwarf as lens: tE %.1f d, theta_E %.2f mas, u0 %.3f, mass %.2f, source motion (E,N) %s" % (np.exp(q[1]), th, q[2], np.exp(s.x[2]), s.x[5:].round(1)))
    f = starlens(L, T0, .03, 3., 50., PM, MASS, sM=.1, pmprior=BULGE)[0]; e = np.linalg.pinv(f.jac.T@f.jac)[3, 3]**.5
    print("parallax from the brightening, without Gaia's: %.2f +- %.2f mas (Gaia %.2f +- %.2f)" % (f.x[3], e, PLX, EPLX))
    mu = np.hypot(PM[0]-s.x[5], PM[1]-s.x[6]); print("moving apart at %.1f mas/yr: %.0f mas in December 2026" % (mu, mu*8.78))
    for lab, pm in (("motion reversed", (-PM[0], -PM[1])), ("motion turned by 90 degrees", (-PM[1], PM[0]))): print(lab, "chi2 %.1f" % (2*starlens(L, T0, .03, PLX, EPLX, pm, MASS, sM=.1, pmprior=BULGE)[0].cost))
