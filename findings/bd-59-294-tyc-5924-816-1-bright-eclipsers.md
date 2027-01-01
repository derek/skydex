---
id: bd-59-294-tyc-5924-816-1-bright-eclipsers
name: BD+59 294
batch_count: 2
short_description: "Two bright double stars that hide each other every 35 and 40 days, weighed and measured with Gaia and TESS"
claim: "BD+59 294 (TIC 390341749, G = 10.1) and TYC 5924-816-1 (TIC 420963339, G = 11.0) are candidate double-lined eclipsing binaries on stretched orbits of 34.6213 d (e = 0.61) and 40.4475 d (e = 0.34). Gaia DR4 speeds and TESS eclipses give 1.50 + 1.48 (each ± 0.07) and 1.28 + 1.21 (each ± 0.08) solar masses, with radii that add up to 3.13 ± 0.06 and 3.87 ± 0.10 solar radii. Gaia DR4's eclipse table gives BD+59 294 a period of 9.70 d, which fits neither its own speed orbit nor TESS."
claim_type: archival candidate
kind: eclipsing-binary
uat:
- Eclipsing binary stars
- Spectroscopic binary stars
- Stellar masses
- Stellar radii
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutout: findings/assets/bd-59-294-tyc-5924-816-1-bright-eclipsers/cutout.webp
  cutout_label: "DSS2 colour (N up, E left)"
  fov_arcsec: 266
  survey: dss2
  figure: findings/assets/bd-59-294-tyc-5924-816-1-bright-eclipsers/figure.webp
  figure_caption: "BD+59 294: both eclipses in TESS sectors 18, 58 and 85 with one fitted model. Diamonds are Gaia DR4 visits, which were not used in the fit."
coords:
  ra_deg: 24.56418
  dec_deg: 60.15003
  epoch_mjd: 57936.375
identifiers:
- BD+59 294
- TIC 390341749
- Gaia DR4 509600863276267392
- Gaia DR3 509600863276267392
- TYC 5924-816-1
- TIC 420963339
- Gaia DR4 2968137072322637184
- Gaia DR3 2968137072322637184
summary_rows:
- label: BD+59 294
  value: "1.50 + 1.48 M☉ (± 0.07), P = 34.6213 d, e = 0.61"
  dim: "eclipses 50% and 44% deep; radii about 1.6 R☉ each; 314 pc"
- label: TYC 5924-816-1
  value: "1.28 + 1.21 M☉ (± 0.08), P = 40.4475 d, e = 0.34"
  dim: "eclipses 13% and 30% deep; radii add to 3.87 ± 0.10 R☉; 533 pc"
- label: Blind forecast
  value: "2 minutes early (BD+59 294, TESS 2024)"
  dim: "model fitted to the 2019 and 2022 dips only"
- label: Gaia visits inside eclipses
  value: "11 of 11 within 0.01 of the TESS model"
  dim: "4 for BD+59 294 and 7 for TYC 5924-816-1; none was used in the fit"
- label: Next eclipses
  value: "BD+59 294: 21 January 2027 00:24 UTC (50%)"
  dim: "TYC 5924-816-1: 11 January 2027 21:59 UTC (30%)"
