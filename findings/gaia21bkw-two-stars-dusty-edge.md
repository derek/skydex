---
id: gaia21bkw-two-stars-dusty-edge
name: "Gaia21bkw (NSV 15700)"
short_description: "A young star in Perseus whose jumps in light look like two stars coming out in turn from behind a dusty edge"
claim: "Candidate explanation for a known variable: the brightening of the young star Gaia21bkw = NSV 15700 = Gaia DR3 121404294367988608 in NGC 1333, so far read as accretion bursts, follows the pattern of two stars on a 377 +- 3 day eccentric orbit (e = 0.41 +- 0.04) emerging in turn from behind a moving opaque edge, like KH 15D. ZTF r shows four levels: 20.21 (both hidden), 19.00 (star A), 18.12 (star B) and 17.82 (both). The light of A plus the light of B, with the steady glow counted once, predicts 17.83 for the last level. Gaia G gives 16.84 predicted and 16.84 measured. A model fitted to ZTF nights before mid 2023 forecasts 136 later nights to 0.08 mag (median). With the timing fixed, it also fits NEOWISE from 2014 to 2024, SPHEREx in 2025 and 2026 and Gaia DR4 photometry from 2014 to 2019. No spectrum yet shows two stars. A closer look on 25 December 2026 left it undecided: the published spectra fit accretion bursts better (the photospheric CO bands nearly vanish in the brighter state), while the fixed levels and the timing fit two stars better. We found no earlier report of this explanation."
claim_type: "new explanation of a known variable (candidate)"
status: candidate
kind: circumbinary-disk-occultation-candidate
uat:
  - "Young stellar objects"
  - "Binary stars"
  - "Circumstellar disks"
  - "Eclipses"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/gaia21bkw-two-stars-dusty-edge/wise-2010.webp"
      label: "WISE 3.4 um, 2010"
    - src: "findings/assets/gaia21bkw-two-stars-dusty-edge/wise-2014.webp"
      label: "NEOWISE 3.4 um, 2014"
    - src: "findings/assets/gaia21bkw-two-stars-dusty-edge/wise-2024.webp"
      label: "NEOWISE 3.4 um, 2024"
  fov_arcsec: 182
  survey: auto
  blink_surveys: ["dss2", "unwise"]
  scale_label: null
  figure: findings/assets/gaia21bkw-two-stars-dusty-edge/brightness-history.webp
  figure_caption: "Top: ZTF red light and the two-star model. Middle: heights of the two stars and the edge in the model. Bottom: 4.6 um light with the same timing."
coords:
  ra_deg: 52.237370
  dec_deg: 31.272800
  epoch_mjd: null
identifiers:
  - "Gaia DR3 121404294367988608"
  - "Gaia21bkw"
  - "AT 2021gsx"
  - "NSV 15700"
  - "ASR 118"
  - "2MASS J03285694+3116222"
  - "ZTF19adafuqe"
  - "TIC 417832559"
