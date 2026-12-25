#!/usr/bin/env python3
"""Fits every ZTF photo of the star taken in July and August 2026 (the return), the same way as ztf_photo_fit.py.
Run ztf_photo_fit.py first: it downloads the list of photos to zc/list.csv."""
import pandas as pd, ztf_photo_fit as z
from concurrent.futures import ThreadPoolExecutor
L = pd.read_csv("zc/list.csv", dtype={"filefracday": str}); S = L[(L.obsjd > 2461100) & (L.imgtypecode == "o") & (L.seeing < 2.7)]
with ThreadPoolExecutor(3) as ex: R = [x for x in ex.map(z.one, [r for r in S.itertuples()]) if x]
pd.DataFrame(R).to_csv("ztf_return.csv", index=False); print("DONE", len(S), len(R))