reproduce:
  command: python3 findings/code/bd-59-294-tyc-5924-816-1-bright-eclipsers/replay.py
  files:
  - path: findings/code/bd-59-294-tyc-5924-816-1-bright-eclipsers/chart.csv
    label: The numbers in the chart
  - path: findings/code/bd-59-294-tyc-5924-816-1-bright-eclipsers/replay.py
    label: "Refits both pairs and tests them on Gaia and ASAS (numpy, scipy, pandas, astropy; seconds, no network)"
  - path: findings/code/bd-59-294-tyc-5924-816-1-bright-eclipsers/results.json
    label: "Output of replay.py"
  - path: findings/code/bd-59-294-tyc-5924-816-1-bright-eclipsers/two_bright_pairs.csv
    label: "Adopted numbers for both pairs"
  - path: findings/code/bd-59-294-tyc-5924-816-1-bright-eclipsers/bd59294_tess_eclipses.csv
    label: "TESS brightness around four dips of BD+59 294"
  - path: findings/code/bd-59-294-tyc-5924-816-1-bright-eclipsers/bd59294_gaia_visits.csv
    label: "Gaia DR4 visits of BD+59 294"
  - path: findings/code/bd-59-294-tyc-5924-816-1-bright-eclipsers/tyc5924_tess_eclipses.csv
    label: "TESS brightness around three dips of TYC 5924-816-1"
  - path: findings/code/bd-59-294-tyc-5924-816-1-bright-eclipsers/tyc5924_gaia_visits.csv
    label: "Gaia DR4 visits of TYC 5924-816-1"
  - path: findings/code/bd-59-294-tyc-5924-816-1-bright-eclipsers/tyc5924_asas.csv
    label: "ASAS-3 brightness of TYC 5924-816-1, 2000 to 2009"
  - path: findings/code/bd-59-294-tyc-5924-816-1-bright-eclipsers/eclipse_forecast_2027_new_pairs.csv
    label: "Dips from January to May 2027"
  - path: findings/code/bd-59-294-tyc-5924-816-1-bright-eclipsers/search.py
    label: "The search at the times forecast by Gaia orbits"
  - path: findings/code/bd-59-294-tyc-5924-816-1-bright-eclipsers/phot.py
    label: "Photometry from TESS pictures"
  - path: findings/code/bd-59-294-tyc-5924-816-1-bright-eclipsers/ebfit.py
    label: "Model of two limb-darkened stars on a Kepler orbit"
  - path: findings/code/bd-59-294-tyc-5924-816-1-bright-eclipsers/README.md
    label: "Where each table comes from"
  repo: null
  data_inputs: "Gaia DR4 nss_two_body_orbit, vari_eclipsing_binary and epoch photometry; TESS full-frame images, sectors 18, 58, 85 (BD+59 294) and 5, 32, 98, 107 to 110 (TYC 5924-816-1); ASAS-3"
credit:
  observed_by: "ESA Gaia, NASA TESS, ASAS"
  measured_by: "Derek Gathright (@derek), with Claude (Anthropic)"
  found_by: "Spectroscopic orbits: Gaia Collaboration, DR4. Eclipses on those orbits: Derek Gathright (@derek), with Claude (Anthropic)"
data:
  survey: "Gaia, TESS and ASAS"
  release: "Gaia DR4; TESS sectors 5 to 110; ASAS-3"
  usage_rules: "Public archive data"
