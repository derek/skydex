---
id: gaia-dr3-4156421787156742912-hot-star-lost-disc
name: "Gaia DR3 4156421787156742912"
short_description: "A hot star in Scutum that seems to have lost its whole disc of gas between 2020 and 2024"
claim: "The hot star Gaia DR3 4156421787156742912 (2MASS J18361410-0839325, G 12.7) had a strong infrared excess in 2004 to 2006 (Spitzer), 2010 and 2014 to 2020 (WISE). From early 2021 to April 2024 it faded by 2.30 mag at 3.4 um and 2.68 mag at 4.6 um, which leaves 11.9% and 8.5% of the light. Visible light faded first, by 0.58 mag in g and 0.89 mag in r, half of it by 2020.2 and 2020.8, and the star became bluer. The light that is left follows a bare hot star behind 5.2 mag of dust from 0.47 to 4.6 um. The lost light has the smooth slope of hot gas, not of warm dust. We read this as a Be-type star that lost nearly all of its gas disc. No spectrum since the fade is known to us."
claim_type: "new behaviour of a catalogued emission-line star (candidate)"
status: candidate
kind: variable-star-candidate
uat:
  - "Be stars"
  - "Circumstellar disks"
  - "Emission line stars"
  - "Infrared excess"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/gaia-dr3-4156421787156742912-hot-star-lost-disc/wise-w2-2010.webp"
      label: "WISE 4.6 um, 2010"
    - src: "findings/assets/gaia-dr3-4156421787156742912-hot-star-lost-disc/wise-w2-2020.webp"
      label: "NEOWISE 4.6 um, 2020"
    - src: "findings/assets/gaia-dr3-4156421787156742912-hot-star-lost-disc/wise-w2-2024.webp"
      label: "NEOWISE 4.6 um, 2024"
  fov_arcsec: 110
  survey: auto
  blink_surveys: ["dss2"]
  scale_label: null
  figure: "findings/assets/gaia-dr3-4156421787156742912-hot-star-lost-disc/summary.webp"
  figure_caption: "Light by year in four colours; light by colour before and after the fade; the light that was lost, against hot gas and warm dust; and the largest WISE change of this star against 3,300 published Be transition stars."
coords:
  ra_deg: 279.0587375
  dec_deg: -8.6590782
  epoch_mjd: null
identifiers:
  - "Gaia DR3 4156421787156742912"
  - "2MASS J18361410-0839325"
  - "WISEA J183614.09-083932.6"
  - "ZTF18abqidgz"
  - "TIC 5183589"
