---
id: wisea-j175100-33-581047-3-galaxy-centre-fade-and-return
name: "WISEA J175100.33-581047.3"
short_description: "A galaxy centre that faded about twelvefold in infrared light by 2023, then brightened threefold in half a year"
claim: "The centre of the galaxy WISEA J175100.33-581047.3 (Gaia DR3 5918199436194572544), in Pavo, went nearly dark and then partly came back. Gaia saw its visible light drop by 1.88 mag between September 2014 and October 2016. Its infrared light followed and fell smoothly by 2.7 mag at 3.4 um and 3.0 mag at 4.6 um from 2014 to 2023, to about 6% of its 2010 level. Between September 2023 and March 2024 it rose about threefold. SPHEREx still saw it above the 2023 low in 2025 and 2026, slowly fading. A dust cloud in front, dense enough for the visible fade, would dim 3.4 and 4.6 um by only about 0.1 mag. The likely cause is a sharp drop, and a partial return, of the gas that feeds a massive black hole, so this is a candidate changing-look active nucleus. No spectrum is known to us, and the distance (redshift about 0.16 to 0.21) comes from colours only."
claim_type: "new behaviour of a catalogued infrared source (candidate)"
status: candidate
kind: changing-look-agn-candidate
uat:
  - "Active galactic nuclei"
  - "Supermassive black holes"
  - "Infrared astronomy"
  - "Time domain astronomy"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-31"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/wisea-j175100-33-581047-3-galaxy-centre-fade-and-return/w2-2014.webp"
      label: "4.6 um, NEOWISE, 2014"
    - src: "findings/assets/wisea-j175100-33-581047-3-galaxy-centre-fade-and-return/w2-2023.webp"
      label: "4.6 um, NEOWISE, 2023"
    - src: "findings/assets/wisea-j175100-33-581047-3-galaxy-centre-fade-and-return/w2-2024.webp"
      label: "4.6 um, NEOWISE, March 2024"
  fov_arcsec: 120
  survey: auto
  blink_surveys: ["dss2"]
  scale_label: null
  figure: "findings/assets/wisea-j175100-33-581047-3-galaxy-centre-fade-and-return/summary.webp"
  figure_caption: "NEOWISE 4.6 um pictures of 2014, 2019, 2023 and March 2024 on one grey scale; Gaia light of the centre; infrared light from 2010 to 2026."
coords:
  ra_deg: 267.75138
  dec_deg: -58.17984
  epoch_mjd: null
identifiers:
  - "WISEA J175100.33-581047.3"
  - "2MASS J17510031-5810474"
  - "Gaia DR3 5918199436194572544"
  - "SMSS J175100.37-581047.5"
  - "VHS J175100.33-581047.2"
  - "TIC 337110127"
