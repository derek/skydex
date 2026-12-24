---
id: m13-tidal-tail-desi-speeds
name: "Tidal tails of M13 (NGC 6205)"
short_description: "Stars trailing away from star cluster M13 on both sides, now followed by their speeds"
claim: "Candidate velocity evidence for two-sided tidal tails of the globular cluster M13 (NGC 6205). Among DESI DR1 stars 0.9 to 6 degrees out that match the cluster in Gaia motion, colour, brightness and iron, 101 also match the line-of-sight speed of a particle-spray model, against 12.6 on average at 14 wrong speeds. A line fitted without the model within 4 degrees gives a speed change of -2.96 +- 0.53 km/s per degree along the tail; the model gives -3.0. The tail itself was suggested earlier from star positions and motions; the speed trend along it is the new part."
claim_type: "confirmation (candidate)"
status: candidate
kind: stellar-stream
uat:
  - "Globular star clusters"
  - "Stellar streams"
  - "Tidal tails"
  - "Radial velocity"
moving: false
hunt: new-stellar-streams
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: "findings/assets/m13-tidal-tail-desi-speeds/cutout.webp"
  cutout_label: "M13, Digitized Sky Survey 2 (N up, E left)"
  crosshair: false
  fov_arcsec: 2520
  scale_label: "0.7 degrees wide; the tail stars lie outside this picture"
  figure: "findings/assets/m13-tidal-tail-desi-speeds/map.webp"
  figure_caption: "Tail candidates on the sky. Blue: ahead of M13. Orange: behind it. Grey dots: the model."
coords:
  ra_deg: 250.421814
  dec_deg: 36.459862
  epoch_mjd: null
identifiers:
  - "NGC 6205"
  - "M13"
  - "Gaia DR3 1326902215928109824"
summary_rows:
  - label: stars matching in speed
    value: "101, 0.9 to 6 degrees from M13"
    dim: "12.6 expected by chance, from 14 wrong speeds"
  - label: 1 to 2, 2 to 3, 3 to 4 degrees
    value: "24, 22 and 19 stars"
    dim: "1.2, 1.4 and 2.0 at wrong speeds; at most 6, 4 and 5"
  - label: 6 to 12 degrees
    value: "no significant excess"
    dim: "46 and 53 stars against 33 and 51"
  - label: speed change along the tail
    value: "-2.96 +- 0.53 km/s per degree"
    dim: "fitted without the model, 0.9 to 4 degrees; the model gives -3.0"
  - label: speed at M13
    value: "+1.4 +- 0.8 km/s from the cluster's own"
    dim: "from tail stars alone; stars inside M13 give +1.5"
  - label: second telescope
    value: "3 more tail stars in SDSS within 4 degrees"
    dim: "0.3 expected; 4 DESI stars measured again agree within 7 km/s"
