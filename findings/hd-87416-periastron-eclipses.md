---
id: hd-87416-periastron-eclipses
name: HD 87416
short_description: "A bright, very stretched double star eclipses for 3.5 hours each time its two stars pass closest"
claim: "HD 87416 (TIC 309025566, V = 7.3) is a known quadruple whose inner pair Aa,Ab has a published 44.5 d double-lined orbit with eccentricity 0.83 (Tokovinin 2020). TESS shows that the pair eclipses at every closest approach it covered: 15.7% of the system's light for 3.5 h in sectors 9, 35, 62 and 110. The eclipses come 2.5 min from the time forecast by the speeds alone and give masses of 1.385 and 1.128 Suns and radii of about 1.49 and 1.14 Suns. We found no earlier published period, depth or fit. The live TESS eclipsing-binary database holds a blank, unconfirmed row for the star."
claim_type: archival candidate
kind: eclipsing-binary
uat:
- Eclipsing binary stars
- Spectroscopic binary stars
- Multiple stars
- Stellar masses
- Stellar radii
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutout: findings/assets/hd-87416-periastron-eclipses/cutout.webp
  cutout_label: "DSS2 colour (N up, E left); the quadruple is the bright star in the centre"
  fov_arcsec: 180
  survey: dss2
  figure: findings/assets/hd-87416-periastron-eclipses/figure.webp
  figure_caption: "Top: the four TESS eclipses with one fitted curve. Bottom left: speeds from the published orbit and the time of the eclipses. Bottom right: the orbit from above, star sizes to scale."
coords:
  ra_deg: 151.074128
  dec_deg: -28.378778
  epoch_mjd: 57388.5
identifiers:
- HD 87416
- HIP 49336
- TIC 309025566
- WDS J10043-2823
- Gaia DR4 5465523493944732800
- Gaia DR3 5465523493944732800
summary_rows:
- label: Eclipse
  value: "15.7% of the system's light, 3.5 h"
  dim: "TESS sectors 9, 35, 62 and 110; one per orbit"
- label: Clock
  value: "BTJD 1876.1620 + 44.51631 d x n"
  dim: "period error 0.000003 d; four eclipses within 0.14 min"
- label: Forecast from the speeds alone
  value: "BTJD 1876.1602 ± 0.0010"
  dim: "eclipses come 2.5 min later; 1 in 13,000 by luck"
- label: Tilt
  value: "85.44 (+0.14, -0.11) deg"
  dim: "eccentricity 0.829, so only the close passage eclipses"
- label: Masses
  value: "1.385 ± 0.009 and 1.128 ± 0.006 Suns"
  dim: "published speeds plus this tilt"
- label: Radii
  value: "1.49 ± 0.03 and 1.14 ± 0.04 Suns"
  dim: "sum 2.628 ± 0.012; the split leans on the light share of the spectral lines"
- label: Next eclipses (UTC)
  value: "2027-01-08 02:10, 2027-02-21 14:34, 2027-04-07 02:57"
  dim: "barycentric; seen from Earth up to 8 min earlier or later"
reproduce:
  command: python3 findings/code/hd-87416-periastron-eclipses/analysis.py
  files:
  - path: findings/code/hd-87416-periastron-eclipses/eclipse_chart.csv
    label: The numbers in the chart
  - path: findings/code/hd-87416-periastron-eclipses/analysis.py
    label: "Recomputes every number (numpy, scipy, pandas; seconds)"
  - path: findings/code/hd-87416-periastron-eclipses/ebmodel.py
    label: "Two round stars on the published orbit"
  - path: findings/code/hd-87416-periastron-eclipses/figure.py
    label: "Draws the figure"
  - path: findings/code/hd-87416-periastron-eclipses/results.json
    label: "Output of analysis.py"
  - path: findings/code/hd-87416-periastron-eclipses/tess_eclipses.csv
    label: "TESS 2-minute light around the four eclipses"
  - path: findings/code/hd-87416-periastron-eclipses/next_eclipses.csv
    label: "Coming eclipses, BTJD and UTC"
  - path: findings/code/hd-87416-periastron-eclipses/dipsearch.py
    label: "The single-dip search"
  - path: findings/code/hd-87416-periastron-eclipses/README.md
    label: "Where each file comes from"
  repo: null
  data_inputs: "TESS 2-minute light curves of TIC 309025566 (SPOC, MAST), sectors 9, 35, 36, 62 and 110; orbit of HIP 49336 Aa,Ab from Tokovinin 2020 (AJ 160, 69)"
