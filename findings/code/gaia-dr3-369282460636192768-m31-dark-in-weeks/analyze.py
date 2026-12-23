"""Gaia DR3 369282460636192768: averages by period from brightness_history.csv.
Needs numpy and pandas. Run: python3 analyze.py. 100 = mean before December 2023."""
from pathlib import Path
import numpy as np, pandas as pd
d = pd.read_csv(Path(__file__).with_name("brightness_history.csv"))
d = d[d.source.str.startswith("ZTF")]
P = [("Jun 2018 to Dec 2022", 2018, 2023), ("May to Nov 2023", 2023, 2023.9), ("10 to 17 Dec 2023", 2023.93, 2023.98),
     ("5 Jan 2024", 2024, 2024.05), ("30 Jan to 17 Feb 2024", 2024.05, 2024.2), ("May to Dec 2024", 2024.3, 2025),
     ("2025", 2025, 2026), ("Jan 2026", 2026, 2026.2), ("May 2026", 2026.3, 2027)]
for name, a, b in P:
    for band in "rg":
        q = d[(d.band == band) & (d.year >= a) & (d.year < b)]
        if len(q):
            w = 1 / np.hypot(q.percent_error, 4) ** 2
            m = (q.percent_of_normal * w).sum() / w.sum()
            c = max(1, ((q.percent_of_normal - m) ** 2 * w).sum() / max(1, len(q) - 1)) ** 0.5
            print(f"{name:24s} {band} {m:6.1f} +/- {c / w.sum() ** 0.5:4.1f}  ({len(q)} photos)")
print(pd.read_csv(Path(__file__).with_name("las_cumbres_stacks.csv")).to_string(index=False))