summary_rows:
  - label: four levels, ZTF r
    value: "20.21, 19.00, 18.12, 17.82"
    dim: "both hidden, star A, star B, both in view"
  - label: sum test, ZTF r
    value: "17.83 predicted, 17.82 measured"
    dim: "A plus B, steady glow counted once"
  - label: sum test, Gaia G
    value: "16.84 predicted, 16.84 measured"
    dim: "not used in the fit; only 3 readings with star B alone and 2 with both"
  - label: orbit
    value: "377 +- 3 days, eccentricity 0.41 +- 0.04"
    dim: "model with 11 numbers, 443 ZTF nights"
  - label: forecast test
    value: "0.08 mag median miss on 136 nights"
    dim: "fitted only to nights before mid 2023; 87% within 0.25 mag"
  - label: NEOWISE, 2014 to 2024
    value: "scatter 1.05 to 0.11 mag at 3.4 um, 1.20 to 0.20 at 4.6 um"
    dim: "before and after the model; timing fixed, three levels fitted"
  - label: SPHEREx at 4.6 um
    value: "6.47, 6.65, 6.61"
    dim: "mid 2025, early 2026, mid 2026; model 6.45"
  - label: published reading
    value: "accretion bursts"
    dim: "Giannini et al., arXiv 2601.10404"
  - label: published spectra (closer look)
    value: "CO bands deep when faint, nearly gone when bright"
    dim: "favours bursts or hot dust: the added light is mostly a smooth glow, not a bare star"
  - label: rise by wavelength, first step
    value: "3.0 times at 0.64 um, 3.5 at 2.2 um, 8.5 at 4.6 um"
    dim: "the added light is redder than the faint state"
  - label: fixed-level control
    value: "0.11 for this star; 0.19 to 0.36 for 15 others"
    dim: "scatter left by four fixed levels, as a share of all scatter, Gaia G; the 16 stars of Giannini et al."
  - label: position by state
    value: "same to under 0.1 arcsec"
    dim: "ZTF alert positions; the companion 2 arcsec away is not the second light"
  - label: what it needs
    value: "spectra spread over one 377 day orbit"
    dim: "two stars would show two sets of lines moving in opposite directions"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Magnitude"
    invert_y: true
    series:
      - label: "Two-star model, r"
        color: "#111827"
        style: line
        points: [[2018.42, 20.18], [2018.51, 20.18], [2018.6, 20.18], [2018.7, 20.18], [2018.79, 20.18], [2018.88, 20.18], [2018.98, 20.18], [2019.07, 20.18], [2019.16, 20.18], [2019.25, 20.18], [2019.35, 20.18], [2019.44, 20.18], [2019.53, 20.18], [2019.63, 20.18], [2019.72, 20.18], [2019.81, 20.18], [2019.9, 20.02], [2020.0, 19.07], [2020.09, 19.04], [2020.18, 19.48], [2020.28, 20.17], [2020.37, 20.18], [2020.46, 20.18], [2020.55, 20.18], [2020.65, 20.18], [2020.74, 20.18], [2020.83, 20.08], [2020.93, 19.0], [2021.02, 19.0], [2021.11, 19.0], [2021.2, 19.0], [2021.3, 19.0], [2021.39, 20.1], [2021.48, 20.18], [2021.58, 20.17], [2021.67, 20.11], [2021.76, 20.18], [2021.85, 19.0], [2021.95, 19.0], [2022.04, 19.0], [2022.13, 19.0], [2022.23, 19.0], [2022.32, 19.0], [2022.41, 19.0], [2022.51, 19.8], [2022.6, 18.15], [2022.69, 18.11], [2022.78, 18.44], [2022.88, 19.0], [2022.97, 19.0], [2023.06, 19.0], [2023.16, 19.0], [2023.25, 19.0], [2023.34, 19.0], [2023.43, 18.64], [2023.53, 17.84], [2023.62, 17.97], [2023.71, 18.11], [2023.81, 17.83], [2023.9, 17.84], [2023.99, 18.61], [2024.08, 18.95], [2024.18, 18.94], [2024.27, 18.62], [2024.36, 17.87], [2024.46, 17.83], [2024.55, 17.83], [2024.64, 17.83], [2024.73, 17.83], [2024.83, 17.83], [2024.92, 17.83], [2025.01, 17.83], [2025.11, 17.83], [2025.2, 17.83], [2025.29, 17.83], [2025.38, 17.83], [2025.48, 17.83], [2025.57, 17.83], [2025.66, 17.83], [2025.76, 17.83], [2025.85, 17.83], [2025.94, 17.83], [2026.03, 17.83], [2026.13, 17.83], [2026.22, 17.83], [2026.31, 17.83], [2026.41, 17.83], [2026.5, 17.83], [2026.59, 17.83], [2026.68, 17.83], [2026.78, 17.83], [2026.87, 17.83], [2026.96, 17.83], [2027.06, 17.83], [2027.15, 17.83], [2027.24, 17.83], [2027.33, 17.83], [2027.43, 17.83], [2027.52, 17.83], [2027.61, 17.83], [2027.71, 17.83], [2027.8, 17.83]]
      - label: "ZTF r, 20 day medians"
        color: "#6B7280"
        style: points
        points: [[2018.558, 20.28], [2018.62, 20.26], [2018.674, 20.22], [2018.71, 20.15], [2018.764, 20.22], [2018.844, 20.26], [2018.881, 20.14], [2018.937, 20.24], [2019.007, 20.19], [2019.064, 20.03], [2019.083, 20.08], [2019.149, 20.13], [2019.209, 20.16], [2019.572, 20.17], [2019.613, 20.09], [2019.659, 20.27], [2019.706, 20.24], [2019.77, 20.21], [2019.831, 20.05], [2019.877, 20.06], [2019.949, 19.49], [2020.0, 19.07], [2020.032, 18.99], [2020.085, 19.07], [2020.137, 19.15], [2020.502, 20.04], [2020.527, 20.25], [2020.59, 20.26], [2020.647, 20.29], [2020.714, 20.24], [2020.735, 20.25], [2020.811, 20.16], [2020.869, 19.13], [2020.921, 19.01], [2020.966, 18.95], [2021.03, 19.03], [2021.101, 19.06], [2021.131, 19.07], [2021.169, 19.06], [2021.254, 18.84], [2021.282, 19.01], [2021.491, 19.89], [2021.511, 20.14], [2021.636, 20.29], [2021.685, 20.24], [2021.733, 20.34], [2021.794, 20.24], [2021.852, 19.15], [2021.893, 18.88], [2022.128, 18.98], [2022.166, 18.87], [2022.252, 18.77], [2022.27, 18.62], [2022.508, 19.68], [2022.535, 19.37], [2022.621, 18.17], [2022.663, 18.13], [2022.736, 18.12], [2022.773, 18.2], [2022.824, 18.98], [2022.886, 18.98], [2022.947, 18.96], [2022.977, 19.0], [2023.059, 19.1], [2023.108, 18.91], [2023.135, 19.33], [2023.282, 19.04], [2023.499, 17.96], [2023.528, 18.0], [2023.604, 18.08], [2023.648, 18.18], [2023.708, 18.06], [2023.76, 18.08], [2023.82, 17.78], [2023.867, 17.91], [2023.943, 17.97], [2023.976, 18.39], [2024.036, 19.06], [2024.113, 18.99], [2024.124, 18.83], [2024.217, 18.86], [2024.28, 18.53], [2024.291, 18.34], [2024.49, 17.79], [2024.508, 17.8], [2024.59, 17.89], [2024.65, 17.83], [2024.691, 17.8], [2024.746, 17.81], [2024.809, 17.85], [2024.858, 17.82], [2024.929, 17.78], [2024.97, 17.82], [2025.022, 17.82], [2025.06, 17.89], [2025.145, 17.84], [2025.224, 17.99], [2025.511, 17.77], [2025.55, 17.84], [2025.641, 17.86], [2025.68, 17.7], [2025.71, 17.77]]
      - label: "ZTF alerts r, not fitted"
        color: "#0B6FA4"
        style: points
        points: [[2025.729, 17.99], [2025.808, 17.92], [2025.964, 18.05], [2026.027, 18.14], [2026.054, 18.08], [2026.103, 18.03], [2026.163, 18.05], [2026.508, 17.84], [2026.572, 17.82], [2026.613, 17.91], [2026.66, 17.98], [2026.719, 17.96], [2026.766, 17.99], [2026.847, 17.98], [2026.878, 17.94], [2026.949, 17.9], [2026.968, 17.77]]
      - label: "Gaia G, not fitted"
        color: "#1B6E53"
        style: points
        points: [[2015.013, 19.04], [2015.048, 19.08], [2015.514, 19.07], [2016.088, 19.02], [2016.171, 19.07], [2016.539, 19.09], [2016.602, 19.06], [2016.684, 18.98], [2017.061, 19.09], [2017.127, 19.02], [2017.199, 19.04], [2017.567, 19.04], [2017.711, 18.96], [2018.088, 19.1], [2018.167, 19.13], [2018.226, 19.01], [2018.596, 18.98], [2018.685, 19.02], [2018.737, 19.05], [2019.115, 18.96], [2019.209, 18.96], [2019.249, 19.02], [2019.624, 19.07], [2019.723, 19.04], [2019.761, 19.01], [2020.12, 17.9], [2020.22, 18.8], [2020.25, 18.98], [2020.535, 19.0], [2020.598, 19.08], [2020.689, 19.05], [2020.74, 19.01], [2021.118, 18.01], [2021.214, 17.93], [2021.25, 17.88], [2021.628, 19.02], [2021.746, 19.04], [2022.015, 18.02], [2022.052, 18.01], [2022.146, 17.91], [2022.516, 18.89], [2022.563, 17.54], [2022.658, 17.17], [2023.038, 17.93], [2023.092, 17.85], [2023.174, 17.8], [2023.541, 16.84], [2023.606, 17.1], [2023.686, 17.12], [2024.064, 17.88]]
      - label: "NEOWISE 4.6 um, timing not fitted"
        color: "#C2410C"
        style: points
        points: [[2014.12, 9.98], [2014.65, 10.09], [2015.11, 10.11], [2015.64, 10.03], [2016.09, 10.03], [2016.63, 9.99], [2017.09, 9.97], [2017.64, 9.89], [2018.07, 9.95], [2018.64, 10.08], [2019.07, 9.89], [2019.63, 9.93], [2020.07, 7.96], [2020.64, 9.63], [2021.07, 7.64], [2021.64, 8.97], [2022.07, 7.58], [2022.64, 6.79], [2023.07, 7.9], [2023.64, 6.8], [2024.07, 7.5]]
      - label: "SPHEREx 4.6 um, not fitted"
        color: "#8A5A00"
        style: points
        points: [[2025.64, 6.47], [2026.11, 6.65], [2026.63, 6.61]]
