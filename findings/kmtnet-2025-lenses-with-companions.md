---
id: kmtnet-2025-lenses-with-companions
name: "KMT-2025-BLG-0757"
batch_count: 23
short_description: "Twenty-three stars or planets that seem to travel with a gravitational lens, two of them as light as planets"
claim: "Twenty-three candidate companions to microlensing lenses in the public 2025 KMTNet season, found by searching 3,347 light curves for bumps that one lens cannot make. In each, a two-body lens beats both a single lens and two background stars, and also predicts the data of at least two observatories left out of the fit. Two have planet-like mass ratios: KMT-2025-BLG-0539 (0.0038 to 0.0050) and KMT-2025-BLG-0073 (0.0032 to 0.0069), but three background stars without a planet are not ruled out for either. No published two-body fit was found for any of them."
claim_type: "candidates: companions in already catalogued events"
kind: binary-microlensing-candidates
uat:
  - "Gravitational microlensing"
  - "Binary lens microlensing"
  - "Exoplanet detection methods"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: "findings/assets/kmtnet-2025-lenses-with-companions/cutout.webp"
  cutout_label: "DECaPS colour (N up, E left)"
  fov_arcsec: 30
  survey: auto
  blink_surveys: ["dss2"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 269.201375
  dec_deg: -30.848189
  epoch_mjd: null
identifiers:
  - "KMT-2025-BLG-0757"
  - "KMT-2025-BLG-0073"
  - "KMT-2025-BLG-0232"
  - "KMT-2025-BLG-0252"
  - "KMT-2025-BLG-0282"
  - "KMT-2025-BLG-0311"
  - "KMT-2025-BLG-0515"
  - "KMT-2025-BLG-0539"
  - "KMT-2025-BLG-0587"
  - "KMT-2025-BLG-0597"
  - "KMT-2025-BLG-0602"
  - "KMT-2025-BLG-0706"
  - "KMT-2025-BLG-0818"
  - "KMT-2025-BLG-1725"
  - "KMT-2025-BLG-1759"
  - "KMT-2025-BLG-1881"
  - "KMT-2025-BLG-1919"
  - "KMT-2025-BLG-2101"
  - "KMT-2025-BLG-2185"
  - "KMT-2025-BLG-2293"
  - "KMT-2025-BLG-2345"
  - "KMT-2025-BLG-2866"
  - "KMT-2025-BLG-3270"
  - "OGLE-2025-BLG-0656"
  - "OGLE-2025-BLG-0183"
  - "OGLE-2025-BLG-0685"
  - "OGLE-2025-BLG-0510"
summary_rows:
  - label: "light curves searched"
    value: "3,347"
    dim: "KMTNet, 2025 season"
  - label: "flagged, then fitted"
    value: "369, then 71"
    dim: "chosen by eye among the flagged"
  - label: "candidates"
    value: "23"
    dim: "pass on two or more hidden observatories"
  - label: "luck control"
    value: "0 of 16"
    dim: "ordinary events, largest gain 21; candidates gain 154 to 7,811"
  - label: "published events found again"
    value: "6"
    dim: "3 of them pass every test"
  - label: "lead, companion weight"
    value: "52 to 55% of the lens"
    dim: "KMT-2025-BLG-0757; tE 27.9 days, separation 0.37"
  - label: "lightest companion"
    value: "0.38 to 0.50% of the lens"
    dim: "KMT-2025-BLG-0539; about 2.5 Jupiters (1.5 to 3.4) in a simple Milky Way model"
  - label: "not settled"
    value: "actual masses"
    dim: "only weight ratios are measured; the two planet weights lean on a Galaxy model"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Days from the middle of the event"
    y_label: "Brightness (1 = normal)"
    invert_y: false
    series:
      - label: "KMTNet Australia"
        color: "#0072B2"
        style: points
        points: [[-4.66, 7.18], [-4.619, 9.38], [-4.578, 8.35], [-4.558, 5.79], [-3.661, 3.23], [-3.613, 0.02], [-3.575, 10.15], [-3.542, 4.2], [-3.503, 5.69], [-2.689, 10.25], [-2.66, 13.39], [-2.616, 9.2], [-2.58, 9.05], [-2.54, 7.01], [-2.498, 8.87], [-2.457, 6.33], [-2.417, 8.92], [-1.692, 8.97], [-1.666, 10.22], [-1.627, 8.72], [-1.589, 10.06], [-0.693, 37.02], [-0.657, 33.94], [-0.623, 34.27], [-0.579, 32.93], [-0.547, 29.72], [-0.504, 29.78], [-0.461, 31.14], [0.309, 34.66], [0.342, 34.63], [0.382, 39.8], [0.425, 38.22], [0.463, 39.8], [0.502, 41.5], [0.546, 42.19], [0.584, 43.98], [1.312, 21.34], [1.343, 19.83], [1.391, 13.76], [1.421, 18.66], [1.449, 14.2], [1.499, 23.34], [1.54, 20.91], [1.576, 18.27], [2.35, 9.82], [2.38, 23.1], [2.416, 24.77], [2.518, 18.7], [3.303, 32.45], [3.502, 11.34], [3.543, 9.0], [3.577, 8.49], [4.317, 11.14]]
      - label: "KMTNet Chile"
        color: "#009E73"
        style: points
        points: [[-5.926, 4.9], [-5.905, 4.6], [-5.826, 4.35], [-5.796, 5.9], [-4.048, 7.41], [-4.018, 7.38], [-3.981, 7.19], [-3.938, 7.37], [-3.901, 7.38], [-3.859, 7.11], [-3.815, 7.26], [-3.788, 4.72], [-3.058, 8.41], [-3.014, 8.02], [-2.984, 8.46], [-2.947, 9.37], [-2.897, 8.24], [-2.855, 8.39], [-2.814, 9.2], [-2.794, 8.82], [-2.082, 10.44], [-2.061, 10.11], [-2.021, 10.06], [-1.981, 9.6], [-1.941, 10.05], [-1.901, 10.74], [-1.863, 10.62], [-1.832, 9.85], [-1.794, 9.28], [-1.082, 66.52], [-1.059, 57.05], [-1.023, 49.09], [-0.979, 44.67], [-0.942, 42.36], [-0.906, 39.34], [-0.858, 38.25], [-0.825, 35.8], [-0.8, 35.58], [-0.057, 31.72], [-0.02, 31.89], [0.014, 33.31], [0.061, 33.93], [0.102, 34.85], [0.142, 35.74], [0.172, 34.4], [0.208, 34.84], [0.914, 59.08], [0.935, 63.88], [0.989, 71.47], [1.016, 80.61], [1.066, 118.16], [1.108, 133.79], [1.145, 82.41], [1.184, 21.41], [1.209, 18.71], [1.913, 19.92], [1.943, 16.84], [1.982, 15.44], [2.023, 16.98], [2.057, 16.9], [2.1, 16.71], [2.138, 17.86], [2.942, 9.7], [2.981, 10.46], [3.017, 11.2], [3.053, 11.76], [3.101, 11.36], [3.143, 11.35], [3.186, 11.15], [3.212, 9.12], [3.909, 9.39], [3.939, 9.21], [3.982, 8.44], [4.017, 8.95], [4.06, 9.09], [4.102, 8.51], [4.141, 8.95], [4.19, 7.18], [4.205, 7.81], [4.9, 7.55], [4.965, 7.46], [5.085, 6.57], [5.178, 6.51], [5.899, 5.77], [5.971, 5.86]]
      - label: "KMTNet South Africa"
        color: "#CC79A7"
        style: points
        points: [[-3.279, 26.87], [-3.139, 14.61], [-3.099, 14.28], [-3.064, 8.52], [-2.325, 14.18], [-2.294, 10.08], [-2.254, 8.87], [-2.214, 8.94], [-2.175, 10.38], [-2.14, 9.76], [-2.098, 9.29], [-2.06, 5.36], [-1.326, 9.75], [-1.295, 11.54], [-1.26, 12.45], [-1.219, 12.32], [-1.18, 30.25], [-1.14, 71.42], [-1.096, 79.27], [-1.051, 56.68], [-1.036, 51.0], [-0.297, 32.65], [-0.257, 31.98], [-0.226, 32.14], [-0.18, 30.87], [-0.144, 30.76], [-0.102, 31.12], [-0.064, 32.89], [-0.04, 34.94], [0.671, 47.73], [0.694, 46.13], [0.737, 48.82], [0.773, 51.41], [0.815, 53.05], [0.856, 54.98], [0.899, 61.17], [0.936, 65.39], [1.677, 17.26], [1.7, 18.3], [1.741, 17.26], [1.782, 17.92], [1.826, 15.59], [1.86, 17.67], [1.899, 18.13], [1.941, 17.47], [2.671, 10.6], [2.704, 12.44], [2.745, 12.29], [2.787, 10.71], [2.823, 12.04], [2.87, 11.26], [2.904, 9.71], [2.94, 13.39], [3.67, 9.91], [3.706, 9.73], [3.738, 7.5], [3.781, 10.37], [3.816, 10.48], [5.735, 5.73], [5.826, 4.42], [5.922, 4.37]]
      - label: "Lens with a companion"
        color: "#C2410C"
        style: line
        points: [[-6.0, 4.79], [-5.865, 4.9], [-5.73, 5.0], [-5.596, 5.11], [-5.461, 5.23], [-5.326, 5.35], [-5.191, 5.47], [-5.056, 5.6], [-4.921, 5.74], [-4.787, 5.88], [-4.652, 6.03], [-4.517, 6.19], [-4.382, 6.36], [-4.247, 6.53], [-4.112, 6.71], [-3.978, 6.9], [-3.843, 7.09], [-3.708, 7.3], [-3.573, 7.52], [-3.438, 7.74], [-3.303, 7.98], [-3.169, 8.22], [-3.034, 8.48], [-2.899, 8.74], [-2.764, 9.02], [-2.629, 9.3], [-2.494, 9.6], [-2.36, 9.9], [-2.225, 10.2], [-2.09, 10.52], [-1.955, 10.84], [-1.82, 11.16], [-1.685, 11.5], [-1.551, 11.84], [-1.416, 12.19], [-1.35, 12.36], [-1.341, 12.39], [-1.331, 12.41], [-1.322, 12.44], [-1.313, 12.46], [-1.303, 12.49], [-1.294, 12.52], [-1.285, 12.54], [-1.281, 12.55], [-1.275, 12.57], [-1.266, 12.59], [-1.257, 12.62], [-1.247, 12.64], [-1.238, 12.67], [-1.229, 12.7], [-1.219, 12.72], [-1.21, 12.75], [-1.201, 12.78], [-1.192, 12.8], [-1.182, 12.83], [-1.173, 26.77], [-1.164, 44.09], [-1.154, 59.44], [-1.146, 71.15], [-1.145, 72.66], [-1.136, 83.39], [-1.126, 91.21], [-1.117, 95.46], [-1.108, 94.63], [-1.098, 81.35], [-1.089, 70.58], [-1.08, 64.72], [-1.07, 60.61], [-1.061, 57.47], [-1.052, 54.96], [-1.042, 52.89], [-1.033, 51.13], [-1.024, 49.62], [-1.014, 48.31], [-1.011, 47.89], [-1.005, 47.14], [-0.996, 46.11], [-0.986, 45.18], [-0.977, 44.34], [-0.968, 43.58], [-0.958, 42.89], [-0.949, 42.25], [-0.94, 41.66], [-0.931, 41.12], [-0.921, 40.61], [-0.912, 40.15], [-0.903, 39.71], [-0.893, 39.3], [-0.884, 38.92], [-0.876, 38.63], [-0.875, 38.56], [-0.865, 38.23], [-0.856, 37.91], [-0.847, 37.61], [-0.837, 37.33], [-0.828, 37.07], [-0.819, 36.82], [-0.809, 36.58], [-0.8, 36.35], [-0.742, 35.17], [-0.607, 33.49], [-0.472, 32.68], [-0.337, 32.4], [-0.202, 32.53], [-0.067, 33.01], [0.067, 33.84], [0.202, 35.07], [0.337, 36.79], [0.472, 39.16], [0.607, 42.51], [0.7, 45.73], [0.711, 46.19], [0.722, 46.66], [0.733, 47.15], [0.742, 47.54], [0.744, 47.66], [0.755, 48.19], [0.766, 48.75], [0.777, 49.34], [0.788, 49.95], [0.799, 50.6], [0.81, 51.28], [0.821, 52.0], [0.832, 52.75], [0.843, 53.56], [0.854, 54.4], [0.865, 55.31], [0.876, 56.28], [0.876, 56.29], [0.887, 57.32], [0.898, 58.44], [0.909, 59.66], [0.92, 60.97], [0.931, 62.41], [0.942, 63.99], [0.953, 65.75], [0.964, 67.72], [0.975, 69.94], [0.986, 72.5], [0.997, 75.48], [1.008, 79.05], [1.011, 80.07], [1.019, 83.48], [1.031, 89.28], [1.042, 97.88], [1.053, 114.69], [1.064, 121.06], [1.075, 121.77], [1.086, 119.04], [1.097, 113.69], [1.108, 106.3], [1.119, 97.0], [1.13, 86.17], [1.141, 73.9], [1.146, 67.41], [1.152, 60.35], [1.163, 45.65], [1.174, 29.84], [1.185, 16.7], [1.196, 16.75], [1.207, 16.79], [1.218, 16.84], [1.229, 16.88], [1.24, 16.93], [1.251, 16.98], [1.262, 17.02], [1.273, 17.07], [1.281, 17.1], [1.284, 17.11], [1.295, 17.16], [1.306, 17.2], [1.317, 17.24], [1.328, 17.29], [1.339, 17.33], [1.35, 17.37], [1.416, 17.6], [1.551, 17.95], [1.685, 18.04], [1.82, 17.84], [1.955, 17.36], [2.09, 16.67], [2.225, 15.86], [2.36, 15.01], [2.494, 14.16], [2.629, 13.35], [2.764, 12.59], [2.899, 11.9], [3.034, 11.27], [3.169, 10.69], [3.303, 10.17], [3.438, 9.69], [3.573, 9.25], [3.708, 8.85], [3.843, 8.49], [3.978, 8.15], [4.112, 7.84], [4.247, 7.56], [4.382, 7.29], [4.517, 7.05], [4.652, 6.82], [4.787, 6.6], [4.921, 6.4], [5.056, 6.22], [5.191, 6.04], [5.326, 5.87], [5.461, 5.72], [5.596, 5.57], [5.73, 5.43], [5.865, 5.3], [6.0, 5.17]]
      - label: "Best single lens"
        color: "#6B6B6B"
        style: line
        points: [[-6.0, 4.66], [-5.865, 4.74], [-5.73, 4.84], [-5.596, 4.93], [-5.461, 5.03], [-5.326, 5.14], [-5.191, 5.25], [-5.056, 5.37], [-4.921, 5.49], [-4.787, 5.61], [-4.652, 5.75], [-4.517, 5.89], [-4.382, 6.04], [-4.247, 6.19], [-4.112, 6.36], [-3.978, 6.53], [-3.843, 6.71], [-3.708, 6.91], [-3.573, 7.12], [-3.438, 7.34], [-3.303, 7.57], [-3.169, 7.82], [-3.034, 8.09], [-2.899, 8.38], [-2.764, 8.69], [-2.629, 9.03], [-2.494, 9.39], [-2.36, 9.79], [-2.225, 10.22], [-2.09, 10.69], [-1.955, 11.2], [-1.82, 11.77], [-1.685, 12.4], [-1.551, 13.1], [-1.416, 13.89], [-1.281, 14.77], [-1.146, 15.78], [-1.011, 16.92], [-0.876, 18.24], [-0.742, 19.78], [-0.607, 21.58], [-0.472, 23.71], [-0.337, 26.28], [-0.202, 29.38], [-0.067, 33.19], [0.067, 37.84], [0.202, 43.46], [0.337, 49.93], [0.472, 56.43], [0.607, 61.07], [0.742, 61.59], [0.876, 57.69], [1.011, 51.4], [1.146, 44.82], [1.281, 38.99], [1.416, 34.13], [1.551, 30.15], [1.685, 26.91], [1.82, 24.23], [1.955, 22.01], [2.09, 20.14], [2.225, 18.56], [2.36, 17.19], [2.494, 16.01], [2.629, 14.98], [2.764, 14.07], [2.899, 13.27], [3.034, 12.55], [3.169, 11.91], [3.303, 11.32], [3.438, 10.8], [3.573, 10.32], [3.708, 9.88], [3.843, 9.48], [3.978, 9.11], [4.112, 8.77], [4.247, 8.45], [4.382, 8.16], [4.517, 7.88], [4.652, 7.63], [4.787, 7.39], [4.921, 7.16], [5.056, 6.95], [5.191, 6.76], [5.326, 6.57], [5.461, 6.39], [5.596, 6.23], [5.73, 6.07], [5.865, 5.92], [6.0, 5.78]]
reproduce:
  command: "cd findings/code/kmtnet-2025-lenses-with-companions && LENS_DIR=/tmp/lens python3 run_all.py"
  files:
    - path: findings/code/kmtnet-2025-lenses-with-companions/run_all.py
      label: "Runs the whole search, download included"
    - path: findings/code/kmtnet-2025-lenses-with-companions/fetch_season.py
      label: "Downloads the public 2025 KMTNet light curves"
    - path: findings/code/kmtnet-2025-lenses-with-companions/bumps.py
      label: "Loads the light curves, fits a single lens and scores extra bumps"
    - path: findings/code/kmtnet-2025-lenses-with-companions/run_search.py
      label: "Runs the score over the season"
    - path: findings/code/kmtnet-2025-lenses-with-companions/masked.py
      label: "Refits with the odd stretch left out"
    - path: findings/code/kmtnet-2025-lenses-with-companions/planetfit.py
      label: "The single-lens, two-source and two-body fits"
    - path: findings/code/kmtnet-2025-lenses-with-companions/wide.py
      label: "Grid search over separation, mass ratio and angle"
    - path: findings/code/kmtnet-2025-lenses-with-companions/refine.py
      label: "Error ranges for the final fits"
    - path: findings/code/kmtnet-2025-lenses-with-companions/holdout.py
      label: "Hides one observatory at a time and scores each model on it"
    - path: findings/code/kmtnet-2025-lenses-with-companions/deep.py
      label: "Random-start search used on KMT-2025-BLG-0539"
    - path: findings/code/kmtnet-2025-lenses-with-companions/wide_star.py
      label: "Tests a single lens crossing a wide star"
    - path: findings/code/kmtnet-2025-lenses-with-companions/closer_look.py
      label: "0539 and 0073: planet plus extra star, three stars, Earth's motion"
    - path: findings/code/kmtnet-2025-lenses-with-companions/three_stars.py
      label: "Three background stars of realistic size and no planet"
    - path: findings/code/kmtnet-2025-lenses-with-companions/weigh.py
      label: "Weights and distances of the two planet candidates"
    - path: findings/code/kmtnet-2025-lenses-with-companions/planet_check_models.csv
      label: "Misfit of every model tried on 0539 and 0073"
    - path: findings/code/kmtnet-2025-lenses-with-companions/planet_check_weights.csv
      label: "Weight, distance and separation ranges for 0539 and 0073"
    - path: findings/code/kmtnet-2025-lenses-with-companions/events.csv
      label: "The 23 candidates with fits and hidden-observatory margins"
    - path: findings/code/kmtnet-2025-lenses-with-companions/all_fits.csv
      label: "All 71 fitted events, passed or not"
    - path: findings/code/kmtnet-2025-lenses-with-companions/luck_control.csv
      label: "Sixteen ordinary events fitted the same way"
    - path: findings/code/kmtnet-2025-lenses-with-companions/wide_star_test.csv
      label: "Misfits of every model, wide star included"
  repo: null
  data_inputs: "Public 2025 KMTNet event list and pySIS light curves (kmtnet.kasi.re.kr/ulens)"
credit:
  observed_by: "KMTNet (KASI)"
  measured_by: "KMTNet pySIS photometry; Derek Gathright with Claude (search and fits)"
  found_by: "KMTNet found every event. Derek Gathright (@derek), with Claude (Anthropic), fitted the companions in a Star Hunter darklens hunt"
data:
  survey: "KMTNet"
  release: "KMTNet 2025 season, marked public"
  usage_rules: "KMTNet asks for Kim et al. 2016, JKAS 49, 37 and the acknowledgement below. No OGLE photometry is used, because the OGLE EWS page asks to be contacted before publication."
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: all findings searched for every event name; none listed"
    - "arXiv: search for every KMTNet name and for the OGLE, MOA and PRIME names of the same events; none found, while a published control was found"
    - "Text of 18 arXiv papers on 2025 events and planet searches: none names them; the published control was found"
    - "AAVSO VSX: no variable star at any position"
    - "KMTNet event pages list all the events, as single-lens fits"
    - "Couldn't check: SIMBAD"
  result: "The events are catalogued by KMTNet. No published companion was found for any of them. The survey team flags odd events itself and may have papers in preparation."
reported_to: "Star Hunter report 187 (https://starhunter.fun/result/187); no astronomical authority yet"
---

## Plain-language summary
When a star drifts in front of a farther one, its gravity magnifies the far star in one smooth hill. A planet or second star beside the lens adds sharp spikes. We found 23 events from 2025 that show this, and two of the companions may be as light as planets.

## Introduction
Microlensing finds planets and faint stars that give off too little light to see. KMTNet watches the Milky Way's centre from three continents, and its 2025 data became public in July 2026.

## Methods
We fitted a single lens to 3,347 light curves and scored what was left over; 369 were flagged. We picked 71 by eye and fitted each with one lens, two background stars and a two-body lens. We then hid each observatory in turn, refitted, and scored each model on the hidden data. A candidate must gain at least 100 in misfit, fit to 2.05 per point or better, and win by 25 or more on two hidden observatories. The per-point limit was set after seeing the fits. Events that fitted poorly got a finer search. We fitted a single lens crossing the face of a wide star. For the two planet candidates we also tried a planet plus an extra background star, three background stars with no planet, and the effect of Earth's motion (planet_check_models.csv).

## Results
| Event | Companion weight (% of lens) | Separation | tE (days) | Misfit gain | Observatories passed |
| --- | --- | --- | --- | --- | --- |
| KMT-2025-BLG-0539 | 0.41 (0.38 to 0.5) | 0.90 | 43.3 | 405 | 2 of 3 |
| KMT-2025-BLG-0073 | 0.51 (0.46 to 0.69) | 1.25 | 52.6 | 292 | 2 of 3 |
| KMT-2025-BLG-2866 | 1.8 (1.4 to 1.8) | 0.84 | 60.4 | 332 | 2 of 3 |
| KMT-2025-BLG-0515 | 2.2 (2 to 2.2) | 1.25 | 28.3 | 2,956 | 3 of 3 |
| KMT-2025-BLG-0597 | 5.5 (5.4 to 5.6) | 0.33 | 38.4 | 578 | 2 of 3 |
| KMT-2025-BLG-1881 | 7.8 (7.3 to 8.3) | 0.87 | 18.4 | 664 | 2 of 3 |
| KMT-2025-BLG-0282 | 10 (10 to 11) | 0.50 | 74 | 922 | 2 of 3 |
| KMT-2025-BLG-0232 | 11 (9.2 to 13) | 0.39 | 71.8 | 815 | 2 of 3 |
| KMT-2025-BLG-3270 | 11 (11 to 12) | 0.35 | 27.6 | 7,811 | 2 of 3 |
| KMT-2025-BLG-1759 | 12 (9.1 to 24) | 0.84 | 10.6 | 181 | 3 of 3 |
| KMT-2025-BLG-2185 | 13 (8.1 to 16) | 0.96 | 36.4 | 226 | 3 of 3 |
| KMT-2025-BLG-0252 | 17 (16 to 17) | 0.71 | 36.8 | 776 | 3 of 3 |
| KMT-2025-BLG-2293 | 22 (20 to 98) | 1.04 | 20.9 | 347 | 3 of 3 |
| KMT-2025-BLG-2101 | 23 (5.7 to 28) | 1.11 | 7.36 | 154 | 2 of 3 |
| KMT-2025-BLG-0818 | 24 (18 to 24) | 0.79 | 32.2 | 391 | 2 of 2 |
| KMT-2025-BLG-0602 | 27 (25 to 27) | 1.46 | 11.3 | 2,658 | 3 of 3 |
| KMT-2025-BLG-0706 | 36 (32 to 42) | 0.26 | 41.4 | 185 | 2 of 3 |
| KMT-2025-BLG-0587 | 41 (32 to 53) | 0.16 | 63.3 | 212 | 2 of 3 |
| KMT-2025-BLG-0311 | 47 (39 to 47) | 0.92 | 41 | 1,298 | 2 of 3 |
| KMT-2025-BLG-2345 | 48 (46 to 55) | 0.74 | 40.3 | 279 | 2 of 3 |
| KMT-2025-BLG-0757 | 52 (52 to 55) | 0.37 | 27.9 | 2,921 | 3 of 3 |
| KMT-2025-BLG-1919 | 57 (53 to 63) | 0.35 | 24.2 | 2,564 | 3 of 3 |
| KMT-2025-BLG-1725 | 61 (61 to 74) | 1.34 | 8.96 | 269 | 2 of 3 |

Separation is in units of the lens's reach (its Einstein radius). Ranges cover every answer that fits nearly as well. The same fits on 16 ordinary events gained 21 at most. A single lens crossing a wide star fits all 23 worse than a lens with a companion, by 262 or more. Six published planets and pairs were among the 71. We came close to the published values for KMT-2025-BLG-0481, 0030 and 1160, but found the wrong answer for 2272.

**The two planet candidates.** Adding a background star barely changes the mass ratios (0.0046 and 0.0059). Three background stars of realistic size and no planet are the closest rival. For KMT-2025-BLG-0539 their misfit is 4,633 against 4,602 with a planet, with five more free numbers. For KMT-2025-BLG-0073 it is 1,210 against 1,226, slightly better than a planet, but the three stars must line up almost exactly and the lens must move unusually slowly. With Chile hidden, the planet predicts better in both (1,575 against 1,869, and 1,048 against 3,133). With Australia hidden, the stars do better for 0539, though their starting guess included the flash that only Australia saw. The other tests are near ties.

If they are planets, a simple Milky Way model gives 2.5 Jupiters (1.5 to 3.4) beside a star of 0.6 Suns for 0539, and 1.2 Jupiters (0.5 to 3.0) beside 0.2 Suns for 0073 (68% ranges).

## Discussion
Only weight ratios are measured directly. A planet is the simpler answer for KMT-2025-BLG-0539 and 0073, but not a proven one. The first flash of 0539 is brighter than the planet fit (72 to 92 against about 60). For 0073, Earth's motion improves the fit by 62, mostly from Chile alone; if real, both bodies would be far lighter. KMT-2025-BLG-2866 and 0515 would sit near the line between planets and brown dwarfs. Two South African nights of 0073 sit about 30% above its fit, and hiding South Africa removes the advantage for 0539. Eight more events beat both rivals and pass two hidden observatories, but no fit of ours is good enough, so they are left out (see all_fits.csv). KMT-2025-BLG-1322 is left out for good: a single lens crossing a wide star fits it best. We did not test extra background stars on the other 21, and a better answer may exist, as our miss on 2272 shows. Careful remeasurement of the images would test all of them.

## Acknowledgements
This research has made use of publicly available data (https://kmtnet.kasi.re.kr/ulens/) from the KMTNet system operated by the Korea Astronomy and Space Science Institute (KASI) at three host sites of CTIO in Chile, SAAO in South Africa, and SSO in Australia. Data transfer from the host site to KASI was supported by the Korea Research Environment Open NETwork (KREONET). Reference: Kim et al. 2016, JKAS 49, 37. Event names were cross-matched with the OGLE EWS lists (Udalski et al. 2015, Acta Astron. 65, 1; https://ogle.astrouw.edu.pl/ogle4/ews/ews.html); no OGLE brightness data are used.
