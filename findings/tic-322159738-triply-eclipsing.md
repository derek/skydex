---
id: tic-322159738-triply-eclipsing
name: TIC 322159738
short_description: "Three stars that hide one another: a touching pair slips behind its larger companion every 155 days"
claim: "The contact binary TIC 322159738 (Gaia DR4 270031882460719360, P = 0.258 d) is a candidate triply eclipsing triple. A 27-hour dip in TESS sector 19 falls 1.7 days from the line-up forecast by its 154.73 ± 0.29 d Gaia DR4 orbit, and the pair's flicker stops at the bottom of the dip. ZTF saw it faint again on the same 154.742 ± 0.010 d beat on six more nights: three deep eclipses (pair behind) and three shallow ones (pair in front)."
claim_type: archival candidate
kind: compact-hierarchical-triple-candidate
uat:
- Eclipsing binary stars
- Trinary stars
- Contact binary stars
- Astrometric binary stars
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: findings/assets/tic-322159738-triply-eclipsing/cutout.webp
  cutout_label: "Pan-STARRS i, r, g (N up, E left); the dark dot is saturation"
  fov_arcsec: 60
  survey: panstarrs
  figure: findings/assets/tic-322159738-triply-eclipsing/figure.webp
  figure_caption: "a: the TESS dip, where the pair's flicker stops; b and c: ZTF brightness around the two kinds of outer eclipse."
coords:
  ra_deg: 86.380770
  dec_deg: 58.989389
  epoch_mjd: 57936.375
identifiers:
- TIC 322159738
- Gaia DR4 270031882460719360
- Gaia DR3 270031882460719360
- ATO J086.3807+58.9893
summary_rows:
- label: Outer period
  value: "154.742 ± 0.010 d (TESS + ZTF)"
  dim: "Gaia DR4 orbit alone: 154.73 ± 0.29 d"
- label: Inner pair
  value: "0.258 d contact binary"
  dim: "listed by ATLAS and Gaia"
- label: Deep outer eclipse
  value: "11.5% in TESS, 0.15-0.21 mag in ZTF, 27 h"
  dim: "middle at BTJD 1819.14"
- label: Shallow outer eclipse
  value: "0.05-0.09 mag in ZTF"
  dim: "60.3 d before the deep one"
- label: Flicker at the bottom of the dip
  value: "0.03 ± 0.05 of normal"
  dim: "a day earlier: 0.99 ± 0.05"
- label: Next deep eclipse
  value: "13 February 2027, about 06:00 UTC (± 3 h)"
  dim: "then 17-18 July and 19 December 2027"
