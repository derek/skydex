---
id: gaia-dr3-375336951481694848-hidden-m31-supergiant
name: "Gaia DR3 375336951481694848 (LGGS J004552.68+422045.6)"
short_description: "A red supergiant in Andromeda lost about 80% of its red light while its infrared light barely changed"
claim: "Candidate great dimming of a catalogued red supergiant in M31: Gaia DR3 375336951481694848 faded from r = 18.77 +/- 0.01 (2010-2014) and 18.4 (2019) to 20.72 +/- 0.21 in May 2025, then recovered to 19.93 +/- 0.08 in May 2026. SPHEREx still saw 75-103% of its earlier 1.2-5 micron light in July-August 2025. The star is known and already listed as a slow variable; we found no earlier report of this fade. Cause unproven: new dust or a cooler surface."
claim_type: "new behaviour of a catalogued source (candidate)"
status: candidate
kind: variable-star-candidate
uat:
  - "Red supergiant stars"
  - "Variable stars"
  - "Andromeda Galaxy"
moving: false
hunt: episodic-mass-ejections-massive-stars
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-23"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/gaia-dr3-375336951481694848-hidden-m31-supergiant/epoch2012.webp"
      label: "Pan-STARRS r, 2010-2014 stack"
    - src: "findings/assets/gaia-dr3-375336951481694848-hidden-m31-supergiant/epoch2018.webp"
      label: "ZTF r, 2018 deep stack"
    - src: "findings/assets/gaia-dr3-375336951481694848-hidden-m31-supergiant/epoch2025.webp"
      label: "ZTF r, February 2025"
    - src: "findings/assets/gaia-dr3-375336951481694848-hidden-m31-supergiant/epoch2026.webp"
      label: "ZTF r, May 2026"
  fov_arcsec: 44.25
  survey: auto
  blink_surveys: ["dss2", "ps1"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 11.4694359
  dec_deg: 42.3459525
  epoch_mjd: null
identifiers:
  - "Gaia DR3 375336951481694848"
  - "LGGS J004552.68+422045.6"
  - "2MASS J00455265+4220454"
  - "TIC 191507424"
  - "PS1 158810114693945798"
  - "ZTF18acszfsh"
  - "ZTF18adrmkby"
summary_rows:
  - label: red light, 2010-14 to May 2025
    value: "r 18.77 to 20.72"
    dim: "Pan-STARRS and ZTF; 83% less light"
  - label: red light, May 2026
    value: "r 19.93"
    dim: "about a third of the 2010-14 level"
  - label: infrared, Jul-Aug 2025
    value: "75-103% of before"
    dim: "SPHEREx, 1.2 to 5 microns, against 2MASS and NEOWISE"
  - label: star
    value: "red supergiant, M31"
    dim: "Massey et al. 2021: 3750 K, log L = 4.96"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Magnitude"
    invert_y: true
    series:
      - label: "Red (r), Pan-STARRS and ZTF"
        color: "#D55E00"
        style: points
        points: [[2012.30,18.77,0.01],[2018.69,18.57,0.04],[2019.65,18.39,0.03],[2022.81,18.88,0.02],[2022.90,18.52,0.02],[2023.03,18.49,0.11],[2024.35,18.98,0.02],[2024.36,18.88,0.02],[2024.70,19.37,0.04],[2025.13,20.78,0.15],[2025.35,20.72,0.21],[2026.35,19.93,0.08]]
      - label: "Near-infrared (i), Pan-STARRS and ZTF"
        color: "#5B3A29"
        style: points
        points: [[2012.30,17.48,0.01],[2018.73,17.24,0.02],[2019.70,17.15,0.07],[2020.77,17.34,0.02],[2021.85,17.42,0.06],[2022.64,17.60,0.02],[2022.77,17.52,0.02],[2022.84,17.37,0.02],[2023.65,18.28,0.03],[2023.74,18.21,0.03],[2023.83,18.14,0.04],[2023.89,18.08,0.02],[2023.96,18.17,0.03],[2024.86,17.94,0.02]]
      - label: "Gaia G"
        color: "#6b7280"
        style: points
        points: [[2015.07,18.97,0.08],[2015.90,18.69,0.05],[2017.06,18.85,0.06],[2017.39,18.98,0.02]]
      - label: "3.4 microns (NEOWISE W1)"
        color: "#0072B2"
        style: points
        points: [[2014.05,13.54,0.04],[2014.56,13.72,0.03],[2015.79,13.72,0.05],[2016.78,13.64,0.03],[2017.78,13.55,0.03],[2018.77,13.49,0.03],[2019.77,13.42,0.03],[2020.78,13.44,0.02],[2021.77,13.45,0.04],[2022.77,13.52,0.02],[2023.77,13.79,0.03],[2024.55,13.59,0.03]]
reproduce:
  command: "python3 findings/code/gaia-dr3-375336951481694848-hidden-m31-supergiant/analyze.py"
  files:
    - path: findings/code/gaia-dr3-375336951481694848-hidden-m31-supergiant/analyze.py
      label: "Season values and infrared bands; --photos fits the star again on public ZTF photos"
    - path: findings/code/gaia-dr3-375336951481694848-hidden-m31-supergiant/search.py
      label: "Functions of the whole-frame search that compared old and new brightness"
    - path: findings/code/gaia-dr3-375336951481694848-hidden-m31-supergiant/brightness_history.csv
      label: "Every brightness measurement used in the graph"
    - path: findings/code/gaia-dr3-375336951481694848-hidden-m31-supergiant/season_values.csv
      label: "Season values and errors"
    - path: findings/code/gaia-dr3-375336951481694848-hidden-m31-supergiant/infrared_bands.csv
      label: "SPHEREx brightness in seven bands at three dates"
    - path: findings/code/gaia-dr3-375336951481694848-hidden-m31-supergiant/spherex_star.csv
      label: "SPHEREx brightness of the star on every image"
    - path: findings/code/gaia-dr3-375336951481694848-hidden-m31-supergiant/spherex_empty_spots.csv
      label: "The same measurement at six empty spots"
    - path: findings/code/gaia-dr3-375336951481694848-hidden-m31-supergiant/photo_check.csv
      label: "ZTF photos measured a second time from fresh downloads"
    - path: findings/code/gaia-dr3-375336951481694848-hidden-m31-supergiant/catalogue_search.csv
      label: "Every catalogue table searched, and what it answered"
  repo: null
  data_inputs: "Pan-STARRS DR2 mean table (MAST); ZTF light curves (SNAD) and images (IRSA); Gaia DR3 epoch photometry (VizieR I/355); NEOWISE and SPHEREx (IRSA); 2MASS"
credit:
  observed_by: "Pan-STARRS, ZTF, ESA Gaia, NEOWISE, SPHEREx, 2MASS"
  measured_by: "Survey catalogues; Derek Gathright with Claude (ZTF and SPHEREx image measurements)"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter vanished-star hunt"
data:
  survey: "Pan-STARRS, ZTF, Gaia, NEOWISE, SPHEREx, 2MASS"
  release: "Pan-STARRS DR2; Gaia DR3; ZTF public photos to June 2026; SPHEREx quick release to August 2026"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-23"
  sources:
    - "Skydex: every file on main (commit 2874cb86), by all identifiers above, and by position"
    - "VizieR: the CDS coverage server lists 258 tables whose sky area includes the star; each was queried on its own within 2 arcsec, and 255 answered in full (the other three are an index of observations, a table the server does not hold, and SIMBAD, which was checked separately). 51 of them list the star"
    - "SIMBAD (CfA mirror): the star is 2MASS J00455265+4220454, a red supergiant candidate with six linked papers, all from 2009 to 2023, before the fade"
    - "NED, with a control query at the centre of M31; VSX; ALeRCE and Fink (ZTF alerts)"
    - "OpenAlex full text and Zenodo by LGGS, 2MASS, Gaia and ZTF names; arXiv; web search"
    - "2026 papers on failed-supernova searches in M31 (arXiv 2610.30276, 2601.05317, 2604.05019)"
  result: "No earlier report of the 2024-26 fade found. The star itself is well catalogued: a red supergiant in Massey et al. 2009 and 2021, Gordon et al. 2016, Ren et al. 2019, 2020 and 2021, Neugent et al. 2020 and Wang et al. 2021; a slow variable in VSX (type L, G 18.57-19.11) and a long-period variable candidate in Gaia DR3 (Lebzelter et al. 2023). ZTF issued automatic alerts at this position. Gaia DR4 orbit, planet and black-hole tables do not list it; the DR4 variability tables, the live Transient Name Server and single Pan-STARRS exposures were not checked."
reported_to: "Star Hunter report 149 (starhunter.fun/result/149); no astronomical authority yet"
---

## Plain-language summary
A huge red star in the Andromeda galaxy lost about four fifths of its red light by early 2025, yet it kept shining almost normally in infrared, and it is now getting brighter again. It may have been hidden by a fresh cloud of dust or grown darker and cooler, much as Betelgeuse did in 2019 and 2020.

## Introduction
Some massive stars may collapse without a supernova and simply fade from view. Red supergiants that dim and recover can look the same at first, so each one helps to tell the two apart.

## Methods
We compared 1,316 Pan-STARRS stars in four patches of M31 with ZTF photos from 2025 and 2026, and looked at both stars that were flagged. For this star we fitted the star together with its neighbours on ZTF photos, and did the same on SPHEREx infrared images. As a control we measured six empty spots at the same distance from the bright star 16 arcsec away, and subtracted their median. On each ZTF photo the comparison stars agree with their Pan-STARRS magnitudes to 0.02-0.09 mag.

## Results
Red light fell by 83% between 2010-14 and May 2025, then returned to about a third of the old level. Infrared light stayed far closer to normal.

| Band | Earlier | Jul-Aug 2025 | Jul-Aug 2026 |
| --- | --- | --- | --- |
| r (May photos) | 18.77 | 20.72 ± 0.21 | 19.93 ± 0.08 |
| 1.17-1.31 microns | 1.01 mJy | 1.03 ± 0.13 | 1.17 ± 0.11 |
| 2.05-2.28 microns | 1.52 mJy | 1.18 ± 0.10 | 1.60 ± 0.12 |
| 3.0-3.8 microns | 1.23 mJy | 0.93 ± 0.06 | 1.13 ± 0.06 |

The empty spots gave -0.17 to +0.05 mJy. Earlier changes were smaller: Gaia saw G between 18.57 and 19.11 in 2014-17, and Ren et al. 2019 found no period and a scatter of 0.11 mag. NEOWISE stayed between W1 = 13.3 and 13.9 up to July 2024, before the deepest part of the fade.

## Discussion
Dust and a cooler surface both dim red light more than infrared, and we cannot separate them. Wang et al. 2021 already found dust around this star. The bright neighbour makes single ZTF photos uncertain by a few tenths of a magnitude, one comparison star was off by 1 mag on 2025-02-11, and the earlier infrared values come from other years and telescopes (2MASS, NEOWISE). A spectrum could decide: deeper titanium oxide bands would point to a cooler star, while an unchanged type with more reddening would point to dust.
