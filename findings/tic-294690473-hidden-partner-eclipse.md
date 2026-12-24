---
id: tic-294690473-hidden-partner-eclipse
name: TIC 294690473
short_description: "A star slips behind its bigger partner: one TESS dip that fits a 212-day Gaia orbit seen edge-on"
claim: "TIC 294690473 (Gaia DR4 5812174942978799360, G = 12.95) dimmed once by about 2.9% for 6.1 h in TESS sector 102 (BTJD 4148.494). We read it as a candidate eclipse of the hidden partner in its 212.3 d Gaia DR4 orbit: the dip's shape needs a tilt of 89.4 deg and Gaia measures 89.3 ± 0.6. The dip came 7.1 d later than our forecast from Gaia's visits (error 2.9 d), so one more eclipse is needed."
claim_type: archival candidate
kind: eclipsing-binary-candidate
uat:
- Eclipsing binary stars
- Astrometric binary stars
- Spectroscopic binary stars
- Trinary stars
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: findings/assets/tic-294690473-hidden-partner-eclipse/cutout.webp
  cutout_label: "SkyMapper colour (N up, E left); the dimming star is the fainter, western half of the central blend"
  fov_arcsec: 120
  survey: skymapper
  figure: findings/assets/tic-294690473-hidden-partner-eclipse/figure.webp
  figure_caption: "a: the dip and a small star sliding behind a bigger one; b: the star's speed from Gaia's spectra; c: forecast time and the dip; d: the test of which star of the close pair dims."
coords:
  ra_deg: 267.287280
  dec_deg: -67.328910
  epoch_mjd: 57936.375
identifiers:
- TIC 294690473
- Gaia DR4 5812174942978799360
- Gaia DR3 5812174942978799360
summary_rows:
- label: Dip
  value: "2.89 ± 0.03% of star B's light, 6.1 ± 0.2 h"
  dim: "middle at BTJD 4148.494 ± 0.002 (17 April 2026, 23:50 UTC)"
- label: Gaia DR4 orbit
  value: "212.31 ± 0.21 d, eccentricity 0.50, tilt 89.3 ± 0.6 deg"
  dim: "AstroSpectroSB1; partner about 0.50 (0.43-0.57) solar masses"
- label: Tilt from the dip's shape
  value: "89.39 (+0.14, -0.10) deg"
  dim: "sizes and speed held near what Gaia's masses give"
- label: Timing
  value: "7.1 d later than forecast (error 2.9 d)"
  dim: "15 orbits after Gaia's reference passage"
- label: Which star
  value: "the fainter star of a 3.8 arcsec pair"
  dim: "1 of 50 dips planted on the brighter star looks like the real one"
- label: Period if the reading is right
  value: "212.81 ± 0.04 d"
  dim: "Gaia's visits and the dip fitted together"
- label: Next eclipse
  value: "17 June 2027, about 15:00 UTC (± 2 h)"
  dim: "then 16 January 2028; one was due on 16 November 2026"