viewer_data:
  plot:
    mode: scatter
    title: "TIC 322159738 around its outer eclipses, folded on 154.74 days"
    x_label: Days from predicted middle
    y_label: Fainter than usual (mag)
    invert_y: true
    series:
    - label: ZTF, pair behind the third star
      color: '#2e6db4'
      style: points
      points:
      - [-5.988, 0.000]
      - [-5.947, -0.061]
      - [-5.868, 0.019]
      - [-5.755, -0.040]
      - [-5.636, 0.009]
      - [-4.880, -0.003]
      - [-4.872, 0.017]
      - [-4.841, 0.002]
      - [-4.750, -0.006]
      - [-4.715, -0.008]
      - [-4.587, 0.048]
      - [-4.486, 0.002]
      - [-3.906, -0.004]
      - [-3.905, 0.003]
      - [-3.797, -0.004]
      - [-2.949, -0.074]
      - [-2.915, 0.002]
      - [-2.908, 0.004]
      - [-2.819, 0.007]
      - [-2.709, -0.019]
      - [-2.702, -0.038]
      - [-2.700, 0.002]
      - [-2.668, 0.001]
      - [-2.636, 0.003]
      - [-2.536, -0.019]
      - [-2.296, 0.019]
      - [-2.236, 0.001]
      - [-1.796, -0.011]
      - [-1.771, -0.008]
      - [-0.873, 0.006]
      - [-0.463, 0.009]
      - [-0.154, 0.147]
      - [0.012, 0.211]
      - [0.072, 0.167]
      - [0.090, 0.149]
      - [0.110, 0.196]
      - [0.603, 0.003]
      - [0.654, -0.004]
      - [1.108, 0.018]
      - [1.116, -0.006]
      - [1.117, -0.004]
      - [1.130, -0.004]
      - [1.301, 0.002]
      - [1.368, -0.007]
      - [1.439, 0.024]
      - [1.520, -0.000]
      - [2.203, 0.003]
      - [3.010, 0.017]
      - [3.071, -0.009]
      - [3.157, -0.000]
      - [3.181, 0.000]
      - [3.234, -0.018]
      - [4.017, 0.004]
      - [4.493, 0.003]
      - [4.516, 0.040]
      - [5.077, 0.022]
      - [5.152, 0.010]
      - [5.177, -0.006]
    - label: ZTF, pair in front (60.3 d earlier)
      color: '#c8551b'
      style: points
      points:
      - [-5.645, -0.011]
      - [-5.575, 0.011]
      - [-5.467, 0.006]
      - [-5.437, -0.041]
      - [-5.375, -0.041]
      - [-5.302, 0.025]
      - [-4.827, 0.017]
      - [-4.667, 0.013]
      - [-4.583, -0.007]
      - [-3.853, -0.037]
      - [-3.220, 0.000]
      - [-3.090, -0.044]
      - [-2.163, -0.026]
      - [-2.012, 0.010]
      - [-1.862, 0.000]
      - [-1.819, 0.002]
      - [-1.772, 0.048]
      - [-1.762, 0.015]
      - [-1.687, -0.004]
      - [-1.626, 0.002]
      - [-1.587, -0.015]
      - [-1.546, -0.003]
      - [-1.451, -0.003]
      - [-1.408, -0.037]
      - [-1.349, 0.005]
      - [-1.289, -0.014]
      - [-1.231, -0.003]
      - [-1.184, -0.005]
      - [-0.909, -0.021]
      - [-0.869, 0.009]
      - [-0.439, -0.015]
      - [-0.090, 0.091]
      - [-0.014, 0.087]
      - [0.165, 0.073]
      - [0.165, 0.074]
      - [0.283, 0.006]
      - [0.294, 0.076]
      - [0.377, 0.053]
      - [0.466, 0.003]
      - [0.553, -0.004]
      - [0.631, 0.024]
      - [0.727, 0.009]
      - [0.751, -0.009]
      - [0.770, 0.026]
      - [1.121, -0.024]
      - [1.194, 0.013]
      - [1.394, -0.014]
      - [1.413, -0.033]
      - [1.478, -0.018]
      - [1.480, 0.007]
      - [1.483, -0.003]
      - [1.485, -0.003]
      - [1.488, 0.013]
      - [1.549, 0.002]
      - [1.610, -0.001]
      - [2.083, -0.006]
      - [2.131, -0.011]
      - [2.279, -0.001]
      - [2.395, 0.023]
      - [2.477, 0.002]
      - [2.480, -0.004]
      - [2.482, -0.005]
      - [2.485, 0.012]
      - [2.487, 0.004]
      - [2.672, -0.013]
      - [2.674, -0.004]
      - [2.732, 0.006]
      - [2.737, -0.007]
      - [2.962, 0.047]
      - [2.984, 0.011]
      - [3.140, -0.012]
      - [3.140, -0.009]
      - [4.198, 0.005]
      - [4.282, -0.010]
      - [4.479, -0.002]
      - [4.482, -0.014]
      - [4.484, 0.014]
      - [4.487, 0.014]
      - [4.489, 0.009]
      - [4.603, -0.035]
      - [4.692, -0.011]
      - [4.705, 0.000]
      - [4.727, 0.025]
      - [4.763, 0.000]
      - [5.138, -0.011]
      - [5.204, -0.015]
      - [5.349, -0.019]
      - [5.407, 0.020]
      - [5.940, 0.019]
    - label: TESS sector 19
      color: '#777777'
      style: points
      points:
      - [-1.981, -0.001]
      - [-1.960, -0.002]
      - [-1.939, 0.001]
      - [-1.918, -0.003]
      - [-1.898, 0.002]
      - [-1.877, -0.004]
      - [-1.856, 0.001]
      - [-1.835, 0.004]
      - [-1.814, 0.001]
      - [-1.793, -0.001]
      - [-1.773, -0.006]
      - [-1.752, 0.002]
      - [-1.731, -0.001]
      - [-1.710, -0.004]
      - [-1.689, -0.003]
      - [-1.668, -0.004]
      - [-1.648, -0.004]
      - [-1.627, -0.002]
      - [-1.606, 0.001]
      - [-1.585, 0.002]
      - [-1.564, -0.003]
      - [-1.543, -0.000]
      - [-1.523, -0.003]
      - [-1.502, 0.002]
      - [-1.481, 0.002]
      - [-1.460, 0.000]
      - [-1.439, -0.003]
      - [-1.418, -0.002]
      - [-1.398, -0.003]
      - [-1.377, -0.000]
      - [-1.356, -0.002]
      - [-1.335, -0.000]
      - [-1.314, -0.004]
      - [-1.293, 0.000]
      - [-1.273, -0.004]
      - [-1.252, -0.000]
      - [-1.231, -0.001]
      - [-1.210, -0.003]
      - [-1.189, -0.003]
      - [-1.168, -0.004]
      - [-1.148, -0.002]
      - [-1.127, -0.001]
      - [-1.106, -0.001]
      - [-1.085, -0.003]
      - [-1.064, 0.004]
      - [-1.043, -0.006]
      - [-1.023, 0.001]
      - [-1.002, 0.002]
      - [-0.981, -0.001]
      - [-0.960, -0.002]
      - [-0.939, 0.001]
      - [-0.918, -0.004]
      - [-0.898, 0.003]
      - [-0.877, -0.003]
      - [-0.856, -0.002]
      - [-0.835, -0.001]
      - [-0.814, -0.002]
      - [-0.793, -0.003]
      - [-0.773, 0.003]
      - [-0.752, -0.003]
      - [-0.731, -0.001]
      - [-0.710, -0.000]
      - [-0.689, 0.003]
      - [-0.668, -0.006]
      - [-0.648, -0.007]
      - [-0.627, -0.004]
      - [-0.606, -0.006]
      - [-0.585, 0.003]
      - [-0.564, 0.002]
      - [-0.543, -0.005]
      - [-0.523, 0.006]
      - [-0.502, 0.029]
      - [-0.481, 0.035]
      - [-0.460, 0.029]
      - [-0.439, 0.015]
      - [-0.418, 0.013]
      - [-0.398, 0.029]
      - [-0.377, 0.055]
      - [-0.356, 0.065]
      - [-0.335, 0.071]
      - [-0.314, 0.057]
      - [-0.293, 0.052]
      - [-0.273, 0.068]
      - [-0.252, 0.093]
      - [-0.231, 0.096]
      - [-0.210, 0.103]
      - [-0.189, 0.106]
      - [-0.168, 0.089]
      - [-0.148, 0.107]
      - [-0.127, 0.130]
      - [-0.106, 0.131]
      - [-0.085, 0.133]
      - [-0.064, 0.132]
      - [-0.043, 0.098]
      - [-0.023, 0.110]
      - [-0.002, 0.144]
      - [0.019, 0.149]
      - [0.040, 0.148]
      - [0.061, 0.141]
      - [0.082, 0.104]
      - [0.102, 0.101]
      - [0.123, 0.133]
      - [0.144, 0.129]
      - [0.165, 0.117]
      - [0.186, 0.111]
      - [0.207, 0.086]
      - [0.227, 0.073]
      - [0.248, 0.087]
      - [0.269, 0.087]
      - [0.290, 0.088]
      - [0.311, 0.078]
      - [0.332, 0.057]
      - [0.352, 0.035]
      - [0.373, 0.034]
      - [0.394, 0.049]
      - [0.415, 0.049]
      - [0.436, 0.043]
      - [0.457, 0.015]
      - [0.477, 0.005]
      - [0.498, 0.001]
      - [0.519, 0.006]
      - [0.540, 0.007]
      - [0.561, 0.007]
      - [0.582, -0.001]
      - [0.602, 0.001]
      - [0.623, -0.000]
      - [0.644, -0.000]
      - [0.665, -0.004]
      - [0.686, 0.001]
      - [0.707, -0.002]
      - [0.727, -0.001]
      - [0.748, -0.002]
      - [0.769, -0.000]
      - [0.790, 0.001]
      - [0.811, -0.002]
      - [0.832, -0.001]
      - [0.852, -0.000]
      - [0.873, 0.001]
      - [0.894, 0.002]
      - [0.915, 0.002]
      - [0.936, -0.006]
      - [0.957, -0.003]
      - [0.977, -0.005]
      - [0.998, -0.001]
      - [1.019, -0.004]
      - [1.040, -0.001]
      - [1.061, -0.006]
      - [1.082, -0.007]
      - [1.102, -0.001]
      - [1.123, 0.002]
      - [1.144, -0.003]
      - [1.165, 0.005]
      - [1.186, -0.003]
      - [1.207, -0.004]
      - [1.227, -0.009]
      - [1.248, 0.001]
      - [1.269, -0.000]
      - [1.290, 0.001]
      - [1.311, 0.002]
      - [1.332, 0.002]
      - [1.352, -0.001]
      - [1.373, 0.006]
      - [1.394, -0.000]
      - [1.415, 0.001]
      - [1.436, 0.000]
      - [1.457, 0.002]
      - [1.477, -0.002]
      - [1.498, -0.002]
      - [1.519, 0.001]
      - [1.540, 0.001]
      - [1.561, 0.004]
      - [1.582, -0.001]
      - [1.602, 0.001]
      - [1.623, -0.001]
      - [1.644, 0.000]
      - [1.665, -0.000]
      - [1.686, 0.003]
      - [1.707, -0.000]
      - [1.727, 0.004]
      - [1.748, 0.000]
      - [1.769, -0.002]
      - [1.790, 0.001]
      - [1.811, 0.003]
      - [1.832, 0.001]
      - [1.853, 0.002]
      - [1.873, 0.000]
      - [1.894, 0.005]
      - [1.915, -0.000]
      - [1.936, 0.003]
      - [1.957, -0.002]
      - [1.978, 0.003]
