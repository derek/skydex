---
id: wise-j095756-575653-carina-ice-climber
name: "WISE J095756.78-575653.5"
short_description: "A hidden star in Carina, seen through ice, that became about 11 times brighter in infrared light and stayed bright"
claim: "Eruptive young star candidate: WISE J095756.78-575653.5, 82 arcsec from the HII region G281.560-02.478, brightened slowly in NEOWISE from 2014 to early 2022 and then fast. From January 2014 to January 2024 it rose 2.6 mag at 3.4 um (14.11 to 11.53) and 2.5 mag at 4.6 um (12.00 to 9.49), 1.9 mag of it after January 2022. SPHEREx finds it still bright from June 2025 to mid 2026, at 9.29 to 9.37 at 4.6 um and 12.97 to 13.18 near 2.15 um, where VISTA measured Ks 16.02 to 16.23 in 2018 and 2019. The rises at 2.15, 3.4 and 4.6 um (2.9, 2.3 and 2.2 mag) are too similar for clearing dust alone. Its spectrum shows deep water ice and CO2 ice absorption. VarWISE lists it as a variable; we found no report of the climb. A near-infrared spectrum is needed to say whether it is an accretion outburst."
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
    - src: "findings/assets/wise-j095756-575653-carina-ice-climber/wise-2010.webp"
      label: "WISE 3.4 um, 2010"
    - src: "findings/assets/wise-j095756-575653-carina-ice-climber/wise-2014.webp"
      label: "NEOWISE 3.4 um, 2014"
    - src: "findings/assets/wise-j095756-575653-carina-ice-climber/wise-2024.webp"
      label: "NEOWISE 3.4 um, 2024"
  fov_arcsec: 182
  survey: auto
  blink_surveys: ["dss2", "unwise"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 149.486599
  dec_deg: -57.948207
  epoch_mjd: null
identifiers:
  - "WISE J095756.78-575653.5"
  - "VarWISE J095756.75-575653.5"
summary_rows:
  - label: rise at 3.4 um
    value: "14.11 to 11.53, January 2014 to January 2024"
    dim: "2.6 mag, 10.7 times; 1.9 mag of it after January 2022"
  - label: rise at 2.15 um
    value: "Ks 16.02 to 16.23 (2018-19), then 13.18 (2025-26)"
    dim: "VISTA, then SPHEREx: 2.9 mag from the medians, about 15 times"
  - label: now
    value: "9.29, 9.37, 9.34 at 4.6 um"
    dim: "SPHEREx, mid 2025, early 2026, mid 2026"
  - label: colour of the rise
    value: "2.9, 2.3 and 2.2 mag at 2.15, 3.4 and 4.6 um"
    dim: "clearing dust alone that gives 2.9 at 2.15 um would give only about 1.6 and 1.3"
  - label: ice
    value: "17% of the light left at 3.0 um, 27% at 4.27 um"
    dim: "against the level on either side; three ordinary neighbours show no dip"
  - label: control
    value: "11 neighbours varied by at most 0.37 and 0.32 mag"
    dim: "3.4 and 4.6 um, 2014 to 2024"
  - label: company
    value: "32 red stars within 0.15 deg, 9.5 expected"
    dim: "the HII region next to it is listed at 7.0 kpc (uncertain); the star has no distance of its own"
  - label: what it needs
    value: "a near-infrared spectrum"
    dim: "Ks about 13"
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
        points: [[2010.5, 13.07], [2014.01, 12.0], [2014.49, 11.97], [2015.01, 11.89], [2015.48, 11.84], [2016.0, 11.82], [2016.47, 11.74], [2017.01, 11.63], [2017.45, 11.67], [2018.0, 11.57], [2018.44, 11.59], [2019.01, 11.65], [2019.44, 11.51], [2020.0, 11.5], [2020.44, 11.44], [2021.0, 11.51], [2021.44, 11.63], [2022.01, 11.39], [2022.44, 10.95], [2023.0, 10.05], [2023.44, 9.65], [2024.0, 9.49]]
      - label: "3.4 um (WISE, NEOWISE)"
        color: "#0B6FA4"
        style: points
        points: [[2010.5, 15.11], [2014.01, 14.11], [2014.49, 14.11], [2015.01, 14.0], [2015.48, 13.96], [2016.0, 13.98], [2016.47, 13.88], [2017.01, 13.73], [2017.45, 13.72], [2018.0, 13.72], [2018.44, 13.68], [2019.01, 13.74], [2019.44, 13.54], [2020.0, 13.56], [2020.44, 13.43], [2021.0, 13.54], [2021.44, 13.61], [2022.01, 13.43], [2022.44, 12.96], [2023.0, 12.12], [2023.44, 11.65], [2024.0, 11.53]]
      - label: "2.15 um (VISTA)"
        color: "#7A1F5C"
        style: points
        points: [[2018.0, 16.22], [2018.18, 16.14], [2018.22, 16.13], [2018.91, 16.11], [2019.03, 16.23], [2019.2, 16.07], [2019.21, 16.02]]
      - label: "SPHEREx, WISE 4.6 um band"
        color: "#8A5A00"
        style: points
        points: [[2025.47, 9.29], [2026.01, 9.37], [2026.45, 9.34]]
      - label: "SPHEREx, WISE 3.4 um band"
        color: "#4A6FA5"
        style: points
        points: [[2025.47, 11.35], [2026.01, 11.39], [2026.45, 11.58]]
      - label: "SPHEREx, 2.15 um"
        color: "#1B6E53"
        style: points
        points: [[2025.47, 13.18], [2026.01, 12.97], [2026.45, 13.18]]
reproduce:
  command: "python3 findings/code/wise-j095756-575653-carina-ice-climber/verify.py"
  files:
    - path: findings/code/wise-j095756-575653-carina-ice-climber/verify.py
      label: "Recomputes the quoted numbers from the tables"
    - path: findings/code/wise-j095756-575653-carina-ice-climber/analyze.py
      label: "Measures the star and its neighbours again from fresh downloads (NEOWISE, SPHEREx)"
    - path: findings/code/wise-j095756-575653-carina-ice-climber/hunt3.py
      label: "Functions for the pictures, light curves and SPHEREx fits"
    - path: findings/code/wise-j095756-575653-carina-ice-climber/erupt.py
      label: "The search of the patches"
    - path: findings/code/wise-j095756-575653-carina-ice-climber/pick_neowise.csv
      label: "NEOWISE history, 21 half-years"
    - path: findings/code/wise-j095756-575653-carina-ice-climber/pick_vista.csv
      label: "VISTA brightness in J, H and Ks"
    - path: findings/code/wise-j095756-575653-carina-ice-climber/pick_spherex.csv
      label: "SPHEREx measurements, 519 images"
    - path: findings/code/wise-j095756-575653-carina-ice-climber/spectrum_binned_with_neighbours.csv
      label: "Spectrum of the star and its neighbours"
    - path: findings/code/wise-j095756-575653-carina-ice-climber/neighbours_neowise.csv
      label: "Eleven neighbours"
    - path: findings/code/wise-j095756-575653-carina-ice-climber/brightened_263_stars.csv
      label: "All 263 stars that brightened, with verdicts"
    - path: findings/code/wise-j095756-575653-carina-ice-climber/patches.csv
      label: "The 110 patches searched"
  repo: null
  data_inputs: "NEOWISE-R single exposures (IRSA, AWS), AllWISE, VISTA VVVX images (ESO), SPHEREx public images (IRSA, AWS), 2MASS, CatWISE2020"
credit:
  observed_by: "WISE and NEOWISE, VISTA (VVVX), SPHEREx"
  measured_by: "Survey catalogues; Derek Gathright with Claude (VISTA and SPHEREx photometry)"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter eruptingstar hunt"
data:
  survey: "NEOWISE-R, AllWISE, VVVX, SPHEREx"
  release: "NEOWISE 2014 to 2024; VVVX 2018 to 2019; SPHEREx public images to mid 2026"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: every finding, by name and position"
    - "VizieR: 169 catalogue tables whose sky coverage (CDS MOC server) includes the star, each queried alone (B/assocdata/obscore did not answer)"
    - "VSX; VarWISE; SPICY; the published list of eruptive young stars (JKAS 58, 209); Gaia alerts; TNS"
    - "Text of 15 papers on infrared outbursts, among them arXiv 2602.07129, 2311.18187, 2503.13971, 2501.03929, 2401.14464 and 2609.27039; web search"
    - "Couldn't check: SIMBAD (did not answer); the full table of arXiv 2504.21237; the WISE Transients Project list (arXiv 2611.38160)"
  result: "Already in VarWISE, an automatic list of variable WISE sources, with the machine-made class cv (cataclysmic variable) and amplitudes of 0.59 and 0.43 mag, and in a WISE anomaly list (J/A+A/606/A39). No published report of the climb, or of a young star here, was found."
reported_to: "Star Hunter report 181; no astronomical authority yet"
---

## Plain-language summary
A star hidden from ordinary view became about 11 times brighter in infrared light between 2014 and 2024, most of it in two years. It was still bright in mid 2026. It sits beside a cloud where stars are being born, and its light reaches us through ice. Baby stars may gain part of their weight in feeding bursts that look like this.

## Introduction
Some young stars brighten for years when gas from their disc falls onto them faster than usual (FU Orionis and related outbursts). This star is close to the HII region G281.560-02.478 (IRAS 09563-5743) in Carina. It is not in Gaia DR3 or 2MASS.

## Methods
We compared the 2014 and 2024 NEOWISE exposures in random Milky Way patches: 574,934 stars in 12 patches, then 3,456,445 stars in 98 more from the same random seed. This star came from the second set, where 221 stars brightened and 78 climbed. We then measured it in 519 SPHEREx images and in VISTA pictures from seven dates, which were not used to find it. The SPHEREx fits include the neighbours; VISTA was calibrated on stars from 2MASS.

## Results
| When | 2.15 um | 3.4 um | 4.6 um | Source |
| --- | --- | --- | --- | --- |
| 2010 | | 15.11 | 13.07 | AllWISE |
| January 2014 | | 14.11 | 12.00 | NEOWISE |
| 2018 to 2019 | 16.02 to 16.23 | 13.54 to 13.74 | 11.51 to 11.65 | VISTA, NEOWISE |
| January 2022 | | 13.43 | 11.39 | NEOWISE |
| January 2024 | | 11.53 | 9.49 | NEOWISE |
| Mid 2025 to mid 2026 | 12.97 to 13.18 | 11.35 to 11.58 | 9.29 to 9.37 | SPHEREx |

The star's position moved by no more than about 0.4 arcsec as it brightened. The nearest Gaia star is 8.9 arcsec away and is fitted separately. The spectrum dips at 3.0 um (water ice) and 4.27 um (CO2 ice).

## Discussion
Clearing dust alone would brighten 2.15 um far more than 4.6 um, so it does not fit by itself, though dust may play a part. VarWISE's automatic class is an exploding white dwarf; deep ice, a slow climb and a long plateau make that unlikely. A stellar merger or another kind of slow outburst is not ruled out. The ice may lie in the cloud in front and not around the star. A spectrum near 2.2 um, showing either CO absorption or hydrogen and CO emission, would show whether gas is pouring onto the star.
