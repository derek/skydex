---
id: tic-141616140-two-clocks-white-dwarf
name: TIC 141616140
short_description: "A hot dead star and the fast-spinning Sun-like star it circles give the same age on two separate clocks"
claim: "The unseen companion of the G dwarf TIC 141616140 (Gaia DR4 1141991435610545792; 773.5 d, e = 0.73) has a mass of 0.95-1.01 Msun. Its GALEX far-ultraviolet light fits a white dwarf near 20,000 K that has cooled for about 240 Myr. TESS shows that the G dwarf spins every 5.4 days in 11 sectors, like stars of its color in clusters 150-400 Myr old. Either the pair is that young, or mass transfer from the white dwarf's parent spun the star up. It is a candidate; no ultraviolet spectrum exists that we know of."
claim_type: new measurement
kind: white-dwarf-binary
uat:
- White dwarf stars
- Astrometric binary stars
- Stellar rotation
- Ultraviolet photometry
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-25"
viewer: data-plot
images:
  cutout: findings/assets/tic-141616140-two-clocks-white-dwarf/cutout.webp
  cutout_label: "DSS2 color (N up, E left)"
  fov_arcsec: 60
  survey: dss2
  figure: findings/assets/tic-141616140-two-clocks-white-dwarf/figure.webp
  figure_caption: "a: Gaia velocities; b: TESS light in two of 11 sectors; c: the star's spin beside stars of the same color in four clusters."
coords:
  ra_deg: 108.804514
  dec_deg: 79.764224
  epoch_mjd: 57936.375
identifiers:
- TIC 141616140
- Gaia DR4 1141991435610545792
- Gaia DR3 1141991435610545792
- TYC 4534-1261-1
- 2MASS J07151312+7945518
summary_rows:
- label: Orbit
  value: "P = 773.52 ± 0.18 d, e = 0.728 ± 0.003, i = 79.8 ± 0.1°"
  dim: "Gaia DR4 AstroSpectroSB1; own fit to velocities alone: e = 0.739 ± 0.013"
- label: Companion mass
  value: "0.95 Msun (0.91-0.98) from the wobble, 1.01 (0.95-1.07) from the speeds"
  dim: "G dwarf 0.945 ± 0.067 Msun"
- label: White dwarf
  value: "about 19,800 K, cooling for 240 Myr (220-270)"
  dim: "hydrogen surface; helium surface: 22,500 K and 180 Myr (160-200)"
- label: Spin of the G dwarf
  value: "5.39 d in 11 TESS sectors, 2019-2024"
  dim: "light swings by 1.2-3.1%"
- label: Spin age
  value: "about 150-400 Myr"
  dim: "medians: NGC 2516 4.9 d, NGC 3532 5.8 d, Praesepe 8.9 d, NGC 6811 10.5 d"
- label: Two ordinary stars
  value: "disfavored"
  dim: "they would give about 6.0% of the light; Gaia allows at most 3.2%"
