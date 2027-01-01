---
id: wdj0606-6419-debris-dips-15p8-hours
name: "WDJ060624.85-641925.79 (debris candidate)"
short_description: "Dead star that dims every 15.8 hours, perhaps behind crumbling rock"
claim: "Candidate transiting debris: the white dwarf Gaia DR4 5477544518994531584 shows dips that repeat every 15.8 hours in TESS images from 2018 to 2025, about 30% deep in July and August 2018 and shallower since, after Gaia saw it fade and flicker from mid-2017."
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
  cutout: "findings/assets/wdj0606-6419-debris-dips-15p8-hours/cutout.webp"
  cutout_label: "DESI Legacy Surveys DR10 colour (N up, E left)"
  fov_arcsec: 36
  survey: legacy
  blink_surveys: [legacy, dss2, unwise]
  scale_label: '36" (~3,800 AU at 105.6 pc)'
coords:
  ra_deg: 91.603884
  dec_deg: -64.323731
identifiers:
  - "Gaia DR4 5477544518994531584"
  - "Gaia DR3 5477544518994531584"
  - "TIC 737185905"
  - "WDJ060624.85-641925.79"
  - "GALEX J060625.0-641926"
summary_rows:
  - label: repeat time
    value: "15.8 h"
    dim: "15.75 to 15.89 h by season; not one strict clock"
  - label: deepest dips
    value: "about 30%"
    dim: "TESS sector 1, 2018; 38 of 38 rounds dim; a few % to 15% later"
  - label: signal strength
    value: "22"
    dim: "mean power over 33 sectors; best of 20 shuffles 2.6"
  - label: where the dips come from
    value: '0.5" from the star'
    dim: 'bootstrap 0.4" and 0.7"; nearest Gaia star is at 7.6"'
  - label: Gaia DR4
    value: "8% fainter after mid-2017"
    dim: "scatter 3.5% before, 6.0% after; lowest visit 72%"
  - label: star
    value: "G 18.16, 7,500 K, 105.6 pc"
    dim: "no infrared excess in CatWISE W1, W2"
