---
id: tic-259122614-triply-eclipsing
name: TIC 259122614
short_description: "Three stars that hide one another: a third star crosses a close, non-eclipsing pair every 325 days"
claim: "TIC 259122614 (TYC 9262-2007-1, Gaia DR4 5798797734767985024, G = 10.5) is a candidate triply eclipsing triple whose inner 1.185 d pair does not eclipse. TESS saw three dips within one day in June 2019 (up to 15.6%) and one 5% dip in February 2026, both inside the forecast of the star's Gaia DR4 orbit (326.3 ± 1.0 d, inclination 89.9 ± 1.4 deg). One three-star model fits both events with an outer period of 325.40 d (325.20-325.56); the opposite order of the stars fits clearly worse (misfit 567 against 431)."
claim_type: archival candidate
kind: compact-hierarchical-triple-candidate
uat:
- Eclipsing binary stars
- Trinary stars
- Ellipsoidal variable stars
- Astrometric binary stars
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-25"
viewer: data-plot
images:
  cutout: findings/assets/tic-259122614-triply-eclipsing/cutout.webp
  cutout_label: "DECaPS DR2 colour (N up, E left)"
  fov_arcsec: 72
  survey: decaps
  figure: findings/assets/tic-259122614-triply-eclipsing/figure.webp
  figure_caption: "TESS light around the June 2019 event (third star in front of the pair) and the February 2026 event (third star behind), with the three-star model."
coords:
  ra_deg: 222.807167
  dec_deg: -70.399196
  epoch_mjd: 57936.375
identifiers:
- TIC 259122614
- Gaia DR4 5798797734767985024
- Gaia DR3 5798797734767985024
- TYC 9262-2007-1
summary_rows:
- label: Outer period
  value: "325.40 d (325.20-325.56), three-star model"
  dim: "Gaia DR4 orbit alone: 326.3 ± 1.0 d, inclination 89.9 ± 1.4 deg"
- label: Inner pair
  value: "1.18526 d, no eclipses, 1.3% tidal ripple"
  dim: "listed as an ellipsoidal candidate; VSX gives half this period"
- label: Event of 7-8 June 2019
  value: "three dips in one day: 15.6%, 8.4%, 9.1%"
  dim: "BTJD 1641.68, 1642.10, 1642.59 (TESS sector 12)"
- label: Event of 1 February 2026
  value: "one dip of about 5%, six hours"
  dim: "BTJD 4073.13 (TESS sector 99, in jitter-flagged data)"
- label: Same window in 31 neighbours
  value: "star 4.5%; neighbours -0.6% to +0.2%"
  dim: "3,641 other windows of the star: deepest 0.3%"
- label: Misfit, third star in front or behind in 2019
  value: "431 against 567"
  dim: "same data and model; the rival also needs Gaia's orbit direction turned round, which is not counted"
- label: Next eclipse
  value: "14-15 June 2027 (± 2 d), about 16%, a day long"
  dim: "then a 5% one on 14 November 2027"
