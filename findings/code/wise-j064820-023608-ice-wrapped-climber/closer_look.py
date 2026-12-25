#!/usr/bin/env python3
# Claude Science — the python cells of one conversation, exported 2026-12-25 04:43 UTC
# assembled by Claude Science from its record of each cell (the cell's code as read back after it ran) — the code that RAN, nothing re-derived but for ACCOUNT-ID-REMOVED, which stands for an account's folder in a path, and for a cell marked kept, which stands indented inside try/except and ends with the statement that failed; run it top to bottom in one interpreter

# ── cell 1 · run_wyqct4g63dzzy0x8yk54te1540 · succeeded ─────────────────────────────────────────────
import os, io, re, pickle, requests, numpy as np, pandas as pd
from concurrent.futures import ThreadPoolExecutor
from astropy.table import Table
from astropy.coordinates import SkyCoord
import astropy.units as u
W = os.environ["CS_WORKDIR"]; os.makedirs(W + "/.cache/dig", exist_ok=True)
def gat(cat, ra, dec, cols, rad=3.0):
    for i in range(4):
        try:
            r = requests.get("https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query", params=dict(catalog=cat, spatial="cone", radius=rad, radunits="arcsec", objstr=f"{ra} {dec}", outfmt=1, selcols=cols), timeout=50); r.raise_for_status()
            return Table.read(r.text, format="ipac").to_pandas()
        except Exception as e: err = e
    print("fail", cat, ra, dec, repr(err)[:100]); return pd.DataFrame()
# positions: General Catalogue of Variable Stars (VizieR B/gcvs); Gaia17bpi and Gaia18dvy from their discovery papers; the WISE name carries its own
GC = {"V1309 Sco": "17 57 32.94 -30 43 10.0", "V4332 Sgr": "18 50 36.70 -21 23 28.9", "V838 Mon": "07 04 04.85 -03 50 50.8",
      "V2775 Ori": "05 42 48.49 -08 16 34.7", "V960 Mon": "06 59 31.59 -04 05 27.8", "V582 Aur": "05 25 51.98 +34 52 30.0", "V900 Mon": "06 57 22.22 -08 23 17.6",
      "V1647 Ori": "05 46 13.14 -00 06 04.8", "V2493 Cyg": "20 58 17.02 +43 53 43.4", "V2494 Cyg": "20 58 21.09 +52 29 27.7",
      "Gaia17bpi": "19 31 05.60 +18 27 52.0", "Gaia18dvy": "20 05 06.02 +36 29 13.5", "WISE J142238.82-611553.7": "14 22 38.82 -61 15 53.7"}
