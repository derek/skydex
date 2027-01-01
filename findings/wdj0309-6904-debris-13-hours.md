---
id: wdj0309-6904-debris-13-hours
name: "WDJ030929.20-690428.13 (debris candidate)"
short_description: "Dead star that changes by tens of percent on a 13-hour beat, with warm dust and calcium"
claim: "Candidate transiting debris: the white dwarf Gaia DR3 4646377710523903104 (TIC 650300054) changes by tens of percent every 13.1 hours in TESS images in 2018 to 2020 and every 12.85 hours in 2023 to 2025, with a shape that changes between seasons. It is also 8 and 14 times brighter than a bare star at 3.4 and 4.6 micrometres, and public VLT spectra show calcium."
claim_type: new discovery
kind: dipper
status: candidate
uat:
  - White dwarf stars
  - Debris disks
  - Transits
  - Variable stars
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2027-01-01"
images:
  cutout: "findings/assets/wdj0309-6904-debris-13-hours/cutout.webp"
  cutout_label: "DESI Legacy Surveys DR10 colour (N up, E left)"
  fov_arcsec: 38
  survey: legacy
  blink_surveys: [legacy, dss2, unwise]
  scale_label: '38" (~5,800 AU at 152 pc)'
coords:
  ra_deg: 47.37202
  dec_deg: -69.07423
identifiers:
  - "Gaia DR3 4646377710523903104"
  - "Gaia DR4 4646377710523903104"
  - "TIC 650300054"
  - "WDJ030929.20-690428.13"
  - "GALEX J030929.2-690427"
summary_rows:
  - label: repeat time
    value: "13.1 h, then 12.85 h"
    dim: "2018 to 2020, then 2023 to 2025"
  - label: size of the change
    value: "+71% in 2018, -29% in 2025"
    dim: "average cycle, against the catalogue brightness"
  - label: signal strength
    value: "484 and 436"
    dim: "Jul-Aug 2018 and Jul-Nov 2025; highest of 100 shuffles 52 and 47"
  - label: nearby stars
    value: "weaker in 11 of 11 sectors"
    dim: "20 stars of similar brightness, same test"
  - label: infrared
    value: "8x at 3.4 um, 14x at 4.6 um"
    dim: "CatWISE2020 against a bare 10,430 K star"
  - label: calcium
    value: "Ca II K, 0.39 and 0.34 angstrom"
    dim: "two public X-shooter spectra, 7 Dec 2023, errors 0.02"
  - label: star
    value: "G 18.75, 10,430 K, 152 pc"
    dim: 'nearest Gaia star 13" away, tested and ruled out'
reproduce:
  command: "python3 findings/code/wdj0309-6904-debris-13-hours/verify.py"
  files:
    - path: findings/code/wdj0309-6904-debris-13-hours/tess_folds.csv
      label: The numbers in the chart
    - path: findings/code/wdj0309-6904-debris-13-hours/verify.py
      label: Redo the shuffle, nearby-star, infrared and Gaia tests from the tables
    - path: findings/code/wdj0309-6904-debris-13-hours/tess_light.csv
      label: TESS light in 15 or 30-minute steps, 13 sectors from 1 to 97
    - path: findings/code/wdj0309-6904-debris-13-hours/tess_seasons.csv
      label: Best period, strength and shuffles in each season
    - path: findings/code/wdj0309-6904-debris-13-hours/control_stars.csv
      label: The same test on 20 nearby stars
    - path: findings/code/wdj0309-6904-debris-13-hours/infrared.csv
      label: Visible and infrared brightness
    - path: findings/code/wdj0309-6904-debris-13-hours/neowise.csv
      label: NEOWISE brightness, 2014 to 2024
    - path: findings/code/wdj0309-6904-debris-13-hours/gaia_dr4_visits.csv
      label: Gaia DR4 visits in G, BP and RP
    - path: findings/code/wdj0309-6904-debris-13-hours/neighbours.csv
      label: Gaia DR4 stars nearby
    - path: findings/code/wdj0309-6904-debris-13-hours/period_search_and_map.py
      label: Period search and the map of where a signal comes from
    - path: findings/code/wdj0309-6904-debris-13-hours/tess_ffi_light.py
      label: Fit of one star in TESS full-frame pixels
    - path: findings/code/wdj0309-6904-debris-13-hours/cubewcs.py
      label: Read the headers of the TESS full-frame cubes
  data_inputs: "MAST TESS full-frame image cubes, 13 sectors from 1 to 97; Gaia DR4 epoch photometry; CatWISE2020, AllWISE and NEOWISE; VISTA VHS; ESO archive X-shooter spectra of 7 December 2023, programme 112.25GY.001"