viewer_data:
  plot:
    mode: scatter
    title: "TIC 294690473 on 17-18 April 2026 (TESS sector 102, 20-minute averages)"
    x_label: Hours from the middle of the dip
    y_label: Light of star B (1 = normal)
    series:
    - label: TESS
      color: '#2e6db4'
      style: points
      points:
      - [-13.69, 0.9998]
      - [-13.36, 0.9999]
      - [-13.03, 1.0008]
      - [-12.69, 1.0006]
      - [-12.36, 0.9995]
      - [-12.03, 1.0056]
      - [-11.69, 1.0045]
      - [-11.36, 1.0014]
      - [-11.03, 1.0029]
      - [-10.69, 1.0004]
      - [-10.36, 0.9990]
      - [-10.02, 1.0031]
      - [-9.69, 1.0035]
      - [-9.36, 1.0030]
      - [-9.02, 1.0021]
      - [-8.69, 0.9996]
      - [-8.36, 0.9985]
      - [-8.02, 1.0001]
      - [-7.69, 0.9957]
      - [-7.36, 0.9989]
      - [-7.02, 1.0001]
      - [-6.69, 1.0035]
      - [-6.36, 1.0005]
      - [-6.02, 1.0024]
      - [-5.69, 1.0001]
      - [-5.36, 1.0012]
      - [-5.02, 0.9974]
      - [-4.69, 1.0013]
      - [-4.36, 0.9996]
      - [-4.02, 0.9961]
      - [-3.69, 1.0027]
      - [-3.36, 1.0026]
      - [-3.02, 0.9992]
      - [-2.69, 1.0007]
      - [-2.36, 0.9922]
      - [-2.02, 0.9891]
      - [-1.69, 0.9856]
      - [-1.36, 0.9812]
      - [-1.02, 0.9758]
      - [-0.69, 0.9720]
      - [-0.36, 0.9700]
      - [-0.02, 0.9745]
      - [0.31, 0.9727]
      - [0.64, 0.9728]
      - [0.98, 0.9755]
      - [1.31, 0.9804]
      - [1.64, 0.9840]
      - [1.98, 0.9902]
      - [2.31, 0.9906]
      - [2.64, 0.9957]
      - [2.98, 1.0018]
      - [3.31, 1.0027]
      - [3.64, 0.9978]
      - [3.98, 0.9990]
      - [4.31, 0.9974]
      - [4.64, 0.9992]
      - [4.98, 0.9996]
      - [5.31, 0.9993]
      - [5.64, 0.9997]
      - [5.98, 0.9998]
      - [6.31, 0.9997]
      - [6.64, 0.9982]
      - [6.98, 0.9996]
      - [7.31, 1.0034]
      - [7.64, 0.9969]
      - [7.98, 0.9952]
      - [8.31, 1.0016]
      - [8.64, 1.0009]
      - [8.98, 0.9974]
      - [9.31, 1.0011]
      - [9.64, 1.0004]
      - [9.98, 1.0014]
      - [10.31, 0.9973]
      - [10.64, 0.9987]
      - [10.98, 0.9980]
      - [11.31, 1.0041]
      - [11.64, 1.0032]
      - [11.98, 0.9966]
      - [12.31, 1.0024]
      - [12.64, 0.9961]
      - [12.98, 1.0005]
      - [13.31, 0.9977]
      - [13.64, 1.0013]
      - [13.98, 1.0011]
reproduce:
  command: python3 findings/code/tic-294690473-hidden-partner-eclipse/analysis.py
  files:
  - path: findings/code/tic-294690473-hidden-partner-eclipse/analysis.py
    label: "Recomputes every number (numpy, scipy, pandas; under a minute)"
  - path: findings/code/tic-294690473-hidden-partner-eclipse/analysis_model.py
    label: "Two small models used by figure.py"
  - path: findings/code/tic-294690473-hidden-partner-eclipse/figure.py
    label: "Draws the figure"
  - path: findings/code/tic-294690473-hidden-partner-eclipse/results.json
    label: "Output of analysis.py"
  - path: findings/code/tic-294690473-hidden-partner-eclipse/tess_dip.csv
    label: "Star B's TESS light around the dip"
  - path: findings/code/tic-294690473-hidden-partner-eclipse/gaia_positions.csv
    label: "118 Gaia DR4 position visits"
  - path: findings/code/tic-294690473-hidden-partner-eclipse/gaia_speeds.csv
    label: "50 speeds measured in Gaia DR4 visit spectra"
  - path: findings/code/tic-294690473-hidden-partner-eclipse/pixel_test.csv
    label: "Where the missing light sits, real and planted dips"
  - path: findings/code/tic-294690473-hidden-partner-eclipse/pairtest.py
    label: "Makes pixel_test.csv from the TESS pixels"
  - path: findings/code/tic-294690473-hidden-partner-eclipse/locate.py
    label: "Fits a difference picture with the TESS star shape"
  - path: findings/code/tic-294690473-hidden-partner-eclipse/dipsearch.py
    label: "The single-dip search"
  - path: findings/code/tic-294690473-hidden-partner-eclipse/README.md
    label: "Where each table comes from"
  repo: null
  data_inputs: "TESS sector 102 light curves and pixels (SPOC, MAST), QLP light curves of sectors 12, 13, 39, 66 and 93; Gaia DR4 nss_two_body_orbit, nss_masses, epoch astrometry and RVS epoch spectra"
