---
id: wise-j064820-023608-ice-wrapped-climber
name: "WISE J064820.34-023608.4 (IRAS 06458-0233)"
short_description: "A star still wrapped in ice and dust that climbed for over ten years and is now over 50 times brighter in infrared light"
claim: "Eruptive protostar candidate: the embedded source WISE J064820.34-023608.4 (IRAS 06458-0233, source S1 of the cloud G214.5-1.8) brightened by 4.4 mag at 4.6 um between 2010 (WISE, 12.86) and late 2023 (NEOWISE, 8.45), climbing over more than ten years, and stays near 8.4 to 8.5 in SPHEREx from late 2025 to autumn 2026. From 2014 to 2023 it rose 2.95 mag at 3.4 um and 2.66 mag at 4.6 um, too nearly equal for thinning dust. Its SPHEREx spectrum shows deep water ice and weaker CO2 and CO ice absorption. We found no earlier report of the brightening. A near-infrared spectrum is needed to say whether it is an accretion outburst."
claim_type: "new behaviour of a catalogued source (candidate)"
status: candidate
kind: eruptive-young-star-candidate
uat:
  - "Protostars"
  - "Young stellar objects"
  - "Eruptive variable stars"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-23"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/wise-j064820-023608-ice-wrapped-climber/wise-2010.webp"
      label: "WISE 3.4 um, March 2010"
    - src: "findings/assets/wise-j064820-023608-ice-wrapped-climber/wise-2014.webp"
      label: "NEOWISE 3.4 um, spring 2014"
    - src: "findings/assets/wise-j064820-023608-ice-wrapped-climber/wise-2024.webp"
      label: "NEOWISE 3.4 um, March 2024"
  fov_arcsec: 182
  survey: auto
  blink_surveys: ["dss2", "unwise"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 102.084727
  dec_deg: -2.602388
  epoch_mjd: null
identifiers:
  - "WISE J064820.34-023608.4"
  - "IRAS 06458-0233"
  - "HIGALBM214.8957-1.8750"
summary_rows:
  - label: rise at 4.6 um
    value: "12.86 to 8.45, 2010 to late 2023"
    dim: "4.4 mag, about 57 times"
  - label: now
    value: "8.41, 8.46, 8.50"
    dim: "SPHEREx, late 2025, spring 2026, autumn 2026"
  - label: colour of the rise
    value: "2.95 mag at 3.4 um, 2.66 mag at 4.6 um"
    dim: "2014 to 2023; ratio 1.1, thinning dust gives 1.5 or more"
  - label: control
    value: "9 neighbours changed by less than 0.5 mag"
    dim: "same exposures, 2014 to 2023"
  - label: place
    value: "cloud G214.5-1.8, about 2.3 kpc"
    dim: "the cloud's distance (Clarke et al. 2022), not the star's"
  - label: what it needs
    value: "a near-infrared spectrum"
    dim: "about 0.9 mJy at 2.2 um in SPHEREx"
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
        points: [[2010.24, 12.82], [2010.77, 12.94], [2014.25, 11.11], [2014.77, 10.81], [2015.24, 10.95], [2016.22, 10.62], [2016.77, 10.27], [2018.19, 9.59], [2019.19, 9.03], [2019.77, 9.11], [2020.78, 9.10], [2022.19, 8.76], [2022.98, 8.60], [2023.77, 8.45]]
      - label: "3.4 um (WISE, NEOWISE)"
        color: "#0B6FA4"
        style: points
        points: [[2010.25, 16.96], [2014.25, 14.65], [2014.77, 14.37], [2015.24, 14.50], [2016.22, 14.21], [2016.77, 13.69], [2018.19, 12.98], [2019.19, 12.31], [2019.77, 12.39], [2020.78, 12.38], [2022.19, 12.03], [2022.98, 11.87], [2023.77, 11.70]]
      - label: "Spitzer 4.5 um"
        color: "#8A5A00"
        style: points
        points: [[2012.01, 12.43]]
      - label: "Spitzer 3.6 um"
        color: "#4B5FA8"
        style: points
        points: [[2012.01, 14.95]]
      - label: "SPHEREx, WISE 4.6 um band"
        color: "#7A1F5C"
        style: points
        points: [[2025.76, 8.41], [2026.23, 8.46], [2026.76, 8.50]]
      - label: "SPHEREx, WISE 3.4 um band"
        color: "#1B6E53"
        style: points
        points: [[2025.76, 11.42], [2026.23, 11.50], [2026.76, 11.70]]
reproduce:
  command: "python3 findings/code/wise-j064820-023608-ice-wrapped-climber/analyze.py"
  files:
    - path: findings/code/wise-j064820-023608-ice-wrapped-climber/analyze.py
      label: "Measures the star and nine neighbours again from fresh downloads"
    - path: findings/code/wise-j064820-023608-ice-wrapped-climber/hunt3.py
      label: "Functions for the pictures, light curves and SPHEREx fits"
    - path: findings/code/wise-j064820-023608-ice-wrapped-climber/erupt.py
      label: "The search of the 12 patches"
    - path: findings/code/wise-j064820-023608-ice-wrapped-climber/pick_history.csv
      label: "Brightness history"
    - path: findings/code/wise-j064820-023608-ice-wrapped-climber/pick_spectrum.csv
      label: "SPHEREx spectrum, 2.5 to 5 um"
    - path: findings/code/wise-j064820-023608-ice-wrapped-climber/neighbour_controls.csv
      label: "Nine neighbours in NEOWISE and SPHEREx"
    - path: findings/code/wise-j064820-023608-ice-wrapped-climber/brightened_16_stars.csv
      label: "All 16 stars that brightened, with verdicts"
    - path: findings/code/wise-j064820-023608-ice-wrapped-climber/patches.csv
      label: "The 12 patches"
    - path: findings/code/wise-j064820-023608-ice-wrapped-climber/closer_look.py
      label: "Closer look, 25 Dec 2026: comparison with known outbursts and merger remnants"
    - path: findings/code/wise-j064820-023608-ice-wrapped-climber/comparison_histories.csv
      label: "NEOWISE histories of the star, four growth bursts and two merger remnants"
    - path: findings/code/wise-j064820-023608-ice-wrapped-climber/light_before_climb.csv
      label: "The star's brightness before the climb, 3.4 to 70 um"
  repo: null
  data_inputs: "NEOWISE-R single exposures (IRSA, AWS), AllWISE, Spitzer GLIMPSE360, SPHEREx public images (IRSA), CatWISE2020"
credit:
  observed_by: "WISE and NEOWISE, Spitzer, SPHEREx"
  measured_by: "Survey catalogues; Derek Gathright with Claude (SPHEREx fits)"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter eruptingstar hunt"
data:
  survey: "NEOWISE-R, AllWISE, Spitzer GLIMPSE360, SPHEREx"
  release: "NEOWISE 2014 to 2024; SPHEREx public images to October 2026"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-25"
  sources:
    - "Skydex: every finding, by name and position"
    - "VizieR: the 244 catalogue tables whose sky coverage (CDS MOC server) includes the star, each queried alone (243 answered; B/assocdata did not)"
    - "VSX; the published list of eruptive young stars; VarWISE; WISE-VAULT; SPICY (does not cover this longitude)"
    - "SIMBAD (South African mirror, 25 Dec 2026): no object at the WISE position; the nearest is IRAS 06458-0233, a far-infrared source 24 arcsec away, whose two references are the IRAS Point Source Catalog and Clarke et al. 2023. Neither reports a brightening"
    - "Clarke et al. 2022 (arXiv 2211.02422); web search for reports of an outburst"
    - "Couldn't check: the unTimely mid-infrared variable catalogue (arXiv 2511.22071), not online yet"
  result: "Catalogued as an infrared source and as a protostellar clump (98.6 Msun, 62 Lsun) in G214.5-1.8. No published report of the brightening was found."
reported_to: "Star Hunter; no astronomical authority yet"
---

## Plain-language summary
A star that is still forming, hidden inside a cocoon of dust and ice, became over 50 times brighter in infrared light between 2010 and 2023, and it is still bright. Baby stars may gain much of their weight in feeding bursts like this, and few have been caught while still so deeply buried.

## Introduction
Some young stars brighten for years when gas from their disc falls onto them faster than usual (FU Orionis and related outbursts). Most known cases have already shed much of their cocoon. This source has no counterpart in Gaia, 2MASS or UKIDSS, so only infrared surveys could follow it.

## Methods
We compared 226,176 stars in 12 random Milky Way patches between the 2014 and 2024 NEOWISE exposures; 16 passed the brightening rule and this one stood out. We then measured it in 236 SPHEREx images, which were not used to find it, fitting its neighbours at the same time. Nine neighbours served as controls in both data sets.

## Results
| When | 3.4 um | 4.6 um | Source |
| --- | --- | --- | --- |
| 2010 | 16.96 | 12.86 | AllWISE |
| Jan 2012 | 14.95 (3.6 um) | 12.43 (4.5 um) | Spitzer |
| 2014 | 14.65 | 11.11 | NEOWISE |
| 2019 | 12.31 | 9.03 | NEOWISE |
| Late 2023 | 11.70 | 8.45 | NEOWISE |
| Autumn 2026 | 11.70 | 8.50 | SPHEREx |

The neighbours changed by less than 0.5 mag and match their catalogue brightness to 0.25 mag in SPHEREx. The spectrum climbs from about 4 mJy at 2.7 um to 129 mJy at 5 um, with a dip to 0.3 mJy at 3.0 um from water ice, and weaker dips from CO2 ice (4.27 um) and CO ice (4.67 um).

Closer look, 25 Dec 2026. In 2010, before the climb, the source was already very red: 16.96, 12.86, 8.15 and 4.54 mag at 3.4, 4.6, 12 and 22 um in AllWISE, and it lies 5 arcsec from S1, one of only 15 Herschel 70 um sources in the cloud (0.69 Jy; Clarke et al. 2023). Measured the same way, the growth burst Gaia18dvy gained 2.53 mag at 4.6 um from 2014 to 2024 and this source 2.67 mag, both becoming about 0.3 mag bluer in W1-W2. The merger remnants V1309 Sco (2008) and V4332 Sgr (1994) faded by 0.24 and 0.12 mag over the same years.

## Discussion
A merger of two stars is the main rival to a growth burst. It is now disfavoured but not ruled out: the source was a buried far-infrared protostar candidate before it brightened, the chance of an unrelated star lying within 6 arcsec of one of the cloud's 15 such sources is under 1 in 1,000, and a climb of at least 13 years followed by three level years resembles slow FU Orionis-type rises more than published merger outbursts, which mostly peak and fade within about three years. No Galactic merger was caught rising by NEOWISE, so that comparison rests on remnants and on the literature.


The nearly equal rise in both colours argues against clearing dust, and the ices argue against an evolved red giant or a background galaxy. A change in the shape of the cocoon, letting more light out, is not ruled out. The distance is that of the cloud. A spectrum near 2.2 um, showing either CO absorption or hydrogen and CO emission, would show whether gas is pouring onto the star.
