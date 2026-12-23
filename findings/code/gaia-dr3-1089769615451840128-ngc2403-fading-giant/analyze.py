"""Gaia DR3 1089769615451840128 = ZH 2022 in NGC 2403: rise to about 2019, fade since late 2020.
Needs numpy, pandas, requests. Run: python3 analyze.py   (add --live to download the ZTF light curves again)
1. Prints yearly median magnitudes per telescope and filter from brightness_history.csv.
2. Compares the change from the 2018 ZTF stack to the newest photos with 730 similar stars (comparison_730_stars.csv).
3. With --live, reads the ZTF light curves from the SNAD viewer and prints the yearly medians again."""
import os, sys, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
h = pd.read_csv(os.path.join(HERE, "brightness_history.csv"))
h["y"] = np.floor(h.year).astype(int)
print(h.groupby(["source", "band", "y"]).mag.agg(["median", "size"]).round(2).to_string())
c = pd.read_csv(os.path.join(HERE, "comparison_730_stars.csv"))
own = h[h.source.str.startswith("own fit")].sort_values("year").mag.values
print(f"\nThis star, 2018 stack to 2025-26 stack: {own[1]:.2f} to {own[2]:.2f}, change {own[2]-own[1]:+.2f} mag, {100*10**(-.4*(own[2]-own[1])):.0f}% of the light left")
print(f"{len(c)} similar stars: median change {c.ch.median():+.2f}, middle 68% {c.ch.quantile(.16):+.2f} to {c.ch.quantile(.84):+.2f}, largest fade {c.ch.max():+.2f}")
if "--live" in sys.argv:
    import requests
    j = requests.get("https://db.ztf.snad.space/api/v3/data/latest/circle/full/json?ra=114.18657&dec=65.55718&radius_arcsec=1.5", timeout=60).json()
    d = pd.concat([pd.DataFrame(v["lc"]).assign(band=v["meta"]["filter"]) for v in j.values()])
    d["y"] = np.floor(2000 + (d.mjd - 51544.5)/365.25).astype(int)
    print(d.groupby(["band", "y"]).mag.agg(["median", "size"]).round(2).to_string())