credit:
  observed_by: "NASA TESS, ESA Gaia"
  measured_by: "Derek Gathright (@derek), with Claude (Anthropic)"
  found_by: "Orbit: Gaia Collaboration, DR4. Dip: Derek Gathright (@derek), with Claude (Anthropic)"
data:
  survey: "TESS and Gaia"
  release: "TESS sector 102; Gaia DR4"
  usage_rules: "Public archive data"
known_check:
  date: "2026-12-24"
  sources:
  - "TOI, CTOI, AAVSO VSX, TESS-EB (Prsa et al. 2022), Kostov et al. 2025 tables 2 and 3"
  - "Gaia DR3 and DR4 variability and orbit tables"
  - "318 files under 20 MB from 192 Zenodo records on Gaia DR4 binaries, eclipses and single dips"
  - "arXiv titles on Gaia DR4 with TESS, eclipses or triples"
  - "Skydex, by TIC and Gaia number"
  result: "Gaia DR4 lists the 212.3 d orbit, and Gaia DR3 and VSX list the star as a rotating (spotted) variable. We found no report of a dip or eclipse. Not checked: SIMBAD (down), NASA ADS, and 127 Zenodo files over 20 MB."
reported_to: "not yet"
---

## Plain-language summary
Two Sun-like stars about 1,200 light-years away travel together. The fainter one, star B, has a small partner that Gaia noticed only by its pull. On 17 April 2026 TESS saw star B's light sink by 3% for six hours. The best explanation is that the small partner slid partly behind star B, which should happen once every 212 days.

## Introduction
When a partner found by its pull also gets eclipsed, its size, mass and own light can all be measured. Such long orbits rarely line up. Here only one of the two crossings can be seen: the orbit is stretched, and the partner is hidden at its closest but passes clear of the star when it is in front.

## Methods
We searched TESS light curves of 13,606 stars for single dips and fitted the pixels to find which star dims. The dip first turned up in the light of the brighter neighbour, TIC 294690475. We then refitted Gaia DR4's own position visits and visit spectra without the dip, and compared.

## Results
| Test | Result |
|---|---|
| Same loss planted on star A at 50 quiet times | 1 of 50 looks as B-like as the real dip |
| Same moment, 239 other stars on that camera | no shared fault; the sky background is flat |
| Orbit's tilt | 89.39 from the dip, 89.33 ± 0.62 from Gaia |
| Partner's share of the light | 5% (3.7-7.5) from the dip, 2.6% (0-6) in Gaia's mass table |
| Forecast without the dip | BTJD 4141.4 ± 2.9; the dip came 7.1 d later |
| 200 resampled forecasts | 2% as late as the dip |
| Five earlier TESS sectors, and 100, 101, 103 | no other dip, and none was due |

## Discussion
- **The weak point is timing.** A dip at a random time would land this close to the forecast about 7% of the time, and the miss is 2.4 times the forecast's error. The orbit absorbs it by lengthening from 212.39 ± 0.18 to 212.81 d.
- **Other readings:** a dim body crossing star B by chance, unrelated to the orbit, or (less likely) a dip on star A.
- **Not independent:** the tilt from the dip uses star sizes and an orbital speed taken from Gaia's masses.
- **Decisive check:** a 3% dip on star B on 17 June 2027, or in TESS data covering 16 November 2026. A 20 cm telescope that separates the pair would do.