credit:
  observed_by: "NASA TESS; NASA WISE; ESA Gaia; ESO VLT (programme 112.25GY.001, PI Gentile Fusillo) and VISTA; DESI Legacy Surveys"
  measured_by: "TESS full-frame light and calcium line by Derek Gathright with Claude; CatWISE2020; VISTA VHS"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic). Gentile Fusillo and colleagues had already taken the VLT spectra, in a programme on dust and debris at white dwarfs."
data:
  survey: "TESS; WISE; Gaia; VISTA; ESO VLT X-shooter; DESI Legacy Surveys"
  release: "TESS full-frame images, sectors 1 to 97; Gaia DR3 and DR4; CatWISE2020, AllWISE, NEOWISE; VHS (ESO VHS_CAT_V3); ESO Phase 3; Legacy Surveys DR10"
  usage_rules: "Public archives. Based on data obtained from the ESO Science Archive Facility, programme 112.25GY.001. Acknowledge NASA TESS and MAST, WISE and IRSA, ESA Gaia and DPAC, ESO and the Legacy Surveys"
known_check:
  date: "2027-01-01"
  sources:
    - "SIMBAD (South African mirror): white dwarf candidate, 3 catalogue papers"
    - "AAVSO VSX: listed only as a Gaia variable, no type or period"
    - "ESO archive: X-shooter spectra taken by a team that studies debris at white dwarfs, public since December 2024; no paper naming the star was found"
    - "OpenAlex full text for three names of the star: nothing"
    - "arXiv sources of nine papers on debris at white dwarfs (2024 to 2026): not mentioned"
    - "Zenodo: Gaia DR4 dip candidate catalogue v2.1.0 with its list of earlier reports (25637048), and 24904920: not listed"
    - "Madurga Favieres et al. 2024 (A&A 688, A168), VizieR position search: not listed"
    - "Skydex repository, all files: only in two test tables of white-dwarf-periodic-candidates-gaia-dr4-ztf-tess, where a 1.38-hour Gaia period was not supported by TESS"
    - "GitHub list of fading white dwarfs in Gaia DR4 (CraigVG): not listed"
    - "TESS candidates at ExoFOP (TOI and community lists) and the TESS eclipsing binary list: not listed"
  result: "Known as a variable white dwarf with public spectra. No report of the 13-hour pattern, the infrared glow or the calcium was found."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/wdj0309-6904-debris-13-hours/tess_folds.csv", "x": "hours", "y": ["change"], "err": "error", "by": "season"}
    mode: "scatter"
    x_label: "Hours in the cycle"
    y_label: "Change in brightness (%)"
    series:
      - label: "Jul to Aug 2018, every 13.09 h"
        style: points
        points:
          [[0.25, -7.19, 3.21], [0.75, -4.23, 2.88], [1.26, 1.26, 3.28], [1.76, -1.93, 3.43], [2.26, -1.27, 3.49], [2.77, -1.98, 3.04], [3.27, -2.2, 3.65], [3.77, -7.67, 3.63],
           [4.28, -5.78, 3.69], [4.78, -6.25, 3.9], [5.28, -0.64, 4.46], [5.79, 30.11, 3.59], [6.29, 54.62, 4.18], [6.79, 71.1, 4.26], [7.3, 41, 5.76], [7.8, 7.43, 4.83],
           [8.3, -2.09, 3.51], [8.81, -10.88, 3.57], [9.31, -10.89, 2.9], [9.81, -14.72, 3.39], [10.32, -20.67, 3.55], [10.82, -11.88, 4.42], [11.32, -6.59, 3.55], [11.83, -9.95, 3.26],
           [12.33, 0.91, 3.77], [12.83, 0.57, 3.55]]
      - label: "Jul to Nov 2025, every 12.85 h"
        style: points
        points:
          [[0.25, 13.77, 2.65], [0.74, 18.67, 2.88], [1.24, 6.16, 2.96], [1.73, 5.16, 2.54], [2.22, 4.85, 2.33], [2.72, 7.25, 2.71], [3.21, 4.85, 2.49], [3.71, 2.88, 2.46],
           [4.2, 5.47, 2.55], [4.69, 0.95, 2.51], [5.19, 3.14, 2.42], [5.68, -12.73, 2.42], [6.18, -18.1, 2.36], [6.67, -29.18, 2.65], [7.16, -27.85, 2.27], [7.66, -16.68, 2.64],
           [8.15, -1.34, 2.66], [8.65, 2.51, 2.46], [9.14, 2.24, 2.48], [9.63, -1.31, 2.66], [10.13, -2.99, 2.6], [10.62, -10.85, 2.53], [11.12, -7.28, 2.73], [11.61, 10.38, 2.81],
           [12.1, 15.52, 2.86], [12.6, 18.26, 2.75]]
