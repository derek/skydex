---
id: wisea-j013349-87-305241-3-four-year-dust-cycle
name: "WISEA J013349.87+305241.3"
short_description: "A dust-wrapped giant star toward the Triangulum Galaxy that swings fivefold in infrared light about every four years"
claim: "The dust-wrapped star WISEA J013349.87+305241.3 (SSTM3307 J013349.88+305241.3, [MSC2015] VC 17), toward M33 and listed as a dusty red supergiant, brightens and dims by 1.5 to 1.8 mag at 3.4 and 4.6 um in a cycle of about 1,500 days. NEOWISE of 2014 to 2024 alone gives 1,500 +/- 15 d (3.4 um) and 1,520 +/- 10 d (4.6 um). A curve fitted to those years meets WISE readings of 2010 and 2011 within 0.3 mag, and forecast the return to full brightness that SPHEREx saw in summer 2026. Spitzer shows an earlier bright spell in 2004 to 2005, which began earlier than a strict clock would allow. The likely cause is a very slow pulsation that makes dust. A dust-making binary star is not excluded, and no spectrum is known to us."
claim_type: "new behaviour of a catalogued variable star (candidate)"
status: candidate
kind: long-period-variable-candidate
uat:
  - "Long period variable stars"
  - "Red supergiant stars"
  - "Circumstellar dust"
  - "Triangulum Galaxy"
  - "Infrared astronomy"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/wisea-j013349-87-305241-3-four-year-dust-cycle/w2-2018.webp"
      label: "4.6 um, NEOWISE, January 2018"
    - src: "findings/assets/wisea-j013349-87-305241-3-four-year-dust-cycle/w2-2020.webp"
      label: "4.6 um, NEOWISE, January 2020"
    - src: "findings/assets/wisea-j013349-87-305241-3-four-year-dust-cycle/w2-2022.webp"
      label: "4.6 um, NEOWISE, July 2022"
    - src: "findings/assets/wisea-j013349-87-305241-3-four-year-dust-cycle/w2-2024.webp"
      label: "4.6 um, NEOWISE, July 2024"
  fov_arcsec: 120
  survey: auto
  blink_surveys: ["dss2"]
  scale_label: null
  figure: "findings/assets/wisea-j013349-87-305241-3-four-year-dust-cycle/summary.webp"
  figure_caption: "NEOWISE 4.6 um pictures of six visits on one grey scale; 4.6 um brightness from 2004 to 2026 (Spitzer at 4.5 um). The curve is fitted to the shaded years only."
coords:
  ra_deg: 23.45780
  dec_deg: 30.87815
  epoch_mjd: null
identifiers:
  - "WISEA J013349.87+305241.3"
  - "SSTM3307 J013349.88+305241.3"
  - "2MASS J01334986+3052415"
  - "[MSC2015] VC 17"
  - "[VHC2007b] IR 498"
summary_rows:
  - label: cycle
    value: "1,500 +/- 15 d (3.4 um), 1,520 +/- 10 d (4.6 um), from NEOWISE 2014 to 2024 alone"
    dim: "about 4.1 years; 1,505 and 1,520 d with WISE 2010-11 and SPHEREx added"
  - label: swing
    value: "1.77 mag at 3.4 um, 1.74 mag at 4.6 um: about 20% of the light is left at the faintest visit"
    dim: "NEOWISE visit medians, 2014 to 2024, Vega mag"
  - label: bright spells seen
    value: "2004 to 2005 (Spitzer), January 2010 (WISE), January 2014, January 2018, July 2022 (NEOWISE), July to August 2026 (SPHEREx)"
  - label: forecast test
    value: "3.4 um forecast 12.9, 13.1, 13.6 for 2010 to 2011; seen 12.58, 13.10, 13.56. Forecast 13.4, 13.0, 12.9 for 2025 to 2026; seen 13.76, 13.02, 12.76"
    dim: "one wave, fitted to 2014 to 2024 only"
  - label: where the clock fails
    value: "Spitzer saw it bright by July 2004, when the same curve is still near its faint end"
  - label: controls
    value: "358 neighbours: largest swing 1.24 mag, the star 1.86 by the same measure. None of 4,000 random light curves followed a repeating wave as well"
  - label: colours
    value: "2MASS K 14.66; AllWISE 13.03, 12.08, 9.66, 8.08 at 3.4, 4.6, 12 and 22 um; no Gaia source within 2 arcsec"
  - label: what it needs
    value: "an infrared spectrum: a cool pulsating star shows water, carbon monoxide and silicate bands; a dust-making hot pair does not"