reproduce:
  command: "python3 findings/code/gaia21bkw-two-stars-dusty-edge/fit_disc.py"
  files:
    - path: findings/code/gaia21bkw-two-stars-dusty-edge/fit_disc.py
      label: "Fits the model and recomputes the quoted numbers from the tables (about a minute)"
    - path: findings/code/gaia21bkw-two-stars-dusty-edge/ztf_r_nights.csv
      label: "ZTF r, 443 nights, with the model"
    - path: findings/code/gaia21bkw-two-stars-dusty-edge/ztf_alerts_r.csv
      label: "ZTF alert photometry to December 2026"
    - path: findings/code/gaia21bkw-two-stars-dusty-edge/gaia_alert_g.csv
      label: "Gaia Science Alerts photometry, 90 readings"
    - path: findings/code/gaia21bkw-two-stars-dusty-edge/gaia_dr4_g.csv
      label: "Gaia DR4 G photometry, 38 visits"
    - path: findings/code/gaia21bkw-two-stars-dusty-edge/neowise_half_years.csv
      label: "NEOWISE, 21 half-years, with the model"
    - path: findings/code/gaia21bkw-two-stars-dusty-edge/spherex_half_years.csv
      label: "SPHEREx brightness in the WISE 4.6 um band"
    - path: findings/code/gaia21bkw-two-stars-dusty-edge/spherex_images.csv
      label: "SPHEREx measurements, 209 images"
    - path: findings/code/gaia21bkw-two-stars-dusty-edge/erupt10_dig.py
      label: "Closer look: position by state, rise by wavelength, fixed-level control"
    - path: findings/code/gaia21bkw-two-stars-dusty-edge/ztf_alerts_all.csv
      label: "ZTF alert photometry and positions, g and r, to December 2026"
    - path: findings/code/gaia21bkw-two-stars-dusty-edge/dig_control_levels.csv
      label: "Fixed-level control on 16 stars"
    - path: findings/code/gaia21bkw-two-stars-dusty-edge/dig_rise_by_colour.csv
      label: "Rise of each step by wavelength"
    - path: findings/code/gaia21bkw-two-stars-dusty-edge/dig_position_by_state.csv
      label: "ZTF position in each state"
    - path: findings/code/gaia21bkw-two-stars-dusty-edge/model_parameters.csv
      label: "The 11 fitted numbers and their errors"
    - path: findings/code/gaia21bkw-two-stars-dusty-edge/neighbours_neowise.csv
      label: "Fourteen neighbours in NEOWISE"
    - path: findings/code/gaia21bkw-two-stars-dusty-edge/hunt3.py
      label: "Functions for the pictures, light curves and SPHEREx fits"
    - path: findings/code/gaia21bkw-two-stars-dusty-edge/erupt.py
      label: "The search of the patches"
    - path: findings/code/gaia21bkw-two-stars-dusty-edge/brightened_137_stars.csv
      label: "All 137 stars that brightened, with verdicts"
    - path: findings/code/gaia21bkw-two-stars-dusty-edge/patches.csv
      label: "The 538 patches searched"
  repo: null
  data_inputs: "ZTF light curves (IRSA) and alerts (ALeRCE), Gaia Science Alerts, Gaia DR4 epoch photometry, NEOWISE-R and WISE single exposures (IRSA, AWS), SPHEREx public images (IRSA, AWS)"
