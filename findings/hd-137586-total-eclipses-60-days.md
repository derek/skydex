---
id: hd-137586-total-eclipses-60-days
name: HD 137586
short_description: "A bright pair of hot stars that hide each other every 60 days, not every 21 as listed before"
claim: "HD 137586 (TIC 461089862, V = 9.5) is a candidate detached, totally eclipsing B-type binary with P = 60.18878 ± 0.00002 d and e = 0.513 ± 0.002. This replaces the 21.41 d listed by IJspeert et al. (2024), which is the gap between its two different eclipses. With Gaia DR4's 3.56 ± 0.15 solar masses for the evolved primary, the companion has 2.31 ± 0.08 solar masses and the radii are 5.54 ± 0.07 and 2.02 ± 0.03 solar radii."
claim_type: archival candidate
kind: eclipsing-binary
uat:
- Eclipsing binary stars
- B stars
- Stellar radii
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutout: findings/assets/hd-137586-total-eclipses-60-days/cutout.webp
  cutout_label: "DSS2 colour (N up, E left)"
  fov_arcsec: 180
  survey: dss2
coords:
  ra_deg: 232.536797
  dec_deg: -62.904635
  epoch_mjd: 57936.375
identifiers:
- HD 137586
- HIP 75897
- TIC 461089862
- TYC 9026-4479-1
- Gaia DR4 5826983268697829248
- Gaia DR3 5826983268697829248
summary_rows:
- label: Period
  value: "60.18878 ± 0.00002 d"
  dim: "Gaia DR4 speeds and positions alone: 60.195 ± 0.017 d; listed before: 21.41 d"
- label: Big star
  value: "3.56 ± 0.15 M☉ (Gaia DR4), 5.54 ± 0.07 R☉"
  dim: "Gaia brightness and temperature give 5.72 R☉"
- label: Small star
  value: "2.31 ± 0.08 M☉, 2.02 ± 0.03 R☉"
  dim: "log g = 4.20, which needs no assumed mass"
- label: Older data
  value: "both eclipses seen in ASAS-3, 2000 to 2009"
  dim: "0.93 ± 0.06 and 0.87 ± 0.05 of the modelled depth"
- label: Next eclipses (UTC)
  value: "flat eclipse: 22 January 2027 07:26"
  dim: "long eclipse: 2 March 2027 04:16"
reproduce:
  command: python3 findings/code/hd-137586-total-eclipses-60-days/replay.py
  files:
  - path: findings/code/hd-137586-total-eclipses-60-days/chart.csv
    label: The numbers in the chart
  - path: findings/code/hd-137586-total-eclipses-60-days/replay.py
    label: "Quick refit from the attached tables (no network)"
  - path: findings/code/hd-137586-total-eclipses-60-days/results.json
    label: "Output of replay.py"
  - path: findings/code/hd-137586-total-eclipses-60-days/hd-137586-eclipse-light.csv
    label: "TESS brightness around six eclipses"
  - path: findings/code/hd-137586-total-eclipses-60-days/hd-137586-gaia-speeds.csv
    label: "23 Gaia DR4 visit speeds"
  repo: null
  data_inputs: "Gaia DR4 NssTwoBodyOrbit, NssMasses, epoch radial velocities and photometry; TESScut sectors 12, 38, 39, 65, 99, 101; ASAS-3"
credit:
  observed_by: "ESA Gaia, NASA TESS, ASAS"
  measured_by: "Derek Gathright (@derek), with Claude (Anthropic)"
  found_by: "Eclipses: IJspeert et al. 2024. Orbit: Gaia Collaboration, DR4. True period and sizes: Derek Gathright (@derek), with Claude (Anthropic)"
data:
  survey: "Gaia, TESS, ASAS"
  release: "Gaia DR4; TESS sectors 12 to 101; ASAS-3"
  usage_rules: "Public data"