viewer_data:
  plot:
    mode: scatter
    title: "TIC 259122614 at its two line-ups"
    x_label: Days from the middle of the event
    y_label: Fainter than usual (mag)
    invert_y: true
    series:
    - label: TESS, June 2019 (third star in front)
      color: '#2e6db4'
      style: points
      points:
      - [-1.294, -0.0006]
      - [-1.273, -0.0009]
      - [-1.252, -0.0011]
      - [-1.231, 0.0001]
      - [-1.210, -0.0010]
      - [-1.189, -0.0007]
      - [-1.169, 0.0000]
      - [-1.148, -0.0001]
      - [-1.127, -0.0004]
      - [-1.106, -0.0013]
      - [-1.085, -0.0013]
      - [-1.064, -0.0006]
      - [-1.044, -0.0007]
      - [-1.023, -0.0012]
      - [-1.002, 0.0003]
      - [-0.981, -0.0012]
      - [-0.960, -0.0003]
      - [-0.939, -0.0002]
      - [-0.919, -0.0011]
      - [-0.898, 0.0000]
      - [-0.877, -0.0005]
      - [-0.856, -0.0010]
      - [-0.835, -0.0006]
      - [-0.814, -0.0007]
      - [-0.794, 0.0004]
      - [-0.773, -0.0008]
      - [-0.752, -0.0010]
      - [-0.731, -0.0007]
      - [-0.710, -0.0008]
      - [-0.689, -0.0017]
      - [-0.669, -0.0006]
      - [-0.648, -0.0006]
      - [-0.627, -0.0005]
      - [-0.606, 0.0009]
      - [-0.585, 0.0003]
      - [-0.564, 0.0000]
      - [-0.544, 0.0010]
      - [-0.523, 0.0149]
      - [-0.502, 0.0464]
      - [-0.481, 0.0895]
      - [-0.460, 0.1371]
      - [-0.439, 0.1748]
      - [-0.419, 0.1835]
      - [-0.398, 0.1546]
      - [-0.377, 0.1104]
      - [-0.356, 0.0669]
      - [-0.335, 0.0293]
      - [-0.314, 0.0061]
      - [-0.294, 0.0010]
      - [-0.273, 0.0000]
      - [-0.252, 0.0020]
      - [-0.231, 0.0009]
      - [-0.210, 0.0022]
      - [-0.189, 0.0010]
      - [-0.169, 0.0024]
      - [-0.148, 0.0111]
      - [-0.127, 0.0231]
      - [-0.106, 0.0357]
      - [-0.085, 0.0521]
      - [-0.064, 0.0672]
      - [-0.044, 0.0811]
      - [-0.023, 0.0919]
      - [-0.002, 0.0955]
      - [0.019, 0.0945]
      - [0.040, 0.0850]
      - [0.061, 0.0698]
      - [0.081, 0.0514]
      - [0.102, 0.0326]
      - [0.123, 0.0169]
      - [0.144, 0.0051]
      - [0.165, 0.0024]
      - [0.186, 0.0024]
      - [0.206, 0.0013]
      - [0.227, 0.0029]
      - [0.248, 0.0022]
      - [0.269, 0.0024]
      - [0.290, 0.0022]
      - [0.311, 0.0018]
      - [0.331, 0.0024]
      - [0.352, 0.0022]
      - [0.373, 0.0075]
      - [0.394, 0.0231]
      - [0.415, 0.0464]
      - [0.436, 0.0707]
      - [0.456, 0.0930]
      - [0.477, 0.1030]
      - [0.498, 0.1000]
      - [0.519, 0.0816]
      - [0.540, 0.0545]
      - [0.561, 0.0259]
      - [0.581, 0.0069]
      - [0.602, 0.0005]
      - [0.623, 0.0017]
      - [0.644, 0.0018]
      - [0.665, 0.0016]
      - [0.686, 0.0017]
      - [0.706, 0.0029]
      - [0.727, 0.0040]
      - [0.748, 0.0010]
      - [0.769, 0.0019]
      - [0.790, 0.0016]
      - [0.811, 0.0014]
      - [0.831, 0.0004]
      - [0.852, 0.0019]
      - [0.873, 0.0015]
      - [0.894, 0.0020]
      - [0.915, 0.0013]
      - [0.936, 0.0012]
      - [0.956, 0.0014]
      - [0.977, 0.0016]
      - [0.998, 0.0018]
      - [1.019, 0.0002]
      - [1.040, 0.0018]
      - [1.061, 0.0017]
      - [1.081, 0.0016]
      - [1.165, 0.0013]
      - [1.186, 0.0018]
      - [1.206, 0.0015]
      - [1.227, 0.0015]
      - [1.269, 0.0025]
      - [1.290, 0.0010]
    - label: TESS, February 2026 (third star behind)
      color: '#c8551b'
      style: points
      points:
      - [-1.299, -0.0021]
      - [-1.289, -0.0009]
      - [-1.278, -0.0018]
      - [-1.268, -0.0016]
      - [-1.254, -0.0039]
      - [-1.240, -0.0006]
      - [-1.230, -0.0006]
      - [-1.219, -0.0012]
      - [-1.205, -0.0023]
      - [-1.195, -0.0026]
      - [-1.184, -0.0016]
      - [-1.171, -0.0020]
      - [-1.157, -0.0014]
      - [-1.146, -0.0004]
      - [-1.136, -0.0010]
      - [-1.122, 0.0000]
      - [-1.108, -0.0017]
      - [-1.098, -0.0015]
      - [-1.087, -0.0010]
      - [-1.073, -0.0001]
      - [-1.063, -0.0003]
      - [-1.052, 0.0023]
      - [-1.039, 0.0035]
      - [-1.025, 0.0025]
      - [-1.014, 0.0025]
      - [-1.004, -0.0001]
      - [-0.990, -0.0016]
      - [-0.976, -0.0017]
      - [-0.966, 0.0004]
      - [-0.955, -0.0011]
      - [-0.941, -0.0015]
      - [-0.931, -0.0011]
      - [-0.921, -0.0009]
      - [-0.907, -0.0007]
      - [-0.893, -0.0009]
      - [-0.882, -0.0006]
      - [-0.872, -0.0014]
      - [-0.858, -0.0025]
      - [-0.844, -0.0021]
      - [-0.834, -0.0020]
      - [-0.823, -0.0017]
      - [-0.809, -0.0024]
      - [-0.796, -0.0012]
      - [-0.785, 0.0001]
      - [-0.775, 0.0002]
      - [-0.761, -0.0012]
      - [-0.750, 0.0005]
      - [-0.741, -0.0009]
      - [-0.728, 0.0006]
      - [-0.714, -0.0007]
      - [-0.701, -0.0002]
      - [-0.690, 0.0021]
      - [-0.680, 0.0002]
      - [-0.666, 0.0002]
      - [-0.652, 0.0012]
      - [-0.642, 0.0005]
      - [-0.631, 0.0000]
      - [-0.617, 0.0019]
      - [-0.607, 0.0044]
      - [-0.596, 0.0020]
      - [-0.583, 0.0017]
      - [-0.569, 0.0032]
      - [-0.558, 0.0051]
      - [-0.548, 0.0020]
      - [-0.534, 0.0004]
      - [-0.520, 0.0034]
      - [-0.511, 0.0059]
      - [-0.499, 0.0025]
      - [-0.485, 0.0010]
      - [-0.475, 0.0021]
      - [-0.465, 0.0030]
      - [-0.451, 0.0020]
      - [-0.436, 0.0021]
      - [-0.426, 0.0024]
      - [-0.416, 0.0046]
      - [-0.402, 0.0045]
      - [-0.388, 0.0042]
      - [-0.378, -0.0000]
      - [-0.367, 0.0046]
      - [-0.353, 0.0028]
      - [-0.343, 0.0000]
      - [-0.332, 0.0040]
      - [-0.318, 0.0050]
      - [-0.305, 0.0016]
      - [-0.294, 0.0031]
      - [-0.284, 0.0037]
      - [-0.270, 0.0028]
      - [-0.256, 0.0030]
      - [-0.247, 0.0070]
      - [-0.235, 0.0048]
      - [-0.221, 0.0063]
      - [-0.209, 0.0052]
      - [-0.196, 0.0040]
      - [-0.187, 0.0058]
      - [-0.173, 0.0025]
      - [-0.162, 0.0002]
      - [-0.155, 0.0048]
      - [-0.138, 0.0043]
      - [-0.124, 0.0054]
      - [-0.114, 0.0108]
      - [-0.103, 0.0141]
      - [-0.089, 0.0200]
      - [-0.080, 0.0280]
      - [-0.067, 0.0348]
      - [-0.055, 0.0426]
      - [-0.041, 0.0480]
      - [-0.027, 0.0549]
      - [-0.019, 0.0614]
      - [-0.003, 0.0531]
      - [0.007, 0.0495]
      - [0.016, 0.0459]
      - [0.031, 0.0412]
      - [0.042, 0.0303]
      - [0.055, 0.0249]
      - [0.068, 0.0181]
      - [0.077, 0.0170]
      - [0.085, 0.0094]
      - [0.097, 0.0095]
      - [0.111, 0.0035]
      - [0.126, 0.0022]
      - [0.137, 0.0108]
      - [0.155, 0.0089]
      - [0.166, 0.0106]
      - [0.184, 0.0048]
      - [0.210, 0.0074]
      - [0.238, 0.0082]
      - [0.294, 0.0017]
      - [0.382, 0.0080]
      - [0.477, 0.0081]
      - [0.487, -0.0002]
      - [0.497, 0.0018]
      - [0.508, 0.0014]
      - [0.522, 0.0014]
      - [0.536, 0.0010]
      - [0.546, -0.0001]
      - [0.556, 0.0004]
      - [0.570, 0.0003]
      - [0.584, -0.0004]
      - [0.595, -0.0019]
      - [0.605, -0.0017]
      - [0.619, 0.0020]
      - [0.629, 0.0016]
      - [0.640, 0.0002]
