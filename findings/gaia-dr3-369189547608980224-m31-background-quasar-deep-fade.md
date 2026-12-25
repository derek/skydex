---
id: gaia-dr3-369189547608980224-m31-background-quasar-deep-fade
name: "Quasar Gaia DR3 369189547608980224 behind M31"
short_description: "A known quasar behind Andromeda that lost about 80% of its visible light from 2020 to 2023 and is still faint"
claim: "Candidate extreme fade of a known quasar: Gaia DR3 369189547608980224 (z = 1.2962, Nedialkov et al. 2026) fell from its 2018 to 2020 level to 16.6 +/- 1.3% in g, 23.7 +/- 1.0% in r and 14.8 +/- 2.6% in i (1.6 to 2.1 mag) between mid 2023 and January 2025 in ZTF photos, and was still at 34 +/- 5% in r in May 2026. Its infrared light fell by about a quarter, later. Las Cumbres photos also show it at 18 to 50% from 2022 to 2025. The redshift is not ours. We found no earlier report of the fade."
claim_type: "new behaviour of a catalogued source (candidate)"
status: candidate
kind: agn-variability-candidate
uat:
  - "Quasars"
  - "Active galactic nuclei"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-23"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/gaia-dr3-369189547608980224-m31-background-quasar-deep-fade/bright.webp"
      label: "ZTF g stack, 2018 to mid 2020 (dark = light)"
    - src: "findings/assets/gaia-dr3-369189547608980224-m31-background-quasar-deep-fade/faint.webp"
      label: "ZTF g stack, Jul 2024 to Jan 2025, same scale"
    - src: "findings/assets/gaia-dr3-369189547608980224-m31-background-quasar-deep-fade/faint_lco.webp"
      label: "Las Cumbres g stack, Jul 2024 to Jan 2025, same scale"
  fov_arcsec: 60
  survey: auto
  blink_surveys: ["dss2", "ps1"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 11.24000
  dec_deg: 40.98718
  epoch_mjd: null
identifiers:
  - "Gaia DR3 369189547608980224"
  - "PS1 157180112399995199"
  - "SDSS J004457.59+405913.7"
  - "WISEA J004457.62+405914.0"
  - "4XMM J004457.5+405914"
  - "ZTF21abrmuxe"
  - "TIC 600412497"
summary_rows:
  - label: green light left
    value: "16.6 +/- 1.3%"
    dim: "ZTF g, Jul 2023 to Jan 2025, against Jun 2018 to Jun 2020"
  - label: red light left
    value: "23.7 +/- 1.0%"
    dim: "ZTF r, same dates"
  - label: near-infrared left
    value: "14.8 +/- 2.6%"
    dim: "ZTF i, same dates"
  - label: redshift
    value: "z = 1.2962"
    dim: "Nedialkov+ 2026, spectrum of 11 Dec 2021, during the fade"
  - label: second telescope
    value: "g 19 +/- 3%, r 18 +/- 4%"
    dim: "Las Cumbres, Jul 2024 to Jan 2025"
  - label: infrared change
    value: "-28 +/- 8% (W1), -23 +/- 6% (W2)"
    dim: "NEOWISE, Jul 2022 to Jul 2024, against 2014 to 2020"
  - label: latest
    value: "r 34 +/- 5%"
    dim: "ZTF, 24 photos, May 2026"
  - label: still needed
    value: "a new spectrum"
    dim: "to see whether the broad lines faded too"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Brightness (% of June 2018 to June 2020)"
    invert_y: false
    series:
      - label: "Gaia G"
        color: "#0072B2"
        style: points
        points: [[2015.070,101.0,2.4],[2015.141,93.8,3.1],[2015.479,89.8,2.0],[2015.563,86.5,3.0],[2015.630,81.4,2.4],[2015.898,77.1,1.3],[2015.917,76.4,1.3],[2016.026,73.7,2.8],[2016.110,74.1,2.5],[2016.169,72.2,2.3],[2016.603,62.0,2.7],[2016.920,60.4,2.5],[2016.957,54.5,3.1],[2017.154,66.4,1.7],[2017.195,63.7,1.7],[2017.393,71.8,1.8],[2017.643,77.3,2.6],[2017.684,78.0,1.9],[2017.994,99.3,3.1],[2018.419,110.8,2.3],[2018.480,105.5,2.2],[2018.571,98.6,2.6],[2018.684,97.0,1.8],[2018.707,98.7,3.2],[2018.971,89.7,2.0],[2019.032,91.5,2.6],[2019.113,92.3,1.9],[2019.448,97.8,2.4],[2019.523,99.9,2.9],[2019.621,101.6,3.5],[2019.954,110.4,3.9],[2020.024,106.3,2.6]]
      - label: "ZTF g"
        color: "#1B6E53"
        style: points
        points: [[2018.496,116.9,5.1],[2018.675,94.3,3.5],[2018.852,90.8,4.9],[2019.04,84.2,10.7],[2019.446,99.7,7.8],[2019.694,100.9,3.6],[2019.841,108.8,8.4],[2020.049,112.2,7.0],[2020.621,81.0,4.2],[2020.812,80.4,5.1],[2020.985,81.7,5.7],[2021.102,97.8,13.6],[2021.609,42.2,5.0],[2021.691,46.1,11.7],[2021.843,39.9,4.0],[2022.602,30.6,4.6],[2022.73,28.1,7.3],[2022.941,33.5,6.1],[2023.575,10.1,3.1],[2023.737,16.0,2.5],[2023.877,18.4,4.7],[2024.583,19.5,3.9],[2024.712,16.9,3.1],[2024.881,17.3,3.9],[2025.013,20.4,6.9],[2025.699,18.8,2.9],[2025.868,24.1,4.1],[2025.986,33.1,8.3]]
      - label: "ZTF r"
        color: "#D55E00"
        style: points
        points: [[2018.492,108.7,3.8],[2018.668,94.9,2.6],[2018.844,92.3,5.4],[2019.012,101.2,8.1],[2019.454,100.3,5.9],[2019.616,96.0,4.5],[2019.776,111.8,5.3],[2019.905,108.9,7.7],[2020.08,101.9,5.8],[2020.426,109.1,5.7],[2020.618,96.1,3.7],[2020.725,86.4,4.0],[2020.874,83.3,6.9],[2021.027,82.5,6.2],[2021.179,87.1,8.4],[2021.455,62.3,9.2],[2021.651,59.1,5.4],[2021.821,45.8,5.3],[2021.918,41.7,8.5],[2022.414,44.3,9.2],[2022.632,39.1,3.2],[2022.782,36.5,4.9],[2022.95,35.1,7.5],[2023.095,31.8,12.3],[2023.461,28.8,3.1],[2023.627,24.0,2.3],[2023.776,24.4,2.1],[2023.961,25.2,5.1],[2024.599,20.8,2.7],[2024.746,24.5,2.1],[2024.935,25.8,3.7],[2025.031,20.7,7.4],[2025.482,29.1,6.6],[2025.687,24.1,2.0],[2025.868,29.5,2.6],[2026.0,35.9,4.8],[2026.37,34.0,5.3]]
      - label: "ZTF i"
        color: "#6A3D9A"
        style: points
        points: [[2018.593,116.5,13.4],[2018.695,94.3,8.5],[2018.846,80.7,11.3],[2019.633,99.4,5.2],[2019.765,90.8,10.5],[2021.029,75.2,10.1],[2021.555,53.7,10.3],[2021.693,48.7,7.4],[2022.527,26.5,7.2],[2022.786,30.1,6.4],[2023.568,16.7,4.7],[2023.751,12.6,5.6],[2023.861,21.5,8.9],[2024.626,11.5,7.4],[2024.765,15.1,9.3],[2024.932,12.9,11.2]]
      - label: "Las Cumbres g (stacks)"
        color: "#66A61E"
        style: points
        points: [[2023.81,31.7,4.9],[2024.77,18.7,3.2],[2025.81,29.2,2.5]]
      - label: "Las Cumbres r (stacks)"
        color: "#E69F00"
        style: points
        points: [[2022.80,49.8,4.1],[2023.81,34.5,3.6],[2024.77,17.5,3.7],[2025.79,34.4,3.0]]
reproduce:
  command: "python3 findings/code/gaia-dr3-369189547608980224-m31-background-quasar-deep-fade/analyze.py"
  files:
    - path: findings/code/gaia-dr3-369189547608980224-m31-background-quasar-deep-fade/analyze.py
      label: "Averages, quasar comparison and dust test from the tables"
    - path: findings/code/gaia-dr3-369189547608980224-m31-background-quasar-deep-fade/photometry.py
      label: "Fixed-place ZTF brightness and the Las Cumbres stacking steps"
    - path: findings/code/gaia-dr3-369189547608980224-m31-background-quasar-deep-fade/search.py
      label: "Functions of the vanished-star search"
    - path: findings/code/gaia-dr3-369189547608980224-m31-background-quasar-deep-fade/ztf_measurements.csv
      label: "The 457 ZTF measurements to January 2026"
    - path: findings/code/gaia-dr3-369189547608980224-m31-background-quasar-deep-fade/las_cumbres_by_period.csv
      label: "Las Cumbres stacks by period"
    - path: findings/code/gaia-dr3-369189547608980224-m31-background-quasar-deep-fade/quasar_comparison.csv
      label: "Other quasars from the same published list"
    - path: findings/code/gaia-dr3-369189547608980224-m31-background-quasar-deep-fade/gaia_dr4_brightness.csv
      label: "Gaia DR4 visits, 2015 to 2020, with the 2016 dip"
    - path: findings/code/gaia-dr3-369189547608980224-m31-background-quasar-deep-fade/infrared_change.py
      label: "NEOWISE before-and-after test"
    - path: findings/code/gaia-dr3-369189547608980224-m31-background-quasar-deep-fade/infrared_change_by_period.csv
      label: "Infrared change by period, with neighbours and empty places"
    - path: findings/code/gaia-dr3-369189547608980224-m31-background-quasar-deep-fade/checks_and_limits.csv
      label: "Every check, its result and what stays open"
  repo: null
  data_inputs: "ZTF images and light curves (IRSA); Las Cumbres Observatory public archive, 0.35 m r and g photos, 2022 to 2025; Pan-STARRS DR2 (MAST); Gaia DR4 epoch photometry; NEOWISE single exposures (IRSA copy on AWS); LAMOST DR5 obs 279504058; Nedialkov et al. 2026, J/A+A/708/A20 (VizieR)"
credit:
  observed_by: "ZTF, Las Cumbres Observatory, Pan-STARRS, ESA Gaia, NEOWISE, LAMOST"
  measured_by: "Derek Gathright with Claude (ZTF and Las Cumbres image measurements); redshift by Nedialkov et al. 2026"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter vanished-star hunt"
data:
  survey: "ZTF, Las Cumbres Observatory, Pan-STARRS"
  release: "ZTF public photos to May 2026; Las Cumbres public archive to December 2025; Pan-STARRS DR2; Gaia DR4; NEOWISE to July 2024; LAMOST DR5"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-25"
  sources:
    - "Skydex: every finding, by Gaia, Pan-STARRS, ZTF, TIC and J004457 name"
    - "VizieR: 276 of 277 tables covering the spot answered, each queried alone; B/assocdata/obscore failed"
    - "NED (position): listed only as an infrared source, no redshift"
    - "arXiv, Zenodo and OpenAlex by catalogue name: only the paper that gives the redshift"
    - "Fink: ZTF21abrmuxe, 3 alerts, last on 19 Jan 2026, class Unknown"
    - "SIMBAD (South African mirror): only X-ray entries at this spot, latest paper 2012, none on the fade"
    - "Could not be checked: live TNS"
  result: "A known quasar: Nedialkov et al. 2026 (arXiv 2602.20318, No. 83) give z = 1.2962 from C III] and Mg II, and Gaia DR3 lists it as a variable active galaxy. No report of the fade was found in the sources that answered."
reported_to: "Star Hunter; no astronomical authority yet"
---

## Plain-language summary
A quasar is a giant black hole shining as it swallows gas. This one, far behind the Andromeda galaxy, lost about four fifths of its visible light in roughly three years and is still faint in 2026. Quasars flicker all the time, but few fade this much.

## Introduction
Deep fades show how fast the gas feeding a black hole can change, or how clouds can hide it. In one large sample, about 0.3% of quasars dimmed by more than 2 magnitudes in g over about 16 years (arXiv 2108.05381).

## Methods
We compared 62,368 Pan-STARRS stars around M31 with recent green ZTF photos and followed up the deepest losses. We fitted this source at its fixed position on 457 ZTF photos, together with its neighbours, and later on 34 newer ones with 13 control stars. We stacked 165 Las Cumbres photos by season and measured them the same way; 20 neighbours in r and 14 in g typically came out at 0.95 to 1.05 times their catalogue brightness. For the infrared we stacked NEOWISE pictures by half-year, subtracted the 2014 to 2020 average and measured what was left.

## Results
| When | ZTF g, % | ZTF r, % | ZTF i, % |
| --- | --- | --- | --- |
| Jun 2018-Jun 2020 | 100 | 100 | 100 |
| Jul-Dec 2021 | 42 +/- 3 | 56 +/- 4 | 48 +/- 5 |
| 2022 | 30 +/- 3 | 40 +/- 3 | 28 +/- 5 |
| Jul 2023-Jan 2025 | 17 +/- 1 | 24 +/- 1 | 15 +/- 3 |
| Jun 2025-Jan 2026 | 22 +/- 2 | 27 +/- 1 | |
| May 2026 | | 34 +/- 5 | |

**Second telescope.** Las Cumbres gives 50 +/- 4% in r in autumn 2022, then 19 +/- 3% in g and 18 +/- 4% in r from July 2024 to January 2025.

**Infrared.** From July 2022 to July 2024 it was 28 +/- 8% fainter at 3.4 microns and 23 +/- 6% at 4.6 microns.

**An earlier dip.** Gaia DR4 shows 55 +/- 3% in December 2016 and full brightness by 2018.

Among 30 quasars from the same published list, this one dimmed most in r: 1.22 mag in survey light curves, against 0.40 for the next.

## Discussion
**Dust or less fuel?** Ordinary dust over the whole source would take only about 11% and 6% of the infrared light, so the infrared drop favours a black hole being fed less. This is not proof: patchy or grey dust over the bright centre could also fit.

**What is weak.** The depth depends on how the crowded background is handled: a second measurement, made without knowing ours, found the fade too, at 17, 26 and 17% in g, r and i, but call it 4 to 6 times fainter. Las Cumbres reads higher than ZTF in three of four seasons. The 2026 rise is only a hint.

Spectra from December 2014 (LAMOST, noisy) and December 2021 (published, partway down) both show broad lines. A new one would decide: weaker broad lines would point to less fuel.