summary_rows:
  - label: before
    value: "3.4 um 7.68 (2010), 7.84 to 7.89 (2014 to 2017), 7.64 (median 2018 to 2020)"
    dim: "Spitzer 3.6 um 7.82 in 2004 to 2006"
  - label: infrared drop
    value: "3.4 um 7.97 (2021.2), 8.18 (2022.2), 9.09 (2022.7), 9.67 (2023.2), 9.95 (2024.2)"
    dim: "4.6 um went from 7.31 to 9.99"
  - label: visible drop
    value: "g 15.01 to 15.59, r 12.90 to 13.78"
    dim: "level since 2024; g-r went from 2.11 to 1.81"
  - label: order
    value: "half of the fade was over by 2020.2 in g, 2020.8 in r, 2022.3 at 3.4 um and 2022.5 at 4.6 um"
  - label: now
    value: "10.09 at 3.4 um and 10.02 at 4.6 um"
    dim: "319 SPHEREx images, September 2025 to October 2026"
  - label: light left
    value: "matches a 16,000 K star behind 5.2 mag of dust within 0.09 mag in seven bands"
    dim: "dust 4.6 to 5.6 mag for 10,000 to 25,000 K; the cluster gives 5.03"
  - label: light lost
    value: "goes as wavelength^-0.47 from 0.47 to 4.6 um after correction"
    dim: "dust at 1,500 K would give 0.25 mJy in r, against 720 mJy"
  - label: comparison
    value: "largest change 2.36 at 3.4 um and 2.73 at 4.6 um"
    dim: "largest of 3,300 published Be transition stars: 2.12 and 2.48"
  - label: emission before
    value: "H-alpha in emission: VPHAS+ photometry of 2012 and Gaia low-resolution spectra of 2014 to 2017"
  - label: distance
    value: "2,868 pc, about 50 million years old (22 to 97), if in the cluster CWNU 1388"
    dim: "membership from Hunt and Reffert"
  - label: control
    value: "428 neighbours changed by at most 0.40 mag at 3.4 um; 14 by at most 0.04 mag in ZTF"
  - label: what it needs
    value: "one spectrum with H-alpha"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Magnitude"
    invert_y: true
    series:
      - label: "ZTF green light"
        color: "#0072B2"
        style: points
        points: [[2018.244, 14.98], [2018.439, 15.01], [2018.673, 15.01], [2019.430, 15.03], [2019.613, 15.07], [2019.807, 15.12], [2020.249, 15.29], [2020.375, 15.26], [2020.559, 15.28], [2020.782, 15.34], [2021.237, 15.41], [2021.418, 15.42], [2021.620, 15.42], [2021.790, 15.43], [2022.376, 15.47], [2022.636, 15.53], [2022.783, 15.53], [2023.195, 15.52], [2023.392, 15.56], [2023.652, 15.58], [2023.785, 15.58], [2024.216, 15.60], [2024.397, 15.59], [2024.596, 15.59], [2024.793, 15.58], [2025.216, 15.55], [2025.392, 15.58], [2025.612, 15.59], [2025.785, 15.59]]
      - label: "ZTF red light"
        color: "#D55E00"
        style: points
        points: [[2018.434, 12.89], [2018.543, 12.91], [2019.438, 12.89], [2019.580, 12.92], [2019.847, 12.94], [2020.123, 13.05], [2020.443, 13.12], [2020.547, 13.14], [2020.872, 13.29], [2021.131, 13.33], [2021.403, 13.35], [2021.632, 13.40], [2021.866, 13.39], [2022.134, 13.44], [2022.420, 13.50], [2022.628, 13.62], [2022.868, 13.65], [2023.132, 13.64], [2023.395, 13.71], [2023.597, 13.75], [2023.859, 13.75], [2024.123, 13.77], [2024.386, 13.77], [2024.624, 13.79], [2024.790, 13.75], [2025.224, 13.77], [2025.407, 13.78], [2025.604, 13.78], [2025.768, 13.78]]
      - label: "WISE 3.4 um"
        color: "#009E73"
        style: points
        points: [[2010.240, 7.68], [2014.250, 7.81], [2014.742, 7.85], [2015.241, 7.86], [2015.733, 7.89], [2016.238, 7.88], [2016.715, 7.88], [2017.243, 7.86], [2017.702, 7.84], [2018.240, 7.58], [2018.689, 7.70], [2019.245, 7.66], [2019.694, 7.64], [2020.242, 7.62], [2020.691, 7.63], [2021.239, 7.97], [2021.688, 8.01], [2022.244, 8.18], [2022.693, 9.09], [2023.241, 9.67], [2023.690, 9.82], [2024.238, 9.95]]
      - label: "WISE 4.6 um"
        color: "#8A4F7D"
        style: points
        points: [[2010.240, 7.28], [2014.250, 7.45], [2014.742, 7.48], [2015.241, 7.51], [2015.733, 7.55], [2016.238, 7.55], [2016.715, 7.54], [2017.243, 7.54], [2017.702, 7.48], [2018.240, 7.30], [2018.689, 7.38], [2019.245, 7.33], [2019.694, 7.33], [2020.242, 7.28], [2020.691, 7.26], [2021.239, 7.45], [2021.688, 7.47], [2022.244, 7.59], [2022.693, 8.62], [2023.241, 9.48], [2023.690, 9.75], [2024.238, 9.99]]
      - label: "Spitzer 3.6 um"
        color: "#666666"
        style: points
        points: [[2005.0, 7.82]]
      - label: "SPHEREx, 4.6 um"
        color: "#E69F00"
        style: points
        points: [[2026.2, 10.02]]
reproduce:
  command: "python3 findings/code/gaia-dr3-4156421787156742912-hot-star-lost-disc/recheck.py"
  files:
    - path: findings/code/gaia-dr3-4156421787156742912-hot-star-lost-disc/recheck.py
      label: "Recomputes the numbers from the tables beside it"
    - path: findings/code/gaia-dr3-4156421787156742912-hot-star-lost-disc/star_wise_by_visit.csv
      label: "The star in WISE and NEOWISE, 22 visits, 2010 to 2024"
    - path: findings/code/gaia-dr3-4156421787156742912-hot-star-lost-disc/star_ztf_by_quarter.csv
      label: "The star in ZTF, by quarter year, 2018 to 2025"
    - path: findings/code/gaia-dr3-4156421787156742912-hot-star-lost-disc/star_spherex_by_image.csv
      label: "The star in 319 SPHEREx images, 0.74 to 5.0 um"
    - path: findings/code/gaia-dr3-4156421787156742912-hot-star-lost-disc/light_lost_by_colour.csv
      label: "Light before and after the fade, light lost, and the bare star fit"
    - path: findings/code/gaia-dr3-4156421787156742912-hot-star-lost-disc/other_brightness.csv
      label: "2MASS, DENIS, Spitzer and VPHAS+ magnitudes"
    - path: findings/code/gaia-dr3-4156421787156742912-hot-star-lost-disc/neighbour_stars_wise.csv
      label: "428 neighbour stars in WISE"
    - path: findings/code/gaia-dr3-4156421787156742912-hot-star-lost-disc/neighbour_stars_ztf.csv
      label: "Neighbour stars in ZTF"
    - path: findings/code/gaia-dr3-4156421787156742912-hot-star-lost-disc/published_list_peak_to_peak.csv
      label: "Largest WISE change of 3,300 published Be transition stars"
    - path: findings/code/gaia-dr3-4156421787156742912-hot-star-lost-disc/closer_look_24.py
      label: "The closer look, step by step"
    - path: findings/code/gaia-dr3-4156421787156742912-hot-star-lost-disc/nw24.py
      label: "Downloads the WISE pictures"
    - path: findings/code/gaia-dr3-4156421787156742912-hot-star-lost-disc/spfit24.py
      label: "Fits the star in SPHEREx images"
    - path: findings/code/gaia-dr3-4156421787156742912-hot-star-lost-disc/sphx_get.py
      label: "Downloads the SPHEREx cut-outs"
    - path: findings/code/gaia-dr3-4156421787156742912-hot-star-lost-disc/sp23.py
      label: "The Spitzer against NEOWISE search that found the star"
    - path: findings/code/gaia-dr3-4156421787156742912-hot-star-lost-disc/gone.py
      label: "NEOWISE yearly comparison used by the search"
    - path: findings/code/gaia-dr3-4156421787156742912-hot-star-lost-disc/hunt3.py
      label: "Catalogue readers"
  repo: null
  data_inputs: "WISE and NEOWISE single exposures, ZTF light curves, SPHEREx images, Spitzer GLIMPSE (IRSA and public copies); 2MASS, DENIS, VPHAS+ and cluster catalogues (VizieR); Gaia DR3 and DR4; the star list and light curves behind arXiv 2611.02450 (China-VO)"