credit:
  observed_by: "ZTF, Gaia, WISE and NEOWISE, SPHEREx"
  measured_by: "Survey catalogues; Derek Gathright with Claude (SPHEREx photometry and the model)"
  found_by: "Brightening: Gaia Science Alerts, March 2021. Two-star explanation: Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter eruptingstar hunt"
data:
  survey: "ZTF, Gaia, NEOWISE-R, WISE, SPHEREx"
  release: "ZTF public light curves to September 2025 and alerts to December 2026; Gaia DR4; NEOWISE 2014 to 2024; SPHEREx public images to August 2026"
  usage_rules: "Public archival data. We acknowledge ESA Gaia, DPAC and the Photometric Science Alerts Team (http://gsaweb.ast.cam.ac.uk/alerts)."
known_check:
  date: "2026-12-25"
  sources:
    - "Skydex: every finding, by name and Gaia ID"
    - "VSX, the published list of eruptive young stars (JKAS 58, 209), Park et al. 2021 (J/ApJ/920/132) and other VizieR tables at the position"
    - "Text of papers on this star and on similar systems: arXiv 2601.10404, 2612.28677, 2601.16828, 2605.08470, 2606.18971, and papers on KH 15D and Bernhard systems; arXiv and web search"
    - "SIMBAD (South African mirror, 25 December 2026): 2MASS J03285694+3116222, young stellar object, M2.5; titles of all 49 linked papers read"
    - "Couldn't check: the WISE Transients Project table"
  result: "The star and its brightening are known: classical T Tauri star NSV 15700 in VSX, Gaia alert of 19 March 2021, listed as a burst by Park et al. 2021 and explained as accretion bursts by Giannini et al. (arXiv 2601.10404). No report of repeating levels, a 377 day period, a close pair or a circumbinary edge was found, in SIMBAD's 49 papers either."
