---
id: wdj1524-8050-debris-dips-14p2-hours
name: "WDJ152441.21+805012.78 (debris candidate)"
short_description: "Dead star that dims about every 14.2 hours and may glow with warm dust"
claim: "Candidate transiting debris: the white dwarf Gaia DR3 1721066238153407872 shows dips of about 8% that repeat every 14.22 hours in TESS images from November 2019 to February 2020, and weaker ones at 14.83 and 14.15 hours in later seasons, and it is about 3 times brighter at 3.4 micrometres than a bare star."
claim_type: new discovery
kind: dipper
uat:
  - White dwarf stars
  - Debris disks
  - Transits
  - Variable stars
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutout: "findings/assets/wdj1524-8050-debris-dips-14p2-hours/cutout.webp"
  cutout_label: "DESI Legacy Surveys DR9 colour (N up, E left)"
  fov_arcsec: 36
  survey: legacy
  blink_surveys: [legacy, dss2, unwise]
  scale_label: '36" (~7,200 AU at 200 pc)'
coords:
  ra_deg: 231.171056
  dec_deg: 80.836995
identifiers:
  - "Gaia DR3 1721066238153407872"
  - "Gaia DR4 1721066238153407872"
  - "TIC 1102678342"
  - "WDJ152441.21+805012.78"
  - "GALEX J152441.2+805013"
summary_rows:
  - label: repeat time
    value: "14.22 h"
    dim: "2019-20; 14.83 h in 2022 and 2022-23, 14.15 h in late 2024"
  - label: dip
    value: "about 8%, 4 h wide"
    dim: "average of all rounds, TESS sectors 19 to 21"
  - label: signal strength
    value: "193"
    dim: "2019-20; highest of 100 shuffles 38"
  - label: nearby stars
    value: "weaker in 10 of 10 sectors"
    dim: "20 stars of similar brightness, same test"
  - label: infrared
    value: "3.1x at 3.4 um, 4.4x at 4.6 um"
    dim: "CatWISE2020 against a bare 11,300 K star"
  - label: star
    value: "G 18.4, 11,300 K, 200 pc"
    dim: 'nearest Gaia star 25" away, G 20.3'
viewer_data:
  plot:
    made_from: {"file": "findings/code/wdj1524-8050-debris-dips-14p2-hours/tess_fold_14p22h.csv", "x": "hours", "y": ["change"], "err": "error"}
    mode: "scatter"
    x_label: "Hours in the 14.22-hour cycle"
    y_label: "Change in brightness (%)"
    series:
      - label: "TESS, November 2019 to February 2020, all rounds averaged"
        style: points
        points:
          [[0.2, 1.69, 1.59], [0.59, 0.65, 1.45], [0.99, -0.19, 1.44], [1.38, -0.33, 1.41], [1.78, 0.72, 1.49], [2.17, 1.71, 1.47], [2.57, 1.51, 1.56], [2.96, -0.39, 1.51], [3.36, -2.6, 1.43], [3.75, -1.14, 1.29], [4.15, -6.19, 1.44], [4.54, -5.81, 1.37], [4.94, -7.91, 1.58], [5.33, -7.62, 1.42], [5.73, -7.67, 1.42], [6.12, -7.06, 1.54], [6.52, -5.41, 1.66], [6.91, 0.59, 1.53], [7.31, 3.69, 1.29], [7.7, 4.23, 1.7], [8.1, 3.74, 1.38], [8.49, 3.05, 1.3], [8.89, 1.83, 1.45], [9.28, 2.26, 1.49], [9.68, 4.81, 1.52], [10.07, 0.79, 1.38], [10.47, 1.95, 1.59], [10.86, 4.23, 1.38], [11.26, 1.58, 1.67], [11.65, 2.51, 1.29], [12.05, 3.18, 1.37], [12.44, 3.91, 1.76], [12.84, 0.1, 1.5], [13.23, 2.79, 1.51], [13.63, 2.58, 1.3], [14.02, 3.1, 1.45]]
reproduce:
  command: "python3 findings/code/wdj1524-8050-debris-dips-14p2-hours/verify.py"
  files:
    - path: findings/code/wdj1524-8050-debris-dips-14p2-hours/tess_fold_14p22h.csv
      label: The numbers in the chart
    - path: findings/code/wdj1524-8050-debris-dips-14p2-hours/verify.py
      label: Redo the shuffle test, the nearby-star test and the infrared test from the tables
    - path: findings/code/wdj1524-8050-debris-dips-14p2-hours/tess_light_30min.csv
      label: TESS light in 30-minute bins, 19 sectors from 14 to 86
    - path: findings/code/wdj1524-8050-debris-dips-14p2-hours/tess_sectors.csv
      label: Best period and depth in each sector
    - path: findings/code/wdj1524-8050-debris-dips-14p2-hours/control_stars.csv
      label: The same test on 20 nearby stars
    - path: findings/code/wdj1524-8050-debris-dips-14p2-hours/infrared.csv
      label: Visible and infrared brightness
    - path: findings/code/wdj1524-8050-debris-dips-14p2-hours/infrared_controls.csv
      label: CatWISE brightness of similar white dwarfs
    - path: findings/code/wdj1524-8050-debris-dips-14p2-hours/neighbours.csv
      label: Gaia stars within 90 arcseconds
    - path: findings/code/wdj1524-8050-debris-dips-14p2-hours/ztf_light.csv
      label: ZTF light curve
    - path: findings/code/wdj1524-8050-debris-dips-14p2-hours/gaia_dr4_visits.csv
      label: Gaia DR4 visits in G, BP and RP
    - path: findings/code/wdj1524-8050-debris-dips-14p2-hours/tess_ffi_light.py
      label: Fit of one star in TESS full-frame pixels
    - path: findings/code/wdj1524-8050-debris-dips-14p2-hours/period_search_and_map.py
      label: Period search and the map of where a signal comes from
    - path: findings/code/wdj1524-8050-debris-dips-14p2-hours/controls.py
      label: Measure the nearby stars
    - path: findings/code/wdj1524-8050-debris-dips-14p2-hours/cubewcs.py
      label: Read the headers of the TESS full-frame cubes
  data_inputs: "MAST TESS full-frame image cubes, 19 sectors from 14 to 86; CatWISE2020; Legacy Surveys DR9; Pan-STARRS DR2; ZTF; Gaia DR3 and DR4"
