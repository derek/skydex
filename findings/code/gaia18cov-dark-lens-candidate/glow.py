"""Does an ordinary, glowing star work as the lens?  python3 glow.py <Gaia DR4 number> <dust dimming in G>

Run after one_star.py for the same star. Two models are fitted to the same brightness and position data:
  dark     the lens gives no light (light from an unrelated, unmoving neighbour is allowed in the brightness fit)
  ordinary the lens is a main-sequence star of the fitted weight at the fitted distance; its light is added to the
           brightness and pulls the measured position towards the lens
The difference in chi-square says which one the data prefer. 'fainter' makes the ordinary star dimmer than the relation;
'twins' splits the weight between two equal stars.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("LENS4", os.path.abspath("lens_data"))
import numpy as np
from scipy.optimize import least_squares
import run, extra
from shine import absg
K = 8.144


def light(m, off): return absg(m/2) - .753 if off == "twins" else absg(m) + off


def compare(sid, dust, offsets=(0, 1, 2, "twins"), use_extra=True, nrand=60, seed=2, verbose=True):
    r = run.m.loc[sid]; o, ev, fj, fp = run.weigh_event(sid, kmt=use_extra, extra=extra.both(sid) if use_extra else (), verbose=True)
    base = ev.phot(fj.q, True)[1][0][1]; g0 = r.paczynski2_g0; ps0, eps = r.paczynski3_varpi_source, r.paczynski3_varpi_source_error
    t, psi, pf, w, e = ev.A; y = (t - 7936.875)/365.25; B = np.array([np.sin(psi), np.cos(psi), y*np.sin(psi), y*np.cos(psi), pf]).T/e[:, None]

    def model(p, glow, off, parts=False):
        p = np.r_[p[0], np.clip(p[1], 0, 7), p[2:5], np.clip(p[5], -5, 3), p[6]]; q, th, ps = p[:5], np.exp(p[5]), max(p[6], .02); h = max(np.hypot(q[3], q[4]), 1e-6); m = th/K/h; D = 1/(th*h + ps)
        lens = base*10**(-.4*(light(m, off) + dust + 5*np.log10(100*D) - g0)) if glow else 0.
        R = []; Fs = base
        for (l, tt, f, s), sh in zip(ev.P, ev.S):
            A = ev.mag(q, tt, sh)
            if l == "Gaia G" and glow: Fs = max((A*(f - lens)/s**2).sum()/(A*A/s**2).sum(), 1e-3*base); R.append((f - lens - Fs*A)/s)
            else:                                                       # unmagnified light free, but not negative
                M = np.c_[A, np.ones(len(A))]/s[:, None]; c = np.linalg.lstsq(M, f/s, rcond=None)[0]
                if c[1] < 0: c = np.array([(M[:, 0]*f/s).sum()/(M[:, 0]**2).sum(), 0.])
                R.append(f/s - M @ c)
        a, b = ev.tb(q, t, ev.SA); pn, pe = q[3]/h, q[4]/h; N, E = a*pn + b*pe, a*pe - b*pn; u2 = a*a + b*b
        A = (u2 + 2)/np.sqrt(u2*(u2 + 4) + 1e-12); al = N*np.cos(psi) + E*np.sin(psi)
        shift = th*(Fs*A*(-al/(u2 + 2)) + lens*al)/(Fs*A + lens)
        Y = w/e - shift/e; c = np.linalg.lstsq(B, Y, rcond=None)[0]; R.append(Y - B @ c)
        if parts: return m, D, th, h, lens/base, Fs/base, [float((x**2).sum()) for x in R]
        return np.concatenate(R + [[(p[6] - ps0)/eps, q[3]/.6, q[4]/.6, 20*max(abs(q[2]) - 3, 0), 20*max(q[1] - np.log(700), 0)]])

    rng = np.random.default_rng(seed); S = []
    for sg in (1, -1):
        for k in (.6, 1, 1.6, 2.5):
            for c in (.7, 1.1):
                q = np.array(fj.q); q[2] *= sg; q[3:] *= k; S.append(np.r_[q, np.log(o["thE"]*c), ps0])
        for a in np.arange(0, 2*np.pi, np.pi/4): q = np.array(fj.q); S.append(np.r_[q[:2], sg*q[2], .5*np.cos(a), .5*np.sin(a), np.log(2), ps0])
    for _ in range(nrand):                                              # random starts, so that no better ordinary star is missed
        q = np.array(fj.q); a = rng.uniform(0, 2*np.pi); k = 10**rng.uniform(-1, .3)
        S.append(np.r_[q[0], q[1] + rng.normal()*.3, q[2]*rng.choice([-1, 1])*rng.uniform(.4, 1.6), k*np.cos(a), k*np.sin(a), np.log(rng.uniform(.3, 4)), ps0])
    def best(glow, off, more=()):
        b = None
        for x in list(more) + S:
            try: z = least_squares(model, x, args=(glow, off), x_scale=[5, .2, .1, .1, .1, .2, .1], max_nfev=80)
            except Exception: continue
            if b is None or z.cost < b.cost: b = z
        return b
    d = best(False, 0); out = [("dark", 0, 2*d.cost, *model(d.x, False, 0, True))]
    for off in offsets: z = best(True, off, [d.x]); out.append(("ordinary", off, 2*z.cost, *model(z.x, True, off, True)))
    if verbose:
        print(sid, "dust", dust, [p[0] for p in ev.P] + ["positions"])
        for n, off, c, m, D, th, h, L, F, parts in out:
            print(f"{n + (" twins" if off == "twins" else f" {off} mag fainter" if off else ""):22s}: chi2 {c:.1f} (worse than dark by {c - out[0][2]:.1f}); weight {m:.2f} Suns at {D:.2f} kpc, thE {th:.2f}, piE {h:.2f}; lens gives {100*L:.0f}% of the light, star {100*F:.0f}%; parts {np.round(parts, 1)}", flush=True)
    return out


if __name__ == "__main__": compare(sys.argv[1], float(sys.argv[2]))