reported_to: "Star Hunter report 191; no astronomical authority yet"
---

## Plain-language summary
A young star in the constellation Perseus has been getting brighter in jumps since late 2019. A 2026 paper explains the jumps as bursts of gas falling onto the star. We noticed that the light moves between four levels. That is what you would see if there were two stars, circling each other every 377 days and coming out one after the other from behind the edge of a dusty disc. The light of star A plus the light of star B gives almost exactly the light seen when both are out. The idea is not proven. A few spectra over one orbit could settle it.

## Introduction
Gaia21bkw is a low-mass (M4) young star in the cluster NGC 1333, about 300 pc away. Gaia flagged it on 19 March 2021. Giannini et al. (arXiv 2601.10404) saw several peaks in its light and read them as accretion bursts, with far stronger accretion in their March 2023 spectrum than in October 2021. A few young binaries, KH 15D first among them, show another kind of jump: a precessing disc around both stars covers and uncovers them.

## Methods
We found the star by comparing 2014 with 2024 NEOWISE exposures in 538 patches of sky (8,669,809 stars, 137 brightened). It is a bonus pick, in a patch on a known star nursery.

The model has two stars on one Kepler orbit and a straight, soft, opaque edge that moves at a steady speed. It has 11 numbers: the period, the time of closest approach, the eccentricity, the orbit's direction, star A's share of the orbit, the edge's position, speed and softness, and three light levels. We fitted it to 443 nights of ZTF r data only. 120 random starts led to one best solution. Errors come from refitting resampled 20 day blocks.