credit:
  observed_by: "NASA TESS; CTIO 1.5 m with CHIRON (published speeds)"
  measured_by: "Derek Gathright (@derek), with Claude (Anthropic)"
  found_by: "Orbit: A. Tokovinin. Eclipses: Derek Gathright (@derek), with Claude (Anthropic)"
data:
  survey: "TESS"
  release: "Sectors 9, 35, 62, 110 (SPOC)"
  usage_rules: "Public archive data"
known_check:
  date: "2027-01-01"
  sources:
  - "AAVSO VSX, TESS-EB (Prsa et al. 2022), IJspeert et al. 2021, Zasche et al. 2022, Kostov et al. 2022 and 2025, Gaia DR3 eclipsing binaries, TOI and CTOI"
  - "SIMBAD (type: double star, SB*) and the titles of its 50 papers"
  - "Tokovinin 2020 and Tokovinin 2023 (arXiv 2304.01861), which give the orbits"
  - "1,012 files from 134 Zenodo records on TESS and Gaia DR4 binaries"
  - "Skydex, by HD, HIP, TIC and Gaia number"
  result: "The quadruple and all its orbits are known. The live TESS eclipsing-binary database (tessebs.villanova.edu) has a row for the star with no period, no epoch and the note that it is not in the catalog, so somebody flagged its light before us. We found no published report that Aa,Ab eclipses. Not checked: NASA ADS full text, and 78 Zenodo files over 15 MB."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/hd-87416-periastron-eclipses/eclipse_chart.csv", "x": "hours", "y": ["light"], "line": ["fit"]}
    mode: "scatter"
    x_label: "Hours from mid-eclipse"
    y_label: "Light of the whole system (1 = normal)"
    series:
      - label: "Light of the whole system (1 = normal)"
        style: points
        points:
          [[-4.78, 0.9999], [-4.71, 1], [-4.61, 1.0001], [-4.51, 1.0001], [-4.41, 0.9999], [-4.31, 1.0002], [-4.21, 1.0001], [-4.11, 0.9999],
           [-4.01, 1], [-3.91, 1], [-3.81, 1], [-3.71, 1], [-3.61, 0.9998], [-3.51, 1], [-3.41, 1.0001], [-3.31, 0.9999],
           [-3.21, 1], [-3.11, 1.0001], [-3.01, 0.9999], [-2.91, 1.0001], [-2.81, 1], [-2.71, 1], [-2.61, 0.9999], [-2.51, 0.9998],
           [-2.41, 1.0001], [-2.31, 0.9999], [-2.21, 1], [-2.11, 1], [-2.01, 0.9999], [-1.91, 0.9998], [-1.81, 0.9999], [-1.71, 0.9986],
           [-1.61, 0.9942], [-1.5, 0.987], [-1.41, 0.9787], [-1.3, 0.9687], [-1.21, 0.9584], [-1.11, 0.9467], [-1.01, 0.9341], [-0.91, 0.9213],
           [-0.81, 0.9087], [-0.71, 0.8962], [-0.61, 0.8845], [-0.51, 0.8728], [-0.4, 0.8621], [-0.31, 0.8551], [-0.2, 0.8482], [-0.11, 0.8442],
           [-0.01, 0.8429], [0.09, 0.8441], [0.19, 0.8475], [0.29, 0.8529], [0.39, 0.8614], [0.49, 0.8708], [0.59, 0.8816], [0.7, 0.8938],
           [0.79, 0.9058], [0.89, 0.9182], [0.99, 0.931], [1.09, 0.9435], [1.19, 0.9553], [1.3, 0.9664], [1.4, 0.9767], [1.49, 0.9853],
           [1.59, 0.9928], [1.69, 0.998], [1.79, 0.9999], [1.89, 1], [1.99, 1], [2.09, 0.9999], [2.19, 0.9999], [2.29, 1],
           [2.39, 0.9999], [2.49, 1], [2.59, 1.0001], [2.69, 1.0001], [2.79, 1], [2.89, 0.9999], [2.99, 1], [3.09, 1],
           [3.19, 0.9999], [3.29, 1], [3.39, 1.0001], [3.49, 1.0002], [3.59, 0.9999], [3.69, 0.9999], [3.79, 0.9999], [3.89, 1.0001],
           [3.99, 1.0002], [4.09, 1.0001], [4.19, 1], [4.29, 1.0001], [4.39, 0.9999], [4.49, 1.0001], [4.59, 1.0001], [4.69, 1],
           [4.77, 1.0001]]
      - label: "Fitted eclipse"
        style: line
        points:
          [[-4.8, 1], [-1.8, 1], [-1.65, 0.9962], [-1.5, 0.9864], [-1.35, 0.9729], [-1.2, 0.9567], [-1.05, 0.9388], [-0.75, 0.9011],
           [-0.6, 0.8831], [-0.45, 0.867], [-0.3, 0.8542], [-0.15, 0.8458], [0, 0.8428], [0.15, 0.8457], [0.3, 0.8541], [0.45, 0.8669],
           [0.6, 0.883], [0.75, 0.901], [1.05, 0.9387], [1.2, 0.9567], [1.35, 0.9728], [1.5, 0.9864], [1.65, 0.9962], [1.8, 1],
           [4.8, 1]]