credit:
  observed_by: "WISE/NEOWISE, ZTF, SPHEREx, Spitzer, 2MASS, DENIS, VPHAS+, Gaia"
  measured_by: "Survey catalogues; SPHEREx fits by the finders"
  found_by: "The star is in many catalogues, some as a young star candidate. Its fade: Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter vanishedstar hunt"
data:
  survey: "WISE, NEOWISE, ZTF, SPHEREx, Spitzer, 2MASS, DENIS, VPHAS+, Gaia"
  release: "NEOWISE to 2024; ZTF to late 2025; SPHEREx quick release, September 2025 to October 2026; Gaia DR3 and DR4"
  usage_rules: "Public archival data; cite each survey, and arXiv 2611.02450 for the comparison stars"
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: every finding, by name and position"
    - "VizieR: 178 catalogue tables, and VSX"
    - "Gaia DR3 variable stars; Gaia DR3 and DR4 orbits"
    - "The Be star list of J/A+A/682/A59 (2024) and the 3,300 Be transition stars of arXiv 2611.02450 (2026): the star is in neither"
    - "OpenAlex, Zenodo and web searches by name"
    - "Couldn't check: SIMBAD (no answer)"
  result: "The star is catalogued, with H-alpha emission and as a young star candidate. No report of its fade was found."
reported_to: "Star Hunter report 213; no astronomical authority yet"
---

## Plain-language summary
Some hot stars spin so fast that they throw gas into a disc around themselves. The disc glows in the infrared. This star had such a glow whenever infrared telescopes looked from 2004 to 2020. Then the visible light sank, and about two years later the infrared light collapsed. Now only the star itself seems to be left. The gas disc has probably drained away, starting near the star.

## Introduction
Be stars are hot, fast-spinning stars with discs of gas that come and go. A full loss of the disc is a chance to weigh and time how gas moves through it. This star has been listed as a young star candidate because of its infrared glow. It is also a likely member of the cluster CWNU 1388, about 50 million years old, which is too old for a newborn star.

## Methods
We found it by comparing Spitzer stars of 2004 to 2009 with NEOWISE in 2024. We then took the middle value of each WISE visit and each quarter year of ZTF, and fitted the star in 319 SPHEREx images. Light lost is the level before minus the level after, corrected with the dust law of Wang and Chen (2019). The amount of dust comes from fitting a bare hot star to the light that is left.

## Results
- **Order.** Visible light faded in 2020 and the infrared mostly in 2022. Visible glow comes from the inner disc and infrared from further out, so the disc seems to have cleared from the inside.
- **Bare star.** After the fade, seven bands from 0.47 to 4.6 um match a hot star within 0.09 mag, with no infrared excess left.
- **Hot gas.** The lost light falls smoothly from visible to infrared. Dust hot enough to survive gives almost no visible light.
- **Size.** Its largest WISE change exceeds that of all 3,300 stars on a published list of Be transition stars.
- **Controls.** 428 neighbours in WISE and 14 in ZTF did not share the fade. ZTF, WISE and SPHEREx see it independently.

## Discussion
**Dust moving in front: excluded.** The star became bluer, and the fade was deepest in the infrared. Dust does the opposite.

**Loss of a dusty disc around a young star: unlikely.** Dust can't explain the visible light that was lost, and the cluster age argues against a newborn star. Gas and a little dust together are not excluded.

**A measuring fault: unlikely.** Three telescopes agree. The star was slightly overexposed in WISE before the fade, but Spitzer gave the same level.

**Weak points.** There is no spectrum since the fade. The 1 to 2.5 um level before it comes from 1999. SPHEREx shows no clear hydrogen lines, but its resolution is too low to exclude weak ones. The star temperature is assumed, not measured. The comparison list was chosen by its own rules, so larger drops may exist elsewhere. If the star is not in the cluster, its age and distance are open.

## Open questions
- Is H-alpha now in absorption, as a bare star would show?
- Will the disc come back, and does visible light then rise first?
- How fast did the gas drain, and does the star have a companion?