pos = {n: (lambda c: (c.ra.deg, c.dec.deg))(SkyCoord(s, unit=(u.hourangle, u.deg))) for n, s in GC.items()}
pos["pick"] = (102.084727, -2.602388)
MER = ["V1309 Sco", "V4332 Sgr", "V838 Mon"]
def hist(n):
    ra, de = pos[n]
    a = gat("neowiser_p1bs_psd", ra, de, "mjd,w1mpro,w2mpro,qual_frame,w1sat,w2sat,w1rchi2,w2rchi2")
    b = gat("allwise_p3as_mep", ra, de, "mjd,w1mpro_ep,w2mpro_ep,qual_frame")
    if len(b): b = b.rename(columns={"w1mpro_ep": "w1mpro", "w2mpro_ep": "w2mpro"})
    d = pd.concat([x for x in (b, a) if len(x)], ignore_index=True) if len(a) or len(b) else pd.DataFrame()
    if not len(d): return n, None
    d = d[d.qual_frame > 0].copy(); d["yr"] = 2000 + (d.mjd - 51544.5)/365.25; d["ep"] = (d.mjd // 60).astype(int)
    g = d.groupby("ep").agg(yr=("yr", "median"), w1=("w1mpro", "median"), w2=("w2mpro", "median"), n=("mjd", "size"), sat2=("w2sat", "median"), sat1=("w1sat", "median")).reset_index(drop=True)
    return n, g[g.n >= 4].reset_index(drop=True)
with ThreadPoolExecutor(5) as ex: LC = dict(ex.map(hist, list(pos)))
pickle.dump((pos, LC), open(W + "/.cache/dig/lc.pkl", "wb"))
for n, g in LC.items():
    if g is None or not len(g): print(n, "none"); continue
    i = g.w2.idxmin(); print(f"{n:26s} visits {len(g):3d}  W2 first {g.w2.iloc[0]:6.2f} ({g.yr.iloc[0]:.1f})  brightest {g.w2.min():6.2f} ({g.yr[i]:.1f})  last {g.w2.iloc[-1]:6.2f} ({g.yr.iloc[-1]:.1f})  W1-W2 first {g.w1.iloc[0]-g.w2.iloc[0]:5.2f} brightest {g.w1[i]-g.w2[i]:5.2f} last {g.w1.iloc[-1]-g.w2.iloc[-1]:5.2f}  W2 saturated share max {g.sat2.max():.2f}")
aw = gat("allwise_p3as_psd", *pos["pick"], "designation,w1mpro,w1sigmpro,w2mpro,w2sigmpro,w3mpro,w3sigmpro,w4mpro,w4sigmpro,w3snr,w4snr,cc_flags,ext_flg,ph_qual", rad=5)
print(aw.T.to_string())

# ── cell 2 · run_3g9ghff5q40cc7m104jw8y8jz4 · succeeded ─────────────────────────────────────────────
import os, pickle, numpy as np, pandas as pd
W = os.environ["CS_WORKDIR"]
pos, LC = pickle.load(open(W + "/.cache/dig/lc.pkl", "rb"))
ph = pd.read_csv("/mnt/project-files/erupt-hunt-3/pick_history.csv"); print(os.stat("/mnt/project-files/erupt-hunt-3/pick_history.csv").st_size, ph.shape); print(ph.to_string())
KIND = {"pick": "this star", "Gaia18dvy": "growth burst", "Gaia17bpi": "growth burst", "V2775 Ori": "growth burst", "V900 Mon": "growth burst", "V1309 Sco": "merger remnant", "V4332 Sgr": "merger remnant"}
rows = []
for n, k in KIND.items():
    g = LC[n].copy(); g["star"] = "WISE J064820.34-023608.4" if n == "pick" else n; g["kind"] = k; g["times_2014"] = 10**(0.4*(g.w2.iloc[0] - g.w2)); rows.append(g)
    i = g.w2.idxmin(); sl = np.polyfit(g.yr, g.w2, 1)[0]
    print(f"{n:12s} {k:15s} W2 {g.w2.iloc[0]:.2f} ({g.yr.iloc[0]:.1f}) -> {g.w2.iloc[-1]:.2f} ({g.yr.iloc[-1]:.1f}); brightest {g.w2.min():.2f} in {g.yr[i]:.1f}; gain first-to-brightest {g.w2.iloc[0]-g.w2.min():.2f} mag = x{g.times_2014.max():.1f}; mean slope {sl:+.3f} mag/yr; W1-W2 {g.w1.iloc[0]-g.w2.iloc[0]:.2f} -> {g.w1.iloc[-1]-g.w2.iloc[-1]:.2f}")
T = pd.concat(rows)[["star", "kind", "yr", "w1", "w2", "n", "times_2014"]].round(3)
os.makedirs("dig-1", exist_ok=True); T.to_csv("dig-1/comparison_histories.csv", index=False)
# the star in 2010 (AllWISE) and its Herschel 70 um source S1 (0.692 Jy, Clarke et al. 2023): flux and power at the cloud's 2.3 kpc
zp = {3.4: 309.54, 4.6: 171.787, 12: 31.674, 22: 8.363}; m10 = {3.4: 16.957, 4.6: 12.857, 12: 8.150, 22: 4.541}
d = 2300*3.0857e18; Lsun = 3.828e33
S = [(l, zp[l]*10**(-0.4*m10[l])*1e3) for l in zp] + [(70, 692.0)]
for l, f in S: print(f"{l:5.1f} um  {f:9.3f} mJy   nu L_nu = {4*np.pi*d*d*(2.998e14/l)*f*1e-26/Lsun:6.2f} Lsun")
pd.DataFrame(S, columns=["wavelength_um", "flux_mJy"]).assign(source=["AllWISE 2010"]*4 + ["Herschel (Clarke et al. 2023)"]).to_csv("dig-1/light_before_climb.csv", index=False)
print("W2-W4 2010:", m10[4.6]-m10[22], " sep from S1 (102.085,-2.601) arcsec:", np.hypot((102.085-102.084727)*np.cos(np.radians(-2.6)), -2.601+2.602388)*3600)
for area in (2.25, 0.15): print("chance within 6 arcsec of one of 15 sources, map area", area, "sq deg:", 15*np.pi*6**2/(area*3600**2))
g = LC["pick"]; print("pick 2010 to brightest:", 12.857-g.w2.min(), "mag over", g.yr[g.w2.idxmin()]-2010.5, "yr; NEOWISE years:", g.w2.iloc[0]-g.w2.min(), "mag over", g.yr[g.w2.idxmin()]-g.yr.iloc[0])

# ── cell 3 · run_exbaddmeda6wcwmk44yy7p5j88 · succeeded ─────────────────────────────────────────────
import os
try:  # load Claude Science's figure helpers
    exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
except (KeyError, OSError):
    print("figure helpers not loaded")
    apply_figure_style = set_frame = panel_letter = goodness_arrow = check_figure = render_check = panel_crops = lambda *a, **k: {}
import matplotlib.pyplot as plt, numpy as np, pandas as pd
apply_figure_style(sizes=(11, 10, 9))
T = pd.read_csv("dig-1/comparison_histories.csv"); S = pd.read_csv("dig-1/light_before_climb.csv")
me = "WISE J064820.34-023608.4"; w0 = T[T.star == me].w2.iloc[0]
ex = ph[ph.telescope.str.contains("AllWISE|Spitzer|SPHEREx")]
fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.3), gridspec_kw=dict(width_ratios=[1.7, 1]), layout="constrained")
sty = {me: ("#C1440E", "o", "-", 2.4, "This star"), "Gaia18dvy": ("#1F5FA8", "s", "-", 1.3, "Gaia18dvy (growth burst)"), "Gaia17bpi": ("#5B8FD0", "^", "-", 1.3, "Gaia17bpi (growth burst)"),
       "V1309 Sco": ("#555555", "D", "--", 1.3, "V1309 Sco (merged 2008)"), "V4332 Sgr": ("#8A8A8A", "v", "--", 1.3, "V4332 Sgr (merged 1994)")}