viewer_data:
  plot:
    mode: phase
    title: "TIC 141616140: velocities on the 773.5-day orbit"
    x_label: Orbital phase (0.5 = closest approach)
    y_label: Radial velocity (km/s)
    series:
    - label: Gaia DR4 velocities
      color: '#2e6db4'
      style: points
      points:
      - [0.0016, -12.62, 2.03]
      - [0.0306, -12.96, 1.66]
      - [0.0772, -11.79, 1.52]
      - [0.1546, -10.57, 1.46]
      - [0.1547, -6.02, 1.56]
      - [0.1721, -7.93, 1.84]
      - [0.1797, -8.94, 1.39]
      - [0.2502, -4.53, 2.02]
      - [0.2503, -5.5, 1.91]
      - [0.2743, -1.94, 2.24]
      - [0.2773, -5.13, 1.2]
      - [0.2774, -6.2, 1.53]
      - [0.2964, -5.65, 2.64]
      - [0.3801, 4.87, 1.53]
      - [0.3802, 4.57, 1.67]
      - [0.3805, 2.58, 1.85]
      - [0.3989, 4.41, 6.17]
      - [0.4648, 18.87, 1.42]
      - [0.4949, 26.39, 1.81]
      - [0.495, 24.11, 1.49]
      - [0.5084, 13.09, 3.27]
      - [0.5388, -7.31, 2.14]
      - [0.5427, -9.97, 1.56]
      - [0.566, -15.21, 2.44]
      - [0.5874, -17.11, 1.35]
      - [0.5875, -16.91, 1.97]
      - [0.615, -14.07, 1.32]
      - [0.6188, -16.42, 1.96]
      - [0.6412, -16.74, 2.49]
      - [0.6844, -16.71, 1.89]
      - [0.6913, -16.08, 1.23]
      - [0.7104, -18.19, 1.71]
      - [0.7639, -15.03, 1.72]
      - [0.7639, -13.92, 1.38]
      - [0.8333, -12.77, 2.22]
      - [0.8555, -15.51, 1.6]
      - [0.8558, -8.77, 2.16]
      - [0.8716, -15.41, 1.51]
      - [0.9516, -13.79, 2.4]
      - [0.9702, -12.61, 1.72]
      - [0.9875, -9.49, 1.66]
    - label: Orbit fitted to these velocities
      color: '#333333'
      style: line
      points:
      - [0.0, -11.92]
      - [0.04, -11.14]
      - [0.08, -10.3]
      - [0.12, -9.37]
      - [0.16, -8.34]
      - [0.2, -7.16]
      - [0.24, -5.78]
      - [0.28, -4.11]
      - [0.32, -2.01]
      - [0.36, 0.81]
      - [0.4, 4.96]
      - [0.41, 6.34]
      - [0.42, 7.94]
      - [0.43, 9.8]
      - [0.44, 11.99]
      - [0.45, 14.6]
      - [0.46, 17.71]
      - [0.47, 21.3]
      - [0.48, 24.84]
      - [0.48, 24.84]
      - [0.49, 26.28]
      - [0.5, 21.71]
      - [0.51, 11.47]
      - [0.52, 1.75]
      - [0.53, -4.82]
      - [0.54, -8.93]
      - [0.55, -11.52]
      - [0.56, -13.2]
      - [0.57, -14.32]
      - [0.58, -15.08]
      - [0.59, -15.61]
      - [0.6, -15.98]
      - [0.6, -15.98]
      - [0.64, -16.54]
      - [0.68, -16.45]
      - [0.72, -16.12]
      - [0.76, -15.66]
      - [0.8, -15.13]
      - [0.84, -14.56]
      - [0.88, -13.96]
      - [0.92, -13.32]
      - [0.96, -12.64]
      - [1.0, -11.92]
reproduce:
  command: python3 findings/code/tic-141616140-two-clocks-white-dwarf/analysis.py
  files:
  - path: findings/code/tic-141616140-two-clocks-white-dwarf/analysis.py
    label: "Recomputes the numbers from the tables (numpy, scipy, pandas; under a minute)"
  - path: findings/code/tic-141616140-two-clocks-white-dwarf/figure.py
    label: "Draws the figure"
  - path: findings/code/tic-141616140-two-clocks-white-dwarf/results.json
    label: "Output of analysis.py"
  - path: findings/code/tic-141616140-two-clocks-white-dwarf/rv_epochs.csv
    label: "41 Gaia DR4 visit velocities"
  - path: findings/code/tic-141616140-two-clocks-white-dwarf/tess_hourly.csv
    label: "TESS light in 11 sectors, hourly"
  - path: findings/code/tic-141616140-two-clocks-white-dwarf/spin_by_sector.csv
    label: "Spin period in each sector"
  - path: findings/code/tic-141616140-two-clocks-white-dwarf/cluster_spins.csv
    label: "Published spins in four clusters"
  - path: findings/code/tic-141616140-two-clocks-white-dwarf/nuv_controls.csv
    label: "32 similar stars in the near-ultraviolet"
  - path: findings/code/tic-141616140-two-clocks-white-dwarf/active_suns.csv
    label: "Fast-spinning young Suns in the far-ultraviolet"
  - path: findings/code/tic-141616140-two-clocks-white-dwarf/montreal_da.csv
    label: "Montreal hydrogen white-dwarf models (Bedard et al. 2020)"
  - path: findings/code/tic-141616140-two-clocks-white-dwarf/montreal_db.csv
    label: "Montreal helium white-dwarf models (Bedard et al. 2020)"
  - path: findings/code/tic-141616140-two-clocks-white-dwarf/README.md
    label: "Where each table comes from"
  repo: null
  data_inputs: "Gaia DR4 nss_two_body_orbit, nss_masses and epoch velocities; GALEX GR6/7 photometry; TESS sectors 19, 20, 26, 40, 47, 53, 59, 60, 73, 74, 79; published cluster spins via VizieR; Montreal white-dwarf tables via github.com/SihaoCheng/WD_models"
