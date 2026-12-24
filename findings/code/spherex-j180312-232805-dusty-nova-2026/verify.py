"""Recompute the numbers quoted for SPHEREx J180312.96-232805.4 from the attached tables (standard library only)."""
from pathlib import Path
import csv, math, statistics as st
here = Path(__file__).parent
rows = lambda n: list(csv.DictReader(open(here / n)))
R = [r for r in rows("sagittarius_light_all_readings.csv") if not r["note"].strip()]
for r in R:
    r["t"], r["lam"], r["F"] = float(r["mjd"]), float(r["wavelength_um"]), float(r["brightness_mJy"])
VISITS = {"August-September 2025": (60900, 61000), "March-April 2026": (61100, 61140), "August-September 2026": (61270, 61290), "22 September 2026": (61300, 61310)}
print(len(R), "readings in", len({r["picture"] for r in R}), "pictures")
med = {}
for n, (a, b) in VISITS.items():
    g = [r for r in R if a < r["t"] < b]; q = [r["F"] for r in g if 4.0 <= r["lam"] <= 5.05]
    med[n] = st.median(q)
    print(f"{n}: {g[0]['date']} to {g[-1]['date']}, {len(g)} readings; 4.0-5.05 um median {med[n]:.0f} mJy, range {min(q):.0f} to {max(q):.0f} ({len(q)} readings)")
a, b, c = [med[k] for k in list(VISITS)[:3]]
print(f"rise at 4 to 5 um: {b/a:.0f} times; fade by September 2026: {b/c:.1f} times")
near = lambda v, l: min((r for r in R if VISITS[v][0] < r["t"] < VISITS[v][1]), key=lambda r: abs(r["lam"] - l))
mag = lambda f, zero: -2.5 * math.log10(f / 1000 / zero)
k = near("March-April 2026", 2.153); m = near("March-April 2026", 4.6165)
print(f"K about {mag(k['F'], 666.7):.1f} on {k['date']}; 4.6 um about {mag(m['F'], 171.79):.1f} on {m['date']}")


def line(v, l0, width=.14, core=.028):
    """Reading nearest the line against a straight line (log-log) through its neighbours in wavelength."""
    p = near(v, l0); q = [r for r in R if VISITS[v][0] < r["t"] < VISITS[v][1] and core * l0 < abs(r["lam"] - l0) < width * l0 and r["F"] > 0]
    x = [math.log(r["lam"]) for r in q]; y = [math.log(r["F"]) for r in q]; mx, my = st.mean(x), st.mean(y)
    s = sum((i - mx) * (j - my) for i, j in zip(x, y)) / sum((i - mx) ** 2 for i in x); e = lambda i: my + s * (i - mx)
    return p, p["F"] / math.exp(e(math.log(p["lam"]))), st.pstdev([j - e(i) for i, j in zip(x, y)])


for n, l in (("Paschen beta", 1.2818), ("Paschen alpha", 1.8751), ("Brackett alpha", 4.0523)):
    for v in ("March-April 2026", "August-September 2026"):
        p, x, s = line(v, l)
        if p["F"] > 5: print(f"{n}, {v}: {p['F']:.0f} mJy at {p['lam']:.3f} um, {x:.2f} times its neighbours (scatter {100*s:.0f}%)")
print("growth in spring 2026, same colour:")
for x, y in ((3.7686, 3.7362), (2.4406, 2.4202), (4.3973, 4.4222), (1.6312, 1.6358)):
    p, q = near("March-April 2026", x), near("March-April 2026", y)
    print(f"  {p['lam']:.2f} um: {p['F']:.0f} mJy on {p['date']}, {q['F']:.0f} mJy on {q['date']}")
N = rows("neighbour_control.csv")
print("neighbour stars, median brightness in the same pictures, March 2026 and August 2026 against 2025:")
for n in sorted({r["allwise_star"] for r in N}):
    f = [st.median(float(r["aperture_mJy"]) for r in N if r["allwise_star"] == n and a < float(r["mjd"]) < b) for a, b in ((60900, 61000), (61100, 61140), (61270, 61310))]
    print(f"  {n}: {f[1]/f[0]:.2f}, {f[2]/f[0]:.2f}")
P = rows("candidates_920.csv")
print(len(rows("spherex_pictures.csv")), "pictures searched;", len(P), "spots followed;", {k: sum(r["result"] == k for r in P) for k in ("kept", "known", "ruled_out", "scored")})
