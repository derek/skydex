---
id: spicy-108025-young-star-dark-and-calm-2022-2024
name: "SPICY 108025"
short_description: "A young star in Cygnus that went dark and stopped flickering from 2022 to 2024, then came back"
claim: "The young star candidate SPICY 108025 (Gaia DR3 2068367021812549888, a likely member of the cluster Collinder 419) flickered around r = 17.6 from 2018 to late 2021. By April 2022 it sat at r = 19.34, and it stayed there until late March 2024. Its own night-to-night flicker fell from 0.29 to 0.07 mag. The fade was 2.06 mag in g, 1.73 in r, 1.34 in i, 1.75 at 3.4 um and 1.89 at 4.6 um. In spring 2024 it recovered within about three months, and it is still about 0.5 mag below its old level. Dust in front of the star does not explain an infrared fade larger than the i-band fade. We read this as gas nearly ceasing to fall onto the star, with the hot dust close to it cooling at the same time. No spectrum from the dark spell is known to us."
claim_type: "new behaviour of a catalogued young star candidate (candidate)"
status: candidate
kind: young-stellar-object-variable-event
uat:
  - "Classical T Tauri stars"
  - "Stellar accretion"
  - "Protoplanetary disks"
  - "Young stellar objects"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/spicy-108025-young-star-dark-and-calm-2022-2024/ztf-r-before.webp"
      label: "ZTF red light, 2018 to 2019"
    - src: "findings/assets/spicy-108025-young-star-dark-and-calm-2022-2024/ztf-r-dark.webp"
      label: "ZTF red light, 2022 to 2023"
    - src: "findings/assets/spicy-108025-young-star-dark-and-calm-2022-2024/ztf-r-after.webp"
      label: "ZTF red light, October 2025"
  fov_arcsec: 50
  survey: auto
  blink_surveys: ["dss2"]
  scale_label: null
  figure: "findings/assets/spicy-108025-young-star-dark-and-calm-2022-2024/summary.webp"
  figure_caption: "Red photos before, during and after the dark spell; brightness by year in red light and at 3.4 um; light by colour in the three states against a bare small star."
coords:
  ra_deg: 304.649267
  dec_deg: 40.918871
  epoch_mjd: null
identifiers:
  - "SPICY 108025"
  - "Gaia DR3 2068367021812549888"
  - "2MASS J20183583+4055079"
  - "IPHAS J201835.83+405508.0"
  - "WISEA J201835.83+405507.9"
  - "TIC 12364917"
