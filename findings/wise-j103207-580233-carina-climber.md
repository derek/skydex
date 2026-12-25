---
id: wise-j103207-580233-carina-climber
name: "WISE J103207.80-580233.7 (SPICY 7148)"
short_description: "A likely young star in Carina that became more than 17 times brighter in infrared light and stayed bright"
claim: "Eruptive young star candidate: WISE J103207.80-580233.7 (young stellar object candidate SPICY 7148, in the group G285.3+0.0) was nearly level in NEOWISE from 2014 to mid 2021, then climbed. From early 2014 to mid 2024 it rose 3.1 mag at 3.4 um (11.65 to 8.53) and 2.7 mag at 4.6 um (9.88 to 7.18). SPHEREx finds it level at 7.22 to 7.25 at 4.6 um from June 2025 to July 2026, and at 10.06 near 2.15 um, where VISTA measured Ks 13.69 to 14.09 in 2018 and 2019. The rises at 2.15, 3.4 and 4.6 um (about 4.0, 3.1 and 2.7 mag) are too similar for clearing dust alone. Its spectrum shows water ice and CO2 ice absorption. We found no earlier report of the brightening. A near-infrared spectrum is needed to say whether it is an accretion outburst."
claim_type: "new behaviour of a catalogued source (candidate)"
status: candidate
kind: eruptive-young-star-candidate
uat:
  - "Young stellar objects"
  - "Eruptive variable stars"
  - "Protostars"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/wise-j103207-580233-carina-climber/wise-2010.webp"
      label: "WISE 3.4 um, 2010"
    - src: "findings/assets/wise-j103207-580233-carina-climber/wise-2014.webp"
      label: "NEOWISE 3.4 um, 2014"
    - src: "findings/assets/wise-j103207-580233-carina-climber/wise-2024.webp"
      label: "NEOWISE 3.4 um, 2024"
  fov_arcsec: 182
  survey: auto
  blink_surveys: ["dss2", "unwise"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 158.032534
  dec_deg: -58.042673
  epoch_mjd: null
identifiers:
  - "WISE J103207.80-580233.7"
  - "SPICY 7148"
summary_rows:
  - label: rise at 3.4 um
    value: "11.65 to 8.53, early 2014 to mid 2024"
    dim: "3.1 mag, more than 17 times"
  - label: rise at 2.15 um
    value: "Ks 13.69 to 14.09 (2018-19), then 10.06 (2025-26)"
    dim: "VISTA, then SPHEREx: 3.6 to 4.0 mag, about 28 to 39 times"
  - label: now
    value: "7.22, 7.25, 7.23 at 4.6 um"
    dim: "SPHEREx, mid 2025, early 2026, mid 2026"
  - label: colour of the rise
    value: "about 4.0, 3.1 and 2.7 mag at 2.15, 3.4 and 4.6 um"
    dim: "clearing dust alone that gives 4.0 at 2.15 um would give only about 2.2 and 1.8"
  - label: control
    value: "8 steady neighbours varied by at most 0.17 and 0.28 mag"
    dim: "same NEOWISE exposures, 3.4 and 4.6 um, 2014 to 2024"
  - label: company
    value: "169 red stars within 0.15 deg, 22 expected"
    dim: "the group's distance is about 2.7 kpc (flagged as uncertain in SPICY); the star has none of its own"
  - label: what it needs
    value: "a near-infrared spectrum"
    dim: "Ks about 10"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Magnitude"
    invert_y: true
    series:
      - label: "4.6 um (WISE, NEOWISE)"
        color: "#C2410C"
        style: points
        points: [[2010.0, 10.14], [2014.03, 9.88], [2014.52, 9.78], [2015.03, 9.88], [2015.5, 9.82], [2016.02, 9.85], [2016.48, 9.81], [2017.02, 9.78], [2017.47, 9.87], [2018.02, 9.79], [2018.46, 9.67], [2019.02, 9.65], [2019.46, 9.79], [2020.02, 9.68], [2020.46, 9.66], [2021.02, 9.61], [2021.46, 9.59], [2022.02, 9.31], [2022.46, 9.18], [2023.02, 8.75], [2023.46, 7.52], [2024.02, 7.13], [2024.46, 7.18]]
      - label: "3.4 um (WISE, NEOWISE)"
        color: "#0B6FA4"
        style: points
        points: [[2010.0, 12.01], [2014.03, 11.65], [2014.52, 11.54], [2015.03, 11.66], [2015.5, 11.53], [2016.02, 11.64], [2016.48, 11.61], [2017.02, 11.46], [2017.47, 11.56], [2018.02, 11.48], [2018.46, 11.27], [2019.02, 11.31], [2019.46, 11.5], [2020.02, 11.32], [2020.46, 11.24], [2021.02, 11.26], [2021.46, 11.21], [2022.02, 10.87], [2022.46, 10.59], [2023.02, 10.09], [2023.46, 8.9], [2024.02, 8.55], [2024.46, 8.53]]
      - label: "2.15 um (VISTA)"
        color: "#7A1F5C"
        style: points
        points: [[2018.22, 13.69], [2019.01, 13.92], [2019.13, 13.75], [2019.23, 14.01], [2019.26, 14.09], [2019.28, 14.05], [2019.32, 14.08], [2019.33, 14.07]]
      - label: "SPHEREx, WISE 4.6 um band"
        color: "#8A5A00"
        style: points
        points: [[2025.48, 7.22], [2026.01, 7.25], [2026.47, 7.23]]
      - label: "SPHEREx, 2.15 um"
        color: "#1B6E53"
        style: points
        points: [[2025.48, 10.09], [2026.01, 10.05], [2026.47, 10.03]]
reproduce:
  command: "python3 findings/code/wise-j103207-580233-carina-climber/verify.py"
  files:
    - path: findings/code/wise-j103207-580233-carina-climber/verify.py
      label: "Recomputes the quoted numbers from the tables"
    - path: findings/code/wise-j103207-580233-carina-climber/analyze.py
      label: "Measures the star and its neighbours again from fresh downloads (NEOWISE, SPHEREx)"
    - path: findings/code/wise-j103207-580233-carina-climber/hunt3.py
      label: "Functions for the pictures, light curves and SPHEREx fits"
    - path: findings/code/wise-j103207-580233-carina-climber/erupt.py
      label: "The search of the patches"
    - path: findings/code/wise-j103207-580233-carina-climber/pick_neowise.csv
      label: "NEOWISE history"
    - path: findings/code/wise-j103207-580233-carina-climber/pick_vista.csv
      label: "VISTA brightness, eight pictures"
    - path: findings/code/wise-j103207-580233-carina-climber/pick_spherex.csv
      label: "SPHEREx measurements, 363 images"
    - path: findings/code/wise-j103207-580233-carina-climber/spectrum_binned_with_neighbours.csv
      label: "Spectrum of the star and its neighbours"
    - path: findings/code/wise-j103207-580233-carina-climber/after_the_top_comparison.csv
      label: "Change at 3.4 and 4.6 um after the top: this star, three young-star outbursts and one merger"
    - path: findings/code/wise-j103207-580233-carina-climber/neighbours_neowise.csv
      label: "Eight steady neighbours"
    - path: findings/code/wise-j103207-580233-carina-climber/brightened_142_stars.csv
      label: "All 142 stars that brightened, with verdicts"
    - path: findings/code/wise-j103207-580233-carina-climber/patches.csv
      label: "The 72 patches searched"
  repo: null
  data_inputs: "NEOWISE-R single exposures (IRSA, AWS), AllWISE, VISTA VVVX Ks images (ESO), SPHEREx public images (IRSA), 2MASS, CatWISE2020, SPICY"
credit:
  observed_by: "WISE and NEOWISE, VISTA (VVVX), SPHEREx, Spitzer"
  measured_by: "Survey catalogues; Derek Gathright with Claude (VISTA and SPHEREx photometry)"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter eruptingstar hunt"
data:
  survey: "NEOWISE-R, AllWISE, VVVX, SPHEREx"
  release: "NEOWISE 2014 to 2024; VVVX 2018 to 2019; SPHEREx public images to July 2026"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-25"
  sources:
    - "Skydex: every finding, by name and position"
    - "VizieR: 184 catalogue tables whose sky coverage (CDS MOC server) includes the star, each queried alone (B/assocdata/obscore did not answer)"
    - "VSX; VarWISE; the published list of eruptive young stars (JKAS 58, 209); Gaia alerts; TNS"
    - "Text of arXiv 2504.21237, 2406.18303, 2501.03929, 2610.19018, 2401.14464 and 2609.27039; web search"
    - "SIMBAD, through the copy kept by the CfA name resolver (25 Dec 2026): young star candidate, one reference (the SPICY catalogue)"
    - "Couldn't check: the live SIMBAD site and its mirror (did not answer); the full tables of arXiv 2504.21237 and 2609.27039"
  result: "Catalogued as a young star candidate (SPICY 7148), and at this position in a WISE variability list built on data before the climb (J/MNRAS/503/3975) and in a WISE anomaly list (J/A+A/606/A39). No published report of the brightening was found."
reported_to: "Star Hunter report 165; no astronomical authority yet"
---

## Plain-language summary
A star that is probably still forming sat at nearly the same brightness for years. Between 2021 and 2024 it became more than 17 times brighter in infrared light, and it was still bright in July 2026. Baby stars may gain part of their weight in feeding bursts that look like this.

## Introduction
Some young stars brighten for years when gas from their disc falls onto them faster than usual (FU Orionis and related outbursts). The star is a flat-spectrum young star candidate in a crowded nursery in Carina, beside the glowing cloud IRAS 10303-5746.

## Methods
We compared the 2014 and 2024 NEOWISE exposures in random Milky Way patches: 462,625 stars in 12 patches, then 2,122,135 stars in 60 more from the same random seed. This star came from the second set, where 113 stars brightened and 34 climbed. We then measured it in 363 SPHEREx images and eight VISTA pictures, which were not used to find it. The SPHEREx fits include the neighbours; VISTA was calibrated on 12 stars from 2MASS.

## Results
| When | 2.15 um | 3.4 um | 4.6 um | Source |
| --- | --- | --- | --- | --- |
| 2010 | | 12.01 | 10.14 | AllWISE |
| Early 2014 | | 11.65 | 9.88 | NEOWISE |
| 2018 to 2019 | 13.69 to 14.09 | 11.27 to 11.50 | 9.65 to 9.79 | VISTA, NEOWISE |
| Mid 2021 | | 11.21 | 9.59 | NEOWISE |
| Mid 2024 | | 8.53 | 7.18 | NEOWISE |
| Mid 2025 to mid 2026 | 10.06 | about 8.7 to 9.0 | 7.22 to 7.25 | SPHEREx |

The SPHEREx value at 3.4 um rests on few usable images, because the star is bright enough there to trip the overflow flag. The star's position moved by no more than 0.2 arcsec as it brightened. The nearest Gaia star, 4.4 arcsec away, has K 14.05 and cannot supply the light. The spectrum dips at 3.0 um (water ice) and 4.27 um (CO2 ice); nearby stars do not show the dips.

## Discussion
Clearing dust alone would brighten 2.15 um far more than 4.6 um, so it does not fit by itself, though dust may play a part. A plateau of about three years argues against a red giant. After reaching its top the star changed by only 0.10 mag at 4.6 um in 2.5 years. In the same NEOWISE data the young-star outburst Gaia18dvy, which has a similar slow climb and jump, changed by -0.15 mag in 2.5 years, while the merger V1309 Sco faded by 3.0 mag between 1.5 and 5.5 years after its outburst (after_the_top_comparison.csv). That favours a young-star outburst, but it rests on one merger, so a merger or another kind of slow outburst is not ruled out. The ice may lie in the surrounding cloud and not around the star. A spectrum near 2.2 um, showing either CO absorption or hydrogen and CO emission, would show whether gas is pouring onto the star.
