---
id: wise-j130854-634736-centaurus-jump
name: "WISE J130854.80-634736.1"
short_description: "A hidden young star in Centaurus that jumped to about 10 times its infrared brightness and stayed bright"
claim: "Eruptive young star candidate: WISE J130854.80-634736.1 = SPICY 16026, a catalogued Class I young star candidate within about 1 arcsec of the cold clump HIGALBM304.8600-0.9867, varied by less than 0.5 mag at 4.6 um from 2010 to early 2020, brightened slowly to early 2022, and then jumped by 1.8 mag at both 3.4 and 4.6 um by mid 2023. From early 2014 to the mid 2023 peak it rose 2.5 mag at 4.6 um (9.52 to 6.99) and 2.1 mag at 3.4 um (12.19 to 10.09). SPHEREx finds it still bright, and varying, from mid 2025 to mid 2026, at 7.4 to 8.1 at 4.6 um. The rise was not larger at the shorter wavelength, so clearing dust alone does not explain it. Its spectrum shows CO2 ice and water ice absorption. No star is seen at the position in VISTA images from 2010 to 2019 (Ks fainter than about 17). We found no report of the jump. A near-infrared spectrum is needed to say whether it is an accretion outburst."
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
    - src: "findings/assets/wise-j130854-634736-centaurus-jump/wise-2010.webp"
      label: "WISE 4.6 um, 2010"
    - src: "findings/assets/wise-j130854-634736-centaurus-jump/wise-2014.webp"
      label: "NEOWISE 4.6 um, 2014"
    - src: "findings/assets/wise-j130854-634736-centaurus-jump/wise-2024.webp"
      label: "NEOWISE 4.6 um, 2024"
  fov_arcsec: 182
  survey: auto
  blink_surveys: ["dss2", "unwise"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 197.228333
  dec_deg: -63.793356
  epoch_mjd: null
identifiers:
  - "WISE J130854.80-634736.1"
  - "SPICY 16026"
  - "MG304.8600-00.9870"
summary_rows:
  - label: rise at 4.6 um
    value: "9.52 to 6.99, early 2014 to mid 2023"
    dim: "2.5 mag, 10 times; 1.8 mag of it after early 2022"
  - label: rise at 3.4 um
    value: "12.19 to 10.09, early 2014 to mid 2023"
    dim: "2.1 mag, 7 times"
  - label: now
    value: "8.12, 7.38, 7.59 at 4.6 um"
    dim: "SPHEREx, mid 2025, early 2026, mid 2026"
  - label: colour of the rise
    value: "3.4 um rise is 0.83 of the 4.6 um rise"
    dim: "clearing dust alone would make it about 1.2"
  - label: before the jump
    value: "no star at 2.15 um, Ks fainter than about 17"
    dim: "94 VISTA pictures, 2010 to 2019"
  - label: ice
    value: "11% of the light left at 4.27 um, 23% near 3.0 um"
    dim: "against the level on either side; bright ordinary neighbours show no dip"
  - label: control
    value: "19 neighbours changed by at most 0.11 and 0.18 mag"
    dim: "3.4 and 4.6 um, first to last three half-years"
  - label: company
    value: "cold clump HIGALBM304.8600-0.9867, about 1 arcsec away"
    dim: "listed at 7.3 kpc or 2.7 kpc; the distance is uncertain"
  - label: what it needs
    value: "a near-infrared spectrum"
    dim: "its present Ks brightness is not known"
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
        points: [[2010.11, 9.32], [2010.6, 9.56], [2014.11, 9.52], [2014.61, 9.77], [2015.1, 9.53], [2015.59, 9.62], [2016.11, 9.63], [2016.57, 9.79], [2017.1, 9.65], [2017.56, 9.4], [2018.1, 9.35], [2018.54, 9.41], [2019.11, 9.36], [2019.55, 9.36], [2020.1, 9.36], [2020.55, 9.09], [2021.11, 9.12], [2021.55, 8.93], [2022.11, 8.77], [2022.55, 8.03], [2023.1, 7.53], [2023.55, 6.99], [2024.11, 7.41], [2024.55, 7.55]]
      - label: "3.4 um (WISE, NEOWISE)"
        color: "#0B6FA4"
        style: points
        points: [[2010.11, 12.11], [2010.6, 12.3], [2014.11, 12.19], [2014.61, 12.27], [2015.1, 12.24], [2015.59, 12.24], [2016.11, 12.21], [2016.57, 12.27], [2017.1, 12.23], [2017.56, 12.14], [2018.1, 12.1], [2018.54, 12.23], [2019.11, 12.1], [2019.55, 12.1], [2020.1, 12.1], [2020.55, 12.01], [2021.11, 12.01], [2021.55, 11.89], [2022.11, 11.88], [2022.55, 11.28], [2023.1, 10.74], [2023.55, 10.09], [2024.11, 10.53], [2024.55, 10.63]]
      - label: "SPHEREx, WISE 4.6 um band"
        color: "#8A5A00"
        style: points
        points: [[2025.56, 8.12], [2026.1, 7.38], [2026.55, 7.59]]
      - label: "SPHEREx, WISE 3.4 um band"
        color: "#4A6FA5"
        style: points
        points: [[2025.56, 10.61], [2026.1, 10.29], [2026.55, 10.78]]
reproduce:
  command: "python3 findings/code/wise-j130854-634736-centaurus-jump/verify.py"
  files:
    - path: findings/code/wise-j130854-634736-centaurus-jump/verify.py
      label: "Recomputes the quoted numbers from the tables"
    - path: findings/code/wise-j130854-634736-centaurus-jump/analyze.py
      label: "Measures the star and its neighbours again from fresh downloads (NEOWISE, SPHEREx)"
    - path: findings/code/wise-j130854-634736-centaurus-jump/hunt3.py
      label: "Functions for the pictures, light curves and SPHEREx fits"
    - path: findings/code/wise-j130854-634736-centaurus-jump/erupt.py
      label: "The search of the patches"
    - path: findings/code/wise-j130854-634736-centaurus-jump/pick_neowise.csv
      label: "NEOWISE history, 22 half-years"
    - path: findings/code/wise-j130854-634736-centaurus-jump/pick_vista.csv
      label: "VISTA light at the position in J, H and Ks, and two neighbours"
    - path: findings/code/wise-j130854-634736-centaurus-jump/pick_spherex.csv
      label: "SPHEREx measurements, 405 images"
    - path: findings/code/wise-j130854-634736-centaurus-jump/spectrum_binned_with_neighbours.csv
      label: "Spectrum of the star and its neighbours"
    - path: findings/code/wise-j130854-634736-centaurus-jump/neighbours_neowise.csv
      label: "Nineteen neighbours"
    - path: findings/code/wise-j130854-634736-centaurus-jump/vista_neighbours_added.csv
      label: "VISTA stars added to the SPHEREx fit"
    - path: findings/code/wise-j130854-634736-centaurus-jump/brightened_325_stars.csv
      label: "All 325 stars that brightened, with verdicts"
    - path: findings/code/wise-j130854-634736-centaurus-jump/patches.csv
      label: "The 245 patches searched"
  repo: null
  data_inputs: "NEOWISE-R and WISE single exposures (IRSA, AWS), VISTA VVV and VVVX images (ESO), VIRAC2, SPHEREx public images (IRSA, AWS), CatWISE2020, SPICY"
credit:
  observed_by: "WISE and NEOWISE, VISTA (VVV, VVVX), SPHEREx, Spitzer (GLIMPSE)"
  measured_by: "Survey catalogues; Derek Gathright with Claude (VISTA and SPHEREx photometry)"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter eruptingstar hunt"
data:
  survey: "NEOWISE-R, WISE, VVV, VVVX, SPHEREx"
  release: "WISE 2010; NEOWISE 2014 to 2024; VVV and VVVX 2010 to 2019; SPHEREx public images to mid 2026"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: every finding, by name and position"
    - "VizieR: 196 catalogue tables whose sky coverage (CDS MOC server) includes the star"
    - "VSX; VarWISE; SPICY; the published list of eruptive young stars (JKAS 58, 209); TNS copy at Fink; Gaia supernova classes"
    - "Text of eight papers on infrared outbursts: arXiv 2504.21237, 2609.27039, 2602.09777, 2610.19018, 2303.09409, 2310.10832, 2509.15334, 2007.12056; web search"
    - "Couldn't check: SIMBAD (did not answer); the full online table of arXiv 2504.21237; the WISE Transients Project list (arXiv 2611.38160)"
  result: "Known as an infrared source and young star candidate: SPICY 16026 (Class I), MIPSGAL MG304.8600-00.9870, and a Hi-GAL clump. It is not in VSX or VarWISE. No report of the brightening was found."
reported_to: "Star Hunter report 188; no astronomical authority yet"
---

## Plain-language summary
A young star hidden in a cold, dusty cloud became about 10 times brighter in infrared light. It had hardly changed for ten years, then jumped between early 2022 and mid 2023. It was still bright in mid 2026. Baby stars may gain part of their weight in feeding bursts that look like this.

## Introduction
Some young stars brighten when gas from their disc falls onto them faster than usual (FU Orionis, EX Lupi and related outbursts). This star was already listed as a Class I young star candidate, SPICY 16026, from Spitzer images. It lies in the constellation Centaurus, within about 1 arcsec of a cold clump that Herschel mapped (HIGALBM304.8600-0.9867).

## Methods
We compared the 2014 and 2024 NEOWISE exposures of 590,518 stars in 12 random Milky Way patches (seed 207560422). 77 stars brightened, 19 of them climbed, and this is one of the 19. We then measured it in SPHEREx and VISTA images, which were not used to find it. The SPHEREx fits include the neighbours from CatWISE and VISTA. We also searched 233 more patches; that list is attached.

## Results
| When | 3.4 um | 4.6 um | Source |
| --- | --- | --- | --- |
| Early 2010 | 12.11 | 9.32 | WISE |
| Early 2014 | 12.19 | 9.52 | NEOWISE |
| Early 2020 | 12.10 | 9.36 | NEOWISE |
| Early 2022 | 11.88 | 8.77 | NEOWISE |
| Mid 2022 | 11.28 | 8.03 | NEOWISE |
| Early 2023 | 10.74 | 7.53 | NEOWISE |
| Mid 2023 | 10.09 | 6.99 | NEOWISE |
| Mid 2024 | 10.63 | 7.55 | NEOWISE |
| Mid 2025 | 10.61 | 8.12 | SPHEREx |
| Early 2026 | 10.29 | 7.38 | SPHEREx |
| Mid 2026 | 10.78 | 7.59 | SPHEREx |

The SPHEREx values depend on the fit of close neighbours and should be read to about 0.3 mag, more at 3.4 um. The WISE position stayed the same to about 0.4 arcsec. VISTA shows no star at the position in 2010 to 2019, only a faint source 2.2 arcsec away. The spectrum dips at 4.27 um (CO2 ice) and near 3.0 um (water ice).

## Discussion
Clearing dust would brighten 3.4 um more than 4.6 um. The opposite happened. A steady star 4.1 arcsec away adds some light at 3.4 um; without it the two rises are about equal, which dust clearing still does not give. The star is so deeply buried that part of the light may be scattered or come from warm dust. A stellar merger is not ruled out, though the later ups and downs do not favour one. The ice may lie in the cloud in front and not around the star.

The distance matters for how powerful the outburst is: the clump is listed at 7.3 kpc in one Hi-GAL table and 2.7 kpc in another. A spectrum near 2.2 um, showing either CO absorption or hydrogen and CO emission, would show whether gas is pouring onto the star.