reproduce:
  command: python3 findings/code/tic-259122614-triply-eclipsing/analysis.py
  files:
  - path: findings/code/tic-259122614-triply-eclipsing/analysis.py
    label: "Recomputes the misfits, the tidal ripple and the next eclipses (numpy, scipy, pandas; seconds)"
  - path: findings/code/tic-259122614-triply-eclipsing/threestars.py
    label: "The three-star model, its search and its error-bar sampler"
  - path: findings/code/tic-259122614-triply-eclipsing/results.json
    label: "Output of analysis.py"
  - path: findings/code/tic-259122614-triply-eclipsing/tess_s12.csv
    label: "TESS sector 12 light around the 2019 event"
  - path: findings/code/tic-259122614-triply-eclipsing/tess_s99.csv
    label: "TESS sector 99 light around the 2026 event"
  - path: findings/code/tic-259122614-triply-eclipsing/gaia_speeds.csv
    label: "33 Gaia DR4 visit speeds"
  - path: findings/code/tic-259122614-triply-eclipsing/quiet_light.csv
    label: "Light with no eclipse in it (Gaia visits, TESS sectors 65 and 100)"
  - path: findings/code/tic-259122614-triply-eclipsing/neighbours_2026.csv
    label: "The 2026 window measured for 31 neighbours"
  - path: findings/code/tic-259122614-triply-eclipsing/gaia_forecast.csv
    label: "Gaia DR4's orbit carried to both events, 1,000 draws"
  - path: findings/code/tic-259122614-triply-eclipsing/next_eclipses.csv
    label: "Eclipse forecasts to 2030"
  - path: findings/code/tic-259122614-triply-eclipsing/README.md
    label: "Where each table comes from"
  repo: null
  data_inputs: "Gaia DR4 nss_two_body_orbit, visit speeds (EPOCH_PARAMETERS_RVS_SINGLE), visit photometry and RVS visit spectra; TESS full-frame images of sectors 12, 38, 39, 65, 99, 100, 101 and 102 (TESScut); ASAS-3; ASAS-SN"