reproduce:
  command: python3 findings/code/tic-322159738-triply-eclipsing/analysis.py
  files:
  - path: findings/code/tic-322159738-triply-eclipsing/analysis.py
    label: "Recomputes every number (numpy, pandas; seconds)"
  - path: findings/code/tic-322159738-triply-eclipsing/figure.py
    label: "Draws the figure"
  - path: findings/code/tic-322159738-triply-eclipsing/results.json
    label: "Output of analysis.py"
  - path: findings/code/tic-322159738-triply-eclipsing/tess_s19.csv
    label: "TESS sector 19 light curve and model"
  - path: findings/code/tic-322159738-triply-eclipsing/ztf.csv
    label: "1,004 ZTF points with the pair pattern removed"
  - path: findings/code/tic-322159738-triply-eclipsing/eclipse_shape.csv
    label: "Eclipse shape from the TESS model"
  - path: findings/code/tic-322159738-triply-eclipsing/orbit_dr4.csv
    label: "Gaia DR4 orbit and masses"
  - path: findings/code/tic-322159738-triply-eclipsing/next_eclipses.csv
    label: "Predicted line-ups to 2028"
  - path: findings/code/tic-322159738-triply-eclipsing/candidates.csv
    label: "Other stars from the same search"
  - path: findings/code/tic-322159738-triply-eclipsing/README.md
    label: "Where each table comes from"
  repo: null
  data_inputs: "Gaia DR4 nss_two_body_orbit, nss_masses and vari_eclipsing_binary; TESS sector 19 full-frame images (TESScut) and QLP light curves; ZTF public light curves via the SNAD database"