known_check:
  date: "2027-01-01"
  sources:
  - "VSX (live), SIMBAD (IDIA mirror) with every listed paper"
  - "Kostov et al. 2025 (J/ApJS/279/50), Prsa et al. 2022 and the live TESS eclipsing binary catalogue, IJspeert et al. 2021 and 2024, ASAS-SN (II/366), ATLAS, GCVS"
  - "Gaia DR4 vari_eclipsing_binary"
  - "OpenAlex by Gaia number, web search, Zenodo 25311292, 24867256, 24923266 and 24886983"
  - "Skydex (4,194 findings, by identifier)"
  result: "No report of either orbit's eclipses. Gaia DR4's eclipse table lists BD+59 294 with a period of 9.70 d; TYC 5924-816-1 is not in it. BD+59 294 is also among the 900,000 unvetted targets of Kostov et al. 2025 (table 2), with no period. Not checked: the Villanova database of Gaia eclipsing binaries (arXiv 2612.47379; closed during review) and NASA ADS."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/bd-59-294-tyc-5924-816-1-bright-eclipsers/chart.csv", "x": "hours", "y": ["first", "second"]}
    mode: "scatter"
    x_label: "Hours from the middle of the eclipse"
    y_label: "First eclipse (TESS)"
    series:
      - label: "First eclipse (TESS)"
        style: points
        points:
          [[-8.89, 1.0002], [-8.77, 0.9993], [-8.73, 0.9999], [-8.56, 1], [-8.39, 0.9998], [-8.23, 0.9993], [-8.06, 0.9997], [-7.89, 1.0002],
           [-7.77, 0.9999], [-7.73, 1.0001], [-7.56, 1.0002], [-7.39, 1.0001], [-7.27, 0.9998], [-7.23, 1.0003], [-7.06, 1], [-6.89, 1],
           [-6.77, 1.0001], [-6.73, 1.0005], [-6.56, 1.0008], [-6.39, 0.9994], [-6.27, 1.0001], [-6.23, 0.9997], [-6.06, 0.9996], [-6.03, 0.9992],
           [-5.89, 0.9995], [-5.89, 1.0001], [-5.77, 1], [-5.73, 1.0004], [-5.72, 0.9997], [-5.56, 0.9996], [-5.56, 1.0006], [-5.39, 1.0005],
           [-5.39, 0.9997], [-5.27, 1.0006], [-5.23, 0.9997], [-5.22, 1], [-5.06, 0.9998], [-5.06, 1.0007], [-4.89, 1.0003], [-4.89, 1.0001],
           [-4.77, 1.0002], [-4.73, 0.9992], [-4.72, 0.9997], [-4.56, 0.9999], [-4.56, 0.9999], [-4.39, 1.0013], [-4.39, 1], [-4.27, 1],
           [-4.23, 1.0001], [-4.22, 1.0003], [-4.06, 1.0007], [-4.06, 1], [-3.9, 0.9998], [-3.89, 1.0007], [-3.77, 1.0001], [-3.73, 0.9994],
           [-3.73, 0.9999], [-3.56, 0.9999], [-3.56, 0.9997], [-3.4, 1.0005], [-3.39, 0.9999], [-3.27, 0.998], [-3.23, 0.9992], [-3.23, 0.9988],
           [-3.06, 0.9933], [-3.06, 0.9931], [-2.9, 0.9814], [-2.89, 0.9814], [-2.77, 0.9659], [-2.73, 0.9662], [-2.73, 0.9649], [-2.56, 0.9477],
           [-2.56, 0.945], [-2.4, 0.9256], [-2.39, 0.9234], [-2.27, 0.9006], [-2.23, 0.9008], [-2.23, 0.8989], [-2.06, 0.8758], [-2.06, 0.8719],
           [-1.9, 0.8466], [-1.89, 0.8436], [-1.77, 0.8162], [-1.73, 0.817], [-1.73, 0.8152], [-1.56, 0.7858], [-1.56, 0.7833], [-1.4, 0.7541],
           [-1.39, 0.7506], [-1.27, 0.7195], [-1.23, 0.7206], [-1.23, 0.7175], [-1.06, 0.6866], [-1.06, 0.6842], [-0.9, 0.6527], [-0.89, 0.6488],
           [-0.77, 0.6171], [-0.73, 0.6186], [-0.72, 0.6158], [-0.56, 0.5849], [-0.56, 0.5822], [-0.4, 0.5519], [-0.39, 0.5495], [-0.27, 0.5225],
           [-0.23, 0.5224], [-0.23, 0.52], [-0.06, 0.5019], [-0.06, 0.5025], [0.1, 0.5033], [0.11, 0.5062], [0.23, 0.5231], [0.27, 0.5254],
           [0.28, 0.5295], [0.44, 0.5562], [0.44, 0.5609], [0.6, 0.5898], [0.61, 0.594], [0.73, 0.6185], [0.77, 0.6235], [0.78, 0.6294],
           [0.94, 0.6581], [0.94, 0.6628], [1.1, 0.6922], [1.11, 0.6969], [1.23, 0.721], [1.27, 0.7258], [1.27, 0.7298], [1.44, 0.7586],
           [1.44, 0.7631], [1.6, 0.7907], [1.61, 0.7943], [1.73, 0.8178], [1.77, 0.8213], [1.77, 0.8249], [1.94, 0.8513], [1.94, 0.8548],
           [2.1, 0.8786], [2.11, 0.8821], [2.23, 0.9017], [2.27, 0.9044], [2.27, 0.9074], [2.44, 0.9286], [2.44, 0.9319], [2.6, 0.9501],
           [2.61, 0.9514], [2.73, 0.9667], [2.77, 0.9689], [2.77, 0.9712], [2.94, 0.9841], [2.94, 0.9853], [3.1, 0.9952], [3.11, 0.9959],
           [3.23, 0.9982], [3.27, 0.9998], [3.27, 0.9989], [3.44, 0.9997], [3.44, 1.0002], [3.6, 0.9997], [3.61, 1], [3.73, 1.0003],
           [3.77, 0.9995], [3.77, 0.9996], [3.94, 0.9998], [3.94, 0.9999], [4.11, 1.0004], [4.11, 1.0001], [4.23, 1.0003], [4.27, 1.0001],
           [4.28, 0.9992], [4.44, 1.0002], [4.44, 1.0002], [4.61, 0.9999], [4.61, 1], [4.73, 1.0002], [4.77, 0.9998], [4.78, 0.999],
           [4.94, 0.9995], [4.94, 1.0005], [5.11, 0.9999], [5.23, 1], [5.28, 1.0002], [5.44, 0.9996], [5.61, 1], [5.73, 0.9999],
           [5.78, 1.0001], [5.94, 1.0004], [6.11, 1.0001], [6.23, 1], [6.28, 1.001], [6.44, 1], [6.61, 0.9992], [6.73, 0.9996],
           [6.78, 1.0002], [6.94, 1.0008], [7.11, 1.0001], [7.23, 1.0002], [7.28, 1.0008], [7.44, 1], [7.61, 1.0004], [7.73, 1],
           [7.78, 1.0007], [7.94, 0.9997], [8.11, 0.9992], [8.23, 0.9999], [8.28, 0.9997], [8.44, 0.9994], [8.61, 0.9999], [8.73, 0.9998],
           [8.78, 0.9998], [8.94, 0.9998]]
      - label: "Second eclipse (TESS)"
        style: points
        points:
          [[-14.75, 1.0004], [-14.25, 0.9997], [-13.75, 0.9999], [-13.25, 1.0001], [-12.75, 1], [-12.25, 0.9993], [-11.75, 0.999], [-11.25, 0.9981],
           [-10.75, 0.9915], [-10.25, 0.9826], [-9.75, 0.9694], [-9.25, 0.9552], [-8.75, 0.9378], [-8.25, 0.9195], [-7.75, 0.8991], [-7.25, 0.8782],
           [-6.75, 0.855], [-6.25, 0.8316], [-5.75, 0.8071], [-5.25, 0.7826], [-4.75, 0.7568], [-4.25, 0.7309], [-3.75, 0.7049], [-3.25, 0.6789],
           [-2.75, 0.6538], [-2.25, 0.6296], [-1.75, 0.6062], [-1.25, 0.5861], [-0.75, 0.5695], [-0.25, 0.5601], [0.25, 0.5605], [0.75, 0.57],
           [1.25, 0.5864], [1.75, 0.6064], [2.25, 0.6297], [2.75, 0.6543], [3.25, 0.6792], [3.75, 0.7049], [4.25, 0.7311], [4.75, 0.7572],
           [5.25, 0.7826], [5.75, 0.8076], [6.25, 0.8325], [6.75, 0.855], [7.25, 0.8779], [7.75, 0.9002], [8.25, 0.9198], [8.75, 0.9383],
           [9.25, 0.955], [9.75, 0.9699], [10.25, 0.9832], [10.75, 0.9923], [11.25, 0.9987], [11.75, 1.0002], [12.25, 0.9999], [12.75, 1.0009],
           [13.25, 1.0002], [13.75, 1.0004], [14.25, 1.0002], [14.75, 1.0004]]
