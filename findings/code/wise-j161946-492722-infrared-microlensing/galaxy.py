"""Weigh the lens: brightness-curve solutions joined with a simple Milky Way model (disc stars, dust, dead stars)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, lensmodel as L
from astropy.coordinates import SkyCoord; import astropy.units as U
P = np.loadtxt('data/posterior.csv', delimiter=',') ; dust = np.loadtxt('data/dust.csv', delimiter=',', skiprows=1); rd, ek = dust.T
def pc(x, w=None):
    w = np.ones(len(x)) if w is None else w; i = np.argsort(x); return np.round(np.interp([.025, .16, .5, .84, .975], np.cumsum(w[i])/w.sum(), x[i]), 3).tolist()
c = SkyCoord(L.a0*U.deg, L.d0*U.deg); g = c.galactic; lo, b = g.l.rad, g.b.rad
pa = c.position_angle(SkyCoord(g.l, g.b+.01*U.deg, frame='galactic').icrs).rad
R0, V0 = 8.2, 233.
def gal(D):
    X = R0-D*np.cos(b)*np.cos(lo); Y = D*np.cos(b)*np.sin(lo); return np.hypot(X, Y), D*np.sin(b)+.02, X, Y
def dens(D): R, z, _, _ = gal(D); return np.exp(-(R-R0)/2.6)*(np.exp(-abs(z)/.3)+.12*np.exp(-abs(z)/.9))
def pmgal(D):
    R, z, X, Y = gal(D); vt = V0-12; vx, vy, vz = vt*Y/R-11.1, vt*X/R-(V0+12.24), -7.25   # towards centre, towards rotation, north
    return (-vx*np.sin(lo)+vy*np.cos(lo))/(4.74*D), (vz*np.cos(b)-np.sin(b)*(vx*np.cos(lo)+vy*np.sin(lo)))/(4.74*D)
def lb2ne(ml, mb): return mb*np.cos(pa)+ml*np.cos(pa+np.pi/2), mb*np.sin(pa)+ml*np.sin(pa+np.pi/2)
AK = lambda D: np.interp(D, np.r_[0, rd, rd[-1]+4], np.r_[0, ek, ek[-1]+.3])
MASS = np.log([.08, .1, .15, .2, .3, .4, .5, .6, .7, .8, .9, 1, 1.1, 1.2, 1.35, 1.5, 1.8, 2.1, 3, 8]); MI = [15.5, 13.3, 11.4, 10.6, 9.5, 8.6, 7.7, 6.9, 6.3, 5.7, 5.1, 4.6, 4.2, 3.9, 3.3, 2.8, 2.0, 1.4, .2, -2]
def go(n=600000, seed=11, src_pm=True, verbose=True):
    rng = np.random.default_rng(seed); x = P[rng.integers(len(P), size=n)]; tE = np.exp(x[:, 1])/365.25; pN, pE = x[:, 3], x[:, 4]; pi = np.hypot(pN, pE)
    DS = rng.uniform(2, 16, n); DL = rng.uniform(.02, 1, n)*DS
    MK = 10.42-AK(DS)-5*np.log10(DS*100); w = dens(DS)*DS**2*10**(.32*MK)*(MK > -7.3)*(MK < -1)*DS
    sN, sE = lb2ne(*pmgal(DS)); s2 = (27/(4.74*DS))**2; e2 = .95**2 if src_pm else 1e4
    k = 1/e2+1/s2; mN, mE = (-8.162/e2+sN/s2)/k, (-4.960/e2+sE/s2)/k; w = w*np.exp(-.5*((-8.162-sN)**2+(-4.96-sE)**2)/(e2+s2))/(e2+s2)
    muN, muE = rng.normal(mN, k**-.5), rng.normal(mE, k**-.5)
    pr = 1/DL-1/DS; th = pr/pi; M = th/(8.144*pi); mu = th/tE; vN, vE = -(L._v@L.N)*365.25, -(L._v@L.E)*365.25
    lN, lE = muN+mu*pN/pi+pr*vN, muE+mu*pE/pi+pr*vE; tN, tE_ = lb2ne(*pmgal(DL)); dl2 = (30/(4.74*DL))**2
    f = np.exp(-.5*((lN-tN)**2+(lE-tE_)**2)/dl2)/dl2; lm = np.log(M)
    star = np.where(M < .01, 0, np.where(M < .08, (np.maximum(M, 1e-9)/.08)**-.3*.16**-1.3, np.where(M < .5, (M/.5)**-1.3, np.where(M < 1, (M/.5)**-2.3, 2**-2.3*M**-4.5))))*M*(M < 8)
    gs = lambda m, s, k_: k_*np.exp(-.5*((lm-np.log(m))/s)**2)/s/2.507
    G = np.where(pr > 0, dens(DL)*DL**4*mu**4*tE**2/pi*f*w, 0)
    MI_ = np.interp(lm, MASS, MI, left=17)
    return dict(M=M, DL=DL, DS=DS, mu=mu, th=th, G=G, pi=pi, star=star, WD=gs(.62, .17, .24), NS=gs(1.4, .12, .018), BH=gs(9, .45, .0025), MI=MI_, DM=5*np.log10(DL*100), AK=AK(DL), sepN=lN-muN, sepE=lE-muE)
def report(o, lims=((22., 7.), (21., 7.), (22., 10.))):
    al = o['star']+o['WD']+o['NS']+o['BH']; W = o['G']*al; print('effective draws', round(W.sum()**2/(W**2).sum()))
    for k in ('M', 'DL', 'DS', 'mu', 'th'): print(' ', k, pc(o[k], W))
    print('  before visible-light limit:', {k: round(float((o['G']*o[k]).sum()/W.sum()), 3) for k in ('star', 'WD', 'NS', 'BH')})
    for lim, ex in lims:
        ok = o['MI']+o['DM']+ex*o['AK'] > lim; T = (o['G']*(o['star']*ok+o['WD']+o['NS']+o['BH'])).sum()
        print(f'  i fainter than {lim}, A_i={ex} A_K: living star allowed {((o["G"]*o["star"]*ok).sum()/(o["G"]*o["star"]).sum()):.3f};', {k: round(float((o['G']*o[k]*(ok if k == 'star' else 1)).sum()/T), 3) for k in ('star', 'WD', 'NS', 'BH')}, 'M', pc(o['M'], o['G']*(o['star']*ok+o['WD']+o['NS']+o['BH'])))
    print('  weight-blind (every log mass equally common): M', pc(o['M'], o['G']), 'DL', pc(o['DL'], o['G']), 'thE', pc(o['th'], o['G']))

if __name__ == '__main__': report(go())