reproduce:
  command: "python3 findings/code/wisea-j013349-87-305241-3-four-year-dust-cycle/recheck.py"
  files:
    - path: findings/code/wisea-j013349-87-305241-3-four-year-dust-cycle/chart29.csv
      label: The numbers in the chart
    - path: findings/code/wisea-j013349-87-305241-3-four-year-dust-cycle/recheck.py
      label: "Recomputes the numbers from the tables beside it"
    - path: findings/code/wisea-j013349-87-305241-3-four-year-dust-cycle/brightness_all_telescopes.csv
      label: "Brightness at 3.4 and 4.6 um, visit by visit, 2004 to 2026"
    - path: findings/code/wisea-j013349-87-305241-3-four-year-dust-cycle/neighbours.csv
      label: "Swing of 358 neighbours and the star, NEOWISE 2014 to 2024"
    - path: findings/code/wisea-j013349-87-305241-3-four-year-dust-cycle/random_light_curves.csv
      label: "The same test on 4,000 random light curves"
    - path: findings/code/wisea-j013349-87-305241-3-four-year-dust-cycle/spherex_by_image.csv
      label: "The star in each SPHEREx image"
    - path: findings/code/wisea-j013349-87-305241-3-four-year-dust-cycle/spherex_spectrum.csv
      label: "Light by colour in three SPHEREx visits"
    - path: findings/code/wisea-j013349-87-305241-3-four-year-dust-cycle/analysis_cells.py
      label: "All analysis and picture code, in the order it ran"
    - path: findings/code/wisea-j013349-87-305241-3-four-year-dust-cycle/search_new_sky.py
      label: "Compares the 2014 and 2024 NEOWISE lists over a patch of sky"
    - path: findings/code/wisea-j013349-87-305241-3-four-year-dust-cycle/read_neowise_visits.py
      label: "Reads the NEOWISE visits"
    - path: findings/code/wisea-j013349-87-305241-3-four-year-dust-cycle/measure_spitzer_mosaics.py
      label: "Measures the star and its neighbours on Spitzer mosaics"
    - path: findings/code/wisea-j013349-87-305241-3-four-year-dust-cycle/list_neowise_pictures.py
      label: "Lists the NEOWISE pictures"
    - path: findings/code/wisea-j013349-87-305241-3-four-year-dust-cycle/get_neowise_pictures.py
      label: "Downloads and stacks the NEOWISE pictures"
    - path: findings/code/wisea-j013349-87-305241-3-four-year-dust-cycle/get_spherex_images.py
      label: "Downloads the SPHEREx cut-outs"
    - path: findings/code/wisea-j013349-87-305241-3-four-year-dust-cycle/get_spherex_images_2025.py
      label: "Finds the SPHEREx images of 2025 and early 2026"
    - path: findings/code/wisea-j013349-87-305241-3-four-year-dust-cycle/fit_spherex_images.py
      label: "Fits the star and its neighbours in SPHEREx images"
  repo: null
  data_inputs: "AllWISE multiepoch photometry, NEOWISE-R single exposures and images, Spitzer Heritage Archive IRAC mosaics (program 5), SPHEREx quick release images, CatWISE2020 and 2MASS (IRSA); McQuinn et al. 2007 tables (VizieR)"
credit:
  observed_by: "WISE/NEOWISE, Spitzer, SPHEREx, 2MASS"
  measured_by: "Survey catalogues; visit medians, Spitzer and SPHEREx measurements by the finders"
  found_by: "Variable star: McQuinn et al. 2007 and Montiel et al. 2015. Its four-year cycle: Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter vanishedstar hunt"
