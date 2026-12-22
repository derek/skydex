---
id: tic-242380878-gaia-dr4-eclipses
name: "TIC 242380878"
short_description: "Two stars that eclipse each other every 30 days, on an orbit Gaia had already mapped"
claim: "Candidate eclipsing binary: TIC 242380878 (Gaia DR4 6092742513356857728, G = 13.87, 287 pc), which has a Gaia DR4 astrometric orbit of 30.493 +/- 0.019 d, shows eight eclipses in five TESS sectors, three about 18% deep and five about 7% deep, all on one period of 30.46200 +/- 0.00003 d. We found no earlier report of an eclipse period."
claim_type: "new discovery (the eclipses and their period), linked to an already catalogued Gaia DR4 orbit"
status: candidate
kind: eclipsing-binary-candidate
uat:
  - "Eclipsing binary stars"
  - "Astrometric binary stars"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-22"
viewer: data-plot
images:
  cutout: "findings/assets/tic-242380878-gaia-dr4-eclipses/cutout.webp"
  cutout_label: "DSS2 colour (N up, E left)"
  fov_arcsec: 120
  survey: dss2
  blink_surveys: ["dss2"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 213.355453
  dec_deg: -47.571883
  epoch_mjd: null
identifiers:
  - "TIC 242380878"
  - "Gaia DR4 6092742513356857728"
  - "Gaia DR3 6092742513356857728"
  - "2MASS J14132537-4734179"
  - "UCAC4 213-094655"
summary_rows:
  - label: period (TESS)
    value: "30.46200 +/- 0.00003 d"
    dim: "Gaia DR4 orbit: 30.493 +/- 0.019 d (1.6 sigma)"
  - label: eclipses seen
    value: "3 deeper (17.5-18.4%), 5 shallower (7.0-7.9%)"
    dim: "sectors 11, 38, 65, 101, 102; none missing"
  - label: spacing
    value: "0.2775 of an orbit"
    dim: "Gaia predicts 0.33 (68% range 0.20-0.45)"
  - label: eccentricity
    value: "~0.36"
    dim: "from eclipse spacing and durations; Gaia 0.37 +/- 0.22"
  - label: next deeper eclipse
    value: "2027-01-22 07:59 UTC"
    dim: "+/- 4 min in the Solar System barycentre frame"
  - label: distance
    value: "287 pc"
    dim: "Gaia DR4 parallax 3.484 +/- 0.012 mas"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Hours from mid-eclipse"
    y_label: "Relative brightness (TESS, 3x3 pixels, 30-min bins)"
    y_ref: 1.0
    series:
      - label: "Deeper eclipse, TESS sector 38"
        color: "#dc2626"
        style: points
        points: [[-6.81,0.9965],[-6.48,0.9995],[-5.98,1.0032],[-5.48,0.9992],[-4.98,0.996],[-4.48,0.9994],[-3.98,0.996],[-3.48,0.9978],[-2.98,0.9993],[-2.48,0.9981],[-1.98,0.9756],[-1.48,0.9269],[-0.98,0.8708],[-0.48,0.8321],[0.02,0.8186],[0.52,0.8355],[1.02,0.877],[1.52,0.9297],[2.02,0.978],[2.52,1.0033],[3.02,0.9968],[3.52,0.9962],[4.02,0.9986],[4.52,1.0013],[5.02,1.004],[5.52,0.9989],[6.02,0.9998],[6.52,0.9964],[6.85,1.0024]]
      - label: "Deeper eclipse, TESS sector 65"
        color: "#dc2626"
        style: points
        points: [[-6.86,0.9998],[-6.5,0.9975],[-6.0,0.9997],[-5.5,0.9995],[-5.0,1.0025],[-4.5,0.9988],[-4.0,0.9998],[-3.5,0.9987],[-3.0,1.0],[-2.5,0.9979],[-2.0,0.9782],[-1.5,0.9302],[-1.02,0.883],[-0.47,0.8368],[0.0,0.8231],[0.5,0.8405],[1.0,0.8804],[1.5,0.9332],[2.0,0.9784],[2.5,1.0002],[3.0,0.9982],[3.5,1.0007],[4.0,1.0024],[4.5,0.9985],[5.0,0.9973],[5.5,0.9994],[6.0,0.9995],[6.5,1.0015],[6.86,1.0031]]
      - label: "Deeper eclipse, TESS sector 101"
        color: "#dc2626"
        style: points
        points: [[-6.87,0.9963],[-6.51,1.0022],[-6.01,0.9949],[-5.51,1.002],[-5.01,1.0005],[-4.51,0.9997],[-4.01,1.0075],[-3.51,0.997],[-3.01,1.0048],[-2.51,1.0002],[-2.01,0.9762],[-1.51,0.9335],[-1.01,0.8779],[-0.51,0.8355],[-0.01,0.8122],[0.49,0.8316],[0.99,0.8735],[1.49,0.931],[1.99,0.976],[2.49,0.9932],[2.99,1.0027],[3.49,0.9978],[3.99,0.9972],[4.49,1.0012],[4.99,1.0026],[5.49,0.9974],[5.99,0.9979],[6.49,0.998],[6.85,0.996]]
      - label: "Shallower eclipse, TESS sector 11"
        color: "#1d4ed8"
        style: points
        points: [[-6.66,0.9978],[-6.16,1.0032],[-5.66,0.9963],[-5.16,0.9993],[-4.66,0.999],[-4.16,1.001],[-3.66,0.9984],[-3.16,1.0051],[-2.66,0.9971],[-2.16,0.9914],[-1.66,0.9685],[-1.16,0.9548],[-0.66,0.9367],[-0.16,0.9287],[0.34,0.9313],[0.84,0.9406],[1.34,0.9603],[1.84,0.9809],[2.34,0.9976],[2.84,1.0021],[3.34,1.0004],[3.84,1.0],[4.34,0.9989],[5.34,1.002],[5.84,1.0017],[6.34,1.0009],[6.84,1.003]]
      - label: "Shallower eclipse, TESS sector 38"
        color: "#1d4ed8"
        style: points
        points: [[-6.85,1.0013],[-6.43,0.997],[-5.93,1.0016],[-5.43,0.9974],[-4.93,0.9977],[-4.43,1.0026],[-3.93,0.9938],[-3.43,0.9956],[-2.93,0.9949],[-2.43,0.9902],[-1.93,0.9859],[-1.43,0.9588],[-0.93,0.9417],[-0.43,0.9267],[0.07,0.9255],[0.57,0.9264],[1.07,0.9523],[1.57,0.9635],[2.07,0.9847],[2.57,1.0037],[3.07,0.9972],[3.57,0.9965],[4.07,0.9993],[4.57,1.0032],[5.07,0.9971],[5.57,1.0007],[6.07,1.001],[6.57,1.007],[6.9,1.0026]]
      - label: "Shallower eclipse, TESS sector 65"
        color: "#1d4ed8"
        style: points
        points: [[-6.86,1.0038],[-6.49,0.9995],[-5.99,0.9988],[-5.49,0.9979],[-4.99,1.0],[-4.49,0.9993],[-3.99,0.9993],[-3.49,0.9976],[-2.99,0.9992],[-2.49,0.9983],[-1.99,0.9879],[-1.49,0.9674],[-0.99,0.9487],[-0.49,0.9344],[0.01,0.9279],[0.51,0.9331],[1.01,0.949],[1.51,0.9691],[2.01,0.9866],[2.51,0.9987],[3.01,1.0006],[3.51,1.0003],[4.01,1.004],[4.51,1.0009],[5.01,1.0028],[5.51,0.9974],[6.01,1.0018],[6.51,1.0023],[6.87,0.9991]]
      - label: "Shallower eclipse, TESS sector 101"
        color: "#1d4ed8"
        style: points
        points: [[-6.85,1.0077],[-6.52,0.9955],[-6.02,0.9996],[-5.52,1.0026],[-5.02,1.0022],[-4.52,1.0018],[-4.02,0.9996],[-3.52,1.0003],[-3.02,0.9931],[-2.52,0.9973],[-2.02,0.9897],[-1.52,0.9663],[-1.02,0.9423],[-0.52,0.9316],[-0.02,0.9221],[0.48,0.9294],[0.98,0.9492],[1.48,0.9609],[1.98,0.9824],[2.48,0.9958],[2.98,0.9968],[3.48,0.9987],[3.98,0.997],[4.48,1.0004],[4.98,0.9985],[5.48,1.0022],[5.98,1.006],[6.48,0.9979],[6.85,1.0018]]
      - label: "Shallower eclipse, TESS sector 102"
        color: "#1d4ed8"
        style: points
        points: [[-6.85,0.9998],[-6.52,1.0007],[-6.02,1.0002],[-5.49,0.9995],[-5.02,1.0055],[-4.52,1.0004],[-4.02,1.0022],[-3.5,0.9986],[-3.04,0.9961],[-2.54,0.9954],[-2.02,0.9836],[-1.52,0.9647],[-1.0,0.942],[-0.52,0.9323],[0.0,0.9273],[0.49,0.9291],[0.98,0.9376],[1.45,0.966],[2.04,0.9829],[2.45,0.9959],[2.98,0.9983],[3.46,0.9959],[3.98,1.0032],[4.47,1.003],[4.98,1.0009],[5.47,1.0028],[5.98,1.0017],[6.48,0.9964],[6.84,0.9996]]
reproduce:
  command: "python3 findings/code/tic-242380878-gaia-dr4-eclipses/analyze.py"
  files:
    - path: findings/code/tic-242380878-gaia-dr4-eclipses/analyze.py
      label: "Whole analysis: downloads the public data, times the dips, fits the period, and runs the Gaia, missing-dip, random-start and pixel checks"
    - path: findings/code/tic-242380878-gaia-dr4-eclipses/eclipse_times.csv
      label: "The eight eclipse times, depths and durations"
    - path: findings/code/tic-242380878-gaia-dr4-eclipses/gaia_predictions.csv
      label: "Gaia DR4 predicted time and 68% range for each eclipse"
    - path: findings/code/tic-242380878-gaia-dr4-eclipses/pixel_check.csv
      label: "Sky position of the light lost in each eclipse"
    - path: findings/code/tic-242380878-gaia-dr4-eclipses/next_eclipses.csv
      label: "Predicted eclipses, January to May 2027"
    - path: findings/code/tic-242380878-gaia-dr4-eclipses/all_dips_over_3pct.csv
      label: "Every dip deeper than 3% found in either light curve"
    - path: findings/code/tic-242380878-gaia-dr4-eclipses/light_curves_30min.csv
      label: "QLP and 3x3-pixel light curves in 30-minute bins"
    - path: findings/code/tic-242380878-gaia-dr4-eclipses/gaia_neighbours_63arcsec.csv
      label: "Gaia DR4 stars within 63 arcsec"
  repo: null
  data_inputs: "ESA Gaia TAP (gaiadr4.gaia_source, nss_two_body_orbit); MAST QLP full-frame light curves and TESScut image stamps, sectors 11, 38, 65, 101, 102"
credit:
  observed_by: "NASA TESS; ESA Gaia / DPAC"
  measured_by: "Gaia DPAC (orbit); Derek Gathright with Claude (eclipse times, period, checks)"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic)"