---

## Plain-language summary
When two stars circle each other edge-on to us, each one hides the other once per orbit. How long the light drops gives their sizes, and how fast they swing gives their weights. We found this happening in two bright double stars. One of them, BD+59 294, loses half its light for a few hours every 35 days, which a small telescope can see.

## Introduction
Eclipsing pairs with speeds for both stars are the best way to weigh and measure stars. Bright ones on wide orbits are valuable because the stars have hardly changed each other, and they are easy to miss because they eclipse so rarely.

## Methods
We took 7,940 Gaia DR4 orbits with speeds for both stars, worked out when each pair should line up, and looked at those times in the TESS light of 5,635 of them. We fitted one model of two limb-darkened stars to the TESS eclipses of each pair. Mass errors use Gaia's speed errors made 2.3 times larger.

## Results
| Test | BD+59 294 | TYC 5924-816-1 |
|---|---|---|
| TESS eclipses seen | 4 in three sectors | 11 in seven sectors |
| Later eclipses against the forecast | 2 minutes early (2024) | up to 6 minutes early (2025-26) |
| Gaia visits in eclipse that match | 4 of 4 | 7 of 7 |
| Gaia visits outside eclipse, over 3% low | 0 of 163 | 1 of 180 |
| ASAS match on time, best at other shifts | no data | 13.5, 5.7 |

## Discussion
- **Blends:** Gaia separates each star from its neighbours and sees the same depths. TYC 5924-816-1 has a magnitude 11.7 star 16 arcsec away, which makes its dips look shallower in raw TESS pictures.
- **Limits:** the masses rest on Gaia's speeds. For BD+59 294, the eclipses give e = 0.61 and Gaia's speeds 0.635 ± 0.008. The split of the radii of TYC 5924-816-1 is uncertain (about 2.2 and 1.6 solar radii).
- **Decisive check:** a few sharp spectra around the orbits would bring the masses to about 1%.