viewer_data:
  plot:
    made_from: {"file": "findings/code/wdj0606-6419-debris-dips-15p8-hours/tess_2018_two_hour_light.csv", "x": "days", "y": ["change"], "err": "error"}
    mode: "scatter"
    x_label: "Time (days, BJD - 2457000)"
    y_label: "Change in brightness (%)"
    series:
      - label: "TESS, 2-hour averages"
        style: points
        points:
          [[1325.62, -15.07, 10.26], [1325.71, -13, 5.43], [1325.79, -19.62, 10.41], [1325.88, -12.8, 10.56], [1325.96, -3.67, 5.67], [1326.04, 0.82, 10.22], [1326.12, 10.75, 5.22], [1326.21, -20.65, 8.2],
           [1326.29, -20.12, 4.71], [1326.38, -27.48, 4.01], [1326.46, -21.75, 2.4], [1326.54, 6.17, 5.95], [1326.62, -3.02, 5.58], [1326.71, 11.22, 4.96], [1326.79, -4.1, 2.8], [1326.88, -6.45, 9.74],
           [1326.96, -2.65, 6.76], [1327.04, 3.17, 7.01], [1327.12, -7.2, 9.33], [1327.21, 9.57, 3.21], [1327.29, 6.6, 8.78], [1327.38, 17.12, 2.15], [1327.46, -6.28, 2.71], [1327.54, -7.58, 3.24],
           [1327.62, -8.55, 6.37], [1327.71, -17.85, 8.82], [1327.79, -30.3, 3.21], [1327.88, 15.6, 12.01], [1327.96, 24.48, 4.96], [1328.04, 17.05, 9.19], [1328.12, 4.2, 4.15], [1328.21, -4.4, 2.29],
           [1328.29, -8.12, 15.07], [1328.38, -4.2, 5.27], [1328.46, -20.6, 13.12], [1328.54, 12, 4], [1328.62, 15.03, 3.16], [1328.71, 9.18, 9.32], [1328.79, 3.23, 10.41], [1328.88, -4.03, 6.34],
           [1328.96, -2.83, 4.74], [1329.04, -10.03, 8.41], [1329.12, -23.05, 2.42], [1329.21, 2.38, 7.55], [1329.29, 0.93, 1.42], [1329.38, 5.28, 8.86], [1329.46, 6.05, 13.08], [1329.54, -2.92, 6.13],
           [1329.62, -5.97, 4.77], [1329.71, -7.83, 5.47], [1329.79, -26.15, 8.45], [1329.88, 5.38, 3.37], [1329.96, 26.07, 7.14], [1330.04, 11.15, 6.61], [1330.12, 10.3, 5.83], [1330.21, -6.25, 4.32],
           [1330.29, -15.45, 10.98], [1330.38, -23.77, 18.74], [1330.46, -25.25, 13.38], [1330.54, 14.32, 4.02], [1330.62, 9.88, 3.13], [1330.71, 7.95, 4.55], [1330.79, 3.95, 3.43], [1330.88, -7.62, 5.33],
           [1330.96, -9.15, 5.41], [1331.04, -26.12, 16.19], [1331.12, -9.93, 8.83], [1331.21, 0.97, 7.71], [1331.29, 12.1, 2.79], [1331.38, 7.03, 6.86], [1331.46, -3.02, 11.02], [1331.54, -8.35, 9.13],
           [1331.62, -20.38, 7.67], [1331.71, -37.23, 8.55], [1331.79, -3.35, 11.06], [1331.88, 11.62, 8.72], [1331.96, 3.27, 7.82], [1332.04, 16.68, 10.46], [1332.12, 3.73, 6.82], [1332.21, -10.5, 8.94],
           [1332.29, -3, 10.24], [1332.38, -9.78, 13.49], [1332.46, -7.28, 8.84], [1332.54, 8.1, 3.36], [1332.62, 8.6, 1.27], [1332.71, 7.95, 1.48], [1332.79, 6.35, 6.11], [1332.88, -4.43, 8.54],
           [1332.96, -8.12, 8.05], [1333.04, -13.07, 7.39], [1333.12, -9.85, 6.94], [1333.21, 15.68, 4.98], [1333.29, 12.32, 9.33], [1333.38, 4.08, 6.73], [1333.46, 2.02, 6.82], [1333.54, -12.25, 7.24],
           [1333.62, -21.05, 4.94], [1333.71, -31.75, 9.02], [1333.79, -1.15, 9.89], [1333.88, 10.15, 2.1], [1333.96, 3.58, 5.13], [1334.04, -0.93, 4], [1334.12, 0.95, 1.06], [1334.21, -7.17, 5.41],
           [1334.29, -20.25, 12.45], [1334.38, -14.7, 13.15], [1334.46, -5.85, 6.25], [1334.54, 6.5, 4.69], [1334.62, -0.3, 6.68], [1334.71, 8.03, 5.93], [1334.79, 11.62, 9.26], [1334.88, -7.67, 2.77],
           [1334.96, 0.8, 10.08], [1335.04, -23.75, 9.11], [1335.12, -1.7, 3.24], [1335.21, 20.1, 4.57], [1335.29, 11.75, 5.32], [1335.38, 6.2, 7.44], [1335.46, 6.35, 7.89], [1335.54, -4.42, 13.16],
           [1335.62, -24.7, 5.13], [1335.71, -28.35, 7.25], [1335.79, 15.43, 7.01], [1335.88, 9.2, 2.82], [1335.96, 5.53, 4.87], [1336.04, 11.95, 3.59], [1336.12, -11.32, 2.78], [1336.21, -9.25, 5.56],
           [1336.29, -9.38, 6.04], [1336.38, -20.3, 7.74], [1336.46, 15.53, 3.43], [1336.54, -6.1, 2.68], [1336.62, 8.35, 3.66], [1336.71, 4.55, 6.4], [1336.79, 9.78, 4.73], [1336.88, -0.05, 7.68],
           [1336.96, -19.07, 7.43], [1337.04, -32, 7], [1337.12, -1.88, 1.48], [1337.21, 4.55, 5.62], [1337.29, 6.72, 8.04], [1337.38, 6.7, 8.57], [1337.46, 6.08, 2.68], [1337.54, -23.18, 8.21],
           [1337.62, -19.6, 6.29], [1337.71, -16.32, 10.35], [1337.79, 6.33, 3.6], [1337.88, -3.7, 14.3], [1337.96, -0.05, 3.27], [1338.04, -3.65, 2.35], [1338.12, -2.7, 5.97], [1338.21, -9.8, 8.67],
           [1339.96, 1.65, 2.77], [1340.04, -7.15, 6.79], [1340.12, -11.05, 5.92], [1340.21, -8.15, 5.76], [1340.29, -25.07, 6.37], [1340.38, -6.3, 7.67], [1340.46, 9.03, 5.07], [1340.54, 5.47, 5.89],
           [1340.62, 3.7, 3.51], [1340.71, 5, 4.87], [1340.79, 2.08, 7.57], [1340.88, -18.62, 8.86], [1340.96, -36.8, 12.29], [1341.04, -0.07, 9.93], [1341.12, 6.28, 8.16], [1341.21, 11.97, 7.74],
           [1341.29, 12.15, 9.86], [1341.38, 17.85, 10.92], [1341.46, -5.95, 5.45], [1341.54, -4.2, 2.79], [1341.62, -27.5, 15.99], [1341.71, 7.83, 8.24], [1341.79, 18.8, 1.61], [1341.88, 12.38, 4.84],
           [1341.96, 16.9, 3.05], [1342.04, 17.1, 8.85], [1342.12, 3.45, 13.05], [1342.29, -26.12, 4.52], [1342.38, -11.97, 10.24], [1342.46, 0.4, 5.69], [1342.54, 10.18, 4.75], [1342.62, -4.1, 4.58],
           [1342.71, 0.88, 3.74], [1342.79, -7, 7.92], [1342.88, -14.38, 7.77], [1342.96, -29.48, 6.85], [1343.04, -14.6, 2.9], [1343.12, 10.68, 7.16], [1343.21, 16.52, 6.96], [1343.29, -1.7, 3.88],
           [1343.38, 4, 3.38], [1343.46, -8.2, 6.35], [1343.54, 7.72, 13.25], [1343.62, -19.3, 7.37], [1343.71, 4.4, 7.21], [1343.79, 28.25, 5.91], [1343.88, 7.7, 4.78], [1343.96, 4, 5.23],
           [1344.04, 9.07, 7.51], [1344.12, 1.82, 5.04], [1344.21, -23.3, 10.13], [1344.29, -9.78, 4.44], [1344.38, 12.72, 5.17], [1344.46, 13.88, 7.62], [1344.54, 9.78, 4.05], [1344.62, 2.48, 2.28],
           [1344.79, 3.65, 10.05], [1344.88, -21.3, 12.78], [1344.96, -25.55, 2.95], [1345.04, -14.2, 9.05], [1345.12, 0.3, 6.1], [1345.21, 8.35, 3.74], [1345.29, 9.47, 5.11], [1345.38, -8.97, 13.92],
           [1345.46, -10.9, 4.97], [1345.54, -24.57, 7.34], [1345.62, -10.68, 3.97], [1345.71, 15.57, 6.16], [1345.79, 1.8, 9.16], [1345.88, 8.28, 2.45], [1345.96, 0.05, 6.93], [1346.04, -3.1, 9.76],
           [1346.12, 9.55, 7.04], [1346.21, -22.12, 7.42], [1346.29, -13.9, 6.76], [1346.38, 7, 5.58], [1346.46, -5.8, 6.92], [1346.54, 14.28, 6.35], [1346.62, 9.88, 6.37], [1346.71, 1.05, 6.3],
           [1346.79, 6.7, 7.29], [1346.88, -23.8, 6.64], [1346.96, -16.05, 8.24], [1347.04, 18, 5.08], [1347.12, 20.75, 7.68], [1347.29, 6.47, 4.58], [1347.38, -0.82, 19.41], [1347.46, -0.1, 7.92],
           [1347.54, -23.4, 3.78], [1347.62, -7.35, 14.47], [1347.7, -3.23, 6.22], [1347.79, 1.23, 10.96], [1347.88, 11.97, 4.64], [1347.96, 0.28, 9.62], [1348.04, 11.47, 5.33], [1348.12, 6.8, 8.54],
           [1348.2, -28.13, 9.91], [1348.38, -16.05, 5.1], [1348.55, -10.3, 21.31], [1348.62, -6.65, 9.72], [1348.71, 18.43, 5.98], [1348.87, -38.77, 19.64], [1348.95, 6.03, 9.48], [1349.03, 8.87, 4.42],
           [1349.12, 16.13, 8.44], [1349.22, 20.7, 19.98], [1349.38, -5.58, 6.86], [1349.46, -8.15, 12.54], [1349.54, -31.02, 5.35], [1349.62, -1.05, 9.03], [1349.79, -1.02, 2.8], [1349.88, -0.95, 4.21],
           [1349.96, 3.6, 3.43], [1350.04, -12.15, 6.39], [1350.12, -15.45, 3.57], [1350.21, -32.33, 2.87], [1350.29, -6.5, 5.06], [1350.38, 3.88, 2.62], [1350.46, 0.65, 6.01], [1350.54, 16.48, 5.95],
           [1350.62, -1.27, 12.27], [1350.71, 0.23, 3.5], [1350.79, -1.93, 8.68], [1350.88, -6.28, 5.35], [1350.96, 8.3, 8.91], [1351.04, 27.23, 3.03], [1351.12, 26, 8.17], [1351.21, 29.25, 2.65],
           [1351.29, 9.72, 7.32], [1351.38, -5.03, 9.44], [1351.46, -14.4, 3.67], [1351.54, -8.15, 5.21], [1351.62, 0.82, 10.62], [1351.71, 6.22, 7.41], [1351.79, 6.53, 3.58], [1351.88, 1.52, 7.44],
           [1351.96, 0.95, 7.36], [1352.04, -6.38, 5.75], [1352.12, -11.22, 8.36], [1352.29, -21.23, 2.55], [1352.38, -6.92, 3.87], [1352.46, 0.82, 8.27], [1352.54, 1.4, 7.33], [1352.62, -16, 8.93],
           [1352.71, -9.45, 5.1], [1352.79, -31.85, 6.36], [1352.87, -17.37, 4.93]]
