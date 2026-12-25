---
id: sdss-v-white-dwarf-calcium-glow
name: "Glowing calcium at WDJ000545.13+580538.24 and WDJ174234.09+005824.24"
short_description: "Two dead stars that seem to have glowing gas rings, and a check of two more"
claim: "Candidate gaseous debris discs at two white dwarfs, from broad Ca II 8500/8544/8664 emission without H alpha emission in SDSS-V DR20: WDJ000545.13+580538.24 (2.55 ± 0.15 Å in December 2020, four nights) and WDJ174234.09+005824.24 (24.6 ± 2.5 Å, one night). Independent measurements of two discs already listed by Zarco (2026): WDJ003934.14-035647.20 and WDJ195913.04+220852.31."
claim_type: new discovery
kind: white-dwarf-gaseous-debris-disk
uat:
  - White dwarf stars
  - Debris disks
  - Circumstellar gas
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-25"
viewer: data-plot
images:
  cutout: "findings/assets/sdss-v-white-dwarf-calcium-glow/cutout.webp"
  cutout_label: "WDJ000545.13+580538.24, Pan-STARRS i, r, g (N up, E left)"
  fov_arcsec: 43.2
  scale_label: null
coords:
  ra_deg: 1.438198
  dec_deg: 58.094035
  epoch_mjd: 57388.0
identifiers:
  - "Gaia DR3 422688489185463680"
  - "WDJ000545.13+580538.24"
  - "Gaia DR3 4372422152102398720"
  - "WDJ174234.09+005824.24"
  - "Gaia DR3 2527617665632689024"
  - "WDJ003934.14-035647.20"
  - "Gaia DR3 1827014701883095680"
  - "WDJ195913.04+220852.31"
summary_rows:
  - label: "WDJ000545.13+580538.24"
    value: "2.55 ± 0.15 Å"
    dim: "Dec 2020; helium type, G 15.9, 109 pc"
  - label: "WDJ174234.09+005824.24"
    value: "24.6 ± 2.5 Å"
    dim: "1 night, Apr 2021; hydrogen type, G 18.8"
  - label: "WDJ003934.14-035647.20"
    value: "29.2 ± 1.3 Å"
    dim: "listed by Zarco (2026); our check"
  - label: "WDJ195913.04+220852.31"
    value: "19.3 ± 0.7 Å"
    dim: "listed by Zarco (2026); our check"
