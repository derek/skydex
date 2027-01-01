---
id: rubin-unlinked-long-period-comet-candidates
name: "RL025qF: inbound comet candidate at 16 au"
batch_count: 11
short_description: "Eleven unnamed Rubin objects on comet-like paths, one of them falling in to 1.81 au in June 2032"
claim: "Eleven candidate long-period comets: unnamed objects in Rubin's unlinked sightings whose fitted orbits are close to parabolic (e 0.990 to 1.002). The most notable, RL025qF, was 16.1 au from the Sun in late 2026 and should reach 1.81 au around 6 June 2032. No coma has been looked for."
claim_type: new discovery
status: candidate
kind: comet
uat:
  - Comets
  - Long period comets
  - Orbit determination
moving: true
discoverer: "Vera C. Rubin Observatory (objects); Derek Gathright (@derek), with Claude (Anthropic) (orbit type)"
discovered_date: "2027-01-01"
viewer: data-plot
coords:
  ra_deg: 46.2252917
  dec_deg: -64.6977333
  epoch_mjd: 61391.045602
identifiers:
  - "RL025qF (MPC isolated tracklet file, station X05)"
  - OC20601
  - RL025q9
  - RL025qA
  - RL025qC
  - RL025qE
  - RL025qK
  - RL025qM
  - RL025qN
  - RL025qP
  - RL025qS
summary_rows:
  - label: RL025qF orbit
    value: "q 1.815 +/- 0.006 au, i 107.5 deg"
    dim: "e 1.0013 +/- 0.0017; perihelion 2032-06-06, give or take 6 days; 16.1 au from the Sun when seen"
  - label: RL025qF sightings
    value: "12 on 6 nights"
    dim: "2026-11-05 to 2026-12-17, 42 days; scatter 0.21 arcsec; median magnitude 23.0"
  - label: Other ten
    value: "q 2.9 to 13.8 au"
    dim: "e 0.990 to 1.002, 10 to 28 sightings each on 7 to 19 nights, arcs of 33 to 400 days"
  - label: Method test
    value: "C/2017 K2: q 1.813 au"
    dim: "fitted from 12 noisy copies with RL025qF's 12 dates; JPL gives 1.812"
viewer_data:
  plot:
    made_from: {"file": "findings/code/rubin-unlinked-long-period-comet-candidates/orbits.csv", "x": "q_au", "y": ["e"], "err": "e_err", "by": "path"}
    mode: "scatter"
    x_label: "Closest distance to the Sun (Earth = 1)"
    y_label: "Eccentricity (0 = circle, 1 = open path)"
    series:
      - label: "asteroid-like"
        style: points
        points:
          [[2.802, 0.099, 0.0003], [2.852, 0.0475, 0.001], [2.852, 0.0474, 0.0001], [2.804, 0.0989, 0], [2.968, 0.0465, 0.0002], [3.184, 0.02, 0.0001], [2.837, 0.0622, 0.0001]]
      - label: "comet-like"
        style: points
        points:
          [[4.972, 0.9997, 0.0033], [6.229, 0.99, 0.0001], [8.471, 0.9988, 0.0006], [7.311, 1.0014, 0.0003], [10.245, 1.0024, 0], [1.815, 1.0013, 0.0017], [6.021, 0.9954, 0.0001], [10.033, 0.9977, 0.0001],
           [2.86, 1.0019, 0.0004], [13.809, 0.9998, 0.0033], [4.285, 0.9999, 0.0005], [7.802, 0.9997, 0.0003]]
  export_pill: "RL025qF · comet candidate · q 1.81 au"
