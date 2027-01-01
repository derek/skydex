"""HD 18955: recomputes the numbers of the entry from the tables beside it (about 20 seconds).
Needs numpy, scipy, pandas, astropy, rebound, reboundx. `python3 analysis.py --refit` also runs the fit again (minutes)."""
import json, os, sys, numpy as np, pandas as pd
from multiprocessing import Pool
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import trio as T, clock
F = json.load(open(os.path.join(here, 'fits.json')))

def chi(p, cfg):
    R = T.parts(p, cfg); return {k: [round(float(np.sum(v**2)), 1), len(v)] for k, v in R.items()}

def utc(t):
    from astropy.time import Time
    return Time(t + 2450000, format='jd', scale='tdb').utc.strftime('%Y-%m-%d %H:%M')

def main():
    cfg = F['config']; cfg['sig'] = {int(k): v for k, v in cfg['sig'].items()}; p = np.array(F['best'])
    if '--refit' in sys.argv:
        with Pool() as pool: p, c, err, _, _ = T.fit(p, cfg, pool, iters=8, verbose=True)
    q = dict(zip(T.NAMES, p)); out = {'parameters': q, 'chi2_and_points': chi(p, cfg)}
    # the eclipse clock
    X = T.run(q, T.ALL); mid = T.midtimes(q, X)[:, 0]; steady = (mid[3] - mid[0]) / 67
    out['mid_eclipse_bjd_minus_2450000'] = mid.round(5).tolist()
    out['steady_clock_days'] = steady; out['sector31_minutes_off_steady_clock'] = (mid[1] - mid[0] - 17 * steady) * 1440
    out['gap_between_the_two_kinds_days'] = [mid[2] - mid[1], mid[4] - mid[3]]
    # blind test: the same model fitted without the two sector 31 eclipses
    b = clock.allecl(np.array(F['without_sector31']), 9100, 9200); b = b[b.n == 0].sort_values('kind').t.values
    out['forecast_minus_measured_sector31_minutes'] = ((b - mid[1:3]) * 1440).round(2).tolist()
    # Gaia visits with and without the sway of the pair
    _, qq, XX, c, r = T.parts(p, cfg, full=True); g = XX[T.i3:]; S, C = np.sin(T.GA.psi.values), np.cos(T.GA.psi.values); w = 1 / np.hypot(T.GA.err.values, .03)
    bary = (q['m1'] * g[:, 0, :2] + q['m2'] * g[:, 1, :2]) / (q['m1'] + q['m2']); al3 = q['plx'] * (bary[:, 0] * C + bary[:, 1] * S); yr = T.GA.yr.values
    M = np.column_stack([S, C, yr * S, yr * C, T.GA.pf.values]); _, r0 = T.lin(M, r + al3, w); M1 = np.column_stack([M, al3]); c1, r1 = T.lin(M1, r + al3, w)
    sc = np.sqrt(np.linalg.inv((M1 * w[:, None]).T @ (M1 * w[:, None]))[-1, -1])
    out['gaia'] = {'visits': len(w), 'chi2_pair_only': float(np.sum((r0 * w)**2)), 'chi2_with_third_body': float(np.sum((r1 * w)**2)), 'rms_pair_only_mas': float(r0.std()), 'rms_with_third_body_mas': float(r1.std()), 'size_of_sway_over_model': [float(c1[-1]), float(sc)]}
    out['third_body_jupiters'] = q['m3'] * T.MJ; out['third_body_e'] = q['h3']**2 + q['k3']**2
    i1, i3, d = np.radians(q['inc']), np.radians(q['inc3']), np.radians(q['Om'] - q['Om3'])
    out['tilt_between_orbits_deg'] = float(np.degrees(np.arccos(np.cos(i1) * np.cos(i3) + np.sin(i1) * np.sin(i3) * np.cos(d))))
    json.dump(out, open(os.path.join(here, 'results.json'), 'w'), indent=1)
    n = clock.allecl(p, 11380, 13000).sort_values('t'); n = n[n.t > 11405]; n['hidden'] = n.kind.map({0: 'star A (12%)', 1: 'star B (6%)'}); n['utc_barycentric'] = [utc(t) for t in n.t]
    n.rename(columns={'n': 'orbit', 't': 'bjd_tdb_minus_2450000'})[['orbit', 'hidden', 'bjd_tdb_minus_2450000', 'utc_barycentric']].round(5).to_csv(os.path.join(here, 'next_eclipses.csv'), index=False)
    print(json.dumps(out, indent=1)); print(n.head(6).to_string())
if __name__ == '__main__': main()