credit:
  observed_by: "ESA Gaia, NASA TESS, ASAS"
  measured_by: "Derek Gathright (@derek), with Claude (Anthropic)"
  found_by: "Ellipsoidal pair: Green et al. 2023 (candidate). Outer orbit: Gaia Collaboration, DR4. Outer eclipses: Derek Gathright (@derek), with Claude (Anthropic)"
data:
  survey: "Gaia, TESS and ASAS"
  release: "Gaia DR4; TESS sectors 12 to 102; ASAS-3"
  usage_rules: "Public archive data"
known_check:
  date: "2026-12-25"
  sources:
  - "SIMBAD (IDIA mirror), VSX, TESS-EB, TOI, CTOI"
  - "all 180 VizieR tables that cover the position, including Green et al. 2023 (J/MNRAS/522/29), Kostov et al. 2025 tables 2, 3 and 4 and IJspeert et al. 2024"
  - "336 Zenodo records on Gaia DR4 binaries, triples and eclipses (1,180 files under 6 MB)"
  - "web search"
  - "Skydex (2,463 findings, by identifier)"
  result: "SIMBAD lists the star as a pulsating variable with no references; VSX lists a pulsator at 0.5926 d, half the orbital period. Green et al. 2023, Kostov et al. 2025 (table 2, unvetted), IJspeert et al. 2024 and one Zenodo test table (25210453) carry it for the 1.185 d signal only, and Gaia DR4 lists the 326 d orbit. We found no report of the outer eclipses or of the star as a triple. Not checked: NASA ADS and 218 Zenodo files over 6 MB."
