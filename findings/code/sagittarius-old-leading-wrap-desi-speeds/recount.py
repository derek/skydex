"""Recounts the stars on the shared run of speeds. Needs no packages."""
import csv, os, statistics as st
here = os.path.dirname(os.path.abspath(__file__))
read = lambda f: list(csv.DictReader(open(os.path.join(here, f))))
run = lambda ra: 213.704 + 21.012 * (ra - 55) / 10   # km/s, fitted to DESI stars at RA 40 to 75
WIDTH = 2 * 42.07                                    # twice the fitted spread, km/s

def count(rows, lo, hi):
    rows = [(float(r["ra"]), float(r["speed"]), r["group"]) for r in rows]
    rows = [r for r in rows if lo <= r[0] <= hi]
    on = lambda g: [abs(v - run(ra)) < WIDTH for ra, v, k in rows if k == g]
    a, b = on("stream_motion"), on("comparison")
    return sum(a), len(a), len(a) * sum(b) / len(b), len(b)

desi, sdss = read("desi.csv"), read("sdss.csv")
for name, rows, lo, hi in (("DESI, RA 40 to 75", desi, 40, 75), ("DESI, RA 55 to 75", desi, 55, 75), ("SDSS, RA 40 to 75", sdss, 40, 75)):
    k, n, e, m = count(rows, lo, hi)
    print(f"{name}: {k} of {n} on the run, {e:.1f} expected from {m} comparison stars")
mem = []
for r in desi:
    ra, v = float(r["ra"]), float(r["speed"])
    mid, half = (run(ra), WIDTH) if ra >= 40 else (166.7, 73.4)
    if r["group"] == "stream_motion" and abs(v - mid) < half: mem.append(r)
print("stars on the run, RA 25 to 75:", len(mem))
for lo, hi in ((25, 40), (40, 55), (55, 75)):
    q = [r for r in mem if lo <= float(r["ra"]) < hi]
    for m in ("lmc", "nolmc"):
        print(f"RA {lo} to {hi}, {len(q)} stars, median speed minus model {m}: {st.median(float(r['speed']) - float(r['model_' + m + '_speed']) for r in q):+.0f} km/s")