data:
  survey: "TESS + Gaia DR4"
  release: "TESS sectors 11, 38, 65, 101, 102 (full-frame images); Gaia DR4 (2026-12-02)"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-22"
  sources:
    - "Skydex: every file on main, by TIC, Gaia, 2MASS and UCAC4 ID"
    - "Zenodo: CSV, text, JSON, TeX and zip tables in 247 binary-star records, by TIC and Gaia ID; 19 files over 40 MB were not searched"
    - "VizieR (CfA mirror), 10 arcsec: VSX, Gaia DR3 variability tables, ASAS-SN, ATLAS, ZTF, TESS eclipsing-binary lists (Prsa+2022, IJspeert+2021 and 2024, Justesen+2021, Ding+2024, Solanki+2025, Kostov+2025), Green+2023, Fetherolf+2023"
    - "Gaia DR4 vari_eclipsing_binary and vari_classifier_result; Gaia DR3 nss_two_body_orbit"
    - "ExoFOP-TESS TOI and CTOI; arXiv by TIC ID; web search"
  result: "No earlier eclipse period or eclipsing-binary classification found. The star is in Kostov et al. 2025 table 2, a list of about 900,000 unvetted targets with no period or class. The Gaia DR4 orbit is already published; Gaia DR3 has none. A different eclipsing star, ASASSN-V J141327.82-473232.3 (9.071 d), lies 1.8 arcmin away and is excluded by the pixel check. SIMBAD could not be reached."