reported_to: "not yet"
---

## Plain-language summary
What looks like one star in Circinus, about 2,600 light-years away, is probably three. Two stars circle each other every 28 hours without ever hiding each other. A third star circles the pair every 325 days, seen exactly edge-on, so it crosses in front of the pair and later slips behind it. TESS caught one of each.

## Introduction
Triples in which the third star and the inner pair eclipse one another are rare, and almost all known ones were found because the pair itself eclipses. Here the pair only ripples, so the outer eclipses are the only eclipses there are.

## Methods
The star was a lead from a search of Gaia DR4 orbits whose star also shows a short-period signal. We cut our own light curves from the TESS full-frame images of eight sectors, removed the pair's 1.185 d ripple, and compared every event with the line-up times of Gaia's orbit. One model of three limb-darkened stars on two Kepler orbits was fitted to both events, 33 Gaia visit speeds, the size of the tidal ripple, the absence of inner eclipses and the light in which no eclipse was seen. The opposite order of the stars was searched separately.

## Results
| Test | Result |
|---|---|
| 2019 event against Gaia's forecast | 6 d before the forecast middle, inside its spread (1,000 draws) |
| 2026 event against Gaia's forecast | 16 d before the forecast middle, inside its spread |
| 2026 window in 31 neighbours, same pictures | star 4.5%; neighbours -0.6% to +0.2% |
| 3,641 other 2.4-hour windows of the star | deepest drop 0.3% |
| Misfit, third star in front in 2019 | 431 |
| Misfit, third star behind in 2019 (best of three search rounds) | 567 |
| Tidal ripple, model against measured | 1.6% against 1.3% |

In the preferred solution the pair holds about 2.0 and 1.0 solar masses and the third star 1.2, on an outer orbit of about 1.5 au with eccentricity 0.19. The pair's orbit is tilted by about 62 degrees against the outer one.

## Discussion
- **Why three dips in 2019:** the third star takes about a day to cross, and the pair turns almost once in that time, so one star of the pair is covered, the other grazed, and the first covered again.
- **Tilt:** with no inner eclipses the two orbits must differ by roughly 35 degrees or more, whatever the model. That is unusual for so tight a triple.
- **Limits:** Gaia's spectra show one set of lines, and a search for the second star in the visit spectra found nothing above shuffled controls, so the masses are rough. A second family of solutions with a 2.9 solar-mass second star fits somewhat worse (447) and looks unlikely. The model leaves 24% of the light unblocked, while catalogued neighbours give 7%. The 2026 event sits in data flagged for pointing jitter.
- **Older data:** ASAS-3 has three good nights over 0.1 mag faint between 2003 and 2006. Two are three periods apart but 6 to 9 days before the model's forecast; they would fit a period of 325.86 d. They remain unexplained.
- **Decisive check:** photometry around 14-15 June 2027 (about 16% deep, several dips over a day) and 14 November 2027 (about 5%), and sharp spectra over one orbit.