---

## Plain-language summary
This dead star gets much dimmer and brighter on a 13-hour beat, and the pattern changes from year to year. It also glows in infrared, as warm dust would, and its light shows calcium. Broken rock circling the star would explain all three.

## Introduction
Rocky bodies that stray too close to a white dwarf are torn apart. Some such stars are dimmed by the pieces, some have a disk of warm dust, and many have swallowed calcium. Few are known to show all three.

## Methods
We fitted the star in TESS full-frame pixels (13 sectors), removed trends slower than 2.5 days and searched periods from 1 to 53 hours with up to four harmonics. Controls were shuffled light, 20 nearby stars, and a map of which pixels carry the signal. The star came out of a search of 29,651 white dwarfs. In 780 planted tests, periods near 13 to 16 hours were found no more often than others.

## Results

| Season | Best period (h) | Strength | Highest of 100 shuffles |
|---|---|---|---|
| Jul to Aug 2018 | 13.09 | 484 | 52 |
| Aug to Sep 2018 | 13.09 | 103 | 33 |
| Mar to Apr 2019 | 12.98 | 54 | 27 |
| Aug to Sep 2020 | 13.10 | 133 | 39 |
| Jul to Sep 2023 | 12.85 | 217 | 52 |
| Mar to Apr 2025 | 12.84 | 96 | 47 |
| Jul to Nov 2025 | 12.85 | 436 | 47 |

In July 2018 the star had a bright window of about two hours in each cycle. By 2023 the pattern was mostly dips. Sector 3 shows no clear signal and sector 28 only a marginal one.

The map puts the signal within 3" of the white dwarf. A red star 13" away and a galaxy 24" away fit much worse.

Gaia DR4 made 87 visits from 2014 to 2020. They scatter by 25% against errors of 1.6%, and three are below half the usual bright level.

The star is 8 and 14 times too bright at 3.4 and 4.6 micrometres. Dust near 1,150 K fits. At K it is only 2.2 times too bright, which is too red for a brown dwarf companion.

Both X-shooter spectra show the calcium K line, at +5 and +8 km/s. That matches the star's hydrogen lines, so the calcium belongs to the star.

## Discussion
A spinning spotted star would keep one period and would not glow in infrared. A stellar or brown dwarf companion would show in J and K light. The period shift of 2% and the changing shape fit clumps on slightly different orbits.

Only TESS shows the beat. Gaia's own visits confirm the big changes but not the 13 hours: a same-weeks comparison of seven visits was inconclusive. The sizes depend on the star's catalogue brightness, because TESS pixels are wide. The 12-micrometre light may come from the galaxy.

Two nights of fast photometry from the southern hemisphere would show single events and test the beat. The team behind the VLT spectra may know more.
