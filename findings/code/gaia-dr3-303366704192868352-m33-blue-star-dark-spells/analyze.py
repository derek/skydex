"""Gaia DR3 303366704192868352: brightness by period from brightness_history.csv.
Needs numpy and pandas. Run: python3 analyze.py. 100 = normal level of the blend.
The star's own light: the blend minus its close neighbours (34% in green, 39.9% in red, measured on CFHT photos)."""
from pathlib import Path
import numpy as np, pandas as pd
d = pd.read_csv(Path(__file__).with_name("brightness_history.csv"))
REST = {"g": 34.0, "r": 39.9}
P = [("2018 to 2023", 2018, 2023.9), ("late Jun to late Oct 2024", 2024.45, 2024.835), ("Dec 2024", 2024.9, 2025.02),
     ("mid Aug to mid Oct 2025", 2025.55, 2025.8), ("Dec 2025", 2025.9, 2026.0), ("Sep to Nov 2026", 2026.6, 2027)]
for name, a, b in P:
    for src in ("ZTF", "Las Cumbres"):
        for band in "gr":
            q = d[(d.source == src) & (d.band == band) & d.year.between(a, b)]
            if len(q):
                w = 1 / q.error ** 2
                m = (q.percent_of_normal * w).sum() / w.sum()
                e = max(w.sum() ** -0.5, np.sqrt((w * (q.percent_of_normal - m) ** 2).sum() / w.sum() / max(len(q) - 1, 1)))
                k = REST[band]
                print(f"{name:26s} {src:12s} {band} blend {m:6.1f} +/- {e:4.1f}   star alone {100 * (m - k) / (100 - k):5.0f} +/- {100 * e / (100 - k):3.0f}")