summary_rows:
  - label: before
    value: "g 18.95, r 17.61, i 16.84, 3.4 um 12.19, 4.6 um 11.69"
    dim: "medians, 2018 to September 2021 in visible light, 2014 to 2021 in the infrared"
  - label: dark spell
    value: "g 21.02, r 19.34, i 18.18, 3.4 um 13.94, 4.6 um 13.58"
    dim: "seen from April 2022 to late March 2024; the fade began by November 2021"
  - label: flicker
    value: "0.29 mag before, 0.07 dark, 0.21 after"
    dim: "red light, night to night, measuring error removed; 467, 160 and 108 nights"
  - label: return
    value: "r 19.4 in late March 2024, 18.2 by early June 2024, 18.12 median since"
    dim: "SPHEREx 2025 to 2026: 12.7 to 13.0 at 3.4 um, 11.9 to 12.2 at 4.6 um"
  - label: light left
    value: "within 40% of a bare M0 star from g to 3.4 um, 1.75 times that star at 4.6 um"
    dim: "dust set to the cluster's A_V of 2.37; the star type is assumed"
  - label: light lost
    value: "infrared part has the colour of a body at about 1,560 K"
    dim: "close to the temperature where dust evaporates"
  - label: earlier
    value: "strong H-alpha emission in IPHAS photometry and in Gaia's low-resolution spectra"
  - label: distance
    value: "about 1,000 pc and about 5 million years old, as a member of Collinder 419"
    dim: "membership from Hunt and Reffert"
  - label: control
    value: "503 neighbours changed by at most 0.39 mag at 3.4 um; 62 ZTF neighbour curves by at most 0.09 mag"
  - label: how unusual
    value: "4 of 168 other strongly variable young stars had a similar long drop at 4.6 um"
  - label: what it needs
    value: "a spectrum now, and a quick one if it goes dark again"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Magnitude"
    invert_y: true
    series:
      - label: "ZTF green light (18-day medians)"
        color: "#0072B2"
        style: points
        points: [[2018.244, 18.55], [2018.319, 18.86], [2018.351, 18.42], [2018.404, 18.20], [2018.450, 18.72], [2018.499, 18.93], [2018.546, 19.22], [2018.596, 18.80], [2018.651, 18.83], [2018.699, 19.33], [2018.738, 18.82], [2018.853, 18.86], [2018.963, 19.00], [2018.996, 19.46], [2019.203, 18.52], [2019.266, 19.16], [2019.309, 19.10], [2019.337, 18.91], [2019.411, 19.01], [2019.445, 19.21], [2019.503, 18.92], [2019.545, 19.05], [2019.601, 19.13], [2019.649, 19.05], [2019.688, 19.03], [2019.764, 18.64], [2019.796, 18.83], [2019.844, 18.88], [2019.885, 19.35], [2019.961, 18.96], [2020.032, 18.86], [2020.255, 18.92], [2020.312, 18.80], [2020.350, 18.80], [2020.397, 18.65], [2020.446, 18.50], [2020.509, 18.69], [2020.549, 18.91], [2020.599, 19.03], [2020.659, 18.95], [2020.714, 18.87], [2020.742, 18.81], [2020.799, 18.82], [2020.842, 19.15], [2020.900, 18.65], [2020.952, 18.92], [2021.166, 18.52], [2021.258, 19.27], [2021.295, 19.24], [2021.339, 18.72], [2021.404, 19.20], [2021.454, 19.11], [2021.508, 19.02], [2021.549, 18.95], [2021.604, 19.07], [2021.642, 19.01], [2021.697, 19.30], [2021.752, 19.15], [2021.793, 19.21], [2021.853, 19.57], [2021.896, 20.16], [2022.267, 21.07], [2022.404, 21.02], [2022.434, 20.96], [2022.502, 20.95], [2022.562, 21.41], [2022.617, 20.47], [2022.658, 20.97], [2022.711, 21.10], [2022.734, 20.92], [2022.819, 20.93], [2022.830, 21.08], [2023.302, 21.31], [2023.414, 20.96], [2023.465, 21.18], [2023.499, 20.98], [2023.559, 21.40], [2023.646, 20.78], [2023.682, 21.33], [2023.764, 21.00], [2023.802, 21.31], [2023.850, 20.95], [2024.268, 20.25], [2024.304, 20.69], [2024.334, 20.13], [2024.402, 19.94], [2024.454, 19.92], [2024.490, 20.02], [2024.539, 19.74], [2024.588, 19.58], [2024.654, 19.70], [2024.681, 19.59], [2024.753, 19.72], [2024.797, 19.56], [2024.852, 19.64], [2024.901, 19.59], [2024.968, 19.73], [2025.175, 19.78], [2025.214, 19.84], [2025.259, 19.46], [2025.293, 19.52], [2025.362, 19.81], [2025.391, 19.61], [2025.459, 19.80], [2025.500, 19.72], [2025.541, 19.64], [2025.601, 19.80], [2025.661, 19.79], [2025.691, 19.42], [2025.762, 19.58], [2025.795, 19.53]]
      - label: "ZTF red light (18-day medians)"
        color: "#D55E00"
        style: points
        points: [[2018.269, 17.36], [2018.283, 17.42], [2018.361, 17.13], [2018.406, 17.05], [2018.449, 17.43], [2018.497, 17.56], [2018.551, 17.85], [2018.595, 17.51], [2018.650, 17.44], [2018.697, 17.78], [2018.736, 17.50], [2018.853, 17.43], [2018.896, 17.62], [2018.968, 17.79], [2019.269, 17.65], [2019.296, 17.61], [2019.340, 17.76], [2019.413, 17.62], [2019.452, 17.86], [2019.500, 17.55], [2019.548, 17.67], [2019.603, 17.80], [2019.649, 17.77], [2019.687, 17.65], [2019.758, 17.56], [2019.805, 17.54], [2019.843, 17.55], [2019.903, 17.65], [2019.966, 17.81], [2020.013, 17.67], [2020.175, 17.87], [2020.260, 17.60], [2020.301, 17.43], [2020.353, 17.47], [2020.402, 17.61], [2020.449, 17.32], [2020.503, 17.40], [2020.555, 17.70], [2020.598, 17.75], [2020.654, 17.55], [2020.708, 17.51], [2020.741, 17.42], [2020.796, 17.61], [2020.861, 17.67], [2020.897, 17.47], [2020.946, 17.37], [2020.990, 17.99], [2021.166, 17.22], [2021.216, 17.67], [2021.251, 17.83], [2021.295, 17.79], [2021.350, 17.67], [2021.404, 17.87], [2021.448, 17.68], [2021.508, 17.68], [2021.549, 17.57], [2021.601, 17.70], [2021.653, 17.35], [2021.697, 17.83], [2021.746, 17.66], [2021.790, 17.96], [2021.851, 18.13], [2021.894, 18.58], [2022.261, 19.29], [2022.300, 19.34], [2022.353, 19.35], [2022.398, 19.39], [2022.442, 19.27], [2022.497, 19.24], [2022.546, 19.34], [2022.606, 19.33], [2022.647, 19.32], [2022.682, 19.21], [2022.742, 19.30], [2022.794, 19.29], [2022.853, 19.33], [2022.901, 19.38], [2022.972, 19.08], [2023.195, 19.35], [2023.252, 19.34], [2023.302, 19.41], [2023.356, 19.33], [2023.395, 19.33], [2023.456, 19.44], [2023.493, 19.39], [2023.545, 19.38], [2023.605, 19.39], [2023.655, 19.33], [2023.704, 19.35], [2023.741, 19.33], [2023.794, 19.37], [2023.843, 19.34], [2023.937, 19.38], [2024.214, 19.29], [2024.249, 18.98], [2024.306, 18.66], [2024.339, 18.45], [2024.408, 18.24], [2024.454, 18.21], [2024.495, 18.26], [2024.547, 18.08], [2024.597, 18.05], [2024.651, 18.12], [2024.693, 18.07], [2024.753, 18.10], [2024.793, 17.86], [2024.861, 18.17], [2024.891, 18.22], [2024.953, 18.16], [2024.990, 18.04], [2025.175, 18.32], [2025.220, 18.21], [2025.262, 17.95], [2025.303, 18.17], [2025.352, 17.99], [2025.399, 18.32], [2025.445, 18.12], [2025.500, 18.16], [2025.552, 18.13], [2025.604, 18.18], [2025.658, 18.11], [2025.691, 17.97], [2025.751, 18.14], [2025.798, 18.17]]
      - label: "NEOWISE 3.4 um"
        color: "#009E73"
        style: points
        points: [[2014.372, 12.29], [2014.869, 11.93], [2015.370, 12.34], [2015.852, 12.10], [2016.367, 12.19], [2016.836, 12.38], [2017.365, 11.83], [2017.825, 12.15], [2018.370, 11.77], [2018.818, 12.50], [2019.367, 12.21], [2019.815, 11.92], [2020.366, 12.04], [2020.818, 12.38], [2021.369, 12.35], [2021.817, 12.55], [2022.400, 14.02], [2022.800, 13.89], [2023.400, 13.88], [2023.800, 13.88], [2024.370, 12.96]]
      - label: "NEOWISE 4.6 um"
        color: "#8A4F7D"
        style: points
        points: [[2014.372, 11.77], [2014.869, 11.34], [2015.370, 11.86], [2015.852, 11.54], [2016.367, 11.69], [2016.836, 11.88], [2017.365, 11.25], [2017.825, 11.62], [2018.370, 11.18], [2018.818, 11.91], [2019.367, 11.73], [2019.815, 11.25], [2020.366, 11.44], [2020.818, 11.83], [2021.369, 11.82], [2021.817, 12.05], [2022.400, 13.54], [2022.800, 13.53], [2023.400, 13.61], [2023.800, 13.63], [2024.370, 12.41]]
      - label: "SPHEREx 3.4 um"
        color: "#666666"
        style: points
        points: [[2025.417, 12.81], [2025.830, 12.72], [2026.837, 12.95]]
      - label: "SPHEREx 4.6 um"
        color: "#E69F00"
        style: points
        points: [[2025.368, 12.09], [2025.782, 12.18], [2026.374, 11.90], [2026.786, 12.15]]
