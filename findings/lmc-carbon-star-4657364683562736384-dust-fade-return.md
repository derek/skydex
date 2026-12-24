---
id: lmc-carbon-star-4657364683562736384-dust-fade-return
name: "Gaia DR4 4657364683562736384"
short_description: "A steady carbon star in the Large Magellanic Cloud lost about 95% of its visible light by 2020, then mostly came back"
claim: "Deep fade and recovery of the known LMC carbon star KDM2001 6639 (OGLE-LMC-LPV-87824): Gaia G went from a median 15.27 before 2018 to 18.47 in mid 2019, SkyMapper r from 15.59 (December 2014) to 19.02 +/- 0.04 (16 September 2020), and TESS shows it back at 63 to 92% of its old light in 2025. NEOWISE W2 rose from 10.36 to 9.41 between 2014 and 2022, which points to newly formed dust. The likely class is a DY Persei or R Coronae Borealis type decline. No spectrum from the fade exists."
claim_type: "new behaviour of a catalogued variable star (candidate)"
status: candidate
kind: variable-star-candidate
uat:
  - "Carbon stars"
  - "R Coronae Borealis variable stars"
  - "Large Magellanic Cloud"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/lmc-carbon-star-4657364683562736384-dust-fade-return/skymapper-2014.webp"
      label: "SkyMapper r, 20 December 2014"
    - src: "findings/assets/lmc-carbon-star-4657364683562736384-dust-fade-return/skymapper-2019.webp"
      label: "SkyMapper r, 23 October 2019"
    - src: "findings/assets/lmc-carbon-star-4657364683562736384-dust-fade-return/skymapper-2020.webp"
      label: "SkyMapper r, 16 September 2020"
  fov_arcsec: 60
  survey: auto
  blink_surveys: ["dss2"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 88.304580
  dec_deg: -70.295846
  epoch_mjd: null
identifiers:
  - "Gaia DR4 4657364683562736384"
  - "Gaia DR3 4657364683562736384"
  - "OGLE-LMC-LPV-87824"
  - "2MASS J05531306-7017451"
  - "TIC 31316116"
summary_rows:
  - label: before
    value: "G 15.27 (median 2014 to 2017), R about 15.3 to 15.5 on plates of 1975 to 1987"
    dim: "small pulsations only; OGLE-III lists periods of 841, 117 and 226 days"
  - label: fade
    value: "G 15.59 (March 2018), 16.83 (July 2018), 18.47 (mid 2019)"
    dim: "3.2 mag, about 5% of the light left"
  - label: darkest
    value: "r 19.02, i 17.91 and z 17.18 in September 2020"
    dim: "SkyMapper DR4; 3.2 to 3.4 mag below 2014"
  - label: return
    value: "TESS: about 0% in 2020, 10 to 17% in 2021, 44 to 61% in 2023, 63 to 92% in 2025"
    dim: "crowded field, errors of 3 to 7%; SPHEREx at 0.9 um gives 74 to 84% from late 2025 to November 2026"
  - label: infrared
    value: "W1-W2 from 0.12 (2014) to 0.73 (2020); W2 brighter by 0.95 mag in 2022"
    dim: "NEOWISE; the rise began by 2017, before the visible fade"
  - label: control
    value: "five neighbours of like brightness stayed level in the same TESS fits"
    dim: "their mean scatter is 3 to 11%"
  - label: what it needs
    value: "a spectrum, and the OGLE-IV light curve"
    dim: "probably about G 15.5 now, easy for a 2 m telescope"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Light (% of the level before the fade)"
    invert_y: false
    series:
      - label: "Gaia G"
        color: "#222222"
        style: points
        points: [[2014.643, 96.1], [2014.643, 95.8], [2014.852, 104.3], [2015.019, 102.3], [2015.089, 110.6], [2015.184, 109.6], [2015.184, 109.9], [2015.356, 86.4], [2015.534, 106.3], [2015.618, 114.2], [2015.714, 113.4], [2015.714, 113.6], [2015.791, 109.3], [2015.886, 95.8], [2015.957, 90.1], [2016.052, 95.7], [2016.123, 94.6], [2016.218, 94.9], [2016.295, 96.7], [2016.295, 96.9], [2016.391, 84.8], [2016.391, 84.7], [2016.474, 84.8], [2016.474, 84.8], [2016.571, 97.5], [2016.824, 94.0], [2016.919, 98.5], [2016.990, 93.3], [2017.084, 104.5], [2017.085, 104.6], [2017.156, 117.4], [2017.157, 117.3], [2017.252, 104.7], [2017.510, 101.6], [2017.607, 104.6], [2017.607, 104.4], [2017.688, 104.2], [2017.688, 104.6], [2017.784, 102.8], [2017.858, 88.2], [2017.858, 88.6], [2017.953, 83.9], [2018.118, 85.5], [2018.118, 85.5], [2018.191, 74.3], [2018.191, 74.0], [2018.286, 58.7], [2018.286, 58.3], [2018.546, 23.7], [2018.642, 20.5], [2018.722, 16.4], [2018.723, 16.4], [2018.818, 14.2], [2018.986, 11.0], [2018.986, 11.2], [2019.151, 7.4], [2019.225, 6.9], [2019.225, 7.0], [2019.321, 5.6], [2019.402, 5.4], [2019.498, 5.2], [2019.562, 5.9], [2019.661, 6.1], [2019.738, 6.0], [2019.738, 6.2], [2019.833, 6.1], [2019.911, 5.6], [2019.911, 5.7]]
      - label: "DECam r"
        color: "#C0392B"
        style: points
        points: [[2014.123, 76.5], [2014.890, 100.0], [2017.588, 101.3], [2018.129, 79.8], [2018.195, 69.4], [2018.729, 14.7], [2018.732, 14.4], [2018.899, 12.2], [2018.975, 10.1], [2018.978, 10.0], [2018.986, 9.8], [2019.000, 9.4], [2019.112, 6.9], [2019.115, 6.8], [2019.188, 6.8], [2019.841, 5.6]]
      - label: "SkyMapper r"
        color: "#E69F00"
        style: points
        points: [[2014.969, 100.0], [2019.810, 5.9], [2019.813, 5.7], [2020.712, 4.2]]
      - label: "TESS"
        color: "#0072B2"
        style: points
        points: [[2018.604, 19.0], [2018.679, 20.4], [2018.840, 15.0], [2018.911, 15.1], [2019.054, 9.8], [2019.118, 9.3], [2019.194, 8.8], [2019.271, 5.8], [2019.347, 4.2], [2019.423, 1.3], [2020.543, 0.9], [2020.614, 1.6], [2020.688, 0.4], [2020.841, 4.2], [2020.926, 5.9], [2021.071, 10.1], [2021.138, 11.0], [2021.217, 9.6], [2021.290, 11.9], [2021.364, 15.4], [2021.442, 16.6], [2023.083, 55.8], [2023.154, 50.3], [2023.225, 48.6], [2023.299, 44.1], [2023.376, 49.2], [2023.534, 60.9], [2023.610, 56.7], [2023.688, 57.3], [2025.001, 80.1], [2025.077, 66.1], [2025.155, 63.3], [2025.235, 66.7], [2025.598, 79.6], [2025.670, 77.5], [2025.780, 79.4], [2025.935, 92.4]]
      - label: "SPHEREx 0.9 um"
        color: "#7B3F98"
        style: points
        points: [[2025.843, 80.9], [2026.019, 73.5], [2026.836, 83.9]]
      - label: "NEOWISE 4.6 um"
        color: "#8C564B"
        style: points
        points: [[2014.241, 100.0], [2014.253, 99.3], [2015.237, 114.9], [2015.253, 114.9], [2016.237, 120.0], [2016.256, 121.3], [2017.238, 151.6], [2017.254, 153.5], [2018.236, 157.6], [2018.252, 157.9], [2019.235, 178.6], [2019.254, 177.8], [2020.238, 190.9], [2020.253, 190.0], [2021.237, 212.8], [2021.257, 213.6], [2022.238, 241.2], [2022.254, 237.7], [2023.237, 206.4], [2023.252, 204.0], [2024.237, 207.0], [2024.256, 208.2]]
reproduce:
  command: "python3 findings/code/lmc-carbon-star-4657364683562736384-dust-fade-return/recheck.py"
  files:
    - path: findings/code/lmc-carbon-star-4657364683562736384-dust-fade-return/recheck.py
      label: "Recomputes the numbers from the tables and fetches the DECam rows again"
    - path: findings/code/lmc-carbon-star-4657364683562736384-dust-fade-return/brightness.csv
      label: "Every brightness used: Gaia, DECam, SkyMapper, TESS, NEOWISE, SPHEREx"
    - path: findings/code/lmc-carbon-star-4657364683562736384-dust-fade-return/tess_star_and_controls.csv
      label: "TESS light of the star and of five steady neighbours, 37 sectors"
    - path: findings/code/lmc-carbon-star-4657364683562736384-dust-fade-return/spherex_star.csv
      label: "SPHEREx brightness, image by image"
    - path: findings/code/lmc-carbon-star-4657364683562736384-dust-fade-return/gaia_faders_617.csv
      label: "The 617 stars that faded by more than 1.2 mag in the whole-sky Gaia search"
    - path: findings/code/lmc-carbon-star-4657364683562736384-dust-fade-return/gaia_field_stars.csv
      label: "Gaia stars used as the scene for the TESS and SPHEREx fits"
    - path: findings/code/lmc-carbon-star-4657364683562736384-dust-fade-return/gaia_dr4_scan.py
      label: "The whole-sky query on gaiadr4.vari_summary"
    - path: findings/code/lmc-carbon-star-4657364683562736384-dust-fade-return/tess_cutouts.py
      label: "Downloads the TESS cut-outs"
    - path: findings/code/lmc-carbon-star-4657364683562736384-dust-fade-return/tess_scene_fit.py
      label: "Fits the star and its neighbours in TESS images"
    - path: findings/code/lmc-carbon-star-4657364683562736384-dust-fade-return/spherex_fit.py
      label: "Fits the star and its neighbours in SPHEREx images"
    - path: findings/code/lmc-carbon-star-4657364683562736384-dust-fade-return/fit_spherex.py
      label: "Point-spread fit used by spherex_fit.py"
  repo: null
  data_inputs: "Gaia DR4 (ESA archive); NSC DR2 (Astro Data Lab); SkyMapper DR4; TESS cut-outs (MAST); NEOWISE and SPHEREx (public copies on Amazon); catalogues from VizieR; DSS plates (STScI)"
credit:
  observed_by: "ESA Gaia, DECam (Blanco), SkyMapper, NASA TESS, NEOWISE, SPHEREx"
  measured_by: "Survey catalogues; TESS and SPHEREx fits by the finders"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter vanishedstar hunt"
data:
  survey: "Gaia, SkyMapper, TESS, NEOWISE, SPHEREx, NSC"
  release: "Gaia DR4 (December 2026); SkyMapper DR4; TESS sectors 1 to 98; NEOWISE 2014 to 2024; SPHEREx quick release; NSC DR2"
  usage_rules: "Public archival data; cite the Gaia Collaboration, SkyMapper, TESS, NEOWISE, SPHEREx and the NOIRLab Source Catalog"
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: every finding, by name and identifier"
    - "VizieR: 213 catalogue tables whose sky coverage includes the star, all answered"
    - "VSX (VizieR copy); Gaia DR4 science alerts; two web searches; arXiv 2412.16393, 2610.37404 and 2303.12436 (R CrB and DY Per papers)"
    - "Couldn't check: SIMBAD (down), OGLE-IV data after 2009, ATLAS light curves"
  result: "Listed as a carbon star (Kontizas 2001) and as a small-amplitude variable (OGLE-III, MACHO, EROS-2, Gaia; VSX type L, 15.06 to 15.42). No report of the fade or the return was found. OGLE-IV has probably recorded it."
reported_to: "Star Hunter report 196; no astronomical authority yet"
---

## Plain-language summary
This aging star in the Large Magellanic Cloud, about 160,000 light-years away, shone steadily for decades. In 2018 it began to fade, and by 2020 only about 5% of its visible light was left. Then it came back, and by late 2025 it was near its old brightness. Its heat glow doubled in the meantime. The best guess is that the star puffed out a cloud of soot and hid behind it.

## Introduction
Some carbon-rich stars drop suddenly when soot forms in their gas. R Coronae Borealis stars do this often, and the cooler DY Persei stars do it more slowly. Few are known, so each new case helps to show which carbon stars do it and why.

## Methods
We searched the Gaia DR4 table of 403 million variable stars for stars that were bright early and then faded or stopped being seen. We read 2,236 light curves and compared early and late brightness. For this star we added DECam and SkyMapper catalogue rows, NEOWISE visits, and our own fits to TESS and SPHEREx images. Those fits model the star together with its Gaia neighbours. Five neighbours were fitted the same way as a control.

## Results
- **Fade.** Gaia G was 15.27 before 2018, 16.83 in July 2018 and 18.47 in mid 2019. DECam r went from 15.35 (August 2017) to 18.48 (November 2019). SkyMapper r reached 19.02 in September 2020.
- **Return.** TESS saw almost nothing in mid 2020, about half the old light in 2023, and 63 to 92% in 2025. SPHEREx at 0.9 um gives 74 to 84% of SkyMapper's old z level up to November 2026. The bands differ, so read this as roughly recovered.
- **Infrared.** W2 brightened from 10.36 (2014) to 9.41 (2022) while the visible light fell and rose.
- **How unusual.** In our shortlist, 50 stars toward the Magellanic Clouds had faded by their last Gaia visits. Nine of these had been steady before, and the next deepest fade among them is 1.8 mag. The shortlist was picked to hold faders, so this is not a rate.

## Discussion
A broken camera cannot explain it, because separate telescopes agree and neighbours stayed level. In October 2019 the star was down 3.1 mag in r but 2.7 mag in z, and the infrared rose, which fits dust that absorbs the light and gives it out again as heat. An eclipse by a cool companion would not double the 4.6 um light. Normal pulsation of this star is ten times smaller.

What stays open is the class. An ordinary carbon giant can also throw off a thick dust shell. A DY Persei star would show weak hydrogen and strong carbon-13 bands. TESS pixels are 21 arcsec wide, so its absolute level can be off by several percent.

## Open questions
- Is it a DY Persei star, or an ordinary carbon giant that shed one thick shell?
- Does OGLE-IV show the whole fade, and any earlier one?
- Will it fade again?