credit:
  observed_by: "ESA Gaia, NASA TESS, Zwicky Transient Facility"
  measured_by: "Derek Gathright (@derek), with Claude (Anthropic)"
  found_by: "Contact binary: ATLAS (Heinze et al. 2018) and Gaia DR3. Outer orbit: Gaia Collaboration, DR4. Outer eclipses: Derek Gathright (@derek), with Claude (Anthropic)"
data:
  survey: "Gaia, TESS and ZTF"
  release: "Gaia DR4; TESS sector 19; ZTF public data release via SNAD"
  usage_rules: "Public archive data"
known_check:
  date: "2026-12-24"
  sources:
  - "VSX, ATLAS variable stars (Heinze et al. 2018), TESS-EB (Prsa et al. 2022), Kostov et al. 2025 tables 2, 3 and 4, TOI, CTOI"
  - "seven papers on triply eclipsing triples, including arXiv:2204.02539, 2309.01639, 2403.12041, 2510.04565 and 2610.31200"
  - "Islam 2026 (arXiv:2612.32025), by identifier in the text"
  - "about 1,800 files under 20 MB from 290 Zenodo records on Gaia DR4 binaries, triples and eclipses"
  - "web search"
  - "Skydex"
  result: "ATLAS lists the 0.258 d contact binary, VSX and Gaia DR3 list it as an eclipsing variable, and Gaia DR4 lists the 154.73 d orbit. We found no report of the outer eclipses or of the star as a triple. Not checked: SIMBAD (down), NASA ADS, and 325 Zenodo files over 20 MB."