credit:
  observed_by: "NASA TESS; NASA WISE; ESA Gaia; Pan-STARRS; ZTF; DESI Legacy Surveys"
  measured_by: "TESS full-frame light by Derek Gathright with Claude; CatWISE2020; Legacy Surveys DR9; Pan-STARRS DR2"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic). Madurga Favieres et al. 2024 (A&A 688, A168) had already measured the infrared light."
data:
  survey: "TESS; WISE; Gaia; ZTF; Pan-STARRS; DESI Legacy Surveys"
  release: "TESS full-frame images, sectors 14 to 86; CatWISE2020; Gaia DR3 and DR4; ZTF public light curves; Pan-STARRS DR2; Legacy Surveys DR9"
  usage_rules: "Public archives; acknowledge NASA TESS and MAST, WISE and IRSA, ESA Gaia and DPAC, ZTF, Pan-STARRS and the Legacy Surveys"
known_check:
  date: "2027-01-01"
  sources:
    - "SIMBAD (South African mirror): white dwarf, type DA from Gaia spectra, 5 catalogue papers"
    - "AAVSO VSX and Gaia DR3: listed as a variable white dwarf, no period"
    - "Eyer et al. 2019, through Gavras et al. 2023: on a list of possible pulsating (ZZ Ceti) white dwarfs"
    - "Madurga Favieres et al. 2024, table 3: infrared brightness measured, below their cut for faint stars, so marked No Excess"
    - "Bhattacharjee et al. 2025 and arXiv 2609.08923 (debris around white dwarfs): not mentioned"
    - "Skydex repository, all files: in the sample tables of four other entries, no light-curve result"
    - "Two GitHub lists of fading white dwarfs in Gaia DR4 (CraigVG, carson-olaf): not listed"
    - "Could not check: Zenodo (rate limited), community TESS objects, the TESS eclipsing binary list"
  result: "Known as a variable white dwarf. No report of the 14-hour dips was found."
reported_to: "not yet"
---

## Plain-language summary
This dead star dims about every 14 hours, and the dips change from year to year. It also looks too bright in infrared, as warm dust would make it. Broken rock circling the star could do both, but neither is proven.

## Introduction
Rocky bodies that stray too close to a white dwarf are torn apart. A few such stars are dimmed by the pieces, and some have a disk of warm dust.

## Methods
We fitted the star in TESS full-frame pixels (19 sectors), removed trends slower than 2.5 days and searched periods from 1 to 53 hours with up to four harmonics. Controls were shuffled light, 20 nearby stars, and a map of which pixels carry the signal. We compared the infrared light with 1,434 white dwarfs of similar brightness and temperature.

## Results

| Season | Best period (h) | Strength | Highest of 100 shuffles |
|---|---|---|---|
| Nov 2019 to Feb 2020 | 14.22 | 193 | 38 |
| Jan to Feb 2022 | 14.83 | 32 | 26 |
| Nov 2022 to Jan 2023 | 14.83 | 52 | 30 |
| Nov to Dec 2024 | 14.15 | 40 | 30 |

The signal is centred on the white dwarf to within one 6" step of the map. In ten sectors, chosen because the signal looked strongest there, it beats all 20 nearby stars. In the other nine it is weak or absent.

The star is 3.1 and 4.4 times too bright at 3.4 and 4.6 micrometres. Dust near 1,500 K fits.

## Discussion
A spinning spotted star or a companion would keep one period, and this one shifts by 4%. The star is also at the right temperature to pulsate, and its flicker in Gaia and ZTF may be just that. Pulses last minutes. TESS could turn them into a slow signal only by sampling, and its 30-minute exposures would cut that to 3% of the true size, so they cannot explain an 8% dip.

The infrared excess is weaker evidence. WISE pictures are blurry, 40 of the 1,434 comparison stars look as red, and a faint hidden galaxy is possible. Legacy Surveys images show none brighter than about z 23.

TESS noise is about 15% per half hour, so single dips are not seen on their own. Gaia DR4 scatters by 4.4% against errors of 1%. Eight of its visits fall inside TESS sectors 14, 19 and 20 and tend to be lower where TESS is lower, but eight are too few to prove the rhythm, and no other telescope shows it. Two nights of fast photometry on a 1 to 4 metre northern telescope, and a spectrum showing whether the star has metals, would confirm or refute this.
