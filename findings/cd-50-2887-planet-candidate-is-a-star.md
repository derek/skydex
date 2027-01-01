---
id: cd-50-2887-planet-candidate-is-a-star
name: CD-50 2887
short_description: "A 2020 planet candidate that looks like a tiny red star slipping behind a bigger one every 51.75 days"
claim: "CD-50 2887 (TIC 267608606, G = 10.1, 69 pc) is a candidate K-dwarf plus very-low-mass-star eclipsing binary with P = 51.75386 ± 0.00003 d and e = 0.137 ± 0.009. TESS eclipses and Gaia DR4 speeds give a companion of 0.112 ± 0.005 solar masses and 0.138 ± 0.004 solar radii for a 0.745 ± 0.03 solar-mass primary. The single event listed as planet candidate CTOI 267608606.01 is its secondary eclipse."
claim_type: archival candidate
kind: eclipsing-binary
uat:
- Eclipsing binary stars
- Low mass stars
- Stellar radii
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutout: findings/assets/cd-50-2887-planet-candidate-is-a-star/cutout.webp
  cutout_label: "DSS2 colour (N up, E left)"
  fov_arcsec: 180
  survey: dss2
coords:
  ra_deg: 114.467063
  dec_deg: -50.630296
  epoch_mjd: 57936.375
identifiers:
- CD-50 2887
- TIC 267608606
- CTOI 267608606.01
- TYC 8145-1056-1
- Gaia DR4 5493861172770022272
- Gaia DR3 5493861172770022272
summary_rows:
- label: Small star
  value: "0.112 ± 0.005 M☉, 0.138 ± 0.004 R☉"
  dim: "if the big star is 0.745 ± 0.03 M☉ (Gaia DR4)"
- label: Surface gravity of the small star
  value: "log g = 5.21 ± 0.02"
  dim: "needs no assumed mass"
- label: Orbit
  value: "P = 51.75386 ± 0.00003 d, e = 0.137 ± 0.009"
  dim: "Gaia DR4 alone: 51.751 ± 0.008 d"
- label: Blind forecast
  value: "1.7 ± 1.1 minutes early (TESS sector 34)"
  dim: "fitted without that eclipse; forecast error 0.9 minutes"
- label: Next eclipses (UTC)
  value: "4% deep: 16 January 2027 18:02 and 9 March 12:08"
  dim: "0.2% deep: 8 February 2027 12:33"
reproduce:
  command: python3 findings/code/cd-50-2887-planet-candidate-is-a-star/replay.py
  files:
  - path: findings/code/cd-50-2887-planet-candidate-is-a-star/chart.csv
    label: The numbers in the chart
  - path: findings/code/cd-50-2887-planet-candidate-is-a-star/replay.py
    label: "Quick refit from the attached tables (no network); it gives 0.140 R☉, inside the error of the full fit"
  - path: findings/code/cd-50-2887-planet-candidate-is-a-star/results.json
    label: "Output of replay.py"
  - path: findings/code/cd-50-2887-planet-candidate-is-a-star/cd-50-2887-results.csv
    label: "Adopted numbers and errors from the full fit"
  - path: findings/code/cd-50-2887-planet-candidate-is-a-star/cd-50-2887-eclipse-light.csv
    label: "TESS brightness around nine eclipses"
  - path: findings/code/cd-50-2887-planet-candidate-is-a-star/cd-50-2887-gaia-speeds.csv
    label: "30 Gaia DR4 visit speeds"
  - path: findings/code/cd-50-2887-planet-candidate-is-a-star/fullfit.py
    label: "Full model and photometry from the TESS files"
  - path: findings/code/cd-50-2887-planet-candidate-is-a-star/search_lc.py
    label: "Search for single dips"
  - path: findings/code/cd-50-2887-planet-candidate-is-a-star/search_pred.py
    label: "Eclipse forecasts from Gaia DR4 orbits"
  repo: null
  data_inputs: "Gaia DR4 NssTwoBodyOrbit, NssMasses and epoch radial velocities; TESS sectors 7, 8, 9, 34, 61, 62 (SPOC and TESS-SPOC) and 87 to 89 (TESScut)"
