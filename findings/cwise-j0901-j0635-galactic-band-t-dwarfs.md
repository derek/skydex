---
id: cwise-j0901-j0635-galactic-band-t-dwarfs
name: "CWISE J090140.27-530850.8"
batch_count: 2
short_description: "Two candidate cold brown dwarfs close to the plane of the Milky Way, found by their motion and their methane pattern"
claim: "Two T dwarf candidates within 7 degrees of the Galactic plane, where a recent all-sky search (arXiv 2611.37777, |b| > 10 deg) did not look. CWISE J090140.27-530850.8 (b = -4.5) has W1-W2 = 2.20 and moves 0.35 arcsec/yr; it looks like a T6 (T5 to T7) at an estimated 28 pc (23 to 42). CWISE J063558.83+214616.9 (b = +6.5) has W1-W2 = 1.41 and moves 0.60 arcsec/yr; it looks like a T4 to T5 at an estimated 43 pc (36 to 58). In SPHEREx both show the 4 um peak and the 3.3 um methane gap of T dwarfs (signal to noise 13.1 and 10.9; at most 5.1 and 3.1 at blank spots). Types and distances come from colours and brightness. Near-infrared spectra and parallaxes are needed."
claim_type: "new discovery (candidate)"
status: candidate
kind: brown-dwarf
uat:
  - "T dwarfs"
  - "Brown dwarfs"
  - "Proper motions"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/cwise-j0901-j0635-galactic-band-t-dwarfs/vela-decaps.webp"
      label: "J0901-5308, DECaPS2 colour"
    - src: "findings/assets/cwise-j0901-j0635-galactic-band-t-dwarfs/gemini-ps1-y.webp"
      label: "J0635+2146, Pan-STARRS y"
    - src: "findings/assets/cwise-j0901-j0635-galactic-band-t-dwarfs/gemini-uhs-j.webp"
      label: "J0635+2146, UKIRT J"
  fov_arcsec: 36
  survey: auto
  blink_surveys: ["dss2", "unwise"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 135.417795
  dec_deg: -53.147468
  epoch_mjd: 57170.0
identifiers:
  - "CWISE J090140.27-530850.8"
  - "CWISE J063558.83+214616.9"
summary_rows:
  - label: J0901-5308
    value: "W2 15.14, W1-W2 2.20, J 17.22, J-Ks -0.43 +- 0.18"
    dim: "z 20.83, y 19.69 (DECaPS2); motion (-317, +148) +- (33, 36) mas/yr"
  - label: J0635+2146
    value: "W2 15.74, W1-W2 1.41, J 17.26"
    dim: "z about 22.7, y 20.2 (Pan-STARRS); motion (+279, -530) +- (51, 57) mas/yr"
  - label: SPHEREx pattern
    value: "signal to noise 13.1 and 10.9"
    dim: "highest at 14 and 12 blank spots: 5.1 and 3.1"
  - label: motion in unWISE pictures, 2010 to 2024
    value: "22.5 and 10.7 sigma"
    dim: "with the dates shuffled 300 times: at most 14.7 and 6.1"
  - label: what they need
    value: "near-infrared spectra and parallaxes"
    dim: "J about 17.2 and 17.3"
viewer_data:
  plot:
    mode: spectrum
    x_label: "Wavelength (um)"
    y_label: "Brightness (scaled to the mean spectrum)"
    highlight_x: [3.1, 3.6]
    series:
      - label: "J0901-5308 (Vela)"
        color: "#B8336A"
        style: points
        points: [[0.8, 0.138, 0.11], [0.9, 0.018, 0.163], [1.0, 0.206, 0.191], [1.1, 0.161, 0.221], [1.2, 0.42, 0.252], [1.3, 0.565, 0.325], [1.4, -0.031, 0.306], [1.5, 0.139, 0.359], [1.6, 0.257, 0.272], [1.7, 0.063, 0.256], [1.8, -0.006, 0.261], [1.9, -0.004, 0.209], [2.0, 0.16, 0.237], [2.1, 0.306, 0.264], [2.2, 0.066, 0.208], [2.3, 0.085, 0.181], [2.4, -0.041, 0.177], [2.53, -0.042, 0.161], [2.68, 0.017, 0.197], [2.82, 0.137, 0.192], [2.97, 0.342, 0.202], [3.12, 0.187, 0.198], [3.27, -0.035, 0.269], [3.42, 0.17, 0.199], [3.57, 0.336, 0.234], [3.72, 0.606, 0.429], [3.85, 0.931, 0.152], [3.95, 1.229, 0.175], [4.05, 1.365, 0.209], [4.15, 1.315, 0.181], [4.25, 0.915, 0.167], [4.35, 0.743, 0.173], [4.45, 0.812, 0.141], [4.55, 0.544, 0.151], [4.65, 0.705, 0.152], [4.75, 0.687, 0.145]]
      - label: "J0635+2146 (Gemini)"
        color: "#1F6FB2"
        style: points
        points: [[0.8, -0.115, 0.15], [0.9, 0.08, 0.171], [1.0, 0.047, 0.195], [1.1, 0.312, 0.175], [1.2, 0.495, 0.161], [1.3, 0.799, 0.174], [1.4, 0.186, 0.173], [1.5, 0.23, 0.233], [1.6, 0.669, 0.223], [1.7, 0.083, 0.293], [1.8, 0.384, 0.32], [1.9, 0.24, 0.246], [2.0, 0.297, 0.238], [2.1, 0.787, 0.225], [2.2, 0.624, 0.203], [2.3, 0.107, 0.224], [2.4, -0.082, 0.357], [2.53, 0.05, 0.236], [2.68, 0.291, 0.239], [2.82, 0.242, 0.189], [2.97, 0.369, 0.214], [3.12, 0.589, 0.237], [3.27, 0.246, 0.175], [3.42, 0.252, 0.181], [3.57, 0.243, 0.241], [3.72, 0.523, 0.177], [3.85, 1.106, 0.16], [3.95, 0.948, 0.178], [4.05, 1.481, 0.17], [4.15, 1.092, 0.184], [4.25, 0.834, 0.197], [4.35, 0.537, 0.25], [4.45, 0.122, 0.289], [4.55, 0.576, 0.318], [4.65, 0.041, 0.457], [4.75, 0.442, 0.383]]
      - label: "Mean of known T7 dwarfs"
        color: "#64748B"
        style: line
        points: [[0.74, 0.002], [0.77, -0.0], [0.79, 0.001], [0.81, 0.007], [0.83, 0.005], [0.85, 0.015], [0.88, 0.026], [0.9, 0.043], [0.92, 0.052], [0.94, 0.064], [0.96, 0.095], [0.98, 0.16], [1.01, 0.276], [1.03, 0.384], [1.05, 0.515], [1.07, 0.631], [1.09, 0.349], [1.1, 0.259], [1.13, 0.133], [1.16, 0.132], [1.2, 0.365], [1.23, 0.807], [1.26, 1.191], [1.29, 1.022], [1.33, 0.369], [1.36, 0.02], [1.39, 0.02], [1.42, 0.036], [1.46, 0.089], [1.49, 0.17], [1.52, 0.388], [1.55, 0.741], [1.59, 0.802], [1.62, 0.343], [1.64, 0.241], [1.68, 0.19], [1.73, 0.184], [1.77, 0.113], [1.82, 0.069], [1.87, 0.076], [1.91, 0.096], [1.96, 0.105], [2.0, 0.232], [2.05, 0.355], [2.1, 0.366], [2.14, 0.292], [2.19, 0.138], [2.24, 0.059], [2.28, 0.04], [2.33, 0.032], [2.38, 0.038], [2.42, 0.06], [2.5, 0.072], [2.59, 0.048], [2.67, 0.06], [2.75, 0.064], [2.83, 0.097], [2.92, 0.19], [3.0, 0.263], [3.08, 0.202], [3.16, 0.075], [3.25, 0.063], [3.33, 0.06], [3.41, 0.073], [3.49, 0.107], [3.58, 0.171], [3.66, 0.331], [3.74, 0.533], [3.81, 0.739], [3.85, 0.773], [3.88, 0.881], [3.92, 0.98], [3.95, 1.084], [3.99, 1.18], [4.03, 1.301], [4.06, 1.391], [4.1, 1.466], [4.13, 1.469], [4.17, 1.369], [4.2, 1.007], [4.24, 0.81], [4.28, 0.859], [4.31, 0.869], [4.35, 0.917], [4.38, 0.936], [4.41, 0.908], [4.45, 0.805], [4.48, 0.716], [4.52, 0.538], [4.55, 0.514], [4.59, 0.519], [4.62, 0.58], [4.66, 0.676], [4.69, 0.688], [4.72, 0.583], [4.76, 0.638], [4.79, 0.594], [4.83, 0.629]]
reproduce:
  command: "python3 findings/code/cwise-j0901-j0635-galactic-band-t-dwarfs/verify.py"
  files:
    - path: findings/code/cwise-j0901-j0635-galactic-band-t-dwarfs/verify.py
      label: "Recomputes the quoted numbers from the tables"
    - path: findings/code/cwise-j0901-j0635-galactic-band-t-dwarfs/picks.csv
      label: "Measurements of both objects"
    - path: findings/code/cwise-j0901-j0635-galactic-band-t-dwarfs/spherex_J0901.csv
      label: "SPHEREx brightness of the Vela object, 539 images"
    - path: findings/code/cwise-j0901-j0635-galactic-band-t-dwarfs/spherex_J0635.csv
      label: "SPHEREx brightness of the Gemini object, 364 images"
    - path: findings/code/cwise-j0901-j0635-galactic-band-t-dwarfs/blank_spots_J0901.csv
      label: "The same fit at 14 blank spots (Vela)"
    - path: findings/code/cwise-j0901-j0635-galactic-band-t-dwarfs/blank_spots_J0635.csv
      label: "The same fit at 12 blank spots (Gemini)"
    - path: findings/code/cwise-j0901-j0635-galactic-band-t-dwarfs/mean_t_dwarf_spectra.csv
      label: "Mean SPHEREx spectra of known dwarfs (Zenodo 24527431, CC BY 4.0)"
    - path: findings/code/cwise-j0901-j0635-galactic-band-t-dwarfs/patches.csv
      label: "The patches searched"
    - path: findings/code/cwise-j0901-j0635-galactic-band-t-dwarfs/sweep_plane.py
      label: "The CatWISE2020 search"
    - path: findings/code/cwise-j0901-j0635-galactic-band-t-dwarfs/sel.py
      label: "Cuts and match to known lists"
    - path: findings/code/cwise-j0901-j0635-galactic-band-t-dwarfs/mover.py
      label: "Motion test on the unWISE pictures"
    - path: findings/code/cwise-j0901-j0635-galactic-band-t-dwarfs/wv.py
      label: "Gets the unWISE pictures from WiseView"
    - path: findings/code/cwise-j0901-j0635-galactic-band-t-dwarfs/sphx.py
      label: "SPHEREx measurements"
    - path: findings/code/cwise-j0901-j0635-galactic-band-t-dwarfs/h3base.py
      label: "SPHEREx fitting functions"
    - path: findings/code/cwise-j0901-j0635-galactic-band-t-dwarfs/blank.py
      label: "Blank-spot control"
  repo: null
  data_inputs: "CatWISE2020 (Astro Data Lab, IRSA), unWISE pictures through WiseView, SPHEREx public images (IRSA), DECaPS2, NSC DR2, VHS DR5, Pan-STARRS DR2, UHS DR1, Gaia DR3"
credit:
  observed_by: "WISE and NEOWISE, SPHEREx, Dark Energy Camera, VISTA (VHS), Pan-STARRS, UKIRT (UHS)"
  measured_by: "Survey catalogues; Derek Gathright with Claude (SPHEREx, unWISE and UHS measurements)"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter coldnbr hunt"
data:
  survey: "CatWISE2020, unWISE, SPHEREx, DECaPS2, VHS, Pan-STARRS, UHS"
  release: "CatWISE2020; SPHEREx public images to late 2026"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: every finding and attached table, by name"
    - "VizieR: every table whose sky coverage (CDS MOC server) includes the object, each queried alone within 8 arcsec (162 and 220 tables; B/assocdata/obscore did not answer for J0635)"
    - "UltracoolSheet; 20 pc census (arXiv 2312.03639)"
    - "Source tables of arXiv 2611.37777, 2604.01323, 2604.22012, 2612.08216, 2411.01378, 2403.04592, 2301.09817, 2112.04678, 2108.05321, 2008.06396, 1911.12372 and 2408.14447"
    - "NED; arXiv and Zenodo title searches; web search"
    - "Couldn't check: SIMBAD (did not answer)"
  result: "Neither object is on any brown dwarf list we could check. VizieR has them only in general sky surveys, and NED only as unclassified infrared sources. Gaia DR3 has no star at either place."
reported_to: "Star Hunter report 173; no astronomical authority yet"
---

## Plain-language summary
Brown dwarfs are balls of gas too light to shine like stars. These two look like cold ones, probably about 90 and 140 light-years away. They are almost invisible in red light, bright in infrared, and drift past the background stars. The crowded band of the Milky Way hid them.

## Introduction
Searches for cold brown dwarfs often skip the Galactic plane, because crowding fakes both colours and motions. The recent CatWISE2020 and SPHEREx search of arXiv 2611.37777 stops at 10 degrees from it. We looked inside.

## Methods
We searched 156 circles of 2 degree radius near the plane for CatWISE2020 sources with W2 < 16.5, W1-W2 > 1.4 and motion above 0.2 arcsec/yr. Quality cuts left 611. We tested 286 so far for a moving light in unWISE pictures from 2010 to 2024, after removing everything that stays still. The test finds listed brown dwarfs again without being told where they are. For the two unlisted movers that passed, we measured SPHEREx images, fitting the neighbours too, and compared them with the mean spectra of known T dwarfs. We repeated the fit at blank spots nearby.

## Results
| | J0901-5308 | J0635+2146 |
| --- | --- | --- |
| Motion, CatWISE2020 | 0.35 arcsec/yr, 10.3 sigma | 0.60 arcsec/yr, 10.8 sigma |
| W1-W2 | 2.20 +- 0.08 | 1.41 |
| J - W2 | 2.08 | 1.52 |
| Pattern, SPHEREx | 13.1 | 10.9 |
| Type from colours | T6 (T5 to T7) | T4 to T5 |
| Distance estimate | 28 pc (23 to 42) | 43 pc (36 to 58) |

DECaPS2 positions from 2016 and 2018 give J0901 a motion of (-0.31, +0.16) arcsec/yr, independent of WISE. The Pan-STARRS position of J0635 (2012) lies north-west of the CatWISE2020 one, as its motion predicts, but about 1 arcsec off the expected track.

## Discussion
The colours, the infrared peak and the motion together leave little room for a reddened star or a galaxy. SPHEREx alone cannot fix the type: all mean spectra from T5 to T8 fit about equally well. The CatWISE2020 position of J0635 may be pulled by faint neighbours. The distances assume single objects with normal brightness for their colour. The rest of the 611 sources are still to be tested.
