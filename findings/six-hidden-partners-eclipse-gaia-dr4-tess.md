---
id: six-hidden-partners-eclipse-gaia-dr4-tess
name: "TIC 323352861 and five more hidden partners"
batch_count: 6
short_description: "Six stars that dim when an unseen partner lines up, once every 1.6 to 4.9 years"
claim: "Six stars on edge-on Gaia DR4 orbits of 572 to 1,804 days show eclipses in TESS close to the line-up times the Gaia orbits forecast: TIC 323352861 (two eclipses, one of each kind), TIC 198384632, TIC 357416933, TIC 18067612, TIC 464484908 and TIC 448780301. Depths are 7 to 42 percent of the star's light and durations 6.7 to 20 hours. The partners weigh about 0.4 to 1.2 Suns and block or give too much light to be white dwarfs, neutron stars or black holes. They came out of a search for self-lensing flashes, which found none. Candidates: no follow-up spectra, and only TIC 323352861 has two clear eclipses."
claim_type: "candidate, archival photometry and astrometry"
status: candidate
kind: eclipsing-binary
uat:
  - "Eclipsing binary stars"
  - "Astrometric binary stars"
  - "Gravitational microlensing"
  - "Low mass stars"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-31"
viewer: data-plot
images:
  cutout: "findings/assets/six-hidden-partners-eclipse-gaia-dr4-tess/cutout.webp"
  cutout_label: "TIC 323352861 (centre), DSS colour, N up, E left"
  fov_arcsec: 360
  survey: auto
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 131.092470
  dec_deg: -82.095290
  epoch_mjd: null
identifiers:
  - "Gaia DR4 5195319404772344320"
  - "TIC 323352861"
  - "Gaia DR4 1432393793903358592"
  - "TIC 198384632"
  - "Gaia DR4 1275104875980817664"
  - "TIC 357416933"
  - "Gaia DR4 1533324941242906240"
  - "TIC 18067612"
  - "Gaia DR4 6632408349548676096"
  - "TIC 464484908"
  - "Gaia DR4 5846647965419749376"
  - "TIC 448780301"