reproduce:
  command: "python3 findings/code/spicy-108025-young-star-dark-and-calm-2022-2024/recheck.py"
  files:
    - path: findings/code/spicy-108025-young-star-dark-and-calm-2022-2024/recheck.py
      label: "Recomputes the numbers from the tables beside it"
    - path: findings/code/spicy-108025-young-star-dark-and-calm-2022-2024/three_states.csv
      label: "Brightness before, during and after the dark spell"
    - path: findings/code/spicy-108025-young-star-dark-and-calm-2022-2024/star_ztf_by_night.csv
      label: "The star in ZTF, night by night, 2018 to 2025"
    - path: findings/code/spicy-108025-young-star-dark-and-calm-2022-2024/star_wise_by_visit.csv
      label: "The star in NEOWISE by visit, 2014 to 2024"
    - path: findings/code/spicy-108025-young-star-dark-and-calm-2022-2024/star_spherex_by_season.csv
      label: "The star in SPHEREx by season"
    - path: findings/code/spicy-108025-young-star-dark-and-calm-2022-2024/star_spherex_by_image.csv
      label: "The star in 504 SPHEREx images, 0.74 to 5.0 um"
    - path: findings/code/spicy-108025-young-star-dark-and-calm-2022-2024/light_by_colour.csv
      label: "Light by colour before and during the dark spell, and the bare star model"
    - path: findings/code/spicy-108025-young-star-dark-and-calm-2022-2024/neighbour_stars_wise.csv
      label: "Neighbour stars in NEOWISE"
    - path: findings/code/spicy-108025-young-star-dark-and-calm-2022-2024/neighbour_stars_ztf.csv
      label: "Neighbour stars in ZTF"
    - path: findings/code/spicy-108025-young-star-dark-and-calm-2022-2024/other_variable_young_stars.csv
      label: "Largest four-visit drop of 168 other variable young stars"
    - path: findings/code/spicy-108025-young-star-dark-and-calm-2022-2024/older_brightness.csv
      label: "2MASS, UKIDSS, Spitzer and Pan-STARRS magnitudes"
    - path: findings/code/spicy-108025-young-star-dark-and-calm-2022-2024/closer_look_25.py
      label: "The closer look, step by step"
    - path: findings/code/spicy-108025-young-star-dark-and-calm-2022-2024/wst.py
      label: "Downloads the NEOWISE pictures"
    - path: findings/code/spicy-108025-young-star-dark-and-calm-2022-2024/spall.py
      label: "Finds the SPHEREx images"
    - path: findings/code/spicy-108025-young-star-dark-and-calm-2022-2024/spfit25.py
      label: "Fits the star in SPHEREx images"
    - path: findings/code/spicy-108025-young-star-dark-and-calm-2022-2024/hunt3.py
      label: "Catalogue readers and the fitting code"
  repo: null
  data_inputs: "ZTF light curves and pictures; NEOWISE single exposures; SPHEREx images; 2MASS, UKIDSS, Spitzer, Pan-STARRS, IPHAS and cluster catalogues (VizieR); Gaia DR3 and DR4"
