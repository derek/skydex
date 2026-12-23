"""Compare the May 2015 slow mover with orbits listed by shape only (no position on orbit published).

  python3 match_listed_orbits.py positions.csv catalog.csv out.csv

For every listed orbit, slide the object along the orbit, and find the place that best fits the measured
track. Reports, per orbit, the offset at mid-track and the leftover motion across the track after that offset
is removed. Two-body, heliocentric; Earth from a short solar series (good to about 2e-4 au, i.e. about 1 arcsec here),
with the observer placed at Cerro Tololo. Needs numpy only.
"""
import csv, sys
import numpy as np
R = np.radians
EPS = R(23.4392911)

def earth(mjd):
    """Heliocentric J2000 ecliptic position of the observer (au)."""
    T = (mjd + 69.184/86400 - 51544.5) / 36525.0
    L = 280.46646 + 36000.76983*T + 0.0003032*T*T
    M = R(357.52911 + 35999.05029*T - 0.0001537*T*T)
    C = (1.914602-0.004817*T)*np.sin(M) + (0.019993-0.000101*T)*np.sin(2*M) + 0.000289*np.sin(3*M)
    e = 0.016708634 - 0.000042037*T
    r = 1.000001018*(1-e*e)/(1+e*np.cos(M+R(C)))
    lon = R(L + C - 1.397*T)                         # mean equinox of date -> J2000
    p = -np.array([r*np.cos(lon), r*np.sin(lon), 0*r])
    gst = R(280.46061837 + 360.98564736629*(mjd-51544.5)); th = gst + R(-70.80653)   # Cerro Tololo
    la = R(-30.16606); k = 6378.137/149597870.7
    q = k*np.array([np.cos(la)*np.cos(th), np.cos(la)*np.sin(th), np.sin(la)+0*th])
    return p + np.array([q[0], q[1]*np.cos(EPS)+q[2]*np.sin(EPS), -q[1]*np.sin(EPS)+q[2]*np.cos(EPS)])

def helio(a, e, i, node, peri, M):
    E = M + e*np.sin(M)
    for _ in range(60): E = E - (E-e*np.sin(E)-M)/(1-e*np.cos(E))
    x, y = a*(np.cos(E)-e), a*np.sqrt(1-e*e)*np.sin(E)
    cw, sw, cn, sn, ci, si = np.cos(peri), np.sin(peri), np.cos(node), np.sin(node), np.cos(i), np.sin(i)
    return np.array([(cw*cn-sw*sn*ci)*x+(-sw*cn-cw*sn*ci)*y, (cw*sn+sw*cn*ci)*x+(-sw*sn+cw*cn*ci)*y, sw*si*x+cw*si*y])

def radec(v):
    y, z = v[1]*np.cos(EPS)-v[2]*np.sin(EPS), v[1]*np.sin(EPS)+v[2]*np.cos(EPS)
    return np.degrees(np.arctan2(y, v[0])) % 360, np.degrees(np.arctan2(z, np.hypot(v[0], y)))

def main(pos, cat, out):
    P = list(csv.DictReader(open(pos)))
    t = np.array([float(p['mjd']) for p in P]); ra = np.array([float(p['ra']) for p in P]); de = np.array([float(p['dec']) for p in P])
    t0 = t.mean(); ob = earth(t); cd = np.cos(R(de.mean()))
    def resid(el, M0):
        a, e, i, n, w = el; mm = 0.01720209895/a**1.5
        v = lambda lt: helio(a, e, i, n, w, np.asarray(M0)[..., None] + mm*(t-t0-lt)) - ob.reshape((3,)+(1,)*np.ndim(M0)+(-1,))
        x = v(0.0); x = v(np.linalg.norm(x, axis=0)*0.0057755183)
        A, D = radec(x)
        return ((A-ra+180) % 360-180)*cd*3600, (D-de)*3600, np.linalg.norm(x, axis=0)
    rows = []
    for c in csv.DictReader(open(cat)):
        try: el = (float(c['a_au']), float(c['e']), R(float(c['i_deg'])), R(float(c['node_deg'])), R(float(c['peri_deg'])))
        except ValueError: continue
        if not el[1] < 1: continue
        lo, hi = 0, 2*np.pi
        for k in range(9):                                # zoom in on the best place along the orbit
            n = 721 if k == 0 else 41; g = np.linspace(lo, hi, n); x, y, _ = resid(el, g)
            s = np.hypot(x.mean(1), y.mean(1)); b = g[s.argmin()]; w = (hi-lo)/(n-1)*3; lo, hi = b-w, b+w
        x, y, d = resid(el, b); 
        dx, dy = np.polyfit(t-t0, x, 1)[0], np.polyfit(t-t0, y, 1)[0]
        rows.append((c['id'], float(np.hypot(x.mean(), y.mean())), float(np.hypot(dx, dy)*np.ptp(t)), float(d.mean()), np.degrees(b) % 360))
    rows.sort(key=lambda r: r[1])
    with open(out, 'w', newline='') as f:
        w = csv.writer(f); w.writerow('id offset_arcsec motion_mismatch_arcsec_over_track distance_au mean_anomaly_deg_at_mid_track'.split())
        for r in rows: w.writerow([r[0]]+[f'{v:.3f}' for v in r[1:]])
    print(len(rows), 'orbits tested')
    for r in rows[:12]: print('%s  offset %.1f"  motion mismatch %.2f"  distance %.2f au  M %.3f' % r)
if __name__ == '__main__': main(*sys.argv[1:4])