reported_to: "not yet"
---

## Plain-language summary
What looks like one star, about 3,700 light-years away, is three. Two small stars touch and circle each other in six hours. Every 155 days they slip behind a larger third star and their flicker goes out; 94 days later they cross in front of it. Gaia's orbit said when to look.

## Introduction
Triple stars lined up well enough for the pair and the third star to hide each other are rare: little more than a hundred candidates are known. They allow unusually direct sizes and masses.

## Methods
We took Gaia DR4 orbits of stars that also hold a short-period eclipsing pair (1,650 brighter than G = 14.3), removed each pair's own pattern from the TESS light, and looked for extra dips near Gaia's line-up times. For this star we then removed the 0.258 d pattern from ZTF photometry and folded it on the TESS dip.

## Results
| Test | Result |
|---|---|
| TESS dip against Gaia's forecast | 1.7 d early (forecast error about 14 d) |
| ZTF points within 0.2 d of a deep eclipse | 5 of 5 fainter by over 0.1 mag |
| All other ZTF points | 0 of 999 that faint |
| 2,000 random eclipse times, same period | never one point that faint |
| Position of the lost light (TESS) | 1.0 ± 0.4 arcsec from the star |

The search also returned five triply eclipsing stars that were already known. Three more stars showed one extra dip each (candidates.csv).

## Discussion
- **Which star is in front:** at the deep eclipse the flicker vanishes, so the pair is hidden. A crossing pair could mimic this only if both surfaces were equally bright, which the unequal eclipse depths argue against.
- **Neighbours:** stars 13 and 17 arcsec away share the TESS pixels, but ZTF separates them.
- **Limits:** the deep eclipse was caught on three ZTF nights and once by TESS, the shallow one on three nights. TESS missed the other line-ups. The pair's clock wanders by minutes, so we could not test the orbit by eclipse timing. Sizes are not measured.
- **Decisive check:** photometry through 13 February 2027, and spectra showing the third star and the pair moving oppositely.
