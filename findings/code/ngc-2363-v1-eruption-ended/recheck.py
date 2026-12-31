"""Recomputes the numbers of ngc-2363-v1-eruption-ended from the tables beside it (standard library only)."""
import csv, math, os, statistics as st
H = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: list(csv.DictReader(open(os.path.join(H, f))))
v = [r for r in rd('v1_hubble_brightness.csv') if r['use'] == 'True' and r['mag_ab']]
def m(filt, y0, y1):
    return st.mean(float(r['mag_ab']) for r in v if r['filter'] in filt and y0 < float(r['year']) < y1)
left = lambda a, b: 10 ** (-.4 * (b - a))
for name, f, a, b in (('F814W', ['F814W'], (2006, 2007), (2015, 2016)), ('F555W', ['F555W'], (2006, 2007), (2015, 2016)), ('F336W', ['F336W'], (2001, 2002), (2023, 2024))):
    x, y = m(f, *a), m(f, *b)
    print(f'{name}: {x:.2f} in {a[0]}, {y:.2f} in {b[0]}, {100 * left(x, y):.1f}% of the light left')
f06, f15 = 10 ** (-.4 * (m(['F814W'], 2006, 2007) - 23.9)), 10 ** (-.4 * (m(['F814W'], 2015, 2016) - 23.9))
print(f'light in F814W: {f06:.0f} uJy in 2006, {f15:.1f} uJy in 2015; a star still in eruption would be {f06 - f15:.0f} uJy above the later level')
for r in rd('v1_panstarrs_differences.csv'):
    if r['filter'] in 'zy' and float(r['error_ujy']) < 20:
        print(f"Pan-STARRS {r['filter']} {float(r['year']):.2f}: {float(r['flux_above_later_years_ujy']):+.0f} +- {float(r['error_ujy']):.0f} uJy above the later level")
n = [float(r['rel']) for r in rd('neighbour_stars.csv') if r['star'] == 'V1' and r['rel'] and float(r['f1']) > 175 / 1.6 / 15]
print(f'{len(n)} neighbour stars, F814W 2015 against 2006: median {st.median(n):.2f}, lowest {min(n):.2f}')