viewer_data:
  plot:
    mode: spectrum
    x_label: "Speed from the calcium lines (km/s)"
    y_label: "Relative flux"
    invert_y: false
    highlight_x: 0.0
    series:
    - label: "WDJ000545, December 2020 (contrast x 10)"
      color: "#f472b6"
      style: line
      points:
      - [-870.0, 0.8950, 0.0890]
      - [-810.0, 0.8490, 0.0870]
      - [-750.0, 0.9670, 0.1090]
      - [-690.0, 1.0140, 0.1020]
      - [-630.0, 1.1770, 0.0850]
      - [-570.0, 1.2540, 0.0860]
      - [-510.0, 1.0740, 0.1080]
      - [-450.0, 1.1090, 0.0890]
      - [-390.0, 1.0660, 0.0880]
      - [-330.0, 1.0450, 0.0890]
      - [-270.0, 1.1360, 0.1450]
      - [-210.0, 1.0600, 0.0940]
      - [-150.0, 1.2410, 0.0980]
      - [-90.0, 1.3360, 0.1190]
      - [-30.0, 1.2950, 0.0910]
      - [30.0, 1.5260, 0.0900]
      - [90.0, 1.8800, 0.0970]
      - [150.0, 2.2430, 0.1240]
      - [210.0, 2.3060, 0.1310]
      - [270.0, 1.7020, 0.1020]
      - [330.0, 1.0290, 0.0910]
      - [390.0, 0.7720, 0.1100]
      - [450.0, 0.8090, 0.0870]
      - [510.0, 0.8200, 0.0860]
      - [570.0, 0.9970, 0.0870]
      - [630.0, 0.9180, 0.1470]
      - [690.0, 1.0560, 0.0870]
      - [750.0, 0.9190, 0.0860]
      - [810.0, 0.9450, 0.1060]
      - [870.0, 0.9620, 0.0850]
      - [930.0, 1.0590, 0.0850]
      - [990.0, 1.0550, 0.0850]
    - label: "WDJ003934, 2022 to 2024 (already listed)"
      color: "#fb923c"
      style: line
      points:
      - [-990.0, 1.0639, 0.0879]
      - [-930.0, 0.9974, 0.0809]
      - [-870.0, 1.0124, 0.0573]
      - [-810.0, 0.9820, 0.0562]
      - [-750.0, 0.9096, 0.0731]
      - [-690.0, 1.0392, 0.0603]
      - [-630.0, 1.0526, 0.0533]
      - [-570.0, 1.0191, 0.0539]
      - [-510.0, 0.9388, 0.0750]
      - [-450.0, 1.0834, 0.0558]
      - [-390.0, 1.1044, 0.0564]
      - [-330.0, 0.9693, 0.0585]
      - [-270.0, 1.1785, 0.0896]
      - [-210.0, 1.4173, 0.0796]
      - [-150.0, 1.8087, 0.0918]
      - [-90.0, 1.9004, 0.1135]
      - [-30.0, 1.7859, 0.0763]
      - [30.0, 1.8591, 0.0677]
      - [90.0, 1.7925, 0.0733]
      - [150.0, 1.4216, 0.1002]
      - [210.0, 1.0475, 0.1187]
      - [270.0, 1.1953, 0.0907]
      - [330.0, 0.9613, 0.0684]
      - [390.0, 0.9075, 0.0789]
      - [450.0, 1.0533, 0.0562]
      - [510.0, 1.0376, 0.0550]
      - [570.0, 1.0301, 0.0541]
      - [630.0, 0.9848, 0.0825]
      - [690.0, 1.0351, 0.0537]
      - [750.0, 1.0262, 0.0526]
      - [810.0, 0.9613, 0.0687]
      - [870.0, 1.0431, 0.0522]
      - [930.0, 1.0015, 0.0513]
      - [990.0, 1.0094, 0.0509]
    - label: "WDJ195913, Aug 2024 (already listed)"
      color: "#38bdf8"
      style: line
      points:
      - [-990.0, 1.0270, 0.0295]
      - [-930.0, 1.0189, 0.0290]
      - [-870.0, 1.0105, 0.0230]
      - [-810.0, 1.0329, 0.0250]
      - [-750.0, 1.0372, 0.0287]
      - [-690.0, 1.0124, 0.0303]
      - [-630.0, 1.0447, 0.0248]
      - [-570.0, 1.0678, 0.0249]
      - [-510.0, 1.0513, 0.0331]
      - [-450.0, 1.1154, 0.0267]
      - [-390.0, 1.2081, 0.0278]
      - [-330.0, 1.3347, 0.0272]
      - [-270.0, 1.4289, 0.0474]
      - [-210.0, 1.3478, 0.0283]
      - [-150.0, 1.2408, 0.0272]
      - [-90.0, 1.1950, 0.0332]
      - [-30.0, 1.0941, 0.0247]
      - [30.0, 1.0672, 0.0241]
      - [90.0, 1.1042, 0.0246]
      - [150.0, 1.1700, 0.0329]
      - [210.0, 1.1811, 0.0333]
      - [270.0, 1.2047, 0.0281]
      - [330.0, 1.2027, 0.0264]
      - [390.0, 1.2083, 0.0320]
      - [450.0, 1.2685, 0.0259]
      - [510.0, 1.2508, 0.0254]
      - [570.0, 1.1242, 0.0241]
      - [630.0, 1.0430, 0.0387]
      - [690.0, 0.9786, 0.0222]
      - [750.0, 0.9809, 0.0218]
      - [810.0, 1.0158, 0.0278]
      - [870.0, 0.9848, 0.0218]
      - [930.0, 0.9858, 0.0223]
      - [990.0, 1.0193, 0.0222]
    - label: "WDJ174234, 22 Apr 2021"
      color: "#a3e635"
      style: line
      points:
      - [-990.0, 1.0024, 0.1208]
      - [-930.0, 1.0510, 0.1089]
      - [-870.0, 0.9605, 0.0892]
      - [-810.0, 1.0118, 0.0927]
      - [-750.0, 1.0923, 0.1053]
      - [-690.0, 0.9174, 0.1018]
      - [-630.0, 0.9791, 0.0773]
      - [-570.0, 1.0304, 0.0797]
      - [-510.0, 1.1300, 0.1125]
      - [-450.0, 1.1606, 0.0945]
      - [-390.0, 1.2555, 0.0975]
      - [-330.0, 1.2468, 0.0978]
      - [-270.0, 1.5899, 0.1592]
      - [-210.0, 1.6651, 0.1057]
      - [-150.0, 1.2920, 0.1190]
      - [-90.0, 1.1098, 0.1491]
      - [-30.0, 0.9571, 0.0973]
      - [30.0, 1.1711, 0.1051]
      - [90.0, 1.1604, 0.0865]
      - [150.0, 1.2834, 0.1196]
      - [210.0, 1.2322, 0.1344]
      - [270.0, 1.4182, 0.1205]
      - [330.0, 1.3425, 0.1065]
      - [390.0, 1.3848, 0.1144]
      - [450.0, 1.2693, 0.0918]
      - [510.0, 1.0466, 0.0854]
      - [570.0, 0.9579, 0.0800]
      - [630.0, 0.9387, 0.1382]
      - [690.0, 0.9435, 0.0848]
      - [750.0, 1.0085, 0.0802]
      - [810.0, 0.9463, 0.0984]
      - [870.0, 0.9794, 0.0756]
      - [930.0, 1.0854, 0.0805]
      - [990.0, 1.0970, 0.0837]