---

## Plain-language summary
HD 87416 looks like one star of magnitude 7.3, about 300 light-years away. It is really four. Two of them circle each other every 44.5 days on a very stretched path. At the closest point they are only 12 Sun radii apart, and TESS shows that one then hides part of the other for three and a half hours. A small telescope can see it.

## Introduction
The inner orbit was published in 2020 from the stars' speeds. Speeds alone leave the tilt unknown, so they give only lower limits on the masses. Eclipses supply the tilt and the sizes. They are also rare on orbits this long and this stretched.

## Methods
We searched sector 110 for stars with a single dip, then pulled every TESS sector of this star. We fitted one eclipse shape to all four dips, holding the orbit's shape at the published values, and compared the clock with the orbit's own forecast.

## Results
| Check | Result |
|---|---|
| Each 2-minute sector that covered a closest approach | eclipse present (4 of 4) |
| Sector 89, full-frame light | eclipse on time; depth not used |
| Spread around a straight clock | 0.14 min |
| Forecast from the speeds | 2.5 min early, error 1.4 min |
| The other crossing, about 22 d later | no dip, as expected: the stars pass 10 Sun radii apart |
| Sky background | no jump at any eclipse |
| Nearest star bright enough to matter | none: the brightest within 2 arcmin is 140 times fainter |
| Light expected from the sizes | 3.6 Suns; distance and brightness give 3.5 |

## Discussion
- **What is new** is the measured eclipse, and with it the tilt, true masses and sizes. Someone had already flagged the star: the live TESS eclipsing-binary database has an empty, unconfirmed row for it. The stars, the orbit and the quadruple were known.
- **Weakest number:** how the summed radius splits between the two stars. It leans on a light share taken from the strength of the spectral lines. Holding the orbit's shape fixed, as `analysis.py` does, gives 1.50 and 1.12; letting it vary gives the values quoted.
- **Not explained:** the sector 89 full-frame light shows a deeper dip (27%). The star saturates TESS, so that light curve's aperture is a likely cause.
- **No independent telescope yet:** neither Hipparcos nor Gaia looked during an eclipse.
- **Next:** eclipse light curves in two colours would fix the light share. The wide companion pair pulls on this orbit, so the eclipse clock may drift over the years.