known_check:
  date: "2027-01-01"
  sources: [VSX, SIMBAD, TESS Eclipsing Binary catalogue (live), VizieR (204 of 206 tables covering the star), OpenAlex, Skydex, Zenodo 25239102]
  result: "Listed as an eclipsing binary by IJspeert et al. 2024 (J/A+A/691/A242) with 21.41 d, and as a Gaia DR4 orbit of 60.195 d. One row in the Skydex survey gaia-dr4-tess-cycles57-competing-model-slb-audit rejects it as a luminous hot star. No report of the true eclipse period or the sizes found. NASA ADS was not searched."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/hd-137586-total-eclipses-60-days/chart.csv", "x": "hours", "y": ["front", "hidden"], "line": ["front_model"]}
    mode: "scatter"
    x_label: "Hours from mid-eclipse"
    y_label: "Star light (%)"
    series:
      - label: "Small star in front"
        style: points
        points:
          [[-29, 100.022], [-28, 100.003], [-27, 100.039], [-26, 100.016], [-25, 100.009], [-24, 99.981], [-23, 99.99], [-22, 100.004],
           [-21, 100.032], [-20, 100.018], [-19, 99.881], [-18, 99.535], [-17, 99.063], [-16, 98.501], [-15, 97.84], [-14, 97.163],
           [-13, 96.433], [-12, 95.707], [-11, 94.978], [-10, 94.283], [-9, 93.606], [-8, 92.992], [-7, 92.368], [-6, 91.853],
           [-5, 91.402], [-4, 91.035], [-3, 90.74], [-2, 90.508], [-1, 90.398], [0, 90.346], [1, 90.382], [2, 90.457],
           [3, 90.654], [4, 90.966], [5, 91.286], [6, 91.76], [7, 92.242], [8, 92.789], [9, 93.362], [10, 94.047],
           [11, 94.802], [12, 95.387], [13, 96.097], [14, 96.779], [15, 97.516], [16, 98.135], [17, 98.796], [18, 99.294],
           [19, 99.737], [20, 99.955], [21, 99.997], [22, 99.999], [23, 99.978], [24, 100.026], [25, 100.039], [26, 100.021],
           [27, 100.022], [28, 100.079], [29, 100.021]]
      - label: "Small star hidden"
        style: points
        points:
          [[-14, 99.934], [-13, 99.911], [-12, 99.914], [-11, 99.928], [-10, 99.907], [-9, 99.966], [-8, 99.563], [-7, 97.763],
           [-6, 95.139], [-5, 92.288], [-4, 90.062], [-3, 89.509], [-2, 89.502], [-1, 89.53], [0, 89.538], [1, 89.531],
           [2, 89.55], [3, 89.521], [4, 89.762], [5, 91.777], [6, 94.531], [7, 97.24], [8, 99.302], [9, 99.948],
           [10, 99.926], [11, 99.941], [12, 99.932], [13, 99.901], [14, 99.876]]
      - label: "Model"
        style: line
        points:
          [[-29, 100], [-20, 100], [-19, 99.889], [-18, 99.546], [-17, 99.065], [-16, 98.484], [-15, 97.845], [-14, 97.146],
           [-13, 96.435], [-11, 94.976], [-10, 94.268], [-9, 93.597], [-8, 92.968], [-7, 92.359], [-6, 91.844], [-5, 91.402],
           [-4, 91.037], [-3, 90.746], [-2, 90.554], [-1, 90.403], [0, 90.354], [1, 90.379], [2, 90.497], [3, 90.673],
           [4, 90.96], [5, 91.287], [6, 91.733], [7, 92.229], [8, 92.788], [9, 93.359], [10, 94.02], [11, 94.752],
           [12, 95.368], [13, 96.105], [14, 96.817], [15, 97.516], [16, 98.171], [17, 98.802], [18, 99.334], [19, 99.755],
           [20, 99.979], [21, 100], [29, 100]]
---

## Plain-language summary
Two hot stars about 4,100 light-years away take turns hiding each other, and the smaller one vanishes completely for 7.4 hours. An automatic search had listed the pair with a 21-day cycle, but Gaia and TESS together show that the real cycle is 60 days.

## Introduction
Bright pairs with total eclipses let us measure stars directly. Few are known in which a star of about 3.6 solar masses has started to swell and its partner is too far away to disturb it.

## Methods
We took TESS light from six eclipses in full-frame images and fitted it together with 23 Gaia DR4 speeds, using two limb-darkened stars on one orbit. Errors come from 200 refits of resampled data. As checks we used the star's Gaia brightness, two Gaia visits that fell inside eclipses, and ASAS-3 light from 2000 to 2009, none of which went into the fit.

## Results
Corrected for other light in the pixels, a 39.5-hour eclipse 9.7% deep is followed 21.32 days later by a 17-hour flat one 10.5% deep, and both repeat every 60.189 days. The two Gaia visits lost 0.029 and 0.018 magnitudes where the model says 0.031 and 0.018. In four sectors the centre of the lost light lies within 0.1 TESS pixel of the star.

## Discussion
The masses rest on Gaia's estimate for the big star, and other light in the TESS pixels (about 6 to 11% of the total) was estimated, not measured. The fit treats the stars as round and leaves out reflected light. Spectra that show the lines of both stars would weigh them without assumptions; the flat eclipse is the time to see the big star alone.