reported_to: "not yet"
---

## Plain-language summary
Two stars 287 parsecs away circle each other on a stretched orbit, and from Earth each passes in front of the other every 30.5 days. Gaia had already mapped the orbit from the star's tiny wobble; TESS shows the eclipses, which fix its period to within a few seconds.

## Introduction
Gaia DR4 lists many astrometric orbits seen nearly edge-on, but not whether they eclipse. Pairs that do, with periods of weeks, are useful because their masses and sizes can be measured directly.

## Methods
We computed when this star's Gaia DR4 orbit (inclination 88.1 +/- 4.5 deg) lines the two stars up, then timed every dip deeper than 3% in TESS QLP light curves and in our own 3x3-pixel photometry of the image stamps. We fitted one period to all eight dips, looked for missing eclipses, repeated the test at 1,000 random starting times, and located the lost light in each eclipse.

## Results
All eight eclipses fit a period of 30.46200 +/- 0.00003 d, and all eight expected in the images are there. Only 4 of 1,000 random starting times gave a dip in every window. The lost light sits 0.8 to 3.1 arcsec from the star in each eclipse, and no neighbour within 42 arcsec has more than 12% of its light, too little for the deeper eclipses.

| Quantity | TESS | Gaia DR4 |
| --- | --- | --- |
| Period (d) | 30.46200 +/- 0.00003 | 30.493 +/- 0.019 |
| Shallower-to-deeper spacing (orbits) | 0.2775 | 0.33 (0.20-0.45) |
| Eccentricity | ~0.36 | 0.37 +/- 0.22 |

## Discussion
The eclipses came 1.0 to 4.7 days before Gaia's predicted times, within 1.5 times its 68% half-ranges (2.8 to 4.5 days), so the Gaia link rests mainly on the matching period. Depths are diluted by neighbouring stars (15.6-20.9% for the deeper eclipse in QLP), and we give no masses or sizes. Velocities of both stars over one orbit would confirm the pair and weigh it.
