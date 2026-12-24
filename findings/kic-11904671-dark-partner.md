---
id: kic-11904671-dark-partner
name: KIC 11904671
short_description: "Sun-like star with an unseen 0.6-Sun partner, backed by 2009 speeds once set aside as a fault"
claim: "The 0.59 (0.57-0.60) Msun companion that Gaia DR4 finds on a 1,398-day orbit around the G dwarf KIC 11904671 gives no detectable light. An ordinary star of that mass should supply about 17% of the near-infrared light; the APOGEE spectrum shows 0.5 +/- 0.5%. MARVELS velocities from 2009-2010, set aside in 2017 as possible instrument error, follow the Gaia orbit to 0.20 km/s. The companion is a white dwarf candidate; a close pair of small red dwarfs is unlikely but not excluded."
claim_type: new measurement
kind: white-dwarf-binary
uat:
- White dwarf stars
- Astrometric binary stars
- Spectroscopic binary stars
- Radial velocity
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: findings/assets/kic-11904671-dark-partner/cutout.webp
  cutout_label: "DSS2 color (N up, E left)"
  fov_arcsec: 60
  survey: dss2
  figure: findings/assets/kic-11904671-dark-partner/figure.webp
  figure_caption: "a: Gaia's orbit and older velocities; b: the same test on every star of the MARVELS plate; c: red-dwarf light in the APOGEE spectrum."
coords:
  ra_deg: 286.010995
  dec_deg: 50.299220
  epoch_mjd: 57936.375
identifiers:
- KIC 11904671
- TIC 405683868
- TYC 3549-411-1
- Gaia DR4 2133653685808783872
- Gaia DR3 2133653681509923840
- 2MASS J19040263+5017571
summary_rows:
- label: Orbit
  value: "P = 1397.7 ± 1.9 d, e = 0.154 ± 0.004, i = 94.2 ± 0.1°"
  dim: "Gaia DR4 AstroSpectroSB1; own blind fit of 82 visits gives 1398.3 d"
- label: Companion mass if dark
  value: "0.590 Msun (16-84%, 0.574-0.605)"
  dim: "G dwarf 1.12 ± 0.05 Msun (Gaia DR4)"
- label: Red-dwarf light in the spectrum
  value: "0.5 ± 0.5%"
  dim: "planted 16.7% companions: 161 of 161 found, no false alarms"
- label: MARVELS 2009-2010
  value: "0.20 km/s scatter around Gaia's orbit"
  dim: "0.67 km/s if the star never moved; 58 of 59 other plate stars fit the orbit worse than no motion"
- label: APOGEE July 2014
  value: "-39.64 km/s"
  dim: "predicted from Gaia: -39.66 ± 0.23 km/s"
- label: Spin
  value: "12.3 d"
  dim: "Kepler; already in McQuillan et al. (2014)"