reproduce:
  command: "python3 findings/code/sdss-v-white-dwarf-calcium-glow/recheck_rings.py && python3 findings/code/sdss-v-white-dwarf-calcium-glow/recheck_j0005.py"
  files:
    - path: findings/code/sdss-v-white-dwarf-calcium-glow/recheck_rings.py
      label: "Downloads the public spectra of three stars and remeasures the glow"
    - path: findings/code/sdss-v-white-dwarf-calcium-glow/recheck_j0005.py
      label: "The same for the WDJ000545 star; also holds the shared functions"
    - path: findings/code/sdss-v-white-dwarf-calcium-glow/ring-strengths.csv
      label: "Line strengths per visit, three stars (output)"
    - path: findings/code/sdss-v-white-dwarf-calcium-glow/ring-exposures.csv
      label: "Calcium strength and centre in each exposure (output)"
    - path: findings/code/sdss-v-white-dwarf-calcium-glow/ring-profiles.csv
      label: "Mean calcium profiles (output)"
    - path: findings/code/sdss-v-white-dwarf-calcium-glow/ring-control-positions.csv
      label: "Same pattern measured at wrong wavelengths (output)"
    - path: findings/code/sdss-v-white-dwarf-calcium-glow/cassiopeia-line-strengths.csv
      label: "Line strengths per visit, WDJ000545.13+580538.24"
    - path: findings/code/sdss-v-white-dwarf-calcium-glow/cassiopeia-exposures.csv
      label: "Calcium in each exposure, WDJ000545.13+580538.24"
    - path: findings/code/sdss-v-white-dwarf-calcium-glow/cassiopeia-control-positions.csv
      label: "Wrong-wavelength test, WDJ000545.13+580538.24"
    - path: findings/code/sdss-v-white-dwarf-calcium-glow/cetus-ultraviolet-to-infrared.csv
      label: "Brightness of WDJ003934.14-035647.20 from ultraviolet to infrared"
    - path: findings/code/sdss-v-white-dwarf-calcium-glow/fetch_sdssv.py
      label: "Search step 1: reads the calcium region of each SDSS-V spectrum"
    - path: findings/code/sdss-v-white-dwarf-calcium-glow/score_calcium_glow.py
      label: "Search step 2: scores the three-line pattern at right and wrong places"
    - path: findings/code/sdss-v-white-dwarf-calcium-glow/sdssv-high-scores.csv
      label: "The 82 high scores with the verdict by eye"
    - path: findings/code/sdss-v-white-dwarf-calcium-glow/cassiopeia-line-profiles.csv
      label: "Mean calcium and oxygen profiles, WDJ000545.13+580538.24"
  repo: null
  data_inputs: "SDSS-V DR20 BOSS spectra v6_2_1: field 104661 (MJD 59905, 60225, 60285, 60530), field 102402 (MJD 60532, 60533), field 15343 (MJD 59326), and the visits of WDJ000545.13+580538.24 named in recheck_j0005.py"