summary_rows:
  - label: "orbits"
    value: "1.6, 1.6, 2.7, 3.1, 3.8 and 4.9 years"
    dim: "Gaia DR4 positions and speeds, refitted with the eclipse times"
  - label: "eclipse depths"
    value: "7 to 42 percent"
    dim: "after removing neighbours' light in the TESS pixels"
  - label: "partners"
    value: "about 0.4 to 1.2 Suns"
    dim: "ordinary stars, not dead ones"
  - label: "next test"
    value: "TIC 323352861, 17 January 2027 UT"
    dim: "about 9 percent for 17 hours, give or take 6 hours in timing"
  - label: "flash search"
    value: "0 in 1,521 stars"
    dim: "63 percent of planted flashes came back"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Hours from the middle of the dip"
    y_label: "Brightness (percent)"
    invert_y: false
    series:
      - label: "TIC 323352861, partner in front, April 2023"
        color: "#1f5f99"
        style: points
        points: [[-21.75, 100.41], [-21.25, 100.33], [-20.75, 100.45], [-20.25, 100.17], [-19.75, 100.32], [-19.25, 100.0], [-18.75, 100.31], [-18.25, 100.3], [-17.75, 100.29], [-17.25, 100.3], [-16.75, 100.07], [-16.25, 99.79], [-15.75, 100.49], [-15.25, 100.27], [-14.75, 100.25], [-14.25, 100.24], [-13.75, 100.39], [-13.25, 99.94], [-12.75, 100.62], [-12.25, 100.12], [-11.75, 100.23], [-11.25, 99.94], [-10.75, 99.36], [-10.25, 99.12], [-9.75, 97.44], [-9.25, 95.28], [-8.75, 93.49], [-8.25, 91.3], [-7.75, 89.08], [-7.25, 86.1], [-6.75, 83.42], [-6.25, 80.43], [-5.75, 77.43], [-5.25, 74.17], [-4.75, 71.41], [-4.25, 68.5], [-3.75, 65.87], [-3.25, 63.26], [-2.75, 61.15], [-2.25, 59.39], [-1.75, 58.67], [-1.25, 58.24], [-0.75, 58.07], [-0.25, 57.79], [0.25, 57.74], [0.75, 57.98], [1.25, 58.04], [1.75, 58.7], [2.25, 59.49], [2.75, 61.14], [3.25, 63.13], [3.75, 65.66], [4.25, 68.69], [4.75, 71.45], [5.25, 74.37], [5.75, 77.33], [6.25, 80.49], [6.75, 83.67], [7.25, 86.08], [7.75, 88.89], [8.25, 91.05], [8.75, 93.67], [9.25, 95.56], [9.75, 97.49], [10.25, 98.63], [10.75, 99.65], [11.25, 100.46], [11.75, 100.09], [12.25, 100.25], [12.75, 100.01], [13.25, 99.98], [13.75, 100.06], [14.25, 100.06], [14.75, 100.1], [15.25, 99.96], [15.75, 100.28], [16.25, 100.0], [16.75, 100.3], [17.25, 100.45], [17.75, 100.05], [18.25, 100.13], [18.75, 100.26], [19.25, 99.6], [19.75, 100.06], [20.25, 100.17], [20.75, 99.84], [21.25, 99.82], [21.75, 100.05]]
      - label: "TIC 323352861, star in front, June 2025"
        color: "#c2571a"
        style: points
        points: [[-21.73, 100.08], [-21.23, 100.41], [-20.73, 100.04], [-20.23, 100.06], [-19.73, 99.89], [-19.23, 99.98], [-18.73, 100.23], [-18.23, 99.73], [-17.73, 100.07], [-17.23, 100.37], [-16.73, 99.9], [-16.23, 100.18], [-15.73, 100.37], [-15.23, 99.86], [-14.73, 99.71], [-14.23, 100.02], [-13.73, 99.87], [-13.23, 99.67], [-12.73, 100.24], [-12.23, 99.8], [-11.73, 99.89], [-11.23, 100.01], [-10.73, 99.65], [-10.23, 99.82], [-9.73, 100.0], [-9.23, 100.11], [-8.73, 99.66], [-8.25, 98.95], [-7.71, 98.72], [-7.31, 97.5], [-6.77, 97.4], [-6.23, 96.63], [-5.78, 95.81], [-5.4, 95.47], [-4.68, 93.52], [-4.34, 93.43], [1.29, 91.1], [1.77, 91.48], [2.27, 91.16], [2.77, 91.66], [3.27, 91.85], [3.77, 92.01], [4.27, 92.98], [4.77, 94.04], [5.27, 94.88], [5.77, 95.43], [6.27, 96.75], [6.77, 97.56], [7.27, 97.97], [7.77, 98.75], [8.27, 99.42], [8.77, 99.95], [9.27, 100.23], [9.77, 100.57], [10.27, 100.19], [10.77, 100.34], [11.27, 100.49], [11.77, 100.6], [12.27, 100.25], [12.77, 99.91], [13.27, 100.28], [13.77, 100.36], [14.27, 100.36], [14.77, 100.15], [15.27, 100.3], [15.77, 100.19], [16.27, 100.35], [16.77, 100.21], [17.27, 100.0], [17.77, 100.14], [18.27, 100.41], [18.77, 100.04], [19.27, 99.59], [19.77, 100.18], [20.27, 100.25], [20.77, 100.49], [21.27, 100.26], [21.77, 100.35]]
      - label: "TIC 198384632, star in front, June 2022"
        color: "#6b6b6b"
        style: points
        points: [[-21.77, 100.02], [-21.27, 100.04], [-20.77, 100.03], [-20.27, 99.94], [-19.77, 99.95], [-19.27, 99.97], [-18.77, 99.98], [-18.27, 99.95], [-17.77, 100.02], [-17.27, 100.0], [-16.77, 99.96], [-16.27, 99.91], [-15.77, 100.02], [-15.27, 100.01], [-14.77, 100.08], [-14.27, 100.04], [-13.77, 99.99], [-13.27, 100.07], [-12.77, 100.08], [-12.27, 100.01], [-11.77, 99.99], [-11.27, 99.96], [-10.77, 100.05], [-10.27, 100.09], [-9.77, 100.08], [-9.27, 100.0], [-8.77, 99.92], [-8.28, 100.03], [-7.77, 100.04], [-7.27, 99.9], [-6.78, 100.07], [-6.27, 99.99], [-5.78, 99.97], [-5.28, 100.02], [-4.77, 99.94], [-4.28, 99.94], [-3.78, 100.03], [-3.27, 99.25], [-2.78, 97.36], [-2.28, 94.77], [-1.78, 91.95], [-1.28, 89.52], [-0.78, 88.57], [-0.28, 88.61], [0.22, 88.57], [0.72, 88.68], [1.22, 89.33], [1.72, 91.69], [2.22, 94.39], [2.72, 97.05], [3.22, 99.16], [3.72, 99.88], [4.22, 99.86], [4.72, 100.0], [5.22, 100.04], [5.72, 99.91], [6.22, 99.96], [6.72, 99.97], [7.22, 99.95], [7.72, 100.0], [8.22, 100.05], [8.72, 100.08], [9.22, 99.99], [9.72, 99.95], [10.22, 99.98], [10.72, 99.97], [11.22, 100.05], [11.72, 100.04], [12.22, 99.93], [12.72, 100.03], [13.22, 100.02], [13.72, 99.94], [14.22, 99.98], [14.72, 99.98], [15.22, 99.87], [15.72, 100.09], [16.22, 99.98], [16.72, 100.0], [17.22, 100.1], [17.72, 99.89], [18.22, 99.94], [18.72, 99.98], [19.22, 100.04], [19.72, 100.04], [20.22, 100.09], [20.72, 99.98], [21.22, 100.0], [21.72, 99.96]]