summary_rows:
  - label: visible light of the centre
    value: "255 to 264 electrons a second (Sep 2014), 46 (Oct 2016)"
    dim: "Gaia DR4 G, 1.88 mag fainter"
  - label: "3.4 um"
    value: "11.93 (2010), 11.97 (early 2014), 13.24 (late 2016), 14.67 (Sep 2023), 13.52 (Mar 2024)"
    dim: "WISE and NEOWISE, Vega mag"
  - label: "4.6 um"
    value: "10.97 (2010), 10.95 (early 2014), 11.84 (late 2016), 14.04 (Sep 2023), 12.74 (Mar 2024)"
    dim: "WISE and NEOWISE, Vega mag"
  - label: second measurement
    value: "6 to 7% of the 2010 light left in 2022 to 2023, about 20% in March 2024"
    dim: "Legacy Surveys DR11, measured on WISE pictures"
  - label: since then
    value: "3.4 um: 1.09, 1.00, 0.93 mJy; 4.6 um: 1.42, 1.28, 1.19 mJy"
    dim: "SPHEREx, Sep 2025, Mar 2026, Aug 2026; the 2023 low was 0.42 mJy at both"
  - label: dust test
    value: "ordinary dust allows about 0.1 mag at 3.4 and 4.6 um; 2.7 and 3.0 were seen"
  - label: controls
    value: "444 WISE neighbours: median change 0.01 mag, biggest 0.38; 14,710 Gaia lights: none lost more than half its light, this one lost three quarters"
  - label: how unusual
    value: "2 of 430 other sources with active-galaxy colours faded by more than 1 mag at both 3.4 and 4.6 um from 2014 to 2023, none by more than 2"
    dim: "our wider search did meet a few known active galaxies with fades of 1.5 to 2 mag, such as Mrk 6"
  - label: host galaxy
    value: "half-light radius 1.3 arcsec, r 18.3; rough redshift 0.164 +/- 0.035 (DELVE) or about 0.21 (Legacy Surveys)"
  - label: what it needs
    value: "one visible spectrum: exact distance, and whether broad lines are there"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Magnitude"
    invert_y: true
    series:
      - label: "3.4 um, WISE and NEOWISE (Vega)"
        color: "#0072B2"
        style: points
        points: [[2010.360, 11.93], [2014.216, 11.97], [2014.715, 12.06], [2015.214, 12.26], [2015.697, 12.56], [2016.211, 12.93], [2016.680, 13.24], [2017.209, 13.54], [2017.675, 13.88], [2018.214, 14.05], [2018.662, 14.30], [2019.210, 14.37], [2019.659, 14.52], [2020.216, 14.68], [2020.664, 14.69], [2021.213, 14.61], [2021.661, 14.79], [2022.210, 14.68], [2022.659, 14.83], [2023.215, 14.74], [2023.663, 14.67], [2024.212, 13.52]]
      - label: "4.6 um, WISE and NEOWISE (Vega)"
        color: "#D55E00"
        style: points
        points: [[2010.360, 10.97], [2014.216, 10.95], [2014.715, 11.01], [2015.214, 11.13], [2015.697, 11.33], [2016.211, 11.58], [2016.680, 11.84], [2017.209, 12.09], [2017.675, 12.38], [2018.214, 12.62], [2018.662, 12.88], [2019.210, 13.08], [2019.659, 13.30], [2020.216, 13.48], [2020.664, 13.52], [2021.213, 13.72], [2021.661, 13.86], [2022.210, 13.95], [2022.659, 13.97], [2023.215, 13.97], [2023.663, 14.04], [2024.212, 12.74]]
      - label: "3.2 to 3.6 um, SPHEREx (Vega)"
        color: "#56B4E9"
        style: points
        points: [[2025.669, 13.63], [2026.186, 13.73], [2026.669, 13.81]]
      - label: "4.3 to 4.8 um, SPHEREx (Vega)"
        color: "#E69F00"
        style: points
        points: [[2025.646, 12.71], [2026.218, 12.82], [2026.638, 12.9]]
      - label: "visible light of the centre, Gaia G (Vega)"
        color: "#666666"
        style: points
        points: [[2014.677, 19.61], [2014.677, 19.57], [2015.165, 19.82], [2015.241, 19.84], [2015.241, 19.79], [2015.313, 19.90], [2015.313, 19.98], [2015.739, 21.20], [2016.087, 21.37], [2016.829, 21.46]]