credit:
  observed_by: "ESA Gaia, NASA TESS"
  measured_by: "Derek Gathright (@derek), with Claude (Anthropic)"
  found_by: "Single event: Planet Hunters TESS (N. Eisner, ExoFOP, 2020). Orbit: Gaia Collaboration, DR4. Eclipsing pair: Derek Gathright (@derek), with Claude (Anthropic)"
data:
  survey: "Gaia, TESS"
  release: "Gaia DR4; TESS sectors 7 to 89"
  usage_rules: "Public data"
known_check:
  date: "2027-01-01"
  sources: [VSX, SIMBAD, ExoFOP TOI and CTOI lists, TESS Eclipsing Binary catalogue (live), VizieR (216 of 218 tables covering the star), OpenAlex, Skydex, Zenodo (partly)]
  result: "No report of the eclipsing pair found. Earlier traces: CTOI 267608606.01 (one event, 2020), the Gaia DR4 orbit (51.751 d), an unvetted entry in Kostov et al. 2025 table 2, and an empty unconfirmed row in the live TESS Eclipsing Binary catalogue. NASA ADS was not searched."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/cd-50-2887-planet-candidate-is-a-star/chart.csv", "x": "hours", "y": ["front", "hidden"], "line": ["front_model"]}
    mode: "scatter"
    x_label: "Hours from mid-eclipse"
    y_label: "Star light (%)"
    series:
      - label: "Small star in front"
        style: points
        points:
          [[-7.4, 99.999], [-7.2, 99.964], [-7, 99.983], [-6.8, 99.997], [-6.6, 99.989], [-6.4, 100.014], [-6.2, 99.983], [-6, 100.012],
           [-5.8, 99.961], [-5.6, 99.989], [-5.4, 100.012], [-5.2, 99.973], [-5, 99.965], [-4.8, 99.945], [-4.6, 100.008], [-4.4, 99.954],
           [-4.2, 100.018], [-4, 99.992], [-3.8, 99.975], [-3.6, 100.01], [-3.4, 100.022], [-3.2, 99.996], [-3, 100.017], [-2.8, 100.008],
           [-2.6, 99.885], [-2.4, 99.553], [-2.2, 98.952], [-2, 98.187], [-1.8, 97.331], [-1.6, 96.68], [-1.4, 96.432], [-1.2, 96.292],
           [-1, 96.174], [-0.8, 96.107], [-0.6, 96.02], [-0.4, 96.052], [-0.2, 95.976], [0, 95.952], [0.2, 96.001], [0.4, 96.015],
           [0.6, 96.043], [0.8, 96.129], [1, 96.174], [1.2, 96.343], [1.4, 96.469], [1.6, 96.657], [1.8, 97.316], [2, 98.084],
           [2.2, 98.977], [2.4, 99.618], [2.6, 99.959], [2.8, 99.983], [3, 100.006], [3.2, 100.029], [3.4, 100.016], [3.6, 100.009],
           [3.8, 100.011], [4, 100.02], [4.2, 100.013], [4.4, 100.001], [4.6, 99.999], [4.8, 100.01], [5, 99.986], [5.2, 100.038],
           [5.4, 99.999], [5.6, 99.975], [5.8, 100.015], [6, 99.988], [6.2, 100.026], [6.4, 100.004], [6.6, 100.016], [6.8, 100.038],
           [7, 100.003], [7.2, 100.007], [7.4, 100.048]]
      - label: "Small star hidden"
        style: points
        points:
          [[-7.4, 100.014], [-7.2, 100.013], [-7, 100.008], [-6.8, 100.029], [-6.6, 100.004], [-6.4, 99.985], [-6.2, 100.017], [-6, 100.004],
           [-5.8, 100], [-5.6, 100.004], [-5.4, 99.989], [-5.2, 100.002], [-5, 99.987], [-4.8, 100.006], [-4.6, 99.983], [-4.4, 100.008],
           [-4.2, 99.996], [-4, 99.998], [-3.8, 99.983], [-3.6, 100.002], [-3.4, 99.998], [-3.2, 100], [-3, 99.996], [-2.8, 99.956],
           [-2.6, 99.916], [-2.4, 99.877], [-2.2, 99.825], [-2, 99.796], [-1.8, 99.777], [-1.6, 99.805], [-1.4, 99.79], [-1.2, 99.761],
           [-1, 99.779], [-0.8, 99.762], [-0.6, 99.802], [-0.4, 99.752], [-0.2, 99.788], [0, 99.797], [0.2, 99.786], [0.4, 99.79],
           [0.6, 99.806], [0.8, 99.762], [1, 99.819], [1.2, 99.772], [1.4, 99.771], [1.6, 99.781], [1.8, 99.814], [2, 99.783],
           [2.2, 99.819], [2.4, 99.921], [2.6, 99.888], [2.8, 99.975], [3, 99.97], [3.2, 100.006], [3.4, 99.972], [3.6, 100.005],
           [3.8, 100.015], [4, 99.989], [4.2, 99.997], [4.4, 99.983], [4.6, 100.009], [4.8, 99.991], [5, 99.982], [5.2, 99.977],
           [5.4, 100.004], [5.6, 99.978], [5.8, 100.025], [6, 99.994], [6.2, 99.995], [6.4, 99.983], [6.6, 99.99], [6.8, 100.032],
           [7, 100.002], [7.2, 100.011], [7.4, 100.029]]
      - label: "Model"
        style: line
        points:
          [[-7.4, 100], [-2.8, 100], [-2.6, 99.917], [-2.4, 99.549], [-2.2, 98.983], [-2, 98.254], [-1.8, 97.323], [-1.6, 96.707],
           [-1.4, 96.438], [-1.2, 96.287], [-1, 96.201], [-0.8, 96.104], [-0.6, 96.037], [-0.4, 95.996], [-0.2, 95.972], [0, 95.964],
           [0.2, 95.973], [0.4, 96.001], [0.6, 96.041], [0.8, 96.105], [1, 96.183], [1.2, 96.308], [1.4, 96.476], [1.6, 96.7],
           [1.8, 97.292], [2, 98.016], [2.2, 98.95], [2.4, 99.599], [2.6, 99.97], [2.8, 100], [7.4, 100]]