reproduce:
  command: "python3 findings/code/wdj0606-6419-debris-dips-15p8-hours/verify.py"
  files:
    - path: findings/code/wdj0606-6419-debris-dips-15p8-hours/tess_2018_two_hour_light.csv
      label: The numbers in the chart
    - path: findings/code/wdj0606-6419-debris-dips-15p8-hours/verify.py
      label: Redo the period test, the shuffle control and the Gaia numbers from the tables
    - path: findings/code/wdj0606-6419-debris-dips-15p8-hours/tess_light_2018_2021.csv
      label: TESS light in 30-minute bins, sectors 1 to 39
    - path: findings/code/wdj0606-6419-debris-dips-15p8-hours/tess_light_2023_2025.csv
      label: TESS light in 30-minute bins, sectors 61 to 98
    - path: findings/code/wdj0606-6419-debris-dips-15p8-hours/tess_sectors.csv
      label: Best period, depth and harmonic strengths for each sector
    - path: findings/code/wdj0606-6419-debris-dips-15p8-hours/gaia_dr4_visits.csv
      label: Gaia DR4 visits in G, BP and RP
    - path: findings/code/wdj0606-6419-debris-dips-15p8-hours/control_stars.csv
      label: The same search on 8 ordinary white dwarfs, a known debris star and 3 listed dimmers
    - path: findings/code/wdj0606-6419-debris-dips-15p8-hours/neighbours.csv
      label: Gaia stars within 60 arcseconds
    - path: findings/code/wdj0606-6419-debris-dips-15p8-hours/decam_nsc.csv
      label: DECam brightnesses from NSC DR2, 2012 to 2019
    - path: findings/code/wdj0606-6419-debris-dips-15p8-hours/skymapper.csv
      label: SkyMapper DR4 brightnesses
    - path: findings/code/wdj0606-6419-debris-dips-15p8-hours/tessffi.py
      label: Fit of the star in TESS full-frame pixels
    - path: findings/code/wdj0606-6419-debris-dips-15p8-hours/loc.py
      label: Map of where the 15.8-hour signal comes from
    - path: findings/code/wdj0606-6419-debris-dips-15p8-hours/controls.py
      label: Download and measure the control stars
    - path: findings/code/wdj0606-6419-debris-dips-15p8-hours/period_search.py
      label: Trend removal and period search functions
  data_inputs: "MAST TESScut, 13x13 pixel cutouts at the star, 41 sectors from 1 to 98; ESA Gaia DR4 epoch photometry"
