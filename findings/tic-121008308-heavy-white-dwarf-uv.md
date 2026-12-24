---
id: tic-121008308-heavy-white-dwarf-uv
name: TIC 121008308
short_description: "Dead star heavier than the Sun, weighed twice: by its pull and by its ultraviolet glow"
claim: "The unseen companion of the K dwarf TIC 121008308 (Gaia DR4 5088103345887995264), a white-dwarf suspect since 2016 on a 21.33-day orbit, has a true mass of 1.15 (1.11-1.18) Msun from the Gaia DR4 orbit. Its GALEX ultraviolet light and Gaia distance, fitted without the orbit, give 1.20 (1.15-1.26) Msun for one hydrogen white dwarf. The two agree, so a single ultramassive white dwarf near 13,800 K is the likely companion. It is a candidate; no ultraviolet spectrum exists that we know of."
claim_type: new measurement
kind: white-dwarf-binary
uat:
- White dwarf stars
- Compact binary stars
- Astrometric binary stars
- Ultraviolet photometry
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: findings/assets/tic-121008308-heavy-white-dwarf-uv/cutout.webp
  cutout_label: "DSS2 color (N up, E left)"
  fov_arcsec: 60
  survey: dss2
  figure: findings/assets/tic-121008308-heavy-white-dwarf-uv/figure.webp
  figure_caption: "a: velocities; b: near-ultraviolet of 345 similar K dwarfs; c: companion mass from the orbit and from ultraviolet light."
coords:
  ra_deg: 55.426307
  dec_deg: -22.359210
  epoch_mjd: 57936.375
identifiers:
- TIC 121008308
- Gaia DR4 5088103345887995264
- Gaia DR3 5088103345887995264
- 2MASS J03414227-2221335
summary_rows:
- label: Orbit
  value: "P = 21.3269 ± 0.0008 d, e = 0.022 ± 0.008, i = 118.1 ± 0.7°"
  dim: "Gaia DR4 AstroSpectroSB1; own velocity fit K = 49.6 ± 0.5 km/s"
- label: Mass from the orbit
  value: "1.15 Msun (16-84%, 1.11-1.18)"
  dim: "K dwarf 0.814 Msun with a 5% error"
- label: Mass from ultraviolet
  value: "1.20 Msun (16-84%, 1.15-1.26)"
  dim: "one hydrogen white dwarf; models end at 1.3 Msun"
- label: Two ordinary stars
  value: "excluded"
  dim: "they would give about 30% of the G light; Gaia allows about 1%"
- label: GALEX
  value: "FUV = 19.77 ± 0.05, NUV = 18.95 ± 0.02"
  dim: "FUV - NUV = 0.82; bluest of 15 far-UV detected similar stars: 2.18"
- label: Test on older data
  value: "RAVE, October 2011: 16.2 ± 1.1 km/s"
  dim: "predicted from Gaia alone: 16.1 ± 1.4 km/s"