for n, (c, m, ls, lw, lab) in sty.items():
    g = T[T.star == n]; a.plot(g.yr, g.times_2014, ls, color=c, marker=m, ms=4.5 if n == me else 3.5, lw=lw, label=lab, zorder=5 if n == me else 3)
a.plot(ex.year, 10**(0.4*(w0 - ex.mag_4p6um)), "o", mfc="white", mec="#C1440E", ms=6, mew=1.5, zorder=6, label="This star: WISE 2010, Spitzer 2012, SPHEREx 2025-26")
a.set_yscale("log"); a.set_yticks([0.2, 0.5, 1, 2, 5, 10]); a.set_yticklabels(["0.2", "0.5", "1", "2", "5", "10"]); a.set_ylim(0.15, 20); a.set_xlim(2009.3, 2027.7)
a.axhline(1, color="#BBBBBB", lw=0.8, zorder=1); a.set_xlabel("Year"); a.set_ylabel("Brightness at 4.6 µm (first 2014 visit = 1)")
a.set_title("It climbed for years like a known growth burst;\nmerged stars only faded in these years")
a.legend(loc="lower right", fontsize=9, handlelength=2.6)
b.plot(S.wavelength_um[:4], S.flux_mJy[:4], "o-", color="#C1440E", lw=1.5, ms=6, label="WISE, 2010")
b.plot(S.wavelength_um[4:], S.flux_mJy[4:], "s", color="#333333", ms=7, label="Herschel (Clarke et al. 2023)")
b.set_xscale("log"); b.set_yscale("log"); b.set_xticks([3.4, 4.6, 12, 22, 70]); b.set_xticklabels(["3.4", "4.6", "12", "22", "70"]); b.minorticks_off()
b.set_yticks([0.1, 1, 10, 100, 1000]); b.set_yticklabels(["0.1", "1", "10", "100", "1,000"]); b.set_xlim(2.7, 95); b.set_ylim(0.02, 3000)
b.set_xlabel("Wavelength (µm)"); b.set_ylabel("Brightness before the climb (mJy)"); b.set_title("Before the climb it was already\na buried, far-infrared source")
b.legend(loc="lower right", fontsize=9)
# Shows: growth-burst-or-merger.png: left, line plot of 4.6 µm brightness relative to the first 2014 visit against year for this star, growth bursts Gaia18dvy and Gaia17bpi, and merger remnants V1309 Sco and V4332 Sgr; this star gained 11.7 times and Gaia18dvy 10.2 times, the remnants none. Right, the star's 2010 brightness from 3.4 to 70 µm, rising from 0.05 to 692 mJy.
# Methods:
# 1. NEOWISE single exposures (IRSA) within 3 arcsec of each star, good-quality frames only, grouped by visit; the median 4.6 µm magnitude of each visit with at least 4 exposures.
# 2. Each history is divided by its own first visit of 2014-15, so 1 means no change; the vertical scale is logarithmic.
# 3. Open circles add this star's AllWISE 2010, Spitzer 2012 (4.5 µm) and SPHEREx 2025-26 values from the earlier report, on the same scale.
# 4. Comparison positions come from the General Catalogue of Variable Stars and the stars' discovery papers; V4332 Sgr is partly saturated in WISE.
# 5. Right panel: AllWISE 2010 catalogue magnitudes turned into mJy with the WISE zero points, and the 70 µm flux of source S1 from Clarke et al. 2023.
os.makedirs("dig-1", exist_ok=True); fig.savefig("dig-1/growth-burst-or-merger.png")
check_figure(fig, "dig-1/growth-burst-or-merger.png", final_width_in=10, min_pt=8)
plt.close(fig)