credit:
  observed_by: "SDSS-V collaboration"
  measured_by: "Derek Gathright, with Claude (Anthropic)"
  found_by: "Derek Gathright, with Claude (Anthropic)"
data:
  survey: "SDSS-V, DESI, ZTF, Legacy Surveys, WISE, Gaia"
  release: "SDSS-V DR20; DESI DR1; Legacy Surveys DR10; Gaia DR3"
  usage_rules: "Public data"
known_check:
  date: "2026-12-25"
  sources:
    - "Gas-disc lists in arXiv 2509.05180, 2510.25097 and 2609.04314"
    - "SIMBAD (South African mirror), VizieR, AAVSO VSX"
    - "Montreal White Dwarf Database"
    - "Skydex findings and follow-ups"
    - "Web searches by name and Gaia number"
    - "Zarco (2026), White dwarfs 2026: measurements, v1.1, doi 10.5281/zenodo.23463397 (all files searched)"
  result: "WDJ003934.14-035647.20 and WDJ195913.04+220852.31 were listed first by Zarco (2026), from the same SDSS-V DR20 spectra, including the infrared excess of the former. That work is not peer reviewed. For WDJ000545.13+580538.24 and WDJ174234.09+005824.24, both catalogued white dwarfs, no report of the calcium glow was found."
reported_to: "not yet"
---

## Plain-language summary
Two dead stars seem to show the glow of hot calcium gas racing around them. Such rings are thought to form when a small rocky world comes too close and is torn apart. Only a few dozen white dwarfs are known or suspected to have one. We also checked two more that another project had already listed.

## Introduction
Gas discs at white dwarfs betray themselves by broad, often two-peaked calcium emission near 8,500 Å. Earlier entries here (ELG-54, ELG-55 and ELG-56) searched DESI DR1. Zarco (2026, doi 10.5281/zenodo.23463397) searched SDSS-V DR20 and listed WDJ003934.14-035647.20 and WDJ195913.04+220852.31. We searched SDSS-V DR20 without knowing that list, found both, and found two stars it does not name.

## Methods
We scored the three-line calcium pattern in the best spectrum of 27,447 white dwarfs, at the right wavelengths and at shifted ones. Of 16,225 with a parallax above 2 mas, 82 scored high, and we looked at each by eye. Most were stars taking gas from a partner, narrow-lined heated companions, or leftover night-sky light. The known disc star Gaia DR3 1037258898615762048 came back at 60σ. About 7,000 of the faintest stars on the list were not downloaded.

## Results
| Star | Calcium (σ) | Highest at wrong places (σ) | Peaks (km/s) |
| --- | ---: | ---: | --- |
| WDJ000545.13+580538.24 | 19.1 | 5.4 | one-sided, centre +155 |
| WDJ174234.09+005824.24 | 9.9 | 5.0 | -240 ± 21, +296 ± 19 |
| WDJ003934.14-035647.20 (listed) | 22.9 | 9.4 | -135 ± 8, +66 ± 8 |
| WDJ195913.04+220852.31 (listed) | 26.3 | 12.1 | -259 ± 8, +383 ± 10 |

For the two listed stars, the highest wrong-place values overlap the real lines. None of the four shows H alpha emission.

WDJ000545.13+580538.24 glows in all 13 exposures from four nights in December 2020, with a steady centre. Other white dwarfs on the same plates do not. In 2023 it gave 2.9 ± 1.0 Å in October and 0.3 ± 0.6 Å in November, a hint of change that needs a new spectrum.

## Discussion
A close companion or an accreting binary should show hydrogen emission, which we do not see, and moving lines. The centre holds steady at WDJ000545.13+580538.24. WDJ174234.09+005824.24 has one night only, so it is the weaker candidate.

Neighbouring stars spoil the infrared light of both, so warm dust cannot be tested. At WDJ195913.04+220852.31 a second star 1 arcsec away shares the fibre, so its glow is not yet tied to the white dwarf, as Zarco (2026) notes. One sharper spectrum of each star would settle the shape of the lines.
