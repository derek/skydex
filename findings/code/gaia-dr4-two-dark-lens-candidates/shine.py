"""Would the lens be seen if it were an ordinary star? Run after one_star.py for the same star.

python3 shine.py 2929944672635931264 0.34     (second number: dust dimming in G at the lens, in magnitudes)
Each solution of the joint fit gives a weight and a distance. A main-sequence star of that weight is put at that distance
and its light is compared with (a) all the light Gaia sees and (b) the part of it that was not magnified.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
C = os.environ.setdefault("LENS4", os.path.abspath("lens_data"))
import numpy as np
MASS = [.1, .15, .2, .3, .4, .5, .6, .7, .8, .9, 1, 1.1, 1.2, 1.35, 1.5, 1.8, 2.1, 2.5, 3, 5, 10]            # Suns
ABSG = [14.5, 12.9, 12, 10.8, 9.8, 8.8, 7.9, 7.1, 6.3, 5.5, 4.8, 4.4, 4, 3.4, 2.8, 2, 1.4, .9, .2, -1, -2.8]     # rounded main-sequence values


def absg(m): return np.interp(np.log(np.clip(m, .1, 10)), np.log(MASS), ABSG)


if __name__ == "__main__":
    import run, extra
    sid, dust = sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else .4
    r = run.m.loc[sid]; z = np.load(f"{C}/vet/{sid}.npz"); X, th = z["X"], z["th"]; h = np.hypot(X[:, 3], X[:, 4]); m = th/8.144/h
    ev = run.weigh_event(sid, extra=extra.both(sid), verbose=True)[1]; rng = np.random.default_rng(5)
    ps = np.clip(rng.normal(r.paczynski3_varpi_source, r.paczynski3_varpi_source_error, len(m)), .08, None); D = 1/(th*h + ps)
    spare = []
    for q in X:
        c = ev.phot(q, True)[1][0]; spare.append(max(1 - c[0]/c[1], .1))
    for name, k, off in (("one star", m, 0), ("two equal stars", m/2, -.753)):
        f = 10**(-.4*(absg(k) + off + 5*np.log10(D*100) + dust - r.phot_g_mean_mag))
        print(f"{name}: light over all light seen, median {np.median(f):.2f}; fits in the unmagnified light in {100*(f <= spare).mean():.1f}% of solutions; fits even as all the light in {100*(f <= 1).mean():.1f}%")
    print(f"distance {np.median(D):.2f} kpc ({np.percentile(D, 16):.2f} to {np.percentile(D, 84):.2f})")