viewer_data:
  plot:
    mode: phase
    title: "TIC 121008308: velocities on the 21.33-day orbit"
    x_label: Orbital phase (0 = fastest recession)
    y_label: Radial velocity (km/s)
    series:
    - label: Gaia DR4 velocities
      color: '#2e6db4'
      style: points
      points:
      - [0.01, 53.84, 2.28]
      - [0.0241, 51.78, 1.66]
      - [0.1423, 36.96, 1.67]
      - [0.143, 37.07, 1.91]
      - [0.1505, 33.74, 1.96]
      - [0.2101, 21.73, 2.65]
      - [0.2334, 9.2, 1.83]
      - [0.2369, 10.35, 2.01]
      - [0.2451, 9.43, 1.67]
      - [0.2486, 6.66, 1.49]
      - [0.2603, 2.44, 1.49]
      - [0.2713, 2.39, 1.69]
      - [0.2747, 4.85, 3.86]
      - [0.2795, 0.21, 2.3]
      - [0.3143, -13.12, 1.59]
      - [0.3183, -15.57, 1.81]
      - [0.4189, -35.98, 1.95]
      - [0.4453, -38.72, 1.64]
      - [0.4887, -43.67, 2.25]
      - [0.4922, -44.49, 2.92]
      - [0.5115, -44.32, 2.46]
      - [0.5177, -43.43, 1.67]
      - [0.5211, -43.11, 1.8]
      - [0.6063, -26.97, 2.33]
      - [0.619, -32.2, 2.54]
      - [0.6513, -21.73, 2.26]
      - [0.6556, -24.09, 2.16]
      - [0.6591, -21.07, 1.43]
      - [0.6674, -17.97, 2.19]
      - [0.6686, -19.43, 2.14]
      - [0.6693, -18.45, 2.99]
      - [0.6721, -20.61, 2.73]
      - [0.7217, -2.96, 1.93]
      - [0.7281, -0.85, 3.34]
      - [0.7316, 0.62, 1.74]
      - [0.7487, 5.86, 1.85]
      - [0.7866, 16.61, 2.27]
      - [0.7953, 22.3, 1.67]
      - [0.7988, 20.6, 1.43]
      - [0.8328, 31.71, 2.08]
      - [0.8445, 33.72, 2.02]
      - [0.8528, 38.83, 1.74]
      - [0.8562, 39.22, 1.99]
      - [0.8645, 37.83, 2.28]
      - [0.865, 41.07, 1.74]
      - [0.8816, 45.11, 1.79]
      - [0.8995, 55.7, 5.23]
      - [0.903, 47.34, 2.79]
      - [0.9052, 50.23, 2.71]
      - [0.9135, 38.59, 5.08]
      - [0.9652, 52.32, 2.82]
      - [0.9723, 57.12, 1.97]
      - [0.9778, 53.83, 2.62]
    - label: RAVE 2011 (not fitted)
      color: '#c8551b'
      style: points
      points:
      - [0.7812, 16.18, 1.09]
    - label: Circular orbit fitted to Gaia
      color: '#333333'
      style: line
      points:
      - [0.0, 56.05]
      - [0.02, 55.44]
      - [0.05, 53.62]
      - [0.08, 50.64]
      - [0.1, 46.58]
      - [0.12, 41.52]
      - [0.15, 35.6]
      - [0.18, 28.97]
      - [0.2, 21.77]
      - [0.22, 14.21]
      - [0.25, 6.45]
      - [0.28, -1.31]
      - [0.3, -8.88]
      - [0.32, -16.07]
      - [0.35, -22.71]
      - [0.38, -28.63]
      - [0.4, -33.69]
      - [0.43, -37.75]
      - [0.45, -40.73]
      - [0.48, -42.55]
      - [0.5, -43.16]
      - [0.52, -42.55]
      - [0.55, -40.73]
      - [0.58, -37.75]
      - [0.6, -33.69]
      - [0.62, -28.63]
      - [0.65, -22.71]
      - [0.68, -16.07]
      - [0.7, -8.88]
      - [0.73, -1.31]
      - [0.75, 6.45]
      - [0.78, 14.21]
      - [0.8, 21.77]
      - [0.82, 28.97]
      - [0.85, 35.6]
      - [0.88, 41.52]
      - [0.9, 46.58]
      - [0.92, 50.64]
      - [0.95, 53.62]
      - [0.98, 55.44]
      - [1.0, 56.05]
reproduce:
  command: python3 findings/code/tic-121008308-heavy-white-dwarf-uv/analysis.py
  files:
  - path: findings/code/tic-121008308-heavy-white-dwarf-uv/analysis.py
    label: "Recomputes every number from the tables (numpy, scipy, pandas; under a minute)"
  - path: findings/code/tic-121008308-heavy-white-dwarf-uv/figure.py
    label: "Draws the figure"
  - path: findings/code/tic-121008308-heavy-white-dwarf-uv/results.json
    label: "Output of analysis.py"
  - path: findings/code/tic-121008308-heavy-white-dwarf-uv/mass_curves.csv
    label: "The two mass curves of panel c"
  - path: findings/code/tic-121008308-heavy-white-dwarf-uv/orbit_dr4.csv
    label: "Gaia DR4 orbit and masses"
  - path: findings/code/tic-121008308-heavy-white-dwarf-uv/rv_epochs.csv
    label: "53 Gaia DR4 visit velocities"
  - path: findings/code/tic-121008308-heavy-white-dwarf-uv/controls.csv
    label: "450 similar K dwarfs with their GALEX magnitudes"
  - path: findings/code/tic-121008308-heavy-white-dwarf-uv/montreal_da.csv
    label: "Montreal hydrogen white-dwarf colours (Bedard et al. 2020)"
  - path: findings/code/tic-121008308-heavy-white-dwarf-uv/montreal_db.csv
    label: "Montreal helium white-dwarf colours (Bedard et al. 2020)"
  - path: findings/code/tic-121008308-heavy-white-dwarf-uv/README.md
    label: "Where each table comes from"
  repo: null
  data_inputs: "Gaia DR4 nss_two_body_orbit, nss_masses, gaia_source, epoch velocities; GALEX GUVcat_AIS (VizieR II/335) and MAST deep-image photometry; RAVE DR6; TESS sectors 4 and 31; Montreal white-dwarf tables via github.com/SihaoCheng/WD_models"