---

## Plain-language summary
In 2020 volunteers spotted one small dip in an orange star 224 light-years away and it was listed as a possible planet. The dip seems to be a tiny red star, about a ninth of the Sun's mass, slipping behind the orange one.

## Introduction
Stars near the lightest mass that can burn hydrogen are rarely weighed and measured directly, and most that have been circle close to their partner, which may change their size. This pair is well separated, so the small star should be undisturbed.

## Methods
We forecast eclipse times for 12,630 stars with light companions on nearly edge-on Gaia DR4 orbits and looked for dips in TESS light; Kepler-16 and TOI-694 came back without being asked for. For CD-50 2887 one model of two limb-darkened stars was fitted to nine TESS eclipses and 30 Gaia speeds. As controls, one eclipse was left out and forecast, 500 random windows were measured (2 showed a dip over 0.15%), and the centre of the lost light was measured in three sectors.

## Results
Four eclipses of 4% and five of 0.2% all fall on one 51.754-day orbit, and the lost light is centred on the bright star, not on its red companion 8 arcseconds away. The small star's size is 1.00 ± 0.04 times the Baraffe et al. (2015) prediction for its mass at 5 billion years. CTOI 267608606.01 (BTJD 1546.813 ± 0.020) matches a forecast secondary eclipse at 1546.808.

## Discussion
The mass and size rest on Gaia's mass for the big star; the surface gravity does not. The models used have solar metals, while catalogues give this star [Fe/H] between -0.3 and -0.7. The sector 35 eclipse fell in flagged data and was left out. A few sharp spectra, and a look for the small star's own lines in the infrared, would weigh both stars without any assumption.