credit:
  observed_by: "ESA Gaia, NASA GALEX, NASA TESS"
  measured_by: "Derek Gathright (@derek), with Claude (Anthropic)"
  found_by: "White-dwarf candidacy: Ren et al. (2020). Orbit and first companion mass: Gaia Collaboration, DR3 and DR4. Spin, cooling age and their comparison: Derek Gathright (@derek), with Claude (Anthropic)"
data:
  survey: "Gaia, GALEX and TESS"
  release: "Gaia DR4; GALEX GR6/7; TESS sectors 19-79"
  usage_rules: "Public archive data"
known_check:
  date: "2026-12-24"
  sources:
  - "SIMBAD (South African mirror)"
  - "Ren et al. 2020 (arXiv:2010.02885)"
  - "Garbutt et al. 2024 (arXiv:2403.07985), text and preview tables only"
  - "Gaia DR4 GAMS triage catalogue (arXiv:2612.15890)"
  - "VSX, TOI, CTOI, TESS-EB, eRASS1, 2SXPS, 4XMM, LAMOST"
  - "web search"
  - "Skydex"
  result: "Ren et al. (2020) list the star as candidate 360 of 814 white dwarf plus main-sequence pairs, from its ultraviolet excess. SIMBAD links it to Garbutt et al. (2024), whose full table was not reachable. Gaia DR3 and DR4 list the orbit, and Gaia DR4 gives a companion of 1.00 Msun. We found no published spin period, white-dwarf cooling age or comparison of the two. Not checked: NASA ADS and Hubble coverage."
reported_to: "not yet"
---

## Plain-language summary
A star much like the Sun, 695 light-years away, is swung around every two years by something unseen that is about as heavy as the Sun. Far-ultraviolet light suggests a hot white dwarf, the core of a star that died about 240 million years ago. The visible star spins once every 5.4 days, which is typical for a star only 150 to 400 million years old. Two very different clocks give similar times.

## Introduction
Ages of white dwarfs in wide pairs show whether the dead star came from one star or from a merger, and how much gas it gave its partner. A merger is suspected when the white dwarf looks too young for its partner. Post-mass-transfer stars are known to be spun up and then to slow down like normal young stars (Leiner et al. 2018, arXiv:1812.02181).

## Methods
We fitted an eccentric orbit to 41 Gaia DR4 velocities, without the astrometry. We fitted Montreal white-dwarf models to the GALEX far-ultraviolet light at the Gaia distance and the orbital mass. We measured the spin in raw TESS light, sector by sector, and compared it with published spins of stars within 0.04 mag of the same color in four clusters.

## Results
| Quantity | Value (16-84%) |
|---|---|
| Companion mass, wobble / speeds | 0.948 (0.913-0.981) / 1.006 (0.948-1.065) Msun |
| White dwarf, hydrogen | 19,750 K (19,050-20,600); cooling age 244 Myr (222-266) |
| White dwarf, helium | 22,450 K (21,550-23,650); cooling age 179 Myr (161-198) |
| Total age if the white dwarf came from one star | roughly 350-450 Myr |
| Spin | 5.39 d |
| Closest approach | 0.55 au |

## Discussion
- **Young or spun up:** the clocks agree in both cases, so the spin does not tell them apart. A merger is not needed, but it is not excluded.
- **Active star instead of a white dwarf:** unlikely. The far-ultraviolet is at least 70 times stronger, relative to visible light, than in four fast-spinning young G stars.
- **Neighbor's light:** the TESS signal is centered on the star in four sectors tested, not on the G = 14.5 star 44 arcsec away.
- **Luck:** 2.5% of Sun-like Kepler stars spin faster than 6 days (McQuillan et al. 2014).
- **Puzzle:** the orbit is very stretched, although a dying giant would not have fitted inside the closest approach and should have rounded the orbit.
- **Limits:** the far-ultraviolet is one broad band, so the cooling age relies on the orbital mass and the models.
- **Decisive check:** a visible spectrum for lithium (youth) and barium (gas from the dying star), and a far-ultraviolet spectrum.