credit:
  observed_by: "NASA TESS; ESA Gaia; SkyMapper (ANU); CTIO Blanco with DECam"
  measured_by: "TESS full-frame light by Derek Gathright with Claude; Gaia light by Gaia DPAC; SkyMapper DR4; NOIRLab Source Catalog DR2"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic). The star was first flagged as a Gaia-only dimming lead in CraigVG's wd-fading-gaia-dr4 project (December 2026)."
data:
  survey: "TESS; Gaia; SkyMapper; DECam; DESI Legacy Surveys; CatWISE"
  release: "TESS full-frame images, sectors 1 to 98; Gaia DR4; SkyMapper DR4; NSC DR2; Legacy Surveys DR10; CatWISE2020"
  usage_rules: "Public archives; acknowledge NASA TESS and MAST, ESA Gaia and DPAC, SkyMapper, NOIRLab and the Legacy Surveys"
known_check:
  date: "2027-01-01"
  sources:
    - "SIMBAD (South African mirror): listed only as a white dwarf, type DA from Gaia spectra, 5 catalogue papers"
    - "AAVSO VSX, TESS objects of interest, Gaia DR4 orbits and Gaia DR3 variables: not listed"
    - "Skydex repository, all files: one row in the sample table of white-dwarf-slow-waves-cooling-age, no light curve result"
    - "github.com/CraigVG/wd-fading-gaia-dr4: listed as a Gaia-only lead, no second survey and no period"
    - "github.com/carson-olaf/gaia-dr4-deep-dimming: not listed"
    - "Could not check: Zenodo (rate limited), community TESS objects, the TESS eclipsing binary list"
  result: "The fading had been flagged from Gaia alone. No report of the 15.8-hour dips was found."