# ── cell 4 · run_vx0dmxg8n24wkjsm6dkwyrgay4 · succeeded ─────────────────────────────────────────────
fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.6), gridspec_kw=dict(width_ratios=[1.7, 1]), layout="constrained")
for n, (c, m, ls, lw, lab) in sty.items():
    g = T[T.star == n]; a.plot(g.yr, g.times_2014, ls, color=c, marker=m, ms=4.5 if n == me else 3.5, lw=lw, label=lab, zorder=5 if n == me else 3)
a.plot(ex.year, 10**(0.4*(w0 - ex.mag_4p6um)), "o", mfc="white", mec="#C1440E", ms=6, mew=1.5, zorder=6, label="This star: WISE 2010, Spitzer 2012, SPHEREx 2025-26")
a.set_yscale("log"); a.set_yticks([0.1, 0.2, 0.5, 1, 2, 5, 10]); a.set_yticklabels(["0.1", "0.2", "0.5", "1", "2", "5", "10"]); a.minorticks_off(); a.set_ylim(0.035, 20); a.set_xlim(2009.3, 2027.7); a.set_xticks(range(2010, 2028, 2))
a.axhline(1, color="#BBBBBB", lw=0.8, zorder=1); a.set_xlabel("Year"); a.set_ylabel("Brightness at 4.6 µm (first 2014 visit = 1)")
a.set_title("It climbed for years like a known growth burst;\nstars that merged earlier stayed level or faded")
a.legend(loc="lower right", fontsize=9, handlelength=2.6)
b.plot(S.wavelength_um[:4], S.flux_mJy[:4], "o-", color="#C1440E", lw=1.5, ms=6, label="WISE, 2010")
b.plot(S.wavelength_um[4:], S.flux_mJy[4:], "s", color="#333333", ms=7, label="Herschel (Clarke et al. 2023)")
b.set_xscale("log"); b.set_yscale("log"); b.set_xticks([3.4, 4.6, 12, 22, 70]); b.set_xticklabels(["3.4", "4.6", "12", "22", "70"]); b.minorticks_off()
b.set_yticks([0.1, 1, 10, 100, 1000]); b.set_yticklabels(["0.1", "1", "10", "100", "1,000"]); b.set_xlim(2.7, 95); b.set_ylim(0.004, 3000)
b.set_xlabel("Wavelength (µm)"); b.set_ylabel("Brightness before the climb (mJy)"); b.set_title("Before the climb it was already\na buried, far-infrared source")
b.legend(loc="lower right", fontsize=9)
# Shows: growth-burst-or-merger.png: left, line plot of 4.6 µm brightness relative to the first 2014 visit against year for this star, growth bursts Gaia18dvy and Gaia17bpi, and merger remnants V1309 Sco and V4332 Sgr; this star gained 11.7 times and Gaia18dvy 10.2 times, the remnants none. Right, the star's 2010 brightness from 3.4 to 70 µm, rising from 0.05 to 692 mJy.
# Changed: the left title now says that the merged stars stayed level or faded.
# Methods:
# 1. NEOWISE single exposures (IRSA) within 3 arcsec of each star, good-quality frames only, grouped by visit; the median 4.6 µm magnitude of each visit with at least 4 exposures.
# 2. Each history is divided by its own first visit of 2014-15, so 1 means no change; the vertical scale is logarithmic.
# 3. Open circles add this star's AllWISE 2010, Spitzer 2012 (4.5 µm) and SPHEREx 2025-26 values from the earlier report, on the same scale.
# 4. Comparison positions come from the General Catalogue of Variable Stars and the stars' discovery papers; V4332 Sgr is partly saturated in WISE.
# 5. Right panel: AllWISE 2010 catalogue magnitudes turned into mJy with the WISE zero points, and the 70 µm flux of source S1 from Clarke et al. 2023.
fig.savefig("dig-1/growth-burst-or-merger.png")
check_figure(fig, "dig-1/growth-burst-or-merger.png", final_width_in=10, min_pt=8)
plt.close(fig)
shutil.copy("dig-1/growth-burst-or-merger.png", "/mnt/project-files/erupt-hunt-3/dig-1/growth-burst-or-merger.png")