viewer_data:
  plot:
    mode: scatter
    x_label: "Degrees along the tail (positive is ahead of M13)"
    y_label: "Speed relative to M13 (km/s)"
    series:
      - label: "Tail candidates ahead of M13"
        color: "#0B6E99"
        style: points
        points: [[0.06, -2.5, 2.5], [0.15, 7.4, 3.6], [0.18, 38.0, 4.8], [0.32, -12.3, 3.7], [0.71, -1.9, 2.0], [0.74, 0.1, 2.3], [0.96, 2.8, 1.6], [1.11, 3.4, 2.1], [1.24, 4.5, 4.3], [1.35, 0.8, 1.5], [1.36, -11.8, 3.1], [1.39, -5.4, 2.9], [1.44, -4.6, 2.9], [1.48, -4.9, 2.3], [1.50, -2.9, 1.6], [1.52, 44.6, 1.2], [1.53, -1.8, 1.9], [1.58, -0.1, 3.7], [1.63, 1.1, 3.6], [1.66, 0.7, 1.0], [1.72, -4.9, 3.2], [1.72, 0.5, 1.8], [1.73, 0.6, 3.5], [1.92, -6.4, 1.9], [1.92, -17.1, 1.9], [1.99, -7.6, 1.0], [2.02, -1.6, 5.7], [2.03, -2.8, 4.6], [2.08, 27.4, 3.0], [2.31, -17.9, 2.8], [2.54, -6.9, 5.2], [2.61, -11.4, 1.7], [2.64, 0.1, 4.0], [2.67, -5.2, 2.2], [2.72, 17.6, 2.9], [2.78, 47.3, 3.3], [2.80, -7.8, 3.8], [2.82, 13.8, 3.9], [2.83, -23.5, 2.8], [2.98, -8.3, 3.7], [3.17, 9.9, 5.3], [3.19, -9.8, 4.0], [3.31, -1.2, 3.9], [3.36, -22.0, 2.6], [3.36, -17.6, 5.3], [3.38, -6.8, 1.3], [3.41, -7.2, 3.0], [3.43, -6.5, 4.5], [3.64, -14.7, 1.6], [3.70, -15.9, 4.0], [3.73, -14.3, 3.9], [3.85, 1.1, 2.3], [3.87, -11.5, 3.3], [3.88, -1.9, 6.0], [4.03, -13.7, 2.1], [4.34, -3.2, 1.3], [4.35, -18.5, 4.1], [4.90, -29.8, 2.2], [4.91, -17.7, 2.6], [5.13, -2.7, 1.9], [5.54, -22.5, 2.0], [5.55, -24.2, 3.4], [5.66, -25.9, 2.7]]
      - label: "Tail candidates behind M13"
        color: "#C2410C"
        style: points
        points: [[-5.83, 18.7, 1.9], [-4.74, 9.9, 3.9], [-4.57, 7.4, 2.8], [-4.30, 14.6, 2.0], [-3.69, 20.3, 2.0], [-3.64, 21.4, 2.5], [-3.60, 20.5, 2.8], [-3.53, 23.7, 1.5], [-3.31, 14.6, 3.4], [-3.06, 22.9, 2.9], [-2.87, 4.5, 2.8], [-2.83, 19.0, 6.2], [-2.82, 18.0, 2.6], [-2.73, 8.6, 2.6], [-2.68, 7.8, 1.5], [-2.50, 9.4, 2.6], [-2.47, 2.2, 1.9], [-2.45, 8.6, 1.4], [-2.43, 26.5, 3.9], [-2.26, 23.0, 3.8], [-2.04, 2.2, 2.8], [-2.01, -1.6, 2.5], [-1.98, 5.8, 3.2], [-1.98, 0.2, 2.1], [-1.83, 6.4, 5.0], [-1.82, 9.0, 2.6], [-1.68, 14.5, 1.9], [-1.64, 12.2, 2.3], [-1.44, 8.4, 1.5], [-1.42, 12.9, 6.8], [-1.34, 0.7, 3.3], [-1.32, 33.9, 2.0], [-1.19, 6.8, 3.2], [-0.90, -10.8, 7.8], [-0.78, 1.0, 2.1], [-0.54, 49.6, 1.1], [-0.22, 50.9, 1.9], [-0.01, 11.8, 3.5]]
      - label: "Right motion, wrong speed"
        color: "#A0A0A0"
        style: points
        points: [[-5.14, -11.6, 5.0], [-4.55, 90.0, 2.3], [-4.29, -63.7, 1.2], [-4.01, -33.7, 5.2], [-3.53, 46.9, 4.4], [-2.91, 70.6, 3.2], [-2.66, 91.6, 1.6], [-2.12, 79.4, 1.7], [-1.97, 87.7, 1.1], [-1.52, -25.9, 7.5], [-1.50, 98.5, 2.1], [-1.43, 79.1, 4.8], [-1.37, 72.4, 3.6], [-1.33, 73.2, 3.2], [-1.28, 52.9, 2.4], [-0.94, -47.7, 5.0], [-0.87, -24.4, 3.1], [-0.82, -20.6, 5.3], [-0.69, 37.9, 5.4], [-0.50, 58.0, 5.7], [-0.45, -32.5, 6.4], [-0.32, 26.9, 3.4], [-0.32, 59.3, 3.3], [-0.30, 9.5, 4.3], [0.08, 51.7, 2.7], [0.13, -39.3, 1.2], [0.13, 63.5, 3.4], [0.72, -76.2, 1.3], [0.85, 82.9, 2.6], [0.86, 57.7, 3.6], [1.15, 53.6, 1.5], [1.19, 54.2, 1.4], [1.60, 72.5, 4.4], [1.77, -25.6, 1.7], [1.79, -58.4, 2.5], [1.95, 39.2, 1.1], [1.97, -42.5, 5.7], [2.03, 33.7, 2.0], [2.16, 48.3, 0.8], [2.18, 1.2, 1.9], [2.28, -58.7, 1.3], [2.63, 66.8, 6.4], [2.73, -53.0, 1.1], [2.88, -19.9, 2.1], [3.33, -27.1, 3.0], [3.55, 15.2, 2.8], [3.63, 85.6, 5.5], [3.72, 42.4, 2.6], [3.73, -26.9, 3.6], [3.89, 70.0, 1.8], [4.13, 22.4, 2.2], [4.33, 96.4, 0.7], [4.44, 36.6, 3.0], [4.57, 79.9, 2.3], [4.61, 6.1, 1.3], [4.70, 43.6, 5.8], [5.40, 83.0, 7.9], [5.52, 17.9, 1.0], [5.59, 42.3, 1.5], [5.60, 50.1, 1.2], [5.66, 54.0, 1.7]]
      - label: "Line fitted without the model"
        color: "#6B21A8"
        style: line
        points: [[-4, 13.2], [4, -10.4]]