credit:
  observed_by: "ESA Gaia, NASA GALEX, NASA TESS, RAVE"
  measured_by: "Derek Gathright (@derek), with Claude (Anthropic)"
  found_by: "White-dwarf candidacy: Parsons et al. (2016). Orbit: Gaia Collaboration, DR3 and DR4. True mass by our own fit and the ultraviolet mass: Derek Gathright (@derek), with Claude (Anthropic)"
data:
  survey: "Gaia, GALEX, RAVE and TESS"
  release: "Gaia DR4; GALEX GR6/7; RAVE DR6; TESS sectors 4 and 31"
  usage_rules: "Public archive data"
known_check:
  date: "2026-12-24"
  sources:
  - "Parsons et al. 2016 (VizieR J/MNRAS/463/2125)"
  - "Garbutt et al. 2024 (arXiv:2403.07985), figures only"
  - "Yamaguchi et al. 2024 (arXiv:2309.15905), arXiv:2601.15619 and arXiv:2601.14378"
  - "Gaia DR4 GAMS triage catalogue (arXiv:2612.15890)"
  - "VSX, TOI, CTOI, TESS-EB, eRASS1, 2RXS, 2SXPS, 4XMM, GALAH DR3, APOGEE DR17"
  - "web search"
  - "Skydex"
  result: "Parsons et al. (2016) list the star as a white dwarf plus main-sequence candidate from its ultraviolet excess. Gaia DR3 and DR4 list the orbit, and Gaia DR4's own mass table gives 1.14 Msun. A point in a figure of Garbutt et al. (2024) matches its minimum mass of about 0.93 Msun; their full table was not reachable, so that match is by eye. On Skydex the star appears only as one row of an 85-star code table (gaia-dr4-tess-four-ellipsoidal-compact-binaries), with no finding of its own. We found no report that weighs the companion from its ultraviolet light. Not checked: SIMBAD (down) and NASA ADS."
reported_to: "not yet"
---

## Plain-language summary
An ordinary orange star 578 light-years away is swung around every three weeks by something dark that is heavier than the Sun. Its pull and its faint ultraviolet glow give nearly the same weight, which points to a rare, very heavy white dwarf: the burnt-out core of a star, probably smaller than Earth.

## Introduction
White dwarfs above 1.1 Msun are uncommon, and few have a mass that does not lean on models. A nearly circular 21-day orbit also puts this pair in the small class of wide post-common-envelope binaries with ultramassive white dwarfs (Yamaguchi et al. 2024).

## Methods
We fitted a circular orbit to 53 Gaia DR4 velocities and used Gaia's inclination to get the companion's mass. Separately, without the orbit, we fitted Montreal white-dwarf models to the deep GALEX magnitudes at the Gaia distance, taking the K dwarf's own near-ultraviolet from 345 similar stars and allowing for its far-ultraviolet activity, dust (E(B-V) up to 0.017) and calibration errors. As a blind test, the Gaia-only orbit predicted a 2011 RAVE velocity.

## Results
| Quantity | Value (16-84%) |
|---|---|
| Mass from velocities and inclination | 1.147 (1.114-1.181) Msun |
| Mass from the astrometric wobble | 1.151 (1.118-1.183) Msun |
| Mass from ultraviolet light alone | 1.204 (1.149-1.260) Msun |
| White dwarf, using both | 13,800 ± 240 K; cooling age 1.35 (1.28-1.44) Gyr |
| Companion's share of G light | -0.1 ± 0.9% (model: 0.18%) |

A hydrogen white dwarf below about 0.95 Msun that makes the far-ultraviolet would give more near-ultraviolet than the whole system shows. That also argues against two lighter white dwarfs. Two main-sequence stars would need about 30% of the light.

## Discussion
- **Active K dwarf:** unlikely. TESS shows no clear spin signal above about 0.1% (raw light), Gaia's 104 visits scatter by 1.2 mmag, and Gaia sees no H-alpha emission.
- **Neutron star:** possible only if the ultraviolet comes from something else.
- **Limits:** two broad-band points; a helium surface gives 1.28 Msun (at the 1.3 Msun model edge) and agrees less well; the K dwarf mass error is assumed.
- **Decisive check:** a far-ultraviolet spectrum, for example with Hubble, would show the white dwarf's surface gravity directly.