reproduce:
  command: "python findings/code/rubin-unlinked-long-period-comet-candidates/fit_orbits.py findings/code/rubin-unlinked-long-period-comet-candidates/sightings.csv orbits.csv"
  files:
    - path: findings/code/rubin-unlinked-long-period-comet-candidates/fit_orbits.py
      label: Fits every orbit, its errors and the held-back test
    - path: findings/code/rubin-unlinked-long-period-comet-candidates/sightings.csv
      label: The 369 Rubin sightings under 19 labels
    - path: findings/code/rubin-unlinked-long-period-comet-candidates/orbits.csv
      label: Fitted orbits, tests and positions for 1 January 2027
    - path: findings/code/rubin-unlinked-long-period-comet-candidates/known_comet_copies.csv
      label: Made-up noisy sightings of two known comets
    - path: findings/code/rubin-unlinked-long-period-comet-candidates/known_comet_orbits.csv
      label: Orbits fitted to those copies
    - path: findings/code/rubin-unlinked-long-period-comet-candidates/rl025qf_forecast.csv
      label: Where RL025qF should be, month by month to 2033
  repo: null
  data_inputs: "MPC isolated tracklet file (read 1 January 2027); JPL Horizons positions for the two test comets"
credit:
  observed_by: "Vera C. Rubin Observatory"
  measured_by: "Rubin (positions); Derek Gathright with Claude (Anthropic) (orbits)"
  found_by: "Rubin (objects and their links); Derek Gathright with Claude (Anthropic) (orbit type)"
data:
  survey: "Rubin LSST"
  release: "MPC isolated tracklet file, read 1 January 2027"
  usage_rules: "Public data from the Minor Planet Center. No Rubin image pixels are shown."
known_check:
  date: "2027-01-01"
  sources: ["JPL Small-Body Database (comets, and asteroids with e above 0.9)", "MPC comet elements (RL025qF)", "MPChecker", "NEOCP and PCCP", "Giorgi 2026 catalogue (Zenodo 25157200)", "Skydex", "arXiv"]
  result: "No match for these eleven. RL025qL, found by the same fits, is already on Skydex as rl025ql-possible-comet and is not counted."
reported_to: "not yet"
---

## Plain-language summary

Rubin Observatory saw these eleven objects, but they have no names and no published orbits. Their paths look like those of comets from the far edge of the Solar System, and one of them, still beyond Saturn, should round the Sun just outside the orbit of Mars in June 2032.

## Introduction

The Minor Planet Center keeps a public file of sightings not yet tied to a known object. Rubin gives some of its sightings there a shared label across many nights. A comet found years before its closest approach can be watched as it wakes up, so it is worth asking which labels follow comet-like paths.

## Methods

I took the 83 Rubin labels with at least eight sightings over 14 days or more. Each got a free orbit, with no shape assumed, including the pull of the Sun and the four giant planets. Many labels mix several bodies and give false, wild orbits, so I kept only the 19 whose sightings fit one orbit (chi-squared per measurement below 4) and whose eccentricity is known to 0.03. Each orbit was then refitted to its earlier nights and used to forecast the later ones. I also fitted made-up sightings of two known comets, C/2017 K2 and C/2014 UN271, with RL025qF's dates and 0.2 arcsec errors.

## Results

The 19 split cleanly. Seven labels, some of them repeats of the same body, have ordinary asteroid orbits (e 0.02 to 0.10). Twelve have e between 0.990 and 1.002, with nothing in between. One of the twelve, RL025qL, is already on Skydex, which leaves eleven.

RL025qF comes closest to the Sun of the eleven. Leaving out any one night keeps its closest distance between 1.812 and 1.822 au and its date between 5 and 11 June 2032. RL025qM should reach 2.86 au in February 2028.

The held-back nights landed where forecast: the largest misses are within about twice the expected error for all twelve. The known comets came back at 1.813 au (JPL 1.812) and 10.94 au (JPL 10.96).

## Discussion

These orbits are typical of long-period comets, but no image was checked for a coma, so an inactive body on such an orbit is not ruled out. Values of e just above 1 do not show an interstellar origin. For RL025qF they are within the error, and the planets' pull can do the same. Rubin found and linked the objects, and its team may already know what they are. Older images were not searched, because the archive search returned nothing.

The next tests are a deep image to look for a coma, and new positions. On 1 January 2027 RL025qF should be at RA 44.537, Dec -64.169 (J2000), within about an arcsecond. Its brightness in 2032 cannot be forecast yet.
