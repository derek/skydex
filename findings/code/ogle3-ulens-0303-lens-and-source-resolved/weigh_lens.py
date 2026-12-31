"""Weight of the lens from the published flare length and the measured motion between the two stars."""
import numpy as np
rg = np.random.default_rng(1); n = 200000
def split(m, lo, hi): z = rg.normal(size=n); return m+np.where(z < 0, lo, hi)*z
K = 8.144                                               # mas per Sun
plx = rg.normal(2.172, .269, n); mu = rg.normal(20.27, .33, n); tE = split(37.66, 9.00, 10.49)       # Gaia DR4; Euclid minus 2007; Wyrzykowski et al. 2015 (days)
M = (mu*tE/365.25)**2/(K*(plx-.12)); print('Suns:', np.percentile(M[(plx > .5) & (tE > 0)], [2.5, 16, 50, 84, 97.5]).round(2))