reproduce:
  command: "cd findings/code/six-hidden-partners-eclipse-gaia-dr4-tess && python3 eclipses.py"
  files:
    - path: findings/code/six-hidden-partners-eclipse-gaia-dr4-tess/eclipses.py
      label: "Refits all seven dips and six orbits (about 10 seconds; numpy, scipy, pandas)"
    - path: findings/code/six-hidden-partners-eclipse-gaia-dr4-tess/stars.csv
      label: "The six stars: positions, Gaia orbits, star masses"
    - path: findings/code/six-hidden-partners-eclipse-gaia-dr4-tess/eclipse_light.csv
      label: "TESS brightness around each dip"
    - path: findings/code/six-hidden-partners-eclipse-gaia-dr4-tess/gaia_visits.csv
      label: "Gaia DR4 position measurements, one row per visit"
    - path: findings/code/six-hidden-partners-eclipse-gaia-dr4-tess/gaia_speeds.csv
      label: "Gaia DR4 speed measurements"
    - path: findings/code/six-hidden-partners-eclipse-gaia-dr4-tess/six_results.csv
      label: "Results: dip times, depths, orbits, masses, next dates"
    - path: findings/code/six-hidden-partners-eclipse-gaia-dr4-tess/dipping_stars.csv
      label: "All 33 stars with dips: known, leads, unclear, ruled out"
    - path: findings/code/six-hidden-partners-eclipse-gaia-dr4-tess/flash_search.csv
      label: "The 1,411 stars with a usable search result"
    - path: findings/code/six-hidden-partners-eclipse-gaia-dr4-tess/planted_flashes.csv
      label: "480 made-up flashes and how strongly they came back"
    - path: findings/code/six-hidden-partners-eclipse-gaia-dr4-tess/ecl.py
      label: "Brightness and missing-light pictures around a dip, for reading"
    - path: findings/code/six-hidden-partners-eclipse-gaia-dr4-tess/getcut.py
      label: "Cuts star pictures out of the TESS archive, for reading"
    - path: findings/code/six-hidden-partners-eclipse-gaia-dr4-tess/search3.py
      label: "The flash search, for reading"
    - path: findings/code/six-hidden-partners-eclipse-gaia-dr4-tess/inj.py
      label: "Planted flashes, for reading"
    - path: findings/code/six-hidden-partners-eclipse-gaia-dr4-tess/det.py
      label: "Shared light-curve routines, for reading"
  repo: null
  data_inputs: "TESS full-frame images, sectors 1 to 110 (MAST); Gaia DR4 two-body orbits, epoch astrometry, epoch radial velocities and epoch photometry (ESA)"
links:
  - label: "Star Hunter report 240, with pictures and tables"
    url: "https://starhunter.fun/result/240"
  - label: "The brightest self-lensing binaries with Gaia DR4 and TESS (Kawahara et al.)"
    url: "https://arxiv.org/abs/2612.16695"
credit:
  observed_by: "TESS (NASA); Gaia (ESA, DPAC)"
  measured_by: "Derek Gathright with Claude (TESS brightness from the full-frame images and orbit refits)"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter darklens hunt. Kostov et al. 2025 had already put four of the six on a list of about 900,000 unvetted eclipse suspects, with no period"
data:
  survey: "TESS, Gaia"
  release: "TESS full-frame images to sector 110; Gaia DR4"
  usage_rules: "Public archives; acknowledgements below."
