---
parent: gaia-dr4-bh-impostor-triples
id: tic-460528978-eclipse-clock
title: "TIC 460528978: the eclipse clock follows the 1,807-day orbit, so the 2.2 Msun dark partner looks like a 1.65 Msun eclipsing pair"
kind: follow-up
author: Derek Gathright (@derek), with Claude (Anthropic)
date: 2027-01-01
summary: The 0.498 d eclipses of this untested catalog row run up to 10 min early and 13 min late in step with Gaia's outer orbit. Timing, speeds and positions together give 1.65 Msun for the hidden pair and 1.10 Msun for the giant.
reproduce:
  command: python3 findings/followups/gaia-dr4-bh-impostor-triples/code/tic-460528978-eclipse-clock/weigh.py
  files:
    - path: findings/followups/gaia-dr4-bh-impostor-triples/code/tic-460528978-eclipse-clock/timing_chart.csv
      label: The numbers in the chart
    - path: findings/followups/gaia-dr4-bh-impostor-triples/code/tic-460528978-eclipse-clock/weigh.py
      label: Joint fit of eclipse times, speeds and positions (runs in seconds)
    - path: findings/followups/gaia-dr4-bh-impostor-triples/code/tic-460528978-eclipse-clock/clocklib.py
      label: Template timing code used on the TESS light curves
    - path: findings/followups/gaia-dr4-bh-impostor-triples/code/tic-460528978-eclipse-clock/tess_eclipse_delays.csv
      label: 14 half-sector eclipse delays
    - path: findings/followups/gaia-dr4-bh-impostor-triples/code/tic-460528978-eclipse-clock/gaia_visit_speeds.csv
      label: 28 Gaia DR4 visit speeds
    - path: findings/followups/gaia-dr4-bh-impostor-triples/code/tic-460528978-eclipse-clock/gaia_positions.csv
      label: 89 Gaia DR4 visit positions
    - path: findings/followups/gaia-dr4-bh-impostor-triples/code/tic-460528978-eclipse-clock/gaia_visit_brightness.csv
      label: 93 Gaia DR4 G-band visits
  data_inputs: "TESS QLP light curves from MAST (sectors 10, 11, 36, 37, 63, 64, 90, 99); Gaia DR4 epoch astrometry, epoch speeds and epoch photometry"
images:
  cutout: findings/followups/gaia-dr4-bh-impostor-triples/assets/tic-460528978-eclipse-clock/cutout.webp
  cutout_label: DECaPS2 color, north up
  fov_arcsec: 72
  crosshair: true
coords:
  ra_deg: 158.09992
  dec_deg: -62.26184
evidence:
  - label: Star
    value: Gaia DR4 5253746078319030400 = TIC 460528978, G 13.0 red giant; listed as UNTESTED in catalog.csv
  - label: Eclipse clock
    value: Steady clock chi2 508 (12 dof); steady clock plus Gaia's published orbit 6.8 (11 dof); delay size 13.2 +- 0.6 min
  - label: Blind forecast
    value: Fitted without sector 99, the orbit predicts it to 0.6 and 0.2 min (+- 2.1); a steady clock misses by 5 min
  - label: Random orbits
    value: 0.16% of 20,000 random outer orbits fit the 14 delays as well
  - label: Weights
    value: Hidden pair 1.65 Msun (1.51 to 1.81), giant 1.10 Msun (0.99 to 1.21), ranges hold 68%
