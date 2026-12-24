---
id: cwise-j055010-091138-orion-t-dwarf
name: "CWISE J055010.29+091138.0"
short_description: "A candidate cold brown dwarf in Orion near the Milky Way band, whose motion two space telescopes agree on"
claim: "CWISE J055010.29+091138.0 (b = -9.2) is a T dwarf candidate inside the band |b| < 10 deg that a recent all-sky search (arXiv 2611.37777) skipped. It has W1-W2 = 1.58 +- 0.06 and J-W2 = 2.29, and moves 0.28 +- 0.04 arcsec/yr in CatWISE2020. SPHEREx images of 2025 and 2026 put the light 3.9 arcsec south of its CatWISE2020 place; with Pan-STARRS that gives (+0.02, -0.29) +- 0.02 arcsec/yr without using WISE. SPHEREx shows the 4 um peak and 3.3 um methane gap of T dwarfs at signal to noise 15 (at most 2.3 at 14 blank spots). It looks like a T6 (T5 to T7) at an estimated 30 pc (25 to 42). Type and distance come from colours and brightness. A near-infrared spectrum and a parallax are needed."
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
    - src: "findings/assets/cwise-j055010-091138-orion-t-dwarf/ps1-z.webp"
      label: "Pan-STARRS z, 0.87 um"
    - src: "findings/assets/cwise-j055010-091138-orion-t-dwarf/ps1-y.webp"
      label: "Pan-STARRS y, 0.96 um"
    - src: "findings/assets/cwise-j055010-091138-orion-t-dwarf/uhs-j.webp"
      label: "UKIRT J, 1.25 um"
  fov_arcsec: 36
  survey: auto
  blink_surveys: ["dss2", "unwise"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 87.542905
  dec_deg: 9.193892
  epoch_mjd: 57183.0
identifiers:
  - "CWISE J055010.29+091138.0"
summary_rows:
  - label: brightness
    value: "W2 15.23, W1-W2 1.58, J 17.52"
    dim: "z about 22.7, y 20.8 (Pan-STARRS); J measured by us on the UHS picture"
  - label: motion, CatWISE2020
    value: "(+5, -277) +- (36, 39) mas/yr"
    dim: "7.1 sigma"
  - label: motion, Pan-STARRS to SPHEREx
    value: "(+23, -294) +- 24 mas/yr"
    dim: "uses no WISE measurement"
  - label: moving light in unWISE pictures, 2010 to 2024
    value: "9.0 sigma at the listed motion"
    dim: "with the dates shuffled 300 times: at most 7.2"
  - label: SPHEREx pattern
    value: "signal to noise 15"
    dim: "highest at 14 blank spots: 2.3"
  - label: what it needs
    value: "a near-infrared spectrum and a parallax"
    dim: "J about 17.5"
viewer_data:
  plot:
    mode: spectrum
    x_label: "Wavelength (um)"
    y_label: "Brightness (microjansky)"
    highlight_x: [3.1, 3.6]
    series:
      - label: "J0550+0911"
        color: "#B8336A"
        style: points
        points: [[0.8, -42.8, 23.5], [0.9, -12.2, 24.6], [1.0, 10.4, 29.7], [1.1, -30.2, 34.2], [1.2, 49.2, 38.4], [1.3, 73.2, 40.5], [1.4, -52.9, 38.4], [1.5, 5.6, 40.5], [1.6, 74.1, 45.7], [1.7, -7.5, 48.5], [1.8, -41.6, 41.4], [1.9, -27.1, 34.7], [2.0, -10.5, 35.3], [2.1, 19.2, 40.6], [2.2, -11.9, 33.1], [2.3, -42.7, 32.2], [2.4, -49.2, 40.5], [2.53, -22.5, 26.7], [2.67, -30.0, 26.5], [2.83, -5.8, 29.2], [2.98, -13.5, 27.1], [3.12, -9.8, 27.9], [3.27, -10.0, 34.9], [3.42, -12.7, 30.3], [3.57, -13.1, 29.9], [3.73, 47.1, 30.1], [3.85, 162.8, 25.4], [3.95, 146.6, 31.3], [4.05, 229.7, 32.5], [4.15, 220.7, 33.7], [4.25, 139.4, 32.3], [4.35, 158.9, 38.0], [4.45, 130.3, 37.1], [4.55, 55.8, 38.2], [4.65, 80.9, 40.5], [4.75, 127.3, 42.4], [4.85, 140.8, 59.8], [4.95, 195.0, 68.2]]
      - label: "Mean of known T7 dwarfs, scaled"
        color: "#64748B"
        style: line
        points: [[0.74, 0.2], [0.77, -0.0], [0.79, 0.2], [0.81, 1.1], [0.83, 0.8], [0.85, 2.2], [0.88, 4.0], [0.9, 6.5], [0.92, 7.9], [0.94, 9.7], [0.96, 14.3], [0.98, 24.2], [1.01, 41.6], [1.03, 58.0], [1.05, 77.6], [1.07, 95.2], [1.09, 52.6], [1.1, 39.0], [1.13, 20.1], [1.16, 19.9], [1.2, 55.1], [1.23, 121.7], [1.26, 179.6], [1.29, 154.2], [1.33, 55.7], [1.36, 3.0], [1.39, 3.0], [1.42, 5.4], [1.46, 13.5], [1.49, 25.7], [1.52, 58.5], [1.55, 111.8], [1.59, 121.0], [1.62, 51.7], [1.64, 36.4], [1.68, 28.7], [1.73, 27.8], [1.77, 17.0], [1.82, 10.3], [1.87, 11.4], [1.91, 14.5], [1.96, 15.9], [2.0, 35.1], [2.05, 53.5], [2.1, 55.2], [2.14, 44.0], [2.19, 20.9], [2.24, 8.9], [2.28, 6.0], [2.33, 4.8], [2.38, 5.7], [2.42, 9.1], [2.5, 10.9], [2.59, 7.3], [2.67, 9.1], [2.75, 9.6], [2.83, 14.6], [2.92, 28.6], [3.0, 39.6], [3.08, 30.5], [3.16, 11.4], [3.25, 9.5], [3.33, 9.0], [3.41, 11.1], [3.49, 16.2], [3.58, 25.8], [3.66, 49.9], [3.74, 80.4], [3.81, 111.4], [3.85, 116.6], [3.88, 132.9], [3.92, 147.8], [3.95, 163.5], [3.99, 178.0], [4.03, 196.2], [4.06, 209.8], [4.1, 221.1], [4.13, 221.6], [4.17, 206.5], [4.2, 152.0], [4.24, 122.3], [4.28, 129.6], [4.31, 131.0], [4.35, 138.4], [4.38, 141.1], [4.41, 136.9], [4.45, 121.4], [4.48, 108.0], [4.52, 81.1], [4.55, 77.5], [4.59, 78.3], [4.62, 87.4], [4.66, 101.9], [4.69, 103.7], [4.72, 88.0], [4.76, 96.2], [4.79, 89.6], [4.83, 94.9], [4.86, 106.0], [4.9, 109.1], [4.93, 105.8], [4.97, 113.3]]
reproduce:
  command: "python3 findings/code/cwise-j055010-091138-orion-t-dwarf/verify.py"
  files:
    - path: findings/code/cwise-j055010-091138-orion-t-dwarf/verify.py
      label: "Recomputes the quoted numbers from the tables"
    - path: findings/code/cwise-j055010-091138-orion-t-dwarf/pick.csv
      label: "Measurements of the object"
    - path: findings/code/cwise-j055010-091138-orion-t-dwarf/spherex_J0550.csv
      label: "SPHEREx brightness, 331 images"
    - path: findings/code/cwise-j055010-091138-orion-t-dwarf/blank_spots_J0550.csv
      label: "The same fit at 14 blank spots"
    - path: findings/code/cwise-j055010-091138-orion-t-dwarf/mean_t_dwarf_spectra.csv
      label: "Mean SPHEREx spectra of known dwarfs (Zenodo 24527431, CC BY 4.0)"
    - path: findings/code/cwise-j055010-091138-orion-t-dwarf/patches.csv
      label: "The patches searched in this run"
    - path: findings/code/cwise-j055010-091138-orion-t-dwarf/sweep_plane.py
      label: "The CatWISE2020 search, first run"
    - path: findings/code/cwise-j055010-091138-orion-t-dwarf/sweep3.py
      label: "The CatWISE2020 search, further circles"
    - path: findings/code/cwise-j055010-091138-orion-t-dwarf/sel.py
      label: "Cuts and match to known lists"
    - path: findings/code/cwise-j055010-091138-orion-t-dwarf/mover.py
      label: "Motion test on the unWISE pictures"
    - path: findings/code/cwise-j055010-091138-orion-t-dwarf/vetleft.py
      label: "Runs the motion test on a list"
    - path: findings/code/cwise-j055010-091138-orion-t-dwarf/shuffle.py
      label: "Shuffled-date control"
    - path: findings/code/cwise-j055010-091138-orion-t-dwarf/wv.py
      label: "Gets the unWISE pictures from WiseView"
    - path: findings/code/cwise-j055010-091138-orion-t-dwarf/sphs3.py
      label: "SPHEREx measurements"
    - path: findings/code/cwise-j055010-091138-orion-t-dwarf/s3cut.py
      label: "Reads parts of the public SPHEREx images"
    - path: findings/code/cwise-j055010-091138-orion-t-dwarf/sphx.py
      label: "Comparison with mean spectra"
    - path: findings/code/cwise-j055010-091138-orion-t-dwarf/h3base.py
      label: "SPHEREx fitting functions"
    - path: findings/code/cwise-j055010-091138-orion-t-dwarf/blank3.py
      label: "Blank-spot control"
    - path: findings/code/cwise-j055010-091138-orion-t-dwarf/sxpos.py
      label: "Position of the light in SPHEREx, with neighbour control"
  repo: null
  data_inputs: "CatWISE2020 (IRSA), unWISE pictures through WiseView, SPHEREx public images, Pan-STARRS DR2, UHS DR1, 2MASS, Gaia DR3"
credit:
  observed_by: "WISE and NEOWISE, SPHEREx, Pan-STARRS, UKIRT (UHS)"
  measured_by: "Survey catalogues; Derek Gathright with Claude (SPHEREx, unWISE and UHS measurements)"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter coldnbr hunt"
data:
  survey: "CatWISE2020, unWISE, SPHEREx, Pan-STARRS, UHS"
  release: "CatWISE2020; SPHEREx public images to late 2026"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: every finding by name, and attached tables by position"
    - "VizieR (CfA mirror): all 182 tables whose sky coverage includes the object, each queried alone"
    - "UltracoolSheet; 20 pc census (arXiv 2312.03639)"
    - "Source tables of arXiv 2611.37777, 2604.01323, 2604.22012, 2612.08216, 2411.01378, 2409.19191, 2408.14447, 2403.04592, 2301.09817, 2112.04678, 2108.05321, 2106.13408, 2011.11616, 2008.06396, 1911.12372 and 1908.08902"
    - "NED; VSX; arXiv, Zenodo and web searches by name"
    - "Couldn't check: SIMBAD (did not answer)"
  result: "Not on any brown dwarf list we could check. VizieR has it only in the WISE All-Sky, unWISE and CatWISE2020 catalogues. Gaia DR3 and 2MASS have no source at the place."
reported_to: "Star Hunter report 216; no astronomical authority yet"
---

## Plain-language summary
Brown dwarfs are balls of gas too light to shine like stars. This one looks like a cold one, probably about 100 light-years away in Orion. It is almost invisible in red light, bright in infrared, and drifts south past the background stars.

## Introduction
Searches for cold brown dwarfs often skip the Galactic plane, because crowding fakes both colours and motions. The CatWISE2020 and SPHEREx search of arXiv 2611.37777 stops at 10 degrees from it. We looked inside, and this object lies just within that edge.

## Methods
We searched circles of 2 degree radius near the plane for CatWISE2020 sources with W2 < 16.5, W1-W2 > 1.4 and motion above 0.2 arcsec/yr. We tested the ones left over from our first run for a moving light in unWISE pictures from 2010 to 2024, after removing everything that stays still. For this mover we measured SPHEREx images, fitting the neighbours too, and compared them with the mean spectra of known T dwarfs. We repeated the fit at blank spots nearby. We also fitted where the 4 um light sits in SPHEREx, and did the same for three steady neighbours. J comes from the UHS picture, calibrated with 43 2MASS stars.

## Results
| Test | Object | Control |
| --- | --- | --- |
| Moving light in unWISE W2 | 9.0 sigma | 7.2 at most in 300 shuffles |
| SPHEREx pattern | 15 | 2.3 at most at 14 blank spots |
| SPHEREx shift from CatWISE2020 | 3.93 +- 0.32 arcsec south | 1 arcsec or less for three neighbours |

J-W2 = 2.29 and W1-W2 = 1.58 match known dwarfs of type T5 to T7. Their brightness gives 30 pc (25 to 42) and a sideways speed near 40 km/s.

## Discussion
A reddened star or a distant galaxy would not move, and would not show the methane gap. SPHEREx alone cannot fix the type: mean spectra from T5 to T9 fit about equally well. The Pan-STARRS place lies about 0.7 arcsec off the WISE track, probably because faint neighbours pull the WISE position. The distance assumes a single object with normal brightness for its colour.