viewer_data:
  plot:
    mode: scatter
    title: "KIC 11904671: Gaia's orbit against older velocities"
    x_label: Year
    y_label: Radial velocity (km/s)
    series:
    - label: MARVELS (one offset per beam)
      color: '#c8551b'
      style: points
      points:
      - [2009.3413, -41.834, 0.2]
      - [2009.3441, -41.623, 0.2]
      - [2009.3468, -41.644, 0.2]
      - [2009.3496, -41.503, 0.2]
      - [2009.3578, -41.469, 0.2]
      - [2009.3604, -41.43, 0.2]
      - [2009.3659, -41.457, 0.2]
      - [2009.4178, -40.701, 0.2]
      - [2009.4234, -40.396, 0.2]
      - [2009.4289, -40.537, 0.2]
      - [2009.4341, -40.528, 0.2]
      - [2009.4423, -40.52, 0.2]
      - [2009.445, -40.387, 0.2]
      - [2009.448, -40.479, 0.2]
      - [2009.4998, -40.123, 0.2]
      - [2009.5163, -39.788, 0.2]
      - [2009.5191, -39.977, 0.2]
      - [2009.5245, -39.887, 0.2]
      - [2009.5271, -39.753, 0.2]
      - [2010.7861, -40.309, 0.2]
      - [2010.8872, -40.549, 0.2]
    - label: APOGEE 2014
      color: '#2e6db4'
      style: points
      points:
      - [2014.523, -39.635, 0.05]
    - label: Gaia DR4 orbit (not fitted to the points)
      color: '#333333'
      style: line
      points:
      - [2009.049, -45.99]
      - [2009.117, -44.89]
      - [2009.185, -43.83]
      - [2009.254, -42.83]
      - [2009.322, -41.9]
      - [2009.391, -41.06]
      - [2009.459, -40.31]
      - [2009.528, -39.65]
      - [2009.596, -39.08]
      - [2009.665, -38.6]
      - [2009.733, -38.2]
      - [2009.802, -37.88]
      - [2009.87, -37.64]
      - [2009.938, -37.48]
      - [2010.007, -37.39]
      - [2010.075, -37.36]
      - [2010.144, -37.39]
      - [2010.212, -37.49]
      - [2010.281, -37.64]
      - [2010.349, -37.85]
      - [2010.418, -38.11]
      - [2010.486, -38.41]
      - [2010.554, -38.77]
      - [2010.623, -39.17]
      - [2010.691, -39.62]
      - [2010.76, -40.11]
      - [2010.828, -40.64]
      - [2010.897, -41.21]
      - [2010.965, -41.81]
      - [2011.034, -42.46]
      - [2011.102, -43.14]
      - [2011.17, -43.85]
      - [2011.239, -44.59]
      - [2011.307, -45.36]
      - [2011.376, -46.14]
      - [2011.444, -46.95]
      - [2011.513, -47.76]
      - [2011.581, -48.57]
      - [2011.65, -49.37]
      - [2011.718, -50.14]
      - [2011.786, -50.88]
      - [2011.855, -51.56]
      - [2011.923, -52.17]
      - [2011.992, -52.67]
      - [2012.06, -53.06]
      - [2012.129, -53.31]
      - [2012.197, -53.4]
      - [2012.266, -53.31]
      - [2012.334, -53.04]
      - [2012.402, -52.59]
      - [2012.471, -51.96]
      - [2012.539, -51.17]
      - [2012.608, -50.25]
      - [2012.676, -49.23]
      - [2012.745, -48.14]
      - [2012.813, -47.02]
      - [2012.882, -45.89]
      - [2012.95, -44.79]
      - [2013.018, -43.73]
      - [2013.087, -42.74]
      - [2013.155, -41.82]
      - [2013.224, -40.99]
      - [2013.292, -40.25]
      - [2013.361, -39.59]
      - [2013.429, -39.03]
      - [2013.498, -38.56]
      - [2013.566, -38.17]
      - [2013.634, -37.86]
      - [2013.703, -37.63]
      - [2013.771, -37.47]
      - [2013.84, -37.38]
      - [2013.908, -37.36]
      - [2013.977, -37.4]
      - [2014.045, -37.5]
      - [2014.114, -37.66]
      - [2014.182, -37.87]
      - [2014.251, -38.13]
      - [2014.319, -38.44]
      - [2014.387, -38.8]
      - [2014.456, -39.21]
      - [2014.524, -39.66]
      - [2014.593, -40.15]
      - [2014.661, -40.69]
      - [2014.73, -41.26]
      - [2014.798, -41.87]
      - [2014.867, -42.52]
      - [2014.935, -43.2]
      - [2015.003, -43.92]
      - [2015.072, -44.66]
      - [2015.14, -45.43]
reproduce:
  command: python3 findings/code/kic-11904671-dark-partner/analysis.py
  files:
  - path: findings/code/kic-11904671-dark-partner/analysis.py
    label: "Recomputes every number from the tables (numpy, scipy, pandas; under a minute)"
  - path: findings/code/kic-11904671-dark-partner/figure.py
    label: "Draws the figure"
  - path: findings/code/kic-11904671-dark-partner/results.json
    label: "Output of analysis.py"
  - path: findings/code/kic-11904671-dark-partner/orbit_dr4.csv
    label: "Gaia DR4 orbit and masses"
  - path: findings/code/kic-11904671-dark-partner/gaia_visits.csv
    label: "82 Gaia DR4 visits"
  - path: findings/code/kic-11904671-dark-partner/marvels_plate.csv
    label: "MARVELS velocities of all 60 stars on the plate"
  - path: findings/code/kic-11904671-dark-partner/marvels_star_corrected.csv
    label: "The 42 MARVELS velocities of the target, plate drift removed"
  - path: findings/code/kic-11904671-dark-partner/marvels_controls.csv
    label: "The same test on the 59 other stars"
  - path: findings/code/kic-11904671-dark-partner/spectrum_test.csv
    label: "Red-dwarf light found in 161 similar spectra, plain and planted"
  - path: findings/code/kic-11904671-dark-partner/siblings_infrared.csv
    label: "Infrared colours of 828 similar stars"
  - path: findings/code/kic-11904671-dark-partner/siblings_ultraviolet.csv
    label: "Near-ultraviolet light of 700 similar stars"
  - path: findings/code/kic-11904671-dark-partner/red_dwarfs.csv
    label: "Magnitudes assumed for an ordinary companion"
  - path: findings/code/kic-11904671-dark-partner/montreal_da.csv
    label: "White-dwarf magnitudes (Bedard et al. 2020)"
  - path: findings/code/kic-11904671-dark-partner/README.md
    label: "Where each table comes from"
  repo: null
  data_inputs: "Gaia DR4 nss_two_body_orbit, nss_masses, epoch astrometry; SDSS DR12 MARVELS velocities; APOGEE DR17 spectra; 2MASS; AllWISE; GALEX-CAUSE Kepler (Olmedo et al. 2015); Kepler Q0-Q17; Montreal white-dwarf tables"
