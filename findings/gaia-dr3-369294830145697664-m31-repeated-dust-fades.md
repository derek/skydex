---
id: gaia-dr3-369294830145697664-m31-repeated-dust-fades
name: "Gaia DR3 369294830145697664"
short_description: "A light toward Andromeda that keeps going dark within weeks and coming back, with warm dust around it"
claim: "Candidate R Coronae Borealis type star toward M31: Gaia DR3 369294830145697664 (r = 19.9) was detected from 2010 to 2018, then fell from 99 +/- 3% to 3 +/- 9% in red ZTF light between November and December 2018. It stayed dark until August 2020, returned to about 60% in 2021 and 2023 with further drops in 2022, and has been undetected (-1 +/- 1%) from February 2024 to January 2026. Two other telescopes agree: Las Cumbres saw it at 66 +/- 9% in July 2023 and did not see it in December 2023 or later, and CFHT saw it faint in 2020 and missing in December 2025. Infrared catalogues show warm dust. We found no spectrum and no earlier report of the fades. One catalogue gives it a 90% quasar probability."
claim_type: "new behaviour of a catalogued source (candidate)"
status: candidate
kind: variable-star-candidate
uat:
  - "Andromeda Galaxy"
  - "R Coronae Borealis variable stars"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-23"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/gaia-dr3-369294830145697664-m31-repeated-dust-fades/bright.webp"
      label: "ZTF r, Jul to Dec 2018 (middle value of 9 photos)"
    - src: "findings/assets/gaia-dr3-369294830145697664-m31-repeated-dust-fades/dark.webp"
      label: "ZTF r, 2024 to early 2026 (middle value of 25 photos)"
  fov_arcsec: 40
  survey: auto
  blink_surveys: ["dss2", "ps1"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 11.2551334
  dec_deg: 41.7556711
  epoch_mjd: null
identifiers:
  - "Gaia DR3 369294830145697664"
  - "LGGS J004501.25+414520.6"
  - "PS1 158100112551357407"
  - "ZTF18adaacad"
summary_rows:
  - label: first drop
    value: "99 to 3% in weeks"
    dim: "red ZTF light, Nov to Dec 2018"
  - label: now
    value: "-1 +/- 1%"
    dim: "26 red ZTF photos, Feb 2024 to Jan 2026"
  - label: second telescope
    value: "0 +/- 7% in Dec 2025"
    dim: "CFHT violet, against Oct 2016; 12% and 20% in Oct and Nov 2020"
  - label: third telescope network
    value: "66 +/- 9% to -1 +/- 10%"
    dim: "Las Cumbres red light, late Jul 2023 and 3-11 Dec 2023"
  - label: warm dust
    value: "3.6 to 8 micron: 16.05 to 13.12 mag"
    dim: "Spitzer, Khan 2017"
  - label: main doubt
    value: "no spectrum; quasar not excluded"
    dim: "Hughes+ 2022 quasar probability 0.90; Gaia DR3 0.26"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Brightness (% of autumn 2018; CFHT: % of Oct 2016)"
    invert_y: false
    series:
      - label: "Gaia G (DR3)"
        color: "#0072B2"
        style: points
        points: [[2014.65, 58.6, 4.4], [2015.559, 79.7, 2.1], [2015.906, 79.6, 3.0], [2016.068, 74.9, 4.8], [2016.17, 55.5, 2.3], [2016.556, 66.8, 5.7], [2016.658, 74.6, 2.3], [2016.989, 78.3, 5.1], [2017.178, 69.3, 1.3], [2017.392, 77.2, 1.7]]
      - label: "ZTF r"
        color: "#D55E00"
        style: points
        points: [[2018.513, 76.9, 3.4], [2018.658, 95.5, 5.2], [2018.847, 103.4, 5.1], [2019.015, -3.2, 8.2], [2019.392, 1.1, 6.9], [2019.604, -0.2, 4.0], [2019.663, 3.9, 5.1], [2019.757, -0.8, 6.5], [2019.886, 3.1, 5.5], [2020.007, 9.9, 7.5], [2020.091, -1.9, 6.1], [2020.122, 8.3, 8.6], [2020.4, 3.7, 8.1], [2020.479, 6.9, 7.0], [2020.576, -2.5, 11.1], [2020.63, 16.7, 7.3], [2020.746, 20.2, 5.1], [2020.807, 27.7, 6.8], [2020.889, 25.7, 7.4], [2020.985, 27.8, 6.5], [2021.111, 43.1, 6.2], [2021.415, 49.5, 6.0], [2021.528, 62.4, 6.2], [2021.641, 57.6, 4.9], [2021.741, 63.6, 8.1], [2022.396, 19.3, 9.7], [2022.539, 27.8, 5.9], [2022.632, 36.6, 4.6], [2022.796, 55.9, 7.7], [2022.831, 73.0, 8.1], [2022.964, 17.8, 4.4], [2023.407, 56.0, 5.2], [2023.493, 60.0, 4.5], [2023.597, 68.8, 5.3], [2023.789, 69.7, 5.2], [2023.853, 39.0, 8.4], [2023.947, 14.2, 7.2], [2024.002, 20.2, 6.6], [2024.13, 2.1, 11.9], [2024.367, -1.3, 12.1], [2024.519, -4.5, 11.4], [2024.599, 4.3, 5.5], [2024.676, -5.4, 6.0], [2024.825, -1.7, 5.3], [2024.927, -6.1, 6.9], [2024.977, -8.2, 7.4], [2025.068, -8.5, 6.5], [2025.482, -1.8, 5.1], [2025.658, -0.3, 3.1], [2025.779, 4.2, 6.6], [2025.861, -4.1, 7.4], [2025.968, 6.5, 6.9], [2026.039, 1.0, 9.6], [2026.385, 16.4, 11.0]]
      - label: "ZTF g"
        color: "#1B6E53"
        style: points
        points: [[2018.499, 81.2, 6.4], [2018.554, 74.5, 8.1], [2018.639, 90.3, 6.1], [2018.852, 105.6, 5.4], [2018.959, 47.5, 15.3], [2018.99, 8.7, 10.7], [2019.082, -19.9, 12.5], [2019.434, 3.8, 8.0], [2019.602, 4.5, 5.7], [2019.658, 6.9, 5.1], [2019.759, -5.1, 11.2], [2019.871, 19.5, 18.6], [2019.983, 7.4, 6.8], [2020.035, 5.3, 8.3], [2020.122, 4.2, 16.5], [2020.471, -5.2, 11.4], [2020.565, -2.2, 6.1], [2020.646, 1.6, 7.6], [2020.72, 0.4, 9.3], [2020.796, 15.8, 8.9], [2020.886, 1.5, 7.6], [2021.009, 14.5, 8.6], [2021.108, 33.3, 7.7], [2021.545, 44.3, 8.7], [2021.607, 48.5, 8.7], [2021.719, 45.7, 5.7], [2021.776, 46.9, 9.7], [2021.893, 47.0, 8.0], [2022.562, 11.0, 5.8], [2022.647, 36.3, 5.7], [2022.74, 43.8, 8.5], [2022.751, 47.7, 9.4], [2022.862, 39.8, 14.4], [2022.967, 22.3, 7.3], [2023.549, 64.8, 5.2], [2023.625, 78.3, 9.3], [2023.71, 56.6, 6.8], [2023.799, 55.1, 8.3], [2023.853, 39.8, 7.0], [2023.942, 17.3, 10.0], [2024.102, 1.9, 10.4], [2024.495, -3.5, 8.5], [2024.594, 20.5, 9.5], [2024.675, -1.6, 5.3], [2024.828, -4.4, 6.6], [2024.925, -0.1, 14.5], [2025.053, -8.8, 10.8], [2025.487, -20.0, 13.0], [2025.653, 4.2, 5.5], [2025.745, -2.1, 7.0], [2025.795, -2.8, 10.4], [2025.965, -9.7, 7.1], [2026.07, -6.1, 11.6]]
      - label: "CFHT violet (CaHK)"
        color: "#6A3D9A"
        style: points
        points: [[2016.48, 68.0, 8], [2016.755, 100.0, 4], [2017.98, 60.0, 5], [2020.8, 11.5, 4], [2020.86, 20.5, 4], [2025.95, 0.0, 7]]
reproduce:
  command: "python3 findings/code/gaia-dr3-369294830145697664-m31-repeated-dust-fades/analyze.py"
  files:
    - path: findings/code/gaia-dr3-369294830145697664-m31-repeated-dust-fades/analyze.py
      label: "Averages by period from the brightness table"
    - path: findings/code/gaia-dr3-369294830145697664-m31-repeated-dust-fades/force8.py
      label: "Fixed-place ZTF brightness, with control stars"
    - path: findings/code/gaia-dr3-369294830145697664-m31-repeated-dust-fades/cfht8.py
      label: "CFHT photos against neighbours"
    - path: findings/code/gaia-dr3-369294830145697664-m31-repeated-dust-fades/v8lib.py
      label: "Functions of the vanished-star search"
    - path: findings/code/gaia-dr3-369294830145697664-m31-repeated-dust-fades/brightness_history.csv
      label: "Every brightness measurement used"
    - path: findings/code/gaia-dr3-369294830145697664-m31-repeated-dust-fades/las_cumbres.csv
      label: "Las Cumbres brightness by period, before and after scaling to 16 comparison stars"
    - path: findings/code/gaia-dr3-369294830145697664-m31-repeated-dust-fades/brightness_by_period.csv
      label: "ZTF averages per period"
  repo: null
  data_inputs: "ZTF images (IRSA); CFHT MegaCam CaHK photos 2006116, 2006117, 2007084, 2007085, 2539176, 2539177, 2541284, 2541285, 3253810 (CADC); Las Cumbres Observatory public photos, 2017 to 2025; Gaia DR3 epoch photometry (VizieR I/355/epphot); PTF light curves (IRSA); Pan-STARRS DR2 (MAST)"
credit:
  observed_by: "ZTF, CFHT, Las Cumbres Observatory, ESA Gaia, PTF, Pan-STARRS, Spitzer, WISE"
  measured_by: "Survey catalogues; Derek Gathright with Claude (ZTF, CFHT and Las Cumbres image measurements)"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter vanished-star hunt"
data:
  survey: "ZTF, CFHT, Las Cumbres, Gaia, PTF, Pan-STARRS"
  release: "ZTF public photos to mid 2026; Gaia DR3; Pan-STARRS DR2"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-23"
  sources:
    - "Skydex: every finding, by Gaia, LGGS and ZTF name and by position"
    - "VSX and Gaia DR3 variability tables: not listed"
    - "M31 R Coronae Borealis list (Tang et al. 2013); arXiv 2610.30276 (ZTF faders)"
    - "VizieR: every table whose sky coverage (CDS MOC server) includes the star, 360 in all, each queried alone; only B/assocdata/obscore failed"
    - "SIMBAD (CfA copy): listed as a variable star, one paper"
    - "Not checked: live TNS; Fink gave an empty answer"
  result: "No earlier report of the fades found. The source is catalogued: Vilardell et al. 2006 (J/A+A/459/321) list it as a variable with a period of 87.0 days and no eclipse type, from images around 2000; it is also in LGGS, in a yellow supergiant table (J/A+A/695/A226) and in a PHAT sample of dusty giants (Goldman 2022). Hughes et al. 2022 (J/A+A/668/A99) give a quasar probability of 0.90, outside their pure sample."
reported_to: "Star Hunter; no astronomical authority yet"
---

## Plain-language summary
A point of light toward the Andromeda galaxy keeps switching off. It shone for years, vanished within weeks in late 2018, came partway back, dipped again, and has been missing since early 2024. Warm dust glows at the same spot. That is what a rare kind of star does when it puffs out clouds of soot and hides behind them.

## Introduction
R Coronae Borealis stars are carbon-rich giants that fade suddenly when dust forms in front of them, then recover over months or years. Four are known or suspected in M31, with peak red magnitudes of about 19.5 to 20.5 (Tang et al. 2013). This star reaches 19.7.

## Methods
We averaged up to 14 recent red ZTF photos for each of seven camera quadrants around M31 and compared 173,245 Pan-STARRS stars with them. For this star we then fitted the light at its fixed position on 215 ZTF photos, together with its neighbours, so faint or absent light still counts. Zero is the middle ZTF level while it is dark. In CFHT photos we compared violet light with violet light from October 2016, using neighbours in the same photos. Las Cumbres photos were added up by period and measured at the star's fixed place; we divided them by 16 similar stars on the same photos. Their errors are the scatter of empty places and of those stars.

## Results
| When | ZTF red, % | ZTF green, % |
| --- | --- | --- |
| Aug-Nov 2018 | 99 +/- 3 | 98 +/- 5 |
| Dec 2018-Jan 2019 | 3 +/- 9 | 21 +/- 14 |
| Feb 2019-Aug 2020 | 3 +/- 2 | 2 +/- 2 |
| Sep-Dec 2020 | 22 +/- 3 | 9 +/- 5 |
| Jun-Oct 2021 | 58 +/- 3 | 46 +/- 4 |
| May-Jul 2022 | 24 +/- 5 | 11 +/- 6 |
| Oct-Nov 2022 | 60 +/- 7 | 42 +/- 9 |
| Dec 2022 | 18 +/- 4 | 22 +/- 8 |
| May-Oct 2023 | 64 +/- 3 | 63 +/- 4 |
| Nov 2023-Jan 2024 | 21 +/- 4 | 25 +/- 8 |
| Feb 2024-Jan 2026 | -1 +/- 1 | -2 +/- 2 |

The nine neighbours of similar brightness that we measured the same way stayed steady: none had a season below 82% of its usual red light. A second ZTF field (1735, a different chip) agrees, both bright and dark.

**Two other telescopes agree.**

| When | Telescope | Light, % |
| --- | --- | --- |
| Oct 2020 | CFHT violet | 12 +/- 4 |
| Nov 2020 | CFHT violet | 20 +/- 4 |
| late Jul 2023 | Las Cumbres red | 66 +/- 9 |
| 3-11 Dec 2023 | Las Cumbres red | -1 +/- 10 |
| Aug 2024-Dec 2025 | Las Cumbres red | -15 +/- 8 |
| Dec 2025 | CFHT violet | 0 +/- 7 |

CFHT is against October 2016. Against photos from 2017 and 2018 it gives 16 to 26% (+/- 10%) in late 2020 and 1 +/- 16% in December 2025. Las Cumbres is against autumn 2018, like ZTF. Its last value, below zero, means no light was seen and hints at a small background error.

**Is the latest fall a camera fault?** Three other lights toward M31 also went dark around January 2024 in ZTF, two of them on this camera quadrant, so we tested all four together. This star began to fall in October 2023, two months before the others, and Las Cumbres saw the fall separately. All 4,017 comparison stars on the quadrant kept over 60% of their light in summer 2024. We found no fault.

## Discussion
A collapsed star would not come back, and this one has, more than once. The drops take weeks and the returns take months, and green light was lower than red in 2021, as dust would give.

**It may still be a quasar.** One catalogue gives it a 90% quasar probability from Gaia data. Repeated losses of more than 95% of the light within weeks would be very unusual for a quasar, but that does not rule one out. Three of the drops came in November or December. Las Cumbres saw the 2023 one, so it is not a ZTF season effect, and three drops are too few to claim a yearly rhythm. The infrared history was too crowded to use.

One spectrum taken when the star is bright would decide: carbon bands and little hydrogen, or broad redshifted lines.