viewer_data:
  plot:
    made_from: {"file": "findings/followups/gaia-dr4-bh-impostor-triples/code/tic-460528978-eclipse-clock/timing_chart.csv", "x": "year", "y": ["delay_min"], "line": ["orbit_min", "steady_min"], "err": "err_min"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Eclipse delay (minutes)"
    series:
      - label: "Eclipse delay (minutes)"
        style: points
        points:
          [[2019.249, -9.2, 1.97], [2019.286, -6.75, 1.93], [2019.325, -8.08, 1.87], [2019.363, -9.34, 1.9], [2021.196, 13.42, 1.49], [2021.232, 10.38, 1.52], [2021.268, 12.28, 1.37], [2021.304, 9.13, 1.78],
           [2023.222, -6.47, 1.02], [2023.298, -7.09, 0.96], [2025.212, 10.73, 1.23], [2025.251, 12.24, 1.48], [2026.026, 11.56, 1.86], [2026.07, 11.76, 1.89]]
      - label: "Gaia orbit, joint fit"
        style: line
        points:
          [[2019.042, -10], [2019.088, -9.82], [2019.135, -9.57], [2019.181, -9.23], [2019.228, -8.81], [2019.274, -8.28], [2019.321, -7.64], [2019.367, -6.89],
           [2019.414, -6.02], [2019.46, -5.04], [2019.507, -3.95], [2019.553, -2.78], [2019.6, -1.54], [2019.693, 1.03], [2019.739, 2.29], [2019.786, 3.5],
           [2019.832, 4.65], [2019.879, 5.72], [2019.925, 6.71], [2019.972, 7.62], [2020.018, 8.43], [2020.065, 9.17], [2020.111, 9.82], [2020.158, 10.41],
           [2020.204, 10.92], [2020.251, 11.37], [2020.297, 11.75], [2020.343, 12.08], [2020.39, 12.36], [2020.437, 12.58], [2020.483, 12.76], [2020.53, 12.9],
           [2020.576, 13], [2020.622, 13.06], [2020.669, 13.09], [2020.716, 13.08], [2020.762, 13.05], [2020.808, 12.98], [2020.855, 12.89], [2020.901, 12.77],
           [2020.948, 12.63], [2021.041, 12.28], [2021.134, 11.85], [2021.18, 11.6], [2021.273, 11.06], [2021.32, 10.77], [2021.413, 10.14], [2021.459, 9.81],
           [2021.552, 9.11], [2021.645, 8.36], [2021.785, 7.17], [2021.924, 5.91], [2022.064, 4.59], [2022.203, 3.22], [2022.343, 1.82], [2022.715, -1.95],
           [2022.901, -3.8], [2022.994, -4.7], [2023.086, -5.56], [2023.226, -6.79], [2023.319, -7.55], [2023.412, -8.24], [2023.505, -8.86], [2023.552, -9.14],
           [2023.598, -9.39], [2023.644, -9.61], [2023.691, -9.8], [2023.737, -9.95], [2023.784, -10.07], [2023.83, -10.14], [2023.877, -10.16], [2023.923, -10.13],
           [2023.97, -10.04], [2024.016, -9.89], [2024.063, -9.66], [2024.109, -9.35], [2024.156, -8.95], [2024.202, -8.46], [2024.249, -7.86], [2024.295, -7.14],
           [2024.342, -6.31], [2024.388, -5.37], [2024.435, -4.31], [2024.481, -3.16], [2024.528, -1.94], [2024.667, 1.89], [2024.714, 3.12], [2024.76, 4.29],
           [2024.807, 5.39], [2024.853, 6.41], [2024.9, 7.34], [2024.946, 8.18], [2024.993, 8.94], [2025.039, 9.62], [2025.086, 10.23], [2025.132, 10.76],
           [2025.179, 11.23], [2025.225, 11.63], [2025.272, 11.98], [2025.318, 12.27], [2025.365, 12.52], [2025.411, 12.71], [2025.458, 12.86], [2025.504, 12.97],
           [2025.551, 13.05], [2025.597, 13.09], [2025.644, 13.09], [2025.69, 13.06], [2025.737, 13.01], [2025.783, 12.92], [2025.83, 12.81], [2025.876, 12.68],
           [2025.969, 12.34], [2026.062, 11.92], [2026.155, 11.43], [2026.248, 10.87], [2026.341, 10.25], [2026.434, 9.58]]
      - label: "Best steady clock"
        style: line
        points:
          [[2019.042, -3.35], [2026.434, 8.62]]
---

## Findings

- **What was tested.** The parent catalog lists this star with an outer orbit of 1,807.4 d, a partner of 2.20 Msun flagged as dark, and eclipses every 0.497865 d, but no TESS check. If the eclipses come from the partner, their times must shift by the light travel time across the partner's orbit.
- **They do.** Eight TESS sectors from 2019 to 2026 give 14 half-sector times. They follow Gaia's orbit with a delay of the opposite sign to the giant's own motion, so the eclipsing object is the partner and not the giant.
- **Each dip alone agrees.** The deeper dips give 13.4 +- 1.0 min and the shallower 12.2 +- 2.2 min.
- **Gaia sees the dips in this star.** A neighbor sits 5 arcsec away, inside the same TESS pixels. Gaia separates the two, and its 93 visits show the same two dips at the phase the TESS clock predicts. The dips are deeper in BP than in G, so the eclipsed light is bluer than the giant.
- **Both sides weighed.** The delay gives the pair's orbit and the speeds give the giant's, so no mass is assumed. The joint fit gives 1.65 and 1.10 Msun. Gaia's listed 2.20 and 1.94 Msun would need a delay of 17.4 min, which the times rule out.
- **Parallax.** The fitted orbit size needs 0.377 mas if the pair gives no light. That agrees with Gaia's own tentative correction (0.380), not the raw 0.315.

## Limits

- No spectrum shows the pair's own lines yet. Two ordinary stars are the simplest reading; a compact object inside the pair is not strictly excluded.
- Gaia's visits alone are a weak test of the delay: no delay is worse by only 1.7 in chi2.
- The pair outweighs the giant, although the heavier star should have aged first. That may point to mass transfer inside the pair, and it deserves a spectrum.
- Boubée's fits (Zenodo 25597508) include this star with a mass ratio but reject it. NASA ADS was not checked.

## What would settle it

Eclipse times in early 2028 should fall about 16 min before the time the best steady clock gives. The next earliest times fall around November 2028. A spectrum when the pair's lines are far apart would show its two stars directly.