reproduce:
  command: "python3 findings/code/wisea-j175100-33-581047-3-galaxy-centre-fade-and-return/recheck.py"
  files:
    - path: findings/code/wisea-j175100-33-581047-3-galaxy-centre-fade-and-return/recheck.py
      label: "Recomputes the numbers from the tables beside it"
    - path: findings/code/wisea-j175100-33-581047-3-galaxy-centre-fade-and-return/infrared_by_visit.csv
      label: "NEOWISE brightness, visit by visit, 2014 to 2024"
    - path: findings/code/wisea-j175100-33-581047-3-galaxy-centre-fade-and-return/infrared_second_measurement.csv
      label: "Legacy Surveys DR11 light from WISE pictures, 2010 to 2024"
    - path: findings/code/wisea-j175100-33-581047-3-galaxy-centre-fade-and-return/gaia_visits.csv
      label: "Gaia DR4 light of the centre, visit by visit"
    - path: findings/code/wisea-j175100-33-581047-3-galaxy-centre-fade-and-return/gaia_control_small.csv
      label: "14,710 other lights in the same Gaia file, and the galaxy"
    - path: findings/code/wisea-j175100-33-581047-3-galaxy-centre-fade-and-return/infrared_neighbours.csv
      label: "444 isolated WISE neighbours by year"
    - path: findings/code/wisea-j175100-33-581047-3-galaxy-centre-fade-and-return/other_active_galaxies.csv
      label: "Other sources with active-galaxy colours, 2014 and 2023"
    - path: findings/code/wisea-j175100-33-581047-3-galaxy-centre-fade-and-return/spherex_by_season.csv
      label: "SPHEREx light near 3.4 and 4.6 um, three seasons"
    - path: findings/code/wisea-j175100-33-581047-3-galaxy-centre-fade-and-return/spherex_by_image.csv
      label: "The galaxy and three empty spots in each SPHEREx image"
    - path: findings/code/wisea-j175100-33-581047-3-galaxy-centre-fade-and-return/spherex_spectrum.csv
      label: "Light by colour, 0.75 to 5 um"
    - path: findings/code/wisea-j175100-33-581047-3-galaxy-centre-fade-and-return/fade_by_colour.csv
      label: "Fade by colour, and what ordinary dust would do"
    - path: findings/code/wisea-j175100-33-581047-3-galaxy-centre-fade-and-return/closer_look_28_tables.py
      label: "Builds the tables"
    - path: findings/code/wisea-j175100-33-581047-3-galaxy-centre-fade-and-return/closer_look_28_figures.py
      label: "Draws the pictures"
    - path: findings/code/wisea-j175100-33-581047-3-galaxy-centre-fade-and-return/search_new_sky.py
      label: "Compares the 2014 and 2024 NEOWISE lists over a patch of sky"
    - path: findings/code/wisea-j175100-33-581047-3-galaxy-centre-fade-and-return/read_gaia_dr4_visits.py
      label: "Reads Gaia DR4 visits"
    - path: findings/code/wisea-j175100-33-581047-3-galaxy-centre-fade-and-return/gaia_control_group.py
      label: "Builds the Gaia control group"
    - path: findings/code/wisea-j175100-33-581047-3-galaxy-centre-fade-and-return/wise_neighbours.py
      label: "Reads the WISE neighbours"
    - path: findings/code/wisea-j175100-33-581047-3-galaxy-centre-fade-and-return/list_neowise_pictures.py
      label: "Lists the NEOWISE pictures"
    - path: findings/code/wisea-j175100-33-581047-3-galaxy-centre-fade-and-return/get_neowise_pictures.py
      label: "Downloads and stacks the NEOWISE pictures"
    - path: findings/code/wisea-j175100-33-581047-3-galaxy-centre-fade-and-return/get_spherex_images.py
      label: "Downloads the SPHEREx cut-outs"
    - path: findings/code/wisea-j175100-33-581047-3-galaxy-centre-fade-and-return/fit_spherex_images.py
      label: "Fits the galaxy in SPHEREx images"
    - path: findings/code/wisea-j175100-33-581047-3-galaxy-centre-fade-and-return/other_active_galaxies.py
      label: "Builds the comparison with other active galaxies"
  repo: null
  data_inputs: "NEOWISE-R single exposures and AllWISE (IRSA); Legacy Surveys DR11 forced WISE photometry, DELVE DR3 and VHS DR5 (NOIRLab Astro Data Lab); Gaia DR4 epoch photometry; SPHEREx quick release images; 2MASS"
credit:
  observed_by: "WISE/NEOWISE, Gaia, SPHEREx, Dark Energy Camera, VISTA, 2MASS"
  measured_by: "Survey catalogues; medians and SPHEREx fits by the finders"
  found_by: "Listed as an infrared source without a type. Its fade and return: Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter vanishedstar hunt"
