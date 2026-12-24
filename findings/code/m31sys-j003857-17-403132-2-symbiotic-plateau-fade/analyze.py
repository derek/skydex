"""Prints every brightness number quoted in the entry, from the tables beside this file."""
import pathlib
import pandas as pd
H = pathlib.Path(__file__).parent
p = pd.read_csv(H / "plate_brightness.csv")
d = pd.read_csv(H / "digital_brightness.csv")
a = p[p.star == "pick"]
m0 = a.B_mag.median()
print(f"plates: {len(a)}, {a.year.min():.1f} to {a.year.max():.1f}, median B {m0:.2f}, scatter {a.B_mag.std():.2f}")
b = d[(d.star == "pick") & (d.band == "B")].copy()
for col, g in b.groupby("assumed_B_minus_V"):
    for y, q in g.groupby("year"):
        print(f"assumed B-V {col}: {y:.1f}  B {q.mag.mean():.2f}  {100 * 10 ** (-0.4 * (q.mag.mean() - m0)):.1f}% of the plate level")
u = d[(d.star == "pick") & (d.band == "U") & (d.assumed_B_minus_V == 0.8)]
for y, q in u.groupby("year"):
    print(f"U {y:.1f}: {q.mag.mean():.2f}")
c = d[(d.star != "pick") & (d.band == "B")].pivot_table(index="star", columns="year", values="mag")
print("comparison stars, digital blue photos, average change from the first date (mag):")
print((c.sub(c.iloc[:, 0], axis=0)).mean().round(3).to_string())
r = p[p.star != "pick"].groupby("star").B_mag.agg(["median", "std", "count"]).round(2)
print("comparison stars on plates:"); print(r.to_string())
