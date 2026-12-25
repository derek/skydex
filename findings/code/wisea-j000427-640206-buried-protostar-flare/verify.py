#!/usr/bin/env python3
"""Recomputes the numbers quoted for WISEA J000427.05+640206.5 from the tables beside this file. Standard library only."""
import csv, math, os, statistics as st
D = os.path.dirname(os.path.abspath(__file__))
T = lambda f: list(csv.DictReader(open(os.path.join(D, f))))
h = [r for r in T("pick_history.csv") if r["W2_mag"]]
Y = [float(r["year"]) for r in h]; F2 = [float(r["mJy_4.6um"]) for r in h]; F1 = [float(r["mJy_3.4um"]) for r in h]
q2 = st.median(f for y, f in zip(Y, F2) if y < 2016.9); q1 = st.median(f for y, f in zip(Y, F1) if y < 2016.9); i = F2.index(max(F2))
print(f"4.6 um: {q2:.2f} mJy before, {F2[i]:.1f} in {Y[i]:.2f}: {F2[i]/q2:.0f} times; 3.4 um: about {F1[i]/q1:.0f} times (many 3.4 um readings before are limits)")
print(f"last quiet visit {Y[i-1]:.2f}, first bright visit {Y[i]:.2f}: {12*(Y[i]-Y[i-1]):.1f} months apart; last visit {Y[-1]:.2f}: {F2[-1]:.2f} mJy")
v = [(float(r["W2_mag"]), float(r["W1_mag"])) for r in h if r["W1_mostly_limits"] == "False"]; mx, my = st.mean(a for a, _ in v), st.mean(b for _, b in v)
print(f"3.4 against 4.6 um: slope {sum((a-mx)*(b-my) for a, b in v)/sum((a-mx)**2 for a, _ in v):.2f} mag per mag (dust: about 1.2 or more)")
n = T("neighbour_control.csv"); print(f"{len(n)} neighbour stars within 200 arcsec: largest change in January 2017 {max(abs(float(r['w2_change_jan_2017'])) for r in n):.2f} mag")
s = T("pick_spherex_readings.csv"); g = lambda k, *w: st.median(float(r[k]) for r in s if r[k] and any(a <= float(r["lam"]) <= b for a, b in w))
print("CO2 ice, 4.235-4.30 um over 4.06-4.18 and 4.42-4.60 um:", "pick %.2f;" % (g("star", (4.235, 4.30))/g("star", (4.06, 4.18), (4.42, 4.6))), "neighbours", " ".join("%.2f" % (g(f"f{k}", (4.235, 4.30))/g(f"f{k}", (4.06, 4.18), (4.42, 4.6))) for k in range(1, 9)))
c = 2.998e14; e = sorted((c/float(r["lam_um"]), float(r["mJy"])*1e-29) for r in T("pick_quiet_spectrum.csv")); tot = 0
for (a, fa), (b, fb) in zip(e, e[1:]):  # power law between neighbouring points
    k = math.log(fb/fa)/math.log(b/a); tot += fa*a*math.log(b/a) if abs(k+1) < 1e-6 else fa*a/(k+1)*((b/a)**(k+1)-1)
L = lambda f, d: f*4*math.pi*(d*3.0857e19)**2/3.828e26
print("quiet light, 3.6 to 350 um: %.1f, %.1f, %.1f solar luminosities at 1.5, 2.3, 2.8 kpc" % tuple(L(tot, d) for d in (1.51, 2.27, 2.82)))
x = lambda l, t: 14388/l/t; R = lambda t: (4.6028/3.3526)**3*math.expm1(x(4.6028, t))/math.expm1(x(3.3526, t)); lo, hi = 150., 3000.
while hi-lo > .1: m = (lo+hi)/2; lo, hi = (m, hi) if R(m) < F1[i]/F2[i] else (lo, m)
u = x(4.6028, lo); fb = F2[i]*1e-29*c/4.6028/(15/math.pi**4*u**4/math.expm1(u)); print(f"peak as a glow of one temperature, {lo:.0f} K: {fb/tot:.1f} times all the quiet light; whatever its colour, at least {F2[i]*1e-29*c/4.6028/.736/tot:.1f} times")
