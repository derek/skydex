---
id: tyc-8489-512-1-hidden-eclipsing-pair
name: TYC 8489-512-1
short_description: "The unseen, 1.4-Sun partner of a Sun-like star looks like two small stars that eclipse each other every 10.7 hours"
claim: "The dark companion of TYC 8489-512-1 (Gaia DR4 4714104568778128256; P = 477.6 d, e = 0.54) is a candidate close pair of low-mass stars. Dips every 0.2234 d (half of a 0.4468 d orbit) arrive up to 7.6 min early and 3.2 min late in step with the Gaia orbit, with the sign expected if the companion is the eclipsing pair. With Gaia's speeds, the delay weighs both sides without an assumed stellar mass: star 1.14 Msun (0.87-1.44), pair 1.36 Msun (1.18-1.54)."
claim_type: new measurement
kind: multiple-star
uat:
- Eclipsing binary stars
- Astrometric binary stars
- Eclipsing binary minima timing method
- Trinary stars
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutout: findings/assets/tyc-8489-512-1-hidden-eclipsing-pair/cutout.webp
  cutout_label: "Dark Energy Survey DR2 color (N up, E left)"
  fov_arcsec: 180
  survey: des-dr2
  figure: findings/assets/tyc-8489-512-1-hidden-eclipsing-pair/figure.webp
  figure_caption: "a: TESS eclipse delays and the delay forecast from Gaia's orbit; b: misfit against the assumed delay for TESS alone and for Gaia's own visits alone."
coords:
  ra_deg: 33.384077
  dec_deg: -59.499692
  epoch_mjd: 57936.375
identifiers:
- TYC 8489-512-1
- TIC 201753295
- Gaia DR4 4714104568778128256
- Gaia DR3 4714104568778128256
- 2MASS J02133215-5929588
summary_rows:
- label: Outer orbit
  value: "P = 477.56 ± 0.43 d, e = 0.540 ± 0.011, i = 73.8 ± 0.4°"
  dim: "Gaia DR4, positions and speeds; own fit to 52 speeds alone: P = 477.0 ± 1.0 d, e = 0.566 ± 0.020"
- label: Close pair
  value: "P = 0.446805 d, two dips per turn, 1.9% and 1.7% deep"
  dim: "Gaia DR4 lists half of this, 0.2234 d"
- label: Delay amplitude
  value: "-5.90 ± 0.78 min (TESS), about -7 min, -10.5 to -4.0 (Gaia photometry)"
  dim: "negative: the unseen side eclipses; the visible star's own swing would be +7.05 min"
- label: Masses
  value: "star 1.14 Msun (0.87-1.44), pair 1.36 Msun (1.18-1.54)"
  dim: "Gaia DR4 mass table: 1.14 and 1.36 Msun"
- label: Pair's share of the light
  value: "4.7% (3.2-6.3)"
  dim: "two 0.68 Msun dwarfs: about 5%; one 1.36 Msun dwarf: about 47%"
reproduce:
  command: python3 findings/code/tyc-8489-512-1-hidden-eclipsing-pair/analysis.py
  files:
  - path: findings/code/tyc-8489-512-1-hidden-eclipsing-pair/delay_by_phase.csv
    label: The numbers in the chart
  - path: findings/code/tyc-8489-512-1-hidden-eclipsing-pair/analysis.py
    label: "Recomputes the delay, masses and light share (numpy, pandas; seconds)"
  - path: findings/code/tyc-8489-512-1-hidden-eclipsing-pair/eclipse_delays.csv
    label: "12 TESS eclipse delays, by half-sector"
  - path: findings/code/tyc-8489-512-1-hidden-eclipsing-pair/gaia_g_visits.csv
    label: "95 Gaia DR4 G-band visits"
  - path: findings/code/tyc-8489-512-1-hidden-eclipsing-pair/gaia_speeds.csv
    label: "52 Gaia DR4 visit speeds"
  - path: findings/code/tyc-8489-512-1-hidden-eclipsing-pair/gaia_orbit.json
    label: "Gaia DR4 orbit and mass values used"
  - path: findings/code/tyc-8489-512-1-hidden-eclipsing-pair/twelve_other_pairs.csv
    label: "This star and 11 further leads, not vetted one by one"
  repo: null
  data_inputs: "Gaia DR4 nss_two_body_orbit, nss_masses, eclipsing-binary table, epoch photometry and epoch speeds; TESS full-frame light, sectors 2, 28, 29, 30, 69, 96"
credit:
  observed_by: "ESA Gaia, NASA TESS"
  measured_by: "Derek Gathright (@derek), with Claude (Anthropic)"
  found_by: "Orbit, companion mass and dip signal: Gaia Collaboration, DR3 and DR4. First delay fit, rejected there: Boubée (Zenodo 25597508). Companion identified as a pair and weighed: Derek Gathright (@derek), with Claude (Anthropic)"
data:
  survey: "Gaia and TESS"
  release: "Gaia DR4; TESS sectors 2-96"
  usage_rules: "Public archive data"
