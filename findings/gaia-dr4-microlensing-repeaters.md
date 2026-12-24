---
id: gaia-dr4-microlensing-repeaters
name: "Gaia DR4 2028409734172869248 (Gaia18dvi)"
batch_count: 6
short_description: "Six stars on Gaia's lensing list brightened a second time, which a single passing star would not do"
claim: "Contaminant candidates in the Gaia DR4 microlensing table: of 496 events with usable later photometry (388 in ZTF, 152 in Gaia Science Alerts light curves), six sources brightened again by 0.18 to 0.48 mag, 2 to 8 years after the listed event. Five of the six are among the 132 low-magnification events with u0 >= 0.9 (3.8 per cent, 95 per cent range 1.2 to 8.6), none among the 285 with u0 < 0.7. The clearest, Gaia18dvi, rose 0.24 mag in December 2018 and 0.48 mag in 2023, with a g/r flux ratio of 0.74 +/- 0.06 in the second rise."
claim_type: "candidates: new behaviour of catalogued sources"
kind: microlensing-contaminant-candidates
uat:
  - "Gravitational microlensing"
  - "Variable stars"
  - "Time domain astronomy"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: "findings/assets/gaia-dr4-microlensing-repeaters/cutout.webp"
  cutout_label: "Pan-STARRS1 colour (N up, E left)"
  fov_arcsec: 60
  survey: auto
  blink_surveys: ["ps1", "dss2"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 297.879577
  dec_deg: 28.187011
  epoch_mjd: null
identifiers:
  - "Gaia DR4 2028409734172869248"
  - "Gaia18dvi"
  - "AT 2018kam"
  - "Gaia DR4 5972737411950736256"
  - "Gaia20bsd"
  - "Gaia DR4 2175723435928457984"
  - "Gaia DR4 4265847834395446912"
  - "Gaia DR4 2202849491607327360"
  - "Gaia DR4 4320988750504502272"
summary_rows:
  - label: events with later data
    value: "496 of 1,359"
    dim: "ZTF and Gaia Science Alerts"
  - label: brightened again
    value: "6 (1.2%)"
    dim: "95% range 0.4 to 2.6%"
  - label: with u0 of 0.9 or more
    value: "5 of 132 (3.8%)"
    dim: "95% range 1.2 to 8.6%"
  - label: upside-down control
    value: "0 of 388 in ZTF, 1 of 152 in Gaia alerts"
    dim: "the one is a faint neighbour's readings mixed in"
  - label: lead star, first and second rise
    value: "0.24 mag (Dec 2018), 0.48 mag (2023)"
    dim: "Gaia G"
  - label: what it needs
    value: "one spectrum per star"
    dim: "G 14.5 to 18.4"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Magnitudes brighter than usual"
    invert_y: false
    series:
      - label: "Gaia G (Science Alerts)"
        color: "#5B4BA8"
        style: points
        points: [[2015.128, 0.0], [2015.128, 0.02], [2015.128, 0.02], [2015.182, 0.0], [2015.182, 0.05], [2015.287, -0.01], [2015.287, 0.0], [2015.711, -0.04], [2015.959, -0.03], [2015.96, -0.02], [2016.014, -0.03], [2016.014, -0.01], [2016.015, -0.02], [2016.015, -0.01], [2016.161, 0.0], [2016.161, -0.02], [2016.225, 0.0], [2016.421, 0.01], [2016.468, -0.01], [2016.469, 0.0], [2016.598, 0.05], [2016.598, 0.02], [2016.618, 0.01], [2016.619, -0.01], [2016.619, 0.01], [2016.74, 0.01], [2016.802, -0.01], [2016.89, 0.0], [2016.89, -0.02], [2017.004, 0.0], [2017.005, 0.0], [2017.005, -0.02], [2017.048, -0.01], [2017.048, 0.0], [2017.048, -0.04], [2017.049, 0.02], [2017.049, 0.0], [2017.049, -0.01], [2017.193, -0.01], [2017.193, 0.02], [2017.266, 0.01], [2017.266, 0.01], [2017.349, -0.01], [2017.349, 0.01], [2017.458, 0.01], [2017.459, 0.01], [2017.497, 0.01], [2017.497, 0.02], [2017.626, -0.02], [2017.626, 0.0], [2017.627, 0.02], [2017.627, -0.01], [2017.654, 0.01], [2017.654, 0.0], [2017.655, -0.01], [2017.77, 0.05], [2017.84, 0.06], [2017.92, 0.01], [2017.92, 0.01], [2018.051, -0.03], [2018.051, 0.02], [2018.052, 0.02], [2018.052, -0.02], [2018.052, -0.01], [2018.053, -0.01], [2018.087, -0.02], [2018.087, -0.02], [2018.088, -0.03], [2018.088, 0.01], [2018.088, 0.02], [2018.089, 0.0], [2018.224, 0.0], [2018.225, 0.02], [2018.379, 0.05], [2018.38, 0.04], [2018.496, 0.03], [2018.526, 0.08], [2018.526, 0.08], [2018.655, 0.08], [2018.655, 0.07], [2018.691, 0.09], [2018.691, 0.08], [2018.799, 0.13], [2018.799, 0.15], [2018.878, 0.21], [2018.951, 0.23], [2018.951, 0.24], [2019.093, 0.11], [2019.093, 0.13], [2019.093, 0.1], [2019.094, 0.12], [2019.094, 0.09], [2019.134, 0.07], [2019.135, 0.12], [2019.135, 0.08], [2019.135, 0.09], [2019.256, 0.0], [2019.344, 0.0], [2019.345, 0.02], [2019.41, 0.01], [2019.532, -0.01], [2019.532, 0.02], [2019.601, 0.0], [2019.601, 0.02], [2019.602, 0.0], [2019.602, -0.03], [2019.602, 0.01], [2019.646, 0.0], [2019.646, 0.02], [2019.647, -0.02], [2019.647, 0.01], [2019.647, 0.01], [2019.769, 0.01], [2019.769, -0.03], [2019.856, -0.01], [2020.033, 0.02], [2020.033, 0.0], [2020.033, 0.02], [2020.053, -0.01], [2020.054, 0.0], [2020.054, -0.02], [2020.175, -0.01], [2020.176, -0.02], [2020.22, -0.02], [2020.22, 0.02], [2020.321, 0.0], [2020.322, 0.01], [2020.415, 0.0], [2020.415, -0.01], [2020.483, 0.0], [2020.483, 0.01], [2020.484, 0.0], [2020.657, 0.01], [2020.658, -0.01], [2020.694, -0.01], [2020.802, -0.03], [2020.802, -0.01], [2020.882, -0.02], [2020.954, -0.01], [2021.096, 0.03], [2021.096, 0.03], [2021.097, -0.01], [2021.097, 0.01], [2021.097, 0.0], [2021.139, -0.02], [2021.14, 0.0], [2021.14, 0.01], [2021.258, 0.0], [2021.259, -0.01], [2021.348, -0.01], [2021.535, -0.04], [2021.536, -0.04], [2021.557, -0.01], [2021.557, -0.02], [2021.558, -0.02], [2021.686, 0.0], [2021.731, 0.02], [2021.921, -0.02], [2021.922, -0.01], [2021.985, -0.02], [2021.986, -0.01], [2022.131, -0.01], [2022.131, -0.01], [2022.131, 0.0], [2022.186, 0.01], [2022.29, 0.0], [2022.386, 0.0], [2022.387, -0.02], [2022.442, 0.01], [2022.442, 0.02], [2022.569, 0.0], [2022.569, 0.0], [2022.57, 0.01], [2022.57, 0.0], [2022.588, 0.0], [2022.589, 0.01], [2022.714, -0.02], [2022.768, -0.04], [2022.964, 0.01], [2022.964, 0.0], [2023.018, 0.06], [2023.018, 0.07], [2023.163, 0.03], [2023.164, 0.04], [2023.164, 0.03], [2023.228, 0.08], [2023.229, 0.06], [2023.321, 0.07], [2023.471, 0.34], [2023.6, 0.44], [2023.6, 0.46], [2023.601, 0.47], [2023.601, 0.46], [2023.622, 0.48], [2023.622, 0.44], [2023.622, 0.43], [2023.743, 0.43], [2023.806, 0.46], [2023.893, 0.39], [2023.893, 0.43], [2024.008, 0.24], [2024.009, 0.24], [2024.01, 0.26], [2024.051, 0.17], [2024.052, 0.16], [2024.052, 0.19], [2024.052, 0.16], [2024.053, 0.15]]
      - label: "ZTF r (12-day medians)"
        color: "#C2410C"
        style: points
        points: [[2018.271, -0.031], [2018.406, -0.004], [2018.416, -0.011], [2018.487, 0.029], [2018.564, 0.01], [2018.618, 0.075], [2018.656, 0.043], [2018.687, 0.046], [2018.722, 0.042], [2018.751, 0.042], [2018.854, 0.157], [2018.877, 0.163], [2019.008, 0.183], [2019.105, 0.111], [2019.28, 0.033], [2019.341, 0.003], [2019.384, -0.026], [2019.418, 0.025], [2019.448, -0.002], [2019.478, 0.002], [2019.512, 0.011], [2019.543, 0.004], [2019.581, 0.021], [2019.604, 0.011], [2019.642, -0.029], [2019.671, 0.002], [2019.741, 0.026], [2019.862, -0.025], [2020.104, -0.01], [2020.133, 0.002], [2020.341, -0.009], [2020.367, -0.005], [2020.399, -0.008], [2020.425, -0.022], [2020.458, -0.009], [2020.494, -0.009], [2020.535, 0.007], [2020.561, -0.002], [2020.596, 0.008], [2020.628, -0.013], [2020.662, -0.016], [2020.697, -0.013], [2020.727, 0.012], [2020.754, -0.037], [2020.793, -0.017], [2020.824, 0.02], [2020.859, -0.007], [2020.887, -0.04], [2020.919, -0.02], [2021.136, -0.012], [2021.149, 0.01], [2021.228, 0.01], [2021.257, 0.006], [2021.28, 0.012], [2021.316, -0.013], [2021.343, -0.015], [2021.378, 0.02], [2021.484, -0.009], [2021.517, -0.01], [2021.545, 0.009], [2021.579, -0.037], [2021.611, -0.038], [2021.646, 0.004], [2021.686, -0.031], [2021.713, -0.014], [2021.746, -0.001], [2021.835, 0.008], [2021.873, 0.065], [2022.143, -0.004], [2022.16, -0.005], [2022.307, 0.023], [2022.342, 0.028], [2022.369, -0.013], [2022.4, -0.026], [2022.564, 0.033], [2022.663, 0.039], [2022.73, 0.048], [2022.79, -0.009], [2022.834, 0.009], [2022.868, -0.029], [2022.898, -0.01], [2022.93, 0.033], [2022.978, 0.03], [2023.14, 0.054], [2023.324, 0.079], [2023.454, 0.288], [2023.488, 0.329], [2023.553, 0.421], [2023.594, 0.411], [2023.613, 0.451], [2023.682, 0.42], [2023.784, 0.415], [2023.817, 0.414], [2023.85, 0.42], [2023.991, 0.279], [2024.123, 0.119], [2024.244, 0.083], [2024.371, 0.028], [2024.411, 0.03], [2024.439, 0.014], [2024.473, -0.01], [2024.503, 0.043], [2024.528, 0.028], [2024.667, 0.046], [2024.775, 0.063], [2024.802, -0.03], [2024.867, 0.011], [2024.898, 0.015], [2024.929, 0.005], [2025.224, -0.023], [2025.359, -0.003], [2025.456, -0.014], [2025.49, -0.016], [2025.588, 0.023], [2025.661, -0.051], [2025.688, 0.017], [2025.72, 0.03]]
      - label: "ZTF g (12-day medians)"
        color: "#1B7F5C"
        style: points
        points: [[2018.239, -0.01], [2018.251, 0.091], [2018.305, -0.013], [2018.323, 0.064], [2018.361, -0.015], [2018.395, 0.072], [2018.431, -0.027], [2018.455, 0.007], [2018.496, 0.022], [2018.522, 0.052], [2018.556, 0.052], [2018.588, 0.004], [2018.629, 0.047], [2018.689, 0.044], [2018.717, 0.041], [2018.751, 0.06], [2018.854, 0.112], [2019.274, 0.01], [2019.318, 0.039], [2019.337, -0.02], [2019.38, 0.023], [2019.416, -0.027], [2019.441, -0.007], [2019.472, 0.008], [2019.507, -0.008], [2019.545, -0.017], [2019.581, -0.002], [2019.605, 0.012], [2019.646, -0.01], [2019.671, -0.021], [2019.705, 0.016], [2019.743, 0.027], [2019.772, -0.011], [2019.805, 0.012], [2019.835, -0.052], [2019.867, 0.002], [2020.303, 0.038], [2020.336, 0.02], [2020.367, 0.005], [2020.398, -0.027], [2020.428, 0.029], [2020.463, -0.034], [2020.496, -0.036], [2020.529, -0.008], [2020.562, -0.01], [2020.595, 0.01], [2020.632, 0.007], [2020.664, -0.031], [2020.681, 0.005], [2020.73, 0.019], [2020.752, 0.014], [2020.793, 0.005], [2020.824, 0.019], [2020.859, -0.022], [2020.89, -0.024], [2020.919, 0.022], [2021.259, -0.021], [2021.285, -0.023], [2021.316, -0.029], [2021.345, -0.013], [2021.383, -0.006], [2021.417, 0.024], [2021.447, -0.017], [2021.475, -0.023], [2021.516, 0.003], [2021.546, -0.018], [2021.582, -0.009], [2021.617, -0.032], [2021.653, 0.066], [2021.68, 0.028], [2021.71, -0.0], [2021.748, 0.053], [2021.79, 0.093], [2021.844, -0.001], [2021.864, 0.022], [2022.268, -0.023], [2022.301, 0.128], [2022.333, 0.009], [2022.363, -0.007], [2022.402, 0.0], [2022.434, -0.006], [2022.47, -0.024], [2022.501, 0.035], [2022.521, 0.018], [2022.562, -0.016], [2022.595, -0.014], [2022.631, 0.001], [2022.662, 0.002], [2022.71, -0.018], [2022.731, -0.025], [2022.762, 0.039], [2022.792, -0.012], [2022.826, -0.006], [2022.863, 0.042], [2022.89, 0.108], [2023.298, 0.105], [2023.319, 0.05], [2023.36, 0.106], [2023.384, 0.116], [2023.458, 0.181], [2023.488, 0.26], [2023.528, 0.318], [2023.553, 0.297], [2023.587, 0.323], [2023.619, 0.332], [2023.654, 0.32], [2023.685, 0.368], [2023.716, 0.306], [2023.747, 0.354], [2023.785, 0.286], [2023.809, 0.319], [2023.849, 0.258], [2023.876, 0.277], [2024.216, 0.059], [2024.305, 0.014], [2024.333, 0.035], [2024.372, 0.013], [2024.408, 0.017], [2024.445, 0.024], [2024.467, 0.032], [2024.501, 0.012], [2024.534, 0.014], [2024.571, -0.006], [2024.601, -0.021], [2024.638, -0.016], [2024.667, 0.007], [2024.701, -0.0], [2024.775, 0.015], [2024.8, -0.011], [2024.831, 0.01], [2024.867, -0.005], [2024.933, 0.045], [2025.329, -0.031], [2025.358, 0.028], [2025.393, -0.006], [2025.432, -0.009], [2025.456, 0.007], [2025.492, -0.022], [2025.524, -0.017], [2025.557, 0.016], [2025.588, -0.011], [2025.615, 0.035], [2025.654, 0.012], [2025.687, 0.041], [2025.725, 0.077], [2025.757, 0.005], [2025.79, -0.034]]
reproduce:
  command: "cd findings/code/gaia-dr4-microlensing-repeaters && python3 repeat_audit.py && python3 measure_repeats.py"
  files:
    - path: findings/code/gaia-dr4-microlensing-repeaters/repeat_audit.py
      label: "Downloads the public data and applies the rule and its upside-down control"
    - path: findings/code/gaia-dr4-microlensing-repeaters/measure_repeats.py
      label: "Measures the rises, dates and colour ratios"
    - path: findings/code/gaia-dr4-microlensing-repeaters/repeaters.csv
      label: "The six stars and one possible case, measured"
    - path: findings/code/gaia-dr4-microlensing-repeaters/flagged_light_curves.csv
      label: "Every flagged light curve, with why it was counted or not"
    - path: findings/code/gaia-dr4-microlensing-repeaters/checked_stars.csv
      label: "All 496 checked stars (one row per star and telescope)"
    - path: findings/code/gaia-dr4-microlensing-repeaters/repeater_light_curves.csv
      label: "Light curves of the seven stars"
  repo: null
  data_inputs: "gaiadr4.vari_microlensing and gaia_source (ESA); ZTF light curves (SNAD copy); Gaia Science Alerts light curves"
credit:
  observed_by: "Gaia (ESA, DPAC); Zwicky Transient Facility"
  measured_by: "Gaia DR4 microlensing table (Wyrzykowski et al. 2026, arXiv 2612.04044); ZTF light curves through the SNAD service; Derek Gathright with Claude (repeat search)"
  found_by: "The first events are Gaia's (two were also Gaia Science Alerts). Derek Gathright (@derek), with Claude (Anthropic), found the later brightenings in a Star Hunter darklens hunt"
data:
  survey: "Gaia, ZTF"
  release: "Gaia DR4; ZTF public light curves in the SNAD copy; Gaia Science Alerts to January 2025"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: every finding, searched for the source IDs and alert names"
    - "Gaia DR4 microlensing paper (arXiv 2612.04044): gives a provisional contamination estimate; no check of all events for later repeats described"
    - "arXiv 2611.24561 and 2612.06217 (Gaia alert and DR4 microlensing samples): searched for the IDs and alert names, none found"
    - "OpenAlex: Gaia18dvi, no works"
    - "VSX: Gaia18dvi listed as a microlensing event; 2202849491607327360 is ZTF J215952.44+592806.2, a semiregular variable"
    - "VizieR: Gaia DR3 microlensing table and variable-star lists"
    - "Couldn't check: SIMBAD, NEOWISE light curves (IRSA), spectra"
  result: "All six are on Gaia's microlensing list, and one is a listed variable. No report of a second brightening, or of this check across the list, was found."
reported_to: "Star Hunter; no astronomical authority yet"
---

## Plain-language summary
When one star drifts in front of another, its gravity briefly makes the far star look brighter, and that chance line-up should not happen again. Six stars on Gaia's list of such events brightened a second time, so they may be ordinary variable stars in disguise.

## Introduction
Gaia DR4 lists 1,359 microlensing events seen between 2014 and early 2020 ([Wyrzykowski et al. 2026](https://arxiv.org/abs/2612.04044)). Some variable stars show single smooth bumps that look the same, and later data can expose them.

## Methods
We took ZTF light curves for all 722 events north of declination -29.5 (388 usable) and Gaia Science Alerts light curves for 153 (152 usable). A repeat needed at least two 4-day bins brighter than the quiet level by 0.08 mag and 5 sigma, where Gaia's fitted lens adds under 0.02 mag. The same rule turned upside down was the control.

## Results
| Gaia DR4 | G | u0 | First peak | Later rise | Later peak |
| --- | --- | --- | --- | --- | --- |
| 2028409734172869248 | 16.4 | 1.16 | Dec 2018 | 0.48 G, 0.44 r, 0.37 g | mid to late 2023 |
| 5972737411950736256 | 17.4 | 0.73 | Jul 2015 | 0.30 G | Sep 2020 |
| 2175723435928457984 | 18.2 | 1.03 | Apr 2017 | 0.27 r, 0.14 g | Aug 2025 |
| 4265847834395446912 | 14.5 | 0.97 | Dec 2014 | 0.27 r, 0.26 g | mid 2021 |
| 2202849491607327360 | 15.1 | 1.39 | Jan 2018 | 0.18 r, 0.15 g | late 2022 |
| 4320988750504502272 | 18.4 | 1.10 | Aug 2018 | 0.31 r, 0.20 g | late 2020 |

The rule flagged ten stars. We left out one that varies all the time and two whose extra light was the tail of the first event, and list 4090553073540231680 as only possible. The control flagged none of the 388 ZTF stars and one of the 152 alert light curves, where a fainter neighbour's readings are mixed in.

## Discussion
A wide pair of lenses, or two unrelated ones, can also give two events. The unequal rise in green and red light in the lead star argues against that; the others are less clear. For 5972737411950736256 the first peak fell in a gap, so its height is Gaia's fit. The rates are lower limits, since the later data have gaps, and depend on six stars. The type of variable is unknown: a spectrum of each star would settle it.
