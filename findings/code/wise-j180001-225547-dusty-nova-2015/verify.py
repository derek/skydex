"""Recompute the numbers quoted for WISE J180001.93-225547.3 and WISE J172821.43-341846.87 from the attached tables (standard library only)."""
from pathlib import Path
import csv, math, statistics as st
here = Path(__file__).parent
rows = lambda n: list(csv.DictReader(open(here / n)))
Z = {"3.4 um": 309.54, "4.6 um": 171.79}  # Jy at magnitude 0 (WISE)
LAM = {"3.4 um": 3.3526, "4.6 um": 4.6028}


def temperature(w1, w2):
    """Black-body temperature that gives this pair of magnitudes, with no dust correction."""
    want = Z["3.4 um"] * 10 ** (-.4 * w1) / (Z["4.6 um"] * 10 ** (-.4 * w2))
    b = lambda l, t: l ** -3 / (math.exp(14387.77 / (l * t)) - 1)
    lo, hi = 100., 20000.
    for _ in range(80):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if b(LAM["3.4 um"], t) / b(LAM["4.6 um"], t) < want else (lo, t)
    return t


for f, name in (("sagittarius_2015_history.csv", "WISE J180001.93-225547.3"), ("scorpius_2017_history.csv", "WISE J172821.43-341846.87")):
    t = rows(f); print("\n" + name)
    for b in sorted({r["band"] for r in t}):
        g = [r for r in t if r["band"] == b and r["kind"] in ("detected", "saturated")]; u = [r for r in t if r["band"] == b and r["kind"] == "upper limit"]
        if g:
            p = min(g, key=lambda r: float(r["magnitude"])); q = max(g, key=lambda r: float(r["year"]))
            print(f"  {b}: brightest {float(p['magnitude']):.2f} in {float(p['year']):.2f}, last seen {float(q['magnitude']):.2f} in {float(q['year']):.2f}; not seen in", [f"{float(r['year']):.2f} (>{float(r['magnitude']):.1f})" for r in u])
    w = {b: {r["year"]: float(r["magnitude"]) for r in t if r["band"] == b and r["kind"] in ("detected", "saturated")} for b in Z}
    for y in sorted(w["3.4 um"]):
        a, b = w["3.4 um"][y], w["4.6 um"][y]
        print(f"  {float(y):.2f}: 3.4 um {a:.2f}, 4.6 um {b:.2f}, {Z['4.6 um']*10**(-.4*b):.3g} Jy at 4.6 um, black body {temperature(a, b):.0f} K")
s = {(r["band"], r["date"]): float(r["magnitude"]) for r in rows("sagittarius_2015_history.csv")}
v = lambda b, d: s[(b, d)]
print(f"\nPick: J-Ks {v('J (1.25 um)','2015-09-23')-v('Ks (2.15 um)','2015-09-23'):.1f} on 2015-09-23 and {v('J (1.25 um)','2018-09-06')-v('Ks (2.15 um)','2018-09-06'):.1f} on 2018-09-06")
print(f"Pick: 0.88 um light fell by more than {v('z (0.88 um)','2015-09-02')-v('z (0.88 um)','2015-05-28'):.1f} mag between 2015-05-28 and 2015-09-02")
print(f"Pick: 0.63 um light rose by more than {v('r (0.63 um)','2013-07-29')-v('r (0.63 um)','2015-05-13'):.1f} mag between 2013-07-29 and 2015-05-13")
e = [float(r[k]) for r in rows("empty_spot_control.csv") for k in r if k.startswith("empty")]
print(f"\nEmpty spots: {len(e)} fits, {sum(abs(x) > 3 for x in e)} beyond 3 sigma, highest {max(e):+.1f}, lowest {min(e):+.1f}")
n = rows("neighbour_control.csv")
for f in sorted({r["field"] for r in n}):
    c = [float(r["change_at_outburst"]) for r in n if r["field"] == f]; print(f"Neighbours of the {f}: {len(c)} stars, median change {st.median(c):+.3f} mag, largest {max(c, key=abs):+.2f}")
print("\nFade beside known novae (years after brightest, mag lost at 3.4 um, colour):")
for k in dict.fromkeys(r["object"] for r in rows("fade_beside_known_novae.csv")): print(" ", k, [(r["years_after_brightest"], r["fade_3.4um"], r["colour_3.4_minus_4.6"]) for r in rows("fade_beside_known_novae.csv") if r["object"] == k])
p = rows("patches.csv")
for k in ("main", "bonus"): q = [r for r in p if r["set"] == k]; print(f"{k}: {len(q)} patches, {sum(int(float(r['stars'])) for r in q):,} stars")