data:
  survey: "WISE/NEOWISE, Gaia, SPHEREx, Legacy Surveys, DELVE, VHS, 2MASS"
  release: "AllWISE; NEOWISE to 2024; Gaia DR4; SPHEREx quick release 2025 to 2026; Legacy Surveys DR11; DELVE DR3; VHS DR5"
  usage_rules: "Public archival data; cite each survey"
known_check:
  date: "2026-12-31"
  sources:
    - "Skydex: every finding, by position and name"
    - "NED: an infrared source without a type, no papers"
    - "SIMBAD (mirror) and VSX: not listed"
    - "Milliquas; WISE active-galaxy lists of Assef 2018 (R90, C75 and their variable sources) and Secrest 2015: not listed"
    - "Gaia DR3 quasar candidates and variable classes: not listed"
    - "TNS: no transient within 30 arcsec"
    - "eROSITA eRASS1, 2SXPS, XMM slew and ROSAT: no X-ray source; RACS and SUMSS: no radio source"
    - "OpenAlex, Zenodo and web searches by name; arXiv by name"
    - "Not checked: Quaia, and star-by-star tables of papers on variable WISE active galaxies"
  result: "The galaxy is catalogued, but not as an active galaxy. No report of the fade or the return was found."
reported_to: "Star Hunter report 238; no astronomical authority yet"
---

## Plain-language summary
Many big galaxies have a massive black hole in the middle. When gas falls onto it, the gas glows, and dust around it warms up and shines in infrared light. In this galaxy that light nearly went out. The visible glow sank first, within two years. The warm dust then cooled for years, like embers after a fire. In early 2024 the infrared light suddenly rose again. The black hole may have been cut off from most of its gas and then fed again.

## Introduction
Some active galaxies change strongly within years. They are called changing-look active galaxies, and they show that the gas supply of a black hole can change much faster than simple theory expects. Few have been followed through both a fade and a return.

## Methods
We compared the NEOWISE lists of 2014 and 2024 over thousands of patches of sky and looked for sources that had faded. For this one we took visit medians from NEOWISE, a separate measurement of the same telescope's pictures from Legacy Surveys DR11, Gaia DR4 visits of the centre, and our own fits on SPHEREx images with three empty spots nearby. Magnitudes are on the Vega system unless marked.

## Results
- **The visible light went first.** Gaia lost 1.88 mag between September 2014 and October 2016.
- **The infrared followed smoothly,** by 2.7 mag at 3.4 um and 3.0 mag at 4.6 um until 2023.
- **It came back in part.** Between September 2023 and March 2024 it rose by a factor of about 3.
- **It was not a short flare.** In 2010 the infrared light was at the level of early 2014.
- **Controls.** WISE neighbours and Gaia lights in the same data stayed level.

## Discussion
**Less gas reaching the black hole, then more: our best guess.** It explains the order of events, the warm dust that faded after the visible light, and the return.

**A dust cloud in front: excluded as the only cause.** It would leave the infrared almost unchanged.

**A star torn apart, or another long flare: unlikely, not excluded.** The galaxy was already bright in 2010, stayed so for four years, and then came back. But 2MASS saw it fainter in near-infrared light in 2000, so the bright spell may have begun after that.

**A measuring fault: unlikely.** Two ways of measuring WISE pictures agree, and Gaia and SPHEREx are other telescopes.

**Weak points.** There is no spectrum, so neither the active nucleus nor the distance is proven. No X-ray or radio source is listed, though those surveys are not deep. Gaia measures only the sharp centre, so part of the galaxy's light is missing from it. The return rests on one NEOWISE visit, plus SPHEREx levels above the 2023 low.

## Open questions
- Does a spectrum show broad lines now, and at what distance?
- Did the visible light return in 2023 or 2024? Southern surveys may hold the answer.
- Is it still fading?
