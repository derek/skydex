"""Recomputes the numbers of four-fading-blue-stars-m83-ngc6946-ic5332 from the tables beside it (standard library only)."""
import csv, os, statistics as st
H = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: list(csv.DictReader(open(os.path.join(H, f))))
B = rd('four_stars_hubble_brightness.csv')
for s in ('M83b', 'M83a', 'N6946b', 'IC5332'):
    q = sorted((float(r['year']), float(r['mag_ab'])) for r in B if r['star'] == s and r['filter'] == 'F814W' and r['mag_ab'])
    y0, a = min(q, key=lambda t: t[1]); y1, b = q[-1]
    n = [float(r['rel']) for r in rd('neighbour_stars.csv') if r['star'] == s and r['rel']]
    print(f'{s}: F814W {a:.2f} in {y0:.1f}, {b:.2f} in {y1:.1f}, {100 * 10 ** (-.4 * (b - a)):.0f}% of the light left; {len(n)} neighbours, median ratio {st.median(n):.2f}, {sum(x < .5 for x in n)} below half')