data:
  survey: "WISE/NEOWISE, Spitzer, SPHEREx, 2MASS"
  release: "AllWISE; NEOWISE to 2024; Spitzer Heritage Archive; SPHEREx quick release 2025 to 2026"
  usage_rules: "Public archival data; cite each survey"
known_check:
  date: "2027-01-01"
  sources:
    - "Skydex: every finding, by position and name"
    - "SIMBAD (mirror): red supergiant candidate VC 17 and cluster candidate IR 498; papers Montiel 2015 and Javadi 2015"
    - "NED: an infrared source with one paper"
    - "VSX: not listed"
    - "McQuinn et al. 2007: variable, five Spitzer visits, no period. Montiel et al. 2015: variable at 24 um, no period given for it"
    - "No match by position in the tables of Karambelkar et al. 2019, Yuan et al. 2017, Ren et al. 2019 or Ren et al. 2021"
    - "UKIRT M33 papers of 2025 and 2026 cover only the centre of the galaxy, not this star"
    - "TNS and supernova lists: nothing. OpenAlex full-text searches for three of its names and web searches: nothing"
    - "Not checked: star-by-star tables of every M33 variable paper, such as Konchady et al. 2024"
  result: "The star is a known dusty variable. No report of the cycle or its length was found."
reported_to: "Star Hunter report https://starhunter.fun/result/267; no astronomical authority yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/wisea-j013349-87-305241-3-four-year-dust-cycle/chart29.csv", "x": "year", "y": ["WISE", "Spitzer", "SPHEREx"], "line": ["rhythm"]}
    mode: "scatter"
    x_label: "Year"
    y_label: "4.6 um, WISE and NEOWISE (Vega mag)"
    invert_y: true
    series:
      - label: "4.6 um, WISE and NEOWISE (Vega mag)"
        style: points
        points:
          [[2010.05, 11.64], [2010.56, 12.127], [2011.05, 12.638], [2014.06, 11.678], [2014.57, 12.012], [2015.05, 12.447], [2015.57, 12.901], [2016.04, 13.016],
           [2016.57, 13.083], [2017.03, 12.501], [2017.57, 11.95], [2018.02, 11.853], [2018.56, 11.98], [2019, 12.332], [2019.57, 12.976], [2020, 13.245],
           [2020.57, 13.137], [2021.01, 12.924], [2021.56, 12.218], [2022, 11.847], [2022.57, 11.842], [2023.01, 12.158], [2023.57, 12.697], [2024, 13.067],
           [2024.56, 13.422]]
      - label: "4.5 um, Spitzer (Vega mag)"
        style: points
        points:
          [[2004.02, 12.747], [2004.56, 12.002], [2004.62, 11.952], [2005.06, 11.89], [2005.65, 11.941], [2006.1, 12.243]]
      - label: "4.1 to 5.0 um, SPHEREx (Vega mag)"
        style: points
        points:
          [[2025.56, 12.535], [2026.04, 11.925], [2026.56, 11.686]]
      - label: "wave fitted to 2014 to 2024"
        style: line
        points:
          [[2003.98, 13.157], [2004.09, 13.079], [2004.2, 12.983], [2004.31, 12.871], [2004.42, 12.748], [2004.53, 12.617], [2004.64, 12.483], [2004.75, 12.351],
           [2004.86, 12.225], [2004.97, 12.108], [2005.08, 12.006], [2005.19, 11.92], [2005.3, 11.852], [2005.41, 11.805], [2005.52, 11.777], [2005.63, 11.77],
           [2005.74, 11.782], [2005.85, 11.813], [2005.96, 11.86], [2006.07, 11.921], [2006.17, 11.996], [2006.29, 12.082], [2006.39, 12.176], [2006.5, 12.278],
           [2006.61, 12.386], [2006.72, 12.496], [2006.83, 12.608], [2006.94, 12.719], [2007.05, 12.827], [2007.16, 12.928], [2007.27, 13.021], [2007.38, 13.103],
           [2007.49, 13.17], [2007.6, 13.22], [2007.71, 13.251], [2007.82, 13.261], [2007.93, 13.249], [2008.04, 13.214], [2008.15, 13.157], [2008.26, 13.079],
           [2008.37, 12.983], [2008.47, 12.871], [2008.59, 12.748], [2008.69, 12.617], [2008.91, 12.351], [2009.02, 12.225], [2009.13, 12.108], [2009.24, 12.006],
           [2009.35, 11.92], [2009.46, 11.852], [2009.57, 11.805], [2009.68, 11.777], [2009.79, 11.77], [2009.9, 11.782], [2010.01, 11.813], [2010.12, 11.86],
           [2010.23, 11.921], [2010.34, 11.996], [2010.45, 12.082], [2010.56, 12.176], [2010.66, 12.278], [2010.78, 12.386], [2011.1, 12.719], [2011.21, 12.827],
           [2011.32, 12.928], [2011.43, 13.021], [2011.54, 13.103], [2011.65, 13.17], [2011.76, 13.22], [2011.87, 13.251], [2011.98, 13.261], [2012.09, 13.249],
           [2012.2, 13.214], [2012.31, 13.157], [2012.42, 13.079], [2012.53, 12.983], [2012.64, 12.871], [2012.75, 12.748], [2012.86, 12.617], [2012.96, 12.483],
           [2013.08, 12.351], [2013.18, 12.225], [2013.29, 12.108], [2013.4, 12.006], [2013.51, 11.92], [2013.62, 11.852], [2013.73, 11.805], [2013.84, 11.777],
           [2013.95, 11.77], [2014.06, 11.782], [2014.17, 11.813], [2014.28, 11.86], [2014.39, 11.921], [2014.5, 11.996], [2014.61, 12.082], [2014.72, 12.176],
           [2014.83, 12.278], [2014.94, 12.386], [2015.05, 12.496], [2015.15, 12.608], [2015.27, 12.719], [2015.37, 12.827], [2015.48, 12.928], [2015.59, 13.021],
           [2015.7, 13.103], [2015.81, 13.17], [2015.92, 13.22], [2016.03, 13.251], [2016.14, 13.261], [2016.25, 13.249], [2016.36, 13.214], [2016.47, 13.157],
           [2016.58, 13.079], [2016.69, 12.983], [2016.8, 12.871], [2016.91, 12.748], [2017.02, 12.617], [2017.24, 12.351], [2017.35, 12.225], [2017.45, 12.108],
           [2017.57, 12.006], [2017.67, 11.92], [2017.78, 11.852], [2017.89, 11.805], [2018, 11.777], [2018.11, 11.77], [2018.22, 11.782], [2018.33, 11.813],
           [2018.44, 11.86], [2018.55, 11.921], [2018.66, 11.996], [2018.77, 12.082], [2018.88, 12.176], [2018.99, 12.278], [2019.1, 12.386], [2019.43, 12.719],
           [2019.54, 12.827], [2019.64, 12.928], [2019.76, 13.021], [2019.86, 13.103], [2019.97, 13.17], [2020.08, 13.22], [2020.19, 13.251], [2020.3, 13.261],
           [2020.41, 13.249], [2020.52, 13.214], [2020.63, 13.157], [2020.74, 13.079], [2020.85, 12.983], [2020.96, 12.871], [2021.07, 12.748], [2021.18, 12.617],
           [2021.29, 12.483], [2021.4, 12.351], [2021.51, 12.225], [2021.62, 12.108], [2021.73, 12.006], [2021.84, 11.92], [2021.94, 11.852], [2022.06, 11.805],
           [2022.16, 11.777], [2022.27, 11.77], [2022.38, 11.782], [2022.49, 11.813], [2022.6, 11.86], [2022.71, 11.921], [2022.82, 11.996], [2022.93, 12.082],
           [2023.04, 12.176], [2023.15, 12.278], [2023.37, 12.496], [2023.48, 12.608], [2023.59, 12.719], [2023.7, 12.827], [2023.81, 12.928], [2023.92, 13.021],
           [2024.03, 13.103], [2024.14, 13.17], [2024.24, 13.22], [2024.36, 13.251], [2024.46, 13.261], [2024.57, 13.249], [2024.68, 13.214], [2024.79, 13.157],
           [2024.9, 13.079], [2025.01, 12.983], [2025.12, 12.871], [2025.23, 12.748], [2025.34, 12.617], [2025.56, 12.351], [2025.67, 12.225], [2025.78, 12.108],
           [2025.89, 12.006], [2026, 11.92], [2026.11, 11.852], [2026.22, 11.805], [2026.33, 11.777], [2026.43, 11.77], [2026.55, 11.782], [2026.65, 11.813],
           [2026.76, 11.86], [2026.87, 11.921], [2026.98, 11.996], [2027.09, 12.082], [2027.2, 12.176], [2027.31, 12.278], [2027.42, 12.386], [2027.75, 12.719],
           [2027.86, 12.827], [2027.97, 12.928], [2028.08, 13.021], [2028.19, 13.103], [2028.3, 13.17], [2028.41, 13.22], [2028.52, 13.251], [2028.63, 13.261],
           [2028.73, 13.249], [2028.85, 13.214], [2028.95, 13.157], [2029.06, 13.079]]
