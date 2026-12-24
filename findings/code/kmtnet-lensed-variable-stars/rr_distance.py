"""How far is an RR Lyrae star, compared with the other RR Lyrae stars in the same direction?

  LENS_DIR=/tmp/lens python3 rr_distance.py            (after run_all.py, which downloads the OGLE lists)

Uses mean I and V magnitudes and periods of the OGLE Collection of Variable Stars and a dust-free brightness W = I - R (V - I),
with the slope -1.132 log P for ordinary (RRab) stars. The neighbours within 0.4 degrees are taken to be 8.2 kpc away on average.
"""
import os, numpy as np, pandas as pd
import run_all as RA

if __name__ == "__main__":
    V = RA.variables(); L = []
    for l in open(RA.W + "/ocvs/rrlyr_RRab.dat"):
        w = l.split(); L.append((w[0], RA.num(w[1]), RA.num(w[2]), RA.num(w[3])))
    r = pd.DataFrame(L, columns=["vid", "Im", "Vm", "P"]).merge(V[["vid", "vra", "vdec"]], on="vid"); s = r[r.vid == "OGLE-BLG-RRLYR-23912"].iloc[0]
    n = r[(np.hypot((r.vra - s.vra)*np.cos(np.radians(s.vdec)), r.vdec - s.vdec) < .4) & r.Vm.notna() & (r.vid != s.vid)]
    for R in (1.0, 1.217, 1.45, 1.55):
        mu = lambda x: x.Im - R*(x.Vm - x.Im) + 1.132*np.log10(x.P); d = mu(n) - np.median(mu(n)); m = mu(s) - np.median(mu(n)); lo, hi = np.percentile(d, [16, 84])
        print(f"R={R}: {m:.2f} mag beyond the median of {len(n)} neighbours (largest neighbour {d.max():.2f}); distance {8.2*10**(m/5):.1f} kpc, range {8.2*10**((m - hi)/5):.1f} to {8.2*10**((m - lo)/5):.1f}")