reported_to: "not yet"
---

## Plain-language summary
This dead star dims every 15.8 hours, sometimes by about a third, and the dips change shape from month to month. That is what a cloud of broken rock circling the star would do, and only a small number of white dwarfs are known to show it.

## Introduction
Rocky bodies that stray too close to a white dwarf are torn apart, and a few such stars are dimmed by the pieces. This one was known as a Gaia-only fading lead, with no second survey and no period.

## Methods
We fitted the star in TESS full-frame pixels (41 sectors, 33 usable for the period), removed trends slower than 2.5 days and averaged the power at each period over sectors. Controls were 20 time shuffles, 8 ordinary white dwarfs and the known debris star J0328-1219, whose 9.9-hour signal came back. We then mapped which pixels carry the signal.

## Results
The 15.8-hour signal has a mean power of 22, against 2.6 for the best of 20 shuffles. In the first 10 sectors it reaches 35, and the best control star reaches 5 between 2 and 30 hours. In sector 1 all 38 rounds were dimmer at the expected time, with a typical dip about 2.5 hours wide and 30% deep. The signal is centred on the white dwarf, and the nearest Gaia star fits much worse (chi-square higher by 164).

| Season | Best period (h) |
|---|---|
| 2018 to 2019 | 15.89 |
| 2020 to 2021 | 15.85 |
| 2023 | 15.79 |
| 2025 | 15.75 |

In September 2018 Gaia saw the star drop from 99% to 84% within two hours, and the folded TESS light falls by 15% at the same phase. Gaia's other nine visits during TESS sectors do not test it further: the match over all of them is not significant.

## Discussion
An eclipsing companion should keep a fixed depth and would add infrared light, which is not seen. Star spots would not give dips this deep and narrow that change so much. A pulsating star hidden behind it would keep its strength, while this signal fell about fourfold within months. Sector 27 was left out of the period test because it holds a strong 24-hour instrument signal. TESS noise is 18% per half hour, so single later dips are not seen on their own, and the depth scale depends on the catalogue brightness. Two of the other stars we measured showed strong false signals from neighbours 17" and 31" away, so the position test matters. Nobody has looked for metals in a sharp spectrum. Fast photometry over two nights on a 1 to 4 metre southern telescope, plus that spectrum, would confirm or refute this.