credit:
  observed_by: "ZTF, WISE/NEOWISE, SPHEREx, 2MASS, UKIDSS, Spitzer, Pan-STARRS, IPHAS, Gaia"
  measured_by: "Survey catalogues; fits on stacked NEOWISE pictures and SPHEREx images by the finders"
  found_by: "The star is in many catalogues, as a young star and once as a planetary nebula candidate. Its dark spell: Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter vanishedstar hunt"
data:
  survey: "ZTF, NEOWISE, SPHEREx, 2MASS, UKIDSS, Spitzer, Pan-STARRS, IPHAS, Gaia"
  release: "ZTF to late 2025; NEOWISE to 2024; SPHEREx quick release, April 2025 to November 2026; Gaia DR3 and DR4"
  usage_rules: "Public archival data; cite each survey"
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: every finding, by name"
    - "SIMBAD (mirror): four papers, 2009 to 2022, all before or at the start of the dark spell"
    - "VizieR: 225 catalogue tables, and VSX"
    - "Gaia Science Alerts; Gaia DR3 variable stars and orbits"
    - "arXiv 2501.03929 on eruptive young stars in Cygnus X: not in it"
    - "OpenAlex, Zenodo and web searches by name"
  result: "The star is catalogued as a variable, H-alpha emitting young star candidate. No report of the dark spell was found."