credit:
  observed_by: "ESA Gaia, SDSS MARVELS and APOGEE, 2MASS, NASA WISE, GALEX and Kepler"
  measured_by: "Derek Gathright (@derek), with Claude (Anthropic)"
  found_by: "Orbit: Gaia Collaboration, DR4. MARVELS velocities: Grieves et al. (2017) and the MARVELS team. Tests of the companion's light and the match with MARVELS: Derek Gathright (@derek), with Claude (Anthropic)"
data:
  survey: "Gaia, SDSS MARVELS, APOGEE, 2MASS, WISE, GALEX and Kepler"
  release: "Gaia DR4; SDSS DR12 and DR17"
  usage_rules: "Public archive data"
known_check:
  date: "2026-12-24"
  sources:
  - "SIMBAD (15 papers listed for the star)"
  - "Grieves et al. 2017 (arXiv:1702.01784), full text"
  - "Gaia DR4 GAMS triage catalogue (arXiv:2612.15890)"
  - "VSX, TOI, CTOI, TESS-EB, WDS"
  - "Zenodo and OpenAlex, by name and Gaia ID"
  - "web search"
  - "Skydex"
  result: "The orbit and a 0.60 Msun companion are in Gaia DR4. Grieves et al. (2017) fitted this star's MARVELS velocities, then removed it because three stars on its plate varied alike. GAMS says that the wobble alone allows an ordinary companion. SIMBAD's titles include no paper on the companion. On Skydex the star appears only in code tables of tyc-3549-277-1-mass-mismatch, our own search. Not checked: NASA ADS."
reported_to: "not yet"
---

## Plain-language summary
A star much like the Sun, 780 light-years away, is swung around every 3.8 years by something with 0.6 Suns of mass. An ordinary star that heavy would show up in infrared light, and nothing does. The partner is most likely a white dwarf, the burnt-out core of a dead star. Speeds measured in 2009, once put down to instrument trouble, turn out to show the same orbit.

## Introduction
Gaia DR4 lists thousands of wobbling stars, and the wobble alone often cannot tell a faint red dwarf from a white dwarf. This star also has a Kepler light curve, an APOGEE spectrum and forgotten MARVELS velocities, so its companion can be tested several ways.

## Methods
We searched the APOGEE spectrum for red-dwarf lines at the companion's expected velocity, using 161 similar stars as the template and as controls, and planted fake companions in each. We compared infrared colours with 828 similar stars and near-ultraviolet light with 700. For MARVELS we subtracted the median drift of 36 steady stars on the same plate, fitted only one offset per beam, and ran the same test on the plate's 59 other stars.

## Results
| Test | Result |
|---|---|
| Velocity swing | dark companion: 7.93 km/s; Gaia: 8.02 ± 0.35; MARVELS alone: 7.5 (7.0-8.0) |
| Ordinary single star | wobble falls at least 7% short for a 1.05-1.17 Msun primary |
| Infrared colours | chi2 5.4 with no extra light, 68 with an ordinary star (4 colours) |
| Two 0.3 Msun red dwarfs | chi2 14.3; 2 of 828 planted cases look as dark |
| Near-ultraviolet | no excess: a 0.6 Msun white dwarf must be cooler than about 10,000-13,000 K |

## Discussion
- **Plate errors:** the 2017 worry was fair, since the plate does drift. The steady stars drift the other way, and removing that drift improves the match (0.27 to 0.20 km/s).
- **Limits:** the primary mass comes from models. An ordinary companion fits the wobble only if the G star is near 0.9 Msun, and even then its light is missing. The red-dwarf template is hotter than a 0.3 Msun star, so the test for two small stars is weaker.
- **No sign of pollution:** barium lines in three LAMOST spectra are not stronger than in 120 similar stars.
- **Decisive check:** a high-resolution near-infrared spectrum near the velocity extremes would test the red-dwarf pair, and a far-ultraviolet spectrum could detect the white dwarf.