known_check:
  date: "2027-01-01"
  sources:
  - "SIMBAD (South African mirror)"
  - "Boubée, 426 Gaia DR4 and TESS triples (Zenodo 25597508)"
  - "Roberts, 520 Gaia DR4 triples (Zenodo 25149326)"
  - "Czavalinga et al. 2023; Bashi & Tokovinin 2024; Kostov et al. 2025; Mueller-Horn et al. 2026"
  - "VSX, TOI, CTOI, TESS-EB"
  - "Skydex"
  result: "The orbit is public in Gaia DR3 and DR4. Boubée's full fit table includes the star (delay amplitude -0.99 ± 0.12 of the expected size), but the system was rejected and is not among his 426. It is not in Roberts' 520. SIMBAD lists it as a spectroscopic binary with no paper on its companion. On Skydex it is only a table row, including a list of dark companions near eROSITA sources. Not checked: NASA ADS and papers' full text."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/tyc-8489-512-1-hidden-eclipsing-pair/delay_by_phase.csv", "x": "orbital_phase", "y": ["delay_min"], "line": ["gaia_orbit_delay_min"], "err": "error_min"}
    mode: "scatter"
    x_label: "Orbital phase (0 = closest approach)"
    y_label: "Eclipses late by (minutes)"
    series:
      - label: "TESS eclipse delays"
        style: points
        points:
          [[0.1882, -7.67, 1.43], [0.2175, -8.03, 1.48], [0.3214, -7.39, 1.32], [0.3491, -9, 1.32], [0.3778, -5.66, 1.54], [0.4062, -6.67, 1.35], [0.4358, -8.33, 1.48], [0.4656, -5.64, 1.54],
           [0.6691, -1.05, 1.65], [0.6942, -0.32, 1.59], [0.8404, 0.84, 1.51], [0.8706, 1.29, 1.55]]
      - label: "Delay forecast from Gaia's orbit, size fitted"
        style: line
        points:
          [[0, 1.87], [0.02, 0.77], [0.04, -0.45], [0.06, -1.63], [0.08, -2.69], [0.1, -3.62], [0.12, -4.42], [0.14, -5.11],
           [0.16, -5.69], [0.18, -6.17], [0.2, -6.57], [0.22, -6.9], [0.24, -7.16], [0.26, -7.36], [0.28, -7.5], [0.3, -7.59],
           [0.32, -7.63], [0.34, -7.62], [0.36, -7.58], [0.38, -7.49], [0.4, -7.37], [0.42, -7.21], [0.44, -7.02], [0.46, -6.8],
           [0.48, -6.55], [0.5, -6.27], [0.52, -5.97], [0.56, -5.28], [0.58, -4.9], [0.62, -4.07], [0.64, -3.63], [0.68, -2.68],
           [0.7, -2.19], [0.72, -1.68], [0.76, -0.63], [0.8, 0.45], [0.82, 0.98], [0.86, 1.99], [0.88, 2.44], [0.9, 2.82],
           [0.92, 3.1], [0.94, 3.23], [0.96, 3.12], [0.98, 2.68], [1, 1.87]]
---

## Plain-language summary
A star a little heavier than the Sun, 1,700 light-years away, is swung around every 478 days by something too faint to see. Its partner weighs about 1.4 Suns, which could suggest a dead star. But small dips in the light come a few minutes early and late as the partner moves nearer and farther away. That points to two small, ordinary stars that hide each other.

## Introduction
Gaia DR4 lists many unseen companions heavy enough to be white dwarfs or neutron stars. Close pairs of small stars mimic them. If the pair eclipses, light travel time shifts its eclipses along the outer orbit. The sign of the shift shows which side eclipses, and its size gives the mass ratio.

## Methods
We timed the dips in 12 TESS half-sectors and fitted one number, the size of the delay, with the orbit's shape and phase fixed by Gaia. We repeated the fit on Gaia's own G-band visits. The star's swing comes from Gaia's speeds, not from the motion of the light center, which the pair's own light dilutes.

## Results
| Test | Result |
|---|---|
| TESS, no delay / with delay | chi-square 66.8 / 9.0 for 12 points |
| Gaia visits, no delay | worse by chi-square 4.6 |
| TESS and Gaia visits together | -5.95 ± 0.73 min; star 1.15, pair 1.37 Msun |
| Same delay planted 200 times | recovered 195 times |
| Orbits of other stars swapped in | 3 of 300 fit as well (TESS alone: 7.5% of 120) |
| Dips by color, relative to G | blue 0.75 ± 0.08, red 1.30 ± 0.09 |

## Discussion
- **One ordinary star:** excluded; it would give about 47% of the light.
- **One dead star:** it can't make two dips per turn that are deeper in red light.
- **The visible star eclipses:** the delay has the wrong sign, and its speed shows no matching swing above about 2 km/s.
- **A neighbor:** none within 60 arcsec is brighter than G = 18.8, too faint for 2% dips.
- **Limits:** the luck test leaves about a 1% chance. TESS covers only four separate epochs. The masses of the two small stars are not measured one by one; 0.68 Msun each assumes equal stars.
- **X-rays:** eROSITA source 1eRASS J021332.4-592948 lies 10 arcsec away. Two fast-spinning small stars would explain it, but the match is not secure.
- **Decisive check:** eclipses should run earliest, 7.6 minutes early, around 22 February 2027, and latest, about 3 minutes late, around 12 December 2027.