known_check:
  date: "2026-12-31"
  sources:
    - "Skydex: every finding and table searched by Gaia and TIC number. Three of the six appear in tables of other findings (an audit, a training sample, a timing test), none as an eclipsing star"
    - "Kostov et al. 2025 (J/ApJS/279/50): TIC 198384632, 357416933, 18067612 and 323352861 are in the unvetted table 2, without periods. The other two were not found there"
    - "VSX and SIMBAD (mirrors): none listed as eclipsing. SIMBAD calls TIC 357416933 an emission-line star and TIC 464484908 a spectroscopic binary"
    - "NASA TOI list: none"
    - "Couldn't check: the TESS eclipsing binary table (J/ApJS/258/16), several large Zenodo tables and one eclipse prediction list on GitHub"
  result: "The orbits are in Gaia DR4. No report of the eclipses with an orbit was found, but the field is moving fast and some lists could not be opened."
reported_to: "Star Hunter report 240 (https://starhunter.fun/result/240); no astronomical authority yet"
---

## Plain-language summary
Gaia can see a star wobble as an unseen partner pulls on it. If the partner is a dead star, it should briefly magnify the star each time it passes in front. We looked for those flashes and found none, but six stars did the opposite: they dimmed. Their hidden partners are probably ordinary small stars, caught at line-ups that happen only every 1.6 to 4.9 years.

## Introduction
Earlier Skydex entries matched Gaia orbits with TESS eclipses, mostly at periods below 1,000 days, plus a few single stars up to 2,700 days. We looked at long, edge-on orbits with heavy, faint partners.

## Methods
We cut 3,168 small image stacks from the TESS archive around the forecast line-ups. We measured each star, then ran the same search on the light turned upside down and on 480 planted flashes. For stars that dimmed, we mapped where the light went missing and refitted Gaia's positions and speeds together with the dip time.

## Results
| TIC | Dip | In front | Depth | Hours | Orbit (days) |
| --- | --- | --- | --- | --- | --- |
| 198384632 | 16 Jun 2022 | star | 11% | 6.7 | 1396.7 ± 0.4 |
| 357416933 | 4 Apr 2022 | partner | 7% | 13.4 | 1803.8 ± 2.1 |
| 18067612 | 18 Mar 2022 | star | 11% | 14.4 | 996.9 ± 1.8 |
| 464484908 | 22 Jun 2023 | star | 10% | 6.9 | 1130.6 ± 0.5 |
| 448780301 | 15 Apr 2026 | partner | 13% | 13.6 | 588.4 ± 0.8 |
| 323352861 | 9 Apr 2023 | partner | 42% | 19.9 | 572.5 ± 0.2 |
| 323352861 | 23 Jun 2025 | star | 9% | 17.3 | 572.5 ± 0.2 |

**Tests that held up**
- **Timing.** Gaia alone forecast the dips to within 1.5 to 8.4 days, on orbits of 572 to 1,804 days. Swapping which star is in front makes the orbit fits worse by 49 or more in chi-square.
- **Place.** The missing light sits on the star in each case.
- **Partner.** With the partner in front, it must be at least 0.2 Suns wide, far larger than any dead star. With the star in front, the partner must give at least 9 to 11 percent of the light.
- **Both kinds.** TIC 323352861 shows both eclipses, and one orbit fits them.

**Flashes.** In 1,521 stars, 48 brighter bumps passed our cuts against 71 upside-down ones. By eye, all 48 were telescope effects or noise.

## Discussion
Five of the stars have one clear eclipse each. For TIC 198384632 the dip came 4.7 days from Gaia's forecast, with an error of 1.4 days. One Gaia visit in December 2014 shows that star 7.5 percent fainter, 0.7 days from a forecast line-up of the other kind; Gaia flagged most of that visit's readings, so it is only a hint. Where the partner shines, the speeds and the wobble give different masses (0.41 and 0.70 Suns for TIC 323352861), because its light blurs both. TIC 448780301 is in a crowded field, so its depth is less sure.

The next tests: TIC 323352861 on 17 January 2027 (about 9 percent), TIC 357416933 around 12 Mar 2027 (give or take 2.1 days), TIC 18067612 around 1 Sep 2027 (give or take 3.6 days) and TIC 448780301 around 24 Nov 2027 (give or take 0.8 days).

## Acknowledgements
This work includes data collected by the TESS mission, funded by NASA's Science Mission Directorate and obtained from MAST at the Space Telescope Science Institute. It uses data from the ESA mission Gaia, processed by DPAC. The cutout is from the Digitized Sky Survey, through CDS.
