---
id: wise-j072609-190244-climb-and-jump
name: "WISE J072609.63-190244.9 (AT 2024elb)"
short_description: "A hidden young star candidate that brightened slowly for ten years, jumped in the winter of 2023-24, and is still bright"
claim: "Eruptive protostar candidate: the embedded source WISE J072609.63-190244.9 brightened by 3.1 mag at 4.6 um between 2010 (AllWISE, 11.81) and October 2026 (SPHEREx, 8.73): a slow climb of about 1.4 mag from 2014 to autumn 2023, a jump of 1.2 mag by March 2024, then a plateau. At 2.2 um it rose by about 4.4 mag from 2018-19 (VISTA) to 2025-26 (SPHEREx). It appeared in red light during the jump and was reported then as the unclassified transient AT 2024elb (ATLAS24dvq, ZTF24aacdofk), later flagged by the AHA anomaly search of ZTF alerts as a 700 day rise unlike a supernova. The light comes from the north-western star of a 3.4 arcsec pair, SSTGLMC G233.7595-01.2507, on a dense clump about 6.6 kpc away. SPHEREx shows deep water ice and CO2 ice absorption. We found no earlier report of the ten-year climb or of the link to a young star. A near-infrared spectrum is needed to say whether it is an accretion outburst."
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
    - src: "findings/assets/wise-j072609-190244-climb-and-jump/wise-2010.webp"
      label: "WISE 3.4 um, 2010"
    - src: "findings/assets/wise-j072609-190244-climb-and-jump/wise-2014.webp"
      label: "NEOWISE 3.4 um, 2014"
    - src: "findings/assets/wise-j072609-190244-climb-and-jump/wise-2024.webp"
      label: "NEOWISE 3.4 um, 2024"
  fov_arcsec: 182
  survey: auto
  blink_surveys: ["dss2", "unwise"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 111.540166
  dec_deg: -19.045807
  epoch_mjd: null
identifiers:
  - "WISE J072609.63-190244.9"
  - "SSTGLMC G233.7595-01.2507"
  - "AT 2024elb"
  - "ATLAS24dvq"
  - "ZTF24aacdofk"
  - "HIGALBM233.7613-1.2512"
summary_rows:
  - label: rise at 4.6 um
    value: "11.81 to 8.73, 2010 to October 2026"
    dim: "3.1 mag, about 17 times; two close stars measured together"
  - label: rise at 2.2 um
    value: "about 15.7 to 11.3"
    dim: "VISTA 2018-19 to SPHEREx 2025-26, about 60 times"
  - label: now
    value: "8.74, 8.70, 8.73 at 4.6 um"
    dim: "SPHEREx, late 2025, spring 2026, October 2026"
  - label: colour of the rise
    value: "3.2 mag at 3.4 um, 3.1 mag at 4.6 um"
    dim: "ratio 1.04; thinning dust gives about 1.2 to 1.5"
  - label: place
    value: "clump HIGALBM233.7613-1.2512, about 6.6 kpc"
    dim: "the clump's distance from its gas speed, not the star's"
  - label: what it needs
    value: "a near-infrared spectrum"
    dim: "K about 11.3"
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
        points: [[2010.3, 11.81], [2014.81, 11.58], [2015.27, 11.67], [2015.8, 11.48], [2016.25, 11.38], [2016.8, 11.29], [2017.24, 11.18], [2017.81, 11.05], [2018.24, 11.0], [2018.8, 10.87], [2019.23, 10.97], [2019.81, 10.95], [2020.23, 10.82], [2020.8, 10.83], [2021.23, 10.74], [2021.8, 10.57], [2022.23, 10.56], [2022.81, 10.51], [2023.23, 10.44], [2023.8, 10.14], [2024.23, 8.9]]
      - label: "3.4 um (WISE, NEOWISE)"
        color: "#0B6FA4"
        style: points
        points: [[2010.3, 13.24], [2014.81, 13.08], [2015.27, 13.15], [2015.8, 12.88], [2016.25, 12.84], [2016.8, 12.74], [2017.24, 12.68], [2017.81, 12.54], [2018.24, 12.47], [2018.8, 12.3], [2019.23, 12.49], [2019.81, 12.43], [2020.23, 12.29], [2020.8, 12.26], [2021.23, 12.17], [2021.8, 11.96], [2022.23, 11.92], [2022.81, 11.84], [2023.23, 11.74], [2023.8, 11.37], [2024.23, 10.29]]
      - label: "SPHEREx, WISE 4.6 um band"
        color: "#7A1F5C"
        style: points
        points: [[2025.8, 8.74], [2026.28, 8.7], [2026.8, 8.73]]
      - label: "SPHEREx, WISE 3.4 um band"
        color: "#1B6E53"
        style: points
        points: [[2025.8, 10.21], [2026.28, 10.05], [2026.8, 10.03]]
      - label: "VISTA Ks, 2.2 um"
        color: "#4B5FA8"
        style: points
        points: [[2018.17, 15.75], [2018.95, 15.56], [2018.96, 15.82], [2019.0, 15.2], [2019.01, 15.66], [2019.02, 15.6], [2019.02, 15.74], [2019.02, 15.61], [2019.03, 15.55], [2019.06, 15.72], [2019.06, 15.39], [2019.06, 15.82], [2019.28, 15.94], [2019.28, 15.96], [2019.28, 16.03], [2019.29, 15.82]]
      - label: "SPHEREx, 2.2 um"
        color: "#2F6F9F"
        style: points
        points: [[2026.3, 11.27]]
      - label: "ZTF r"
        color: "#8A5A00"
        style: points
        points: [[2023.89, 21.22], [2024.09, 20.27], [2024.15, 19.98], [2024.23, 19.69], [2025.01, 19.39], [2025.27, 19.46], [2025.93, 19.59]]
reproduce:
  command: "python3 findings/code/wise-j072609-190244-climb-and-jump/analyze.py"
  files:
    - path: findings/code/wise-j072609-190244-climb-and-jump/analyze.py
      label: "Measures the star, its position and its neighbours again from fresh downloads"
    - path: findings/code/wise-j072609-190244-climb-and-jump/hunt3.py
      label: "Functions for the pictures, light curves and SPHEREx fits"
    - path: findings/code/wise-j072609-190244-climb-and-jump/sphx_get.py
      label: "Downloads SPHEREx cut-outs"
    - path: findings/code/wise-j072609-190244-climb-and-jump/s3cut.py
      label: "Reads small parts of SPHEREx files from the public cloud copy"
    - path: findings/code/wise-j072609-190244-climb-and-jump/photometry.py
      label: "Brightness measurement used on the VISTA and ZTF images"
    - path: findings/code/wise-j072609-190244-climb-and-jump/erupt.py
      label: "The search of the patches"
    - path: findings/code/wise-j072609-190244-climb-and-jump/pick_history.csv
      label: "Brightness history, all telescopes"
    - path: findings/code/wise-j072609-190244-climb-and-jump/pick_spectrum.csv
      label: "SPHEREx spectrum with three neighbours"
    - path: findings/code/wise-j072609-190244-climb-and-jump/pick_position_by_year.csv
      label: "NEOWISE position by year"
    - path: findings/code/wise-j072609-190244-climb-and-jump/brightened_101_stars.csv
      label: "All 101 stars that brightened, with verdicts"
    - path: findings/code/wise-j072609-190244-climb-and-jump/patches.csv
      label: "The 48 patches"
  repo: null
  data_inputs: "NEOWISE-R single exposures (IRSA, AWS), AllWISE, Spitzer GLIMPSE360, SPHEREx public images (AWS), VISTA VVVX (ESO), ZTF public images (IRSA), Pan-STARRS DR2, CatWISE2020"
credit:
  observed_by: "WISE and NEOWISE, Spitzer, SPHEREx, VISTA, ZTF, ATLAS"
  measured_by: "Survey catalogues; Derek Gathright with Claude (SPHEREx, VISTA and ZTF brightness)"
  found_by: "ATLAS reported the 2024 jump as AT 2024elb, and the AHA search (arXiv 2602.12955) flagged its long red-light rise. Derek Gathright (@derek), with Claude (Anthropic), found the ten-year infrared climb, the plateau and the link to a young star candidate in a Star Hunter eruptingstar hunt"
data:
  survey: "NEOWISE-R, AllWISE, Spitzer GLIMPSE360, SPHEREx, VISTA VVVX, ZTF, Pan-STARRS"
  release: "NEOWISE 2014 to 2024; SPHEREx and ZTF public images to October 2026"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: every finding, by name and position"
    - "Transient Name Server: AT 2024elb = ATLAS24dvq, reported 13 March 2024, orange magnitude 18.24, unclassified, 2.0 arcsec away"
    - "AHA anomaly search of ZTF alerts (arXiv 2602.12955, table 4): ZTF24aacdofk, 700 day rise, unclear host, light curve unlike a supernova; no infrared data or young star mentioned in its entry"
    - "VizieR: the 193 catalogue tables whose sky coverage (CDS MOC server) includes the star, each queried alone; all answered"
    - "VSX; the published list of eruptive young stars; VarWISE; Gaia alerts; Gaia DR3"
    - "Winston et al. 2020 (J/AJ/160/68): listed as a young star candidate"
    - "Couldn't check: SIMBAD (both copies down); the full table of arXiv 2504.21237; the unTimely variable catalogue (arXiv 2511.22071)"
  result: "Catalogued as an infrared source and young star candidate, and as an unclassified 2024 transient with an unusual light curve. No published report of the ten-year infrared climb, the ices or a link between the transient and the young star candidate was found."
reported_to: "Star Hunter; no astronomical authority yet"
---

## Plain-language summary
A star hidden inside a dusty cloud brightened slowly for ten years, then leapt up in the winter of 2023-24. Some of its light now leaks out where ordinary telescopes can see it, and it is still bright almost three years later. It may be a baby star swallowing a large helping of gas.

## Introduction
Some young stars brighten for years when gas from their disc falls onto them faster than usual (FU Orionis and related outbursts). A slow infrared climb before the jump has been followed in few of them. ATLAS reported the jump here as an anonymous transient, and an anomaly search of ZTF alerts ([arXiv 2602.12955](https://arxiv.org/abs/2602.12955)) flagged it as unlike a supernova, with an unclear host.

## Methods
We compared 222,657 stars in 12 random Milky Way patches between the 2014 and 2024 NEOWISE exposures; 33 passed the brightening rule and this one stood out. We then measured it in 470 SPHEREx images, 16 VISTA Ks images and about 200 ZTF images, none used to find it. In SPHEREx the neighbours were fitted at the same time, with the two closest held at their catalogue brightness.

## Results
| When | 3.4 um | 4.6 um | Source |
| --- | --- | --- | --- |
| 2010 | 13.24 | 11.81 | AllWISE |
| Late 2014 | 13.08 | 11.58 | NEOWISE |
| Autumn 2023 | 11.37 | 10.14 | NEOWISE |
| March 2024 | 10.29 | 8.90 | NEOWISE |
| October 2026 | 10.03 | 8.73 | SPHEREx |

ZTF saw nothing in red light to about magnitude 21.6 until late 2023, then r = 21.2 to 19.7 by March 2024 and 19.4 by early 2025. WISE blends two stars 3.4 arcsec apart; its position moved toward the north-western one as the light rose, and the VISTA source and the new red light are there. The red light is centred about 1 arcsec west of the infrared star, as scattered light would be. The SPHEREx spectrum has a deep water ice dip at 3.0 um and a sharp CO2 ice dip at 4.27 um; field stars nearby show neither.

## Discussion
A nova does not fit the ten-year climb or the ice. Thinning dust alone fits badly, because 3.4 and 4.6 um rose by nearly the same amount, but it may have added to the rise since 2019. A stellar merger is not ruled out. The distance is that of the clump. A spectrum near 2.2 um would show whether gas is pouring onto the star.