## Results
| State | ZTF r | Gaia G |
| --- | --- | --- |
| Both hidden | 20.21 (147 nights) | 19.02 (58 readings) |
| Star A in view | 19.00 (95) | 17.92 (17) |
| Star B in view | 18.12 (22) | 17.13 (3) |
| Both in view | 17.82 (92) | 16.84 (2) |
| Predicted for both | 17.83 | 16.84 |

- **Forecast.** Fitted only to nights before mid 2023, the model misses the 136 later nights by 0.08 mag (median).
- **Light not used in the fit.** NEOWISE follows the same timing in 21 half-years. SPHEREx finds the star at the "both in view" level in 2025 and 2026. All 38 Gaia DR4 visits before late 2019 are at the "both hidden" level.
- **Fit quality.** The cost is 223, against 3004 for constant light, 600 for a circular orbit and about 276 for a period of exactly one year.
- **Position.** The NEOWISE position stays the same to about 0.05 arcsec.

![Light in each state, added up](findings/assets/gaia21bkw-two-stars-dusty-edge/sum-test.webp)

## Discussion
**Bursts, after a closer look (25 December 2026).** Neither reading wins. For bursts: in the spectra of Giannini et al. the CO bands and the Na I lines of the photosphere are deep in the faint state (15 October 2021) and nearly gone in the brighter state (28 February 2023), so most of the added light is a smooth continuum and not a second bare photosphere. The steps are also larger in the infrared: 3.0 times at 0.64 um, 3.5 times at 2.2 um and 8.5 times at 4.6 um for the first step. For two stars: accretion bursts need not return to the same levels, add up, or keep to an orbit. Among the 16 stars of Giannini et al., this one is the most step-like in Gaia G (four fixed levels leave 0.11 of the scatter, against 0.19 to 0.36 for the others). It has stayed at the "both in view" level for 221 ZTF alert nights since mid 2024, with 0.09 mag of scatter and no drift. Between the two infrared spectra the J-band light rose 2.8 times and the hydrogen lines Pa-gamma and Pa-beta 3.4 +- 1.4 and 5.8 +- 1.7 times, about what uncovering alone would give. Two stars can still fit if each carries its own hot inner dust that emerges with it; public data cannot test that.

**Radial velocity.** The one public measurement (APOGEE, January 2014, 15.3 km/s, one set of lines) matches the cluster. The model puts the brighter star only 2 to 5 km/s from the system's speed then, so it does not decide. Gaia DR3 gives RUWE 1.05.

**One star.** One star behind patchy dust would not give two different bright levels whose light adds up.

**Seasons.** The period is close to a year, so ground telescopes miss the same part of each cycle. The space telescopes, which look at other times of the year, see the same steps.

**Limits.** The Gaia sum test rests on few readings. Scatter around the model, about 0.13 mag in ZTF, is larger than the errors, as expected for young stars. The edge need not be straight or steady, so the shape of the orbit depends on the model. The published companion about 2 arcsec away is too far out to be one of the two stars, and the ZTF position is the same in every state to under 0.1 arcsec. We could not get the 2014 KMOS spectra of the star and that companion (archive offline). A 1955 photographic plate may show the star brighter than in 2010, but the colour corrections are too uncertain to say.

**Test.** Spectra spread over one 377 day orbit should show two sets of lines moving in opposite directions. The model also says that both stars stay in view for now, with no more large steps until the edge returns.