---

## Plain-language summary
Some giant stars near the end of their lives swell and shrink slowly, like breathing. Each breath can push out gas that cools into dust. This star sits in the direction of the Triangulum Galaxy, about 2.7 million light-years away, and hides in so much dust that it hardly shows in visible light. In infrared light it fades to about a fifth and comes back, again and again, about every four years. Few stars are known to breathe that slowly.

## Introduction
Most pulsating giant stars have cycles of 100 to 1,000 days. The longest cycles belong to very bright, very dusty giants that lose mass quickly, and they are hard to measure because surveys must run for decades. This star was listed as variable from five Spitzer visits in 2004 and 2005, and from 24 um light. Those papers give no period for it.

## Methods
We compared the NEOWISE star lists of 2014 and 2024 over the sky and looked for stars that had faded. This one had, so we followed it back and forward: visit medians from AllWISE and NEOWISE, aperture light on six Spitzer mosaics at 3.6 and 4.5 um, and fits of the star and its neighbours on SPHEREx images, averaged to mimic the two WISE bands. We fitted a repeating wave to 2014 to 2024 only and then compared it with the other years.

## Results
- **The cycle.** NEOWISE covers two and a half turns. Alone it gives about 1,500 days.
- **It holds outside the fitted years.** WISE saw the star fade from a bright spell in January 2010. SPHEREx saw it climb by 1.0 mag from summer 2025 to summer 2026, as forecast. Its summer 2026 level at 3.4 um was 0.1 mag brighter than the curve.
- **It is not a strict clock.** Spitzer saw the star jump from faint in January 2004 to bright by July 2004, earlier than the curve. The dim spells also differ in depth.
- **Controls.** No neighbour swings as much, and no random light curve with the same size and memory followed a wave as well. The random curves test one simple kind of wandering only.

## Discussion
**A very slow pulsation that makes dust: our best guess.** It fits the size of the swing, the red colour and the earlier classification. SPHEREx light in summer 2026 dips near 1.9 um (3.2 sigma) and 2.4 um (2.4 sigma), where water and carbon monoxide absorb in cool stars. That is a hint only: each dip rests on a few images, and the other two visits are too sparse to confirm it.

**A hot pair of stars that makes dust once per orbit: not excluded.** Such pairs can brighten in infrared light every few years. They should show a smooth spectrum without water.

**An active galaxy behind Triangulum: unlikely, not excluded.** Its infrared colours alone would allow one, but a repeating wave over 16 years is not expected.

**A measuring fault: unlikely.** Three space telescopes see the swings, and neighbours stay level.

**Weak points.** No spectrum, so neither membership of Triangulum nor the type of star is proven here. Spitzer and WISE bands differ slightly. WISE blurs together everything within about 6 arcsec; Spitzer shows one dominant source.

## Open questions
- Does a spectrum show water, carbon monoxide and silicate, as in a cool giant?
- Will it be faint again around 2028 to 2029?
- Does its near-infrared light follow the same cycle?