reproduce:
  command: "python3 findings/code/m13-tidal-tail-desi-speeds/verify.py"
  files:
    - path: findings/code/m13-tidal-tail-desi-speeds/verify.py
      label: "Recomputes the counts, the wrong-speed test and the line fit"
    - path: findings/code/m13-tidal-tail-desi-speeds/m13_trail.py
      label: "The search, from DESI stars to candidates, with the model"
    - path: findings/code/m13-tidal-tail-desi-speeds/m13-base-stars-to-12deg.csv
      label: "1,141 stars that pass every cut except speed, out to 12 degrees"
    - path: findings/code/m13-tidal-tail-desi-speeds/m13-trail-222-stars.csv
      label: "The 222 stars within 6 degrees, 101 of them matching in speed"
    - path: findings/code/m13-tidal-tail-desi-speeds/m13-trail-controls.csv
      label: "Counts at the right and wrong speeds"
    - path: findings/code/m13-tidal-tail-desi-speeds/m13-trail-sdss-extra-stars.csv
      label: "Extra stars found in SDSS speeds"
  repo: null
  data_inputs: "DESI DR1 Milky Way Survey catalogue mwsall-pix-iron.fits (RVTAB and GAIA tables, data.desi.lbl.gov), cut to 12 degrees around M13; cluster values from the Local Volume Database"
credit:
  observed_by: "DESI, Gaia (ESA), SDSS, LAMOST"
  measured_by: "Derek Gathright with Claude (selection, model and tests); speeds and iron are from the DESI, SDSS and LAMOST catalogues"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter hunt. The tail was suggested earlier by others: see the known check"
data:
  survey: "DESI Milky Way Survey, Gaia, SDSS, LAMOST"
  release: "DESI DR1, Gaia DR3 and DR4, SDSS DR17, LAMOST DR7"
  usage_rules: "Public data. DESI DR1 is CC BY 4.0"
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: every finding, by name, and the DESI stream census"
    - "Papers on M13 and cluster tails: arXiv 1008.2966, 1606.06430, 2402.01133, 2507.05590, 2510.14924, 2601.01110, and arXiv and web searches"
    - "SIMBAD: 1 of the 101 stars is listed, as an ordinary star"
    - "Couldn't check: the star list of the StarStream catalogue (arXiv 2510.14924), so some of these stars may already be on it"
  result: "Earlier work disagrees on whether the tail exists. Kuzma et al. 2025 (2507.05590) call the outskirts tentatively tail-like, and Chen et al. 2025 (2510.14924) list a stream from Gaia. Jordi and Grebel 2010 (1008.2966), Xu et al. 2024 (2402.01133) and arXiv 2601.01110 see no clear tails. Speeds had linked stars near the cluster to M13 (1606.06430, 2402.01133). We found no published speed trend along the tail."
reported_to: "Star Hunter report 226; no astronomical authority yet"
---

## Plain-language summary
M13 is a ball of several hundred thousand old stars, and the Galaxy's pull seems to be stretching a thin trail of stars out of it on both sides. We found 101 stars out there that move like M13, and their speeds shift steadily along the trail, just as a computer model of escaping stars expects.

## Introduction
Star clusters lose stars to the Galaxy's tides, and the trails they leave trace its gravity. For M13, star counts and motions gave conflicting answers about a trail, and speeds along it were missing.

## Methods
We took DESI DR1 stars within 12 degrees of M13 and kept those matching the cluster in Gaia motion, distance limit, iron, colour and brightness. We then compared their speeds with a particle-spray model of stars lost over 2.5 billion years. As a control we repeated the count at 14 wrong speeds, 35 to 125 km/s away. We also fitted the speed change along the trail without the model, and searched SDSS and LAMOST speeds in the same way.

## Results
| Distance from M13 | Match | Wrong speeds, average (most) |
| --- | --- | --- |
| 1 to 2 degrees | 24 | 1.2 (6) |
| 2 to 3 degrees | 22 | 1.4 (4) |
| 3 to 4 degrees | 19 | 2.0 (5) |
| 4 to 6 degrees | 34 | 8.0 (15) |
| 6 to 9 degrees | 46 | 32.6 (63) |

The stars ahead of M13 lie to the southeast and the stars behind it to the northwest and west. The model-free line changes by -2.96 +- 0.53 km/s per degree and passes within 1.4 km/s of M13's own speed. SDSS adds three stars within 4 degrees that DESI did not observe, against 0.3 expected.

## Discussion
- **About one candidate in eight is probably a chance match.** Beyond 4 degrees the share is higher.
- **The motion cut used the model,** so the agreement in motion is partly built in. The speeds were not used in that cut.
- **DESI's coverage is uneven,** so the numbers do not give the trail's true shape or its star count.
- **The SDSS check is small:** three stars.
- **What would settle it:** speeds for more stars from DESI's next data release, and a star-by-star comparison with the StarStream list.