reported_to: "Star Hunter report 223; no astronomical authority yet"
---

## Plain-language summary
Young stars grow by pulling in gas from a disc around them. The falling gas makes them bright and restless, and it heats the dust nearby. For two years this young star turned dark and calm, and its warm dust faded at the same time. Then the light, the flicker and the warm glow all returned. It looks as if the supply of gas nearly stopped and then started again.

## Introduction
SPICY 108025 is listed as a young star with a disc, and as a likely member of the cluster Collinder 419, about 5 million years old. Strong hydrogen emission shows that gas was falling onto it. A long pause in that infall is a chance to see the bare star, and to watch how the inner disc reacts.

## Methods
The star came from a comparison of NEOWISE star lists of 2014 and 2024. We took nightly medians of ZTF, and medians of each NEOWISE visit. NEOWISE's list no longer has the star in 2022 and 2023, so we stacked the public pictures and fitted it there. We fitted 504 SPHEREx images from 2025 and 2026. The bare star uses published colours of an M0 star, dimmed by the cluster's dust and scaled to the dark red light only.

## Results
- **Everything fell together.** Visible light, flicker and the 3.4 and 4.6 um glow all dropped between late 2021 and spring 2022, and all rose in 2024.
- **Middle colours fell least.** The fade was smallest in i, where the star itself gives most of the light.
- **Nearly bare.** From g to 3.4 um the dark light is close to that of a small star alone. Some dust glow is left at 4.6 um.
- **Not fully back.** Red light is still about 0.5 mag below its old level.
- **Controls.** Hundreds of neighbours did not share the change, and three telescopes saw it.

## Discussion
**Ordinary dust in front: excluded as the only cause.** It fits g, r and i, but it would dim 4.6 um by only about 0.1 mag, and 1.89 was seen.

**A thick cover over the star and its inner disc: unlikely.** It would dim every colour alike. The 4.6 um fade is larger than the i fade by 0.55 +- 0.2 mag, and light leaking past such a cover should still flicker. A mix of a cover and weaker infall is not excluded.

**A measuring fault: unlikely.** Neighbours stayed level.

**Weak points.** There is no spectrum from the dark spell. The star's type is assumed. The infrared dark level comes from faint fits with errors near 0.2 mag, and the i level from three pictures. The behaviour is not unique among very variable young stars.

## Open questions
- Did H-alpha emission vanish during the dark spell?
- What stopped the gas: a gap in the disc, a companion, or a change in the star's magnetic field?
- Will it happen again?
