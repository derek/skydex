#!/usr/bin/env python3
"""Recomputes the numbers quoted for WISEA J043044.23+355951.0 from the tables beside this file. Standard library only."""
import csv, math, os, statistics as st
D = os.path.dirname(os.path.abspath(__file__))
T = lambda f: list(csv.DictReader(open(os.path.join(D, f))))
h = T("pick_history.csv"); Y = [float(r["year"]) for r in h]; F = [float(r["mJy_4.6um"]) for r in h]
S = [r["source"].startswith("SPHEREx") for r in h]
def quiet(a, b): return st.median(f for y, f in zip(Y, F) if a < y < b)
def peak(a, b): return max((f, y) for y, f in zip(Y, F) if a < y < b)
q1, q2 = quiet(2014, 2016), quiet(2019.5, 2020.5); p1, p2 = peak(2016, 2019), peak(2021, 2024)
print(f"4.6 um quiet: {q1:.0f} mJy (2014-15), {q2:.0f} (2019-20)")
print(f"flare 1: {p1[0]:.0f} mJy in {p1[1]:.2f}, {p1[0]/q1:.1f} times; flare 2: {p2[0]:.0f} mJy in {p2[1]:.2f}, {p2[0]/q2:.1f} times; {p2[1]-p1[1]:.1f} years apart")
print("SPHEREx:", ", ".join(f"{f:.0f} mJy in {y:.2f}" for y, f, s in zip(Y, F, S) if s))
w1 = [float(r["W1_mag"]) for r, s in zip(h, S) if not s]; w2 = [float(r["W2_mag"]) for r, s in zip(h, S) if not s]
mx, my = st.mean(w2), st.mean(w1); print(f"W1 against W2: slope {sum((a-mx)*(b-my) for a, b in zip(w2, w1))/sum((a-mx)**2 for a in w2):.2f} (dust gives clearly more than 1)")
s = [(float(r["lam"]), float(r["year"]), float(r["star"])) for r in T("pick_spherex_readings.csv") if r["star"]]
print("August 2026 against 2025.67-2026.14:")
for a, b in ((2.0, 2.45), (2.45, 2.7), (3.6, 3.85), (3.85, 4.15), (4.35, 4.6), (4.75, 5.02)):
    # straight line in log brightness, one shared slope, two levels
    L = [(l-(a+b)/2, math.log(f)) for l, y, f in s if a <= l <= b and y < 2026.3 and f > 0]; H = [(l-(a+b)/2, math.log(f)) for l, y, f in s if a <= l <= b and 2026.5 < y < 2026.72 and f > 0]
    m = lambda g, i: st.mean(v[i] for v in g); sxy = sum((x-m(g, 0))*(z-m(g, 1)) for g in (L, H) for x, z in g); sxx = sum((x-m(g, 0))**2 for g in (L, H) for x, _ in g); k = sxy/sxx
    print(f"  {a}-{b} um: {math.exp(m(H, 1)-m(L, 1)-k*(m(H, 0)-m(L, 0))):.2f} times")
print("  dust alone, matching 2.3 times at 4.5 um, would give 4.0 to 6.4 times at 2.2 um (A4.5/AK of 0.6 to 0.45)")
def bursts(m):  # rises of 1.5 mag above the quiet level, separated by a return to it
    v = sorted(m)[len(m)//2:]; b = st.median(v); on = n = 0
    for x in m:
        if not on and x < b-1.5: on, n = 1, n+1
        elif on and x > b-.6: on = 0
    return n
C = {}
for r in T("control_histories.csv"): C.setdefault(r["ID"], []).append(float(r["w2"]))
o = [bursts(v) for k, v in C.items() if k != "D1435"]; print(f"{sum(n >= 2 for n in o)} of {len(o)} other strongly variable young stars had two or more flares above 1.5 mag; the pick had {bursts(C['D1435'])} up to 2024")
c = T("rhythm_test_168_young_stars.csv"); p = next(r for r in c if r["ID"] == "D1435"); print(f"best single wave, 2014-2024: {float(p['p1']):.0f} days, explains {100*float(p['r1']):.0f}%")
