"""Recounts the numbers in the entry from the two tables. Standard library only."""
import csv, os, random
here = os.path.dirname(os.path.abspath(__file__))
desi = list(csv.DictReader(open(os.path.join(here, "desi.csv"))))
sdss = list(csv.DictReader(open(os.path.join(here, "sdss.csv"))))
f = lambda r, k: float(r[k])
on = [r for r in desi if f(r, "offset_widths") < 2.5]
off = [r for r in desi if f(r, "offset_widths") > 5]
vol = (9**3 - 5**3) / 2.5**3
total = 0
for a, b in ((1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 8)):
    n = sum(a < f(r, "dist_kpc") <= b for r in on)
    e = sum(a < f(r, "dist_kpc") <= b for r in off) / vol
    total += e if b <= 5 else 0
    print(f"DESI {a}-{b} kpc: {n} stars, {e:.1f} expected")
m = [r for r in on if f(r, "dist_kpc") <= 5]
print(f"DESI within 5 kpc: {len(m)} stars, {total:.1f} expected, {sum(not r['earlier_list'] for r in m)} not in earlier lists")


def solve(A, y):
    n = len(A)
    M = [row[:] + [v] for row, v in zip(A, y)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(M[k][i]))
        M[i], M[p] = M[p], M[i]
        for k in range(n):
            if k != i:
                q = M[k][i] / M[i][i]
                M[k] = [x - q * z for x, z in zip(M[k], M[i])]
    return [M[i][n] / M[i][i] for i in range(n)]


def fit(rows, c):
    X = [[1, f(r, "x") + 8.1, f(r, "y"), f(r, "z") - 1.5] for r in rows]
    v = [f(r, c) for r in rows]
    A = [[sum(p[i] * p[j] for p in X) for j in range(4)] for i in range(4)]
    return solve(A, [sum(p[i] * w for p, w in zip(X, v)) for i in range(4)])


random.seed(1)
for c in ("v_out", "v_around", "v_up"):
    b = fit(m, c)
    boot = [fit(random.choices(m, k=len(m)), c) for _ in range(300)]
    sd = []
    for i in range(4):
        u = [q[i] for q in boot]
        k = sum(u) / len(u)
        sd.append((sum((t - k) ** 2 for t in u) / len(u)) ** 0.5)
    print(c, "at x=-8.1, y=0, z=1.5:", " ".join(f"{p:+.1f}+-{s:.1f}" for p, s in zip(b, sd)), "(value, then slope per kpc in x, y, z)")
for k in ("real", "out-speed reversed", "up-speed reversed"):
    g = [r for r in sdss if r["prediction"] == k and f(r, "misfit") < 4 and r["brightness_ok"] == "1"]
    print(f"SDSS, {k}: {len(g)} stars, {sum(not r['earlier_list'] for r in g)} not in earlier lists")
