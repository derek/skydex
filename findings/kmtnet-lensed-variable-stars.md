---
id: kmtnet-lensed-variable-stars
name: "KMT-2018-BLG-2535"
batch_count: 6
short_description: "Six pulsing or eclipsing stars whose own beat grew when gravity magnified them, one far beyond the Galaxy's centre"
claim: "Six candidate identifications of microlensed sources with known variable stars: in each event the variable's own amplitude grows in proportion to the magnification (k = 0.74 to 1.08, where 1 is a lensed variable and 0 an unrelated blend). They are one RR Lyrae star at about 26 kpc, one double-mode delta Scuti star and four eclipsing or contact binaries. Events and stars were catalogued separately; no published link was found."
claim_type: "link: catalogued microlensing events with catalogued variable stars"
kind: microlensed-variable-stars
uat:
  - "Gravitational microlensing"
  - "RR Lyrae variable stars"
  - "Delta Scuti variable stars"
  - "Eclipsing binary stars"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: "findings/assets/kmtnet-lensed-variable-stars/cutout.webp"
  cutout_label: "DECaPS colour (N up, E left)"
  fov_arcsec: 30
  survey: auto
  blink_surveys: ["dss2"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 264.613042
  dec_deg: -24.506306
  epoch_mjd: null
identifiers:
  - "KMT-2018-BLG-2535"
  - "OGLE-BLG-RRLYR-23912"
  - "Gaia DR4 4068259272833830528"
  - "KMT-2024-BLG-0789"
  - "OGLE-BLG-DSCT-04646"
  - "KMT-2022-BLG-0925"
  - "OGLE-BLG-ECL-283302"
  - "Gaia DR4 4062914409429681664"
  - "KMT-2024-BLG-2427"
  - "OGLE-BLG-ECL-138559"
  - "Gaia DR4 4056342761440604032"
  - "KMT-2025-BLG-1268"
  - "OGLE-BLG-ECL-014166"
  - "Gaia DR4 4059459090834722432"
  - "KMT-2022-BLG-2714"
  - "OGLE-BLG-ECL-288317"
summary_rows:
  - label: "events tested"
    value: "166"
    dim: "KMTNet 2015 to 2025, near an OGLE variable star"
  - label: "rhythm grows with the flare"
    value: "10"
    dim: "6 new here, 4 already flagged by OGLE"
  - label: "luck control"
    value: "0 of 121"
    dim: "variable stars 0.8 to 2.2 arcsec from the event"
  - label: "lead, rhythm growth"
    value: "3.04 +/- 0.07 times"
    dim: "while its light grew 3.10 times"
  - label: "lead, distance"
    value: "about 26 kpc"
    dim: "roughly 21 to 30; neighbours assumed at 8.2 kpc"
  - label: "not settled"
    value: "what the lenses are"
    dim: "no masses measured"
viewer_data:
  plot:
    mode: phase
    x_label: "Star's own cycle (period 0.503622 days)"
    y_label: "Change in light (quiet star = 1)"
    invert_y: false
    series:
      - label: "Quiet"
        color: "#6B6B6B"
        style: points
        points: [[0.025, 0.110, 0.028], [0.075, 0.064, 0.032], [0.125, 0.046, 0.032], [0.175, -0.048, 0.027], [0.225, -0.053, 0.042], [0.275, -0.103, 0.031], [0.325, -0.171, 0.033], [0.375, -0.155, 0.038], [0.425, -0.181, 0.023], [0.475, -0.173, 0.026], [0.525, -0.183, 0.042], [0.575, -0.213, 0.035], [0.625, -0.187, 0.040], [0.675, -0.245, 0.054], [0.725, -0.214, 0.051], [0.775, 0.241, 0.062], [0.825, 0.532, 0.037], [0.875, 0.401, 0.034], [0.925, 0.291, 0.049], [0.975, 0.206, 0.033], [1.025, 0.110, 0.028], [1.075, 0.064, 0.032], [1.125, 0.046, 0.032], [1.175, -0.048, 0.027], [1.225, -0.053, 0.042], [1.275, -0.103, 0.031], [1.325, -0.171, 0.033], [1.375, -0.155, 0.038], [1.425, -0.181, 0.023], [1.475, -0.173, 0.026], [1.525, -0.183, 0.042], [1.575, -0.213, 0.035], [1.625, -0.187, 0.040], [1.675, -0.245, 0.054], [1.725, -0.214, 0.051], [1.775, 0.241, 0.062], [1.825, 0.532, 0.037], [1.875, 0.401, 0.034], [1.925, 0.291, 0.049], [1.975, 0.206, 0.033]]
      - label: "Near the peak, about 3 times brighter"
        color: "#C2410C"
        style: points
        points: [[0.050, 0.272, 0.045], [0.150, -0.030, 0.100], [0.250, -0.197, 0.054], [0.350, -0.369, 0.073], [0.450, -0.476, 0.039], [0.550, -0.529, 0.042], [0.650, -0.650, 0.048], [0.750, 0.038, 0.208], [0.850, 1.301, 0.064], [0.950, 0.688, 0.066], [1.050, 0.272, 0.045], [1.150, -0.030, 0.100], [1.250, -0.197, 0.054], [1.350, -0.369, 0.073], [1.450, -0.476, 0.039], [1.550, -0.529, 0.042], [1.650, -0.650, 0.048], [1.750, 0.038, 0.208], [1.850, 1.301, 0.064], [1.950, 0.688, 0.066]]
reproduce:
  command: "cd findings/code/kmtnet-lensed-variable-stars && LENS_DIR=/tmp/lens python3 run_all.py && LENS_DIR=/tmp/lens python3 rr_distance.py"
  files:
    - path: findings/code/kmtnet-lensed-variable-stars/run_all.py
      label: "Runs the whole search, downloads included"
    - path: findings/code/kmtnet-lensed-variable-stars/varlens.py
      label: "Light-curve model with the rhythm growing or not"
    - path: findings/code/kmtnet-lensed-variable-stars/rr_distance.py
      label: "Distance of the RR Lyrae star against 77 neighbours"
    - path: findings/code/kmtnet-lensed-variable-stars/magnified_variable_stars.csv
      label: "The ten passes, six new and four already flagged by OGLE"
    - path: findings/code/kmtnet-lensed-variable-stars/all_166_tested.csv
      label: "First fit of all 166 events"
    - path: findings/code/kmtnet-lensed-variable-stars/refined_fits.csv
      label: "Second fit of the 84 events that could show the effect"
    - path: findings/code/kmtnet-lensed-variable-stars/rhythm_growth.csv
      label: "Size of the rhythm against magnification"
    - path: findings/code/kmtnet-lensed-variable-stars/k_by_observatory.csv
      label: "Growth factor at each observatory"
    - path: findings/code/kmtnet-lensed-variable-stars/period_in_flare.csv
      label: "Period search inside the flares only"
    - path: findings/code/kmtnet-lensed-variable-stars/folded_rhythms.csv
      label: "Folded light, quiet and near the peak"
  repo: null
  data_inputs: "Public KMTNet event lists and pySIS light curves, 2015 to 2025 (kmtnet.kasi.re.kr/ulens); OGLE Collection of Variable Stars, Galactic bulge lists"
credit:
  observed_by: "KMTNet (KASI); OGLE (University of Warsaw) for the variable-star catalogue"
  measured_by: "KMTNet pySIS photometry; Derek Gathright with Claude (fits)"
  found_by: "KMTNet found the events and OGLE the variable stars. Derek Gathright (@derek), with Claude (Anthropic), linked them in a Star Hunter darklens hunt"
data:
  survey: "KMTNet, OGLE Collection of Variable Stars"
  release: "KMTNet seasons 2015 to 2025, marked public; OGLE lists as of 24 December 2026"
  usage_rules: "KMTNet asks for Kim et al. 2016, JKAS 49, 37 and the acknowledgement below. No OGLE photometry is used, only catalogue positions, classes, periods, mean magnitudes and remarks."
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: all findings searched for every event, OGLE and Gaia name; none listed"
    - "OGLE remarks files: none of the six is flagged as lensed (four other passes are)"
    - "Web search for the event names; text of arXiv 2611.25024, 2512.15636, 2001.00025 and 1410.1542 searched for the star names: no link found"
    - "Gaia DR4 microlensing list: none of the six"
    - "AAVSO VSX: the two stars looked up are listed as variables only"
    - "Couldn't check: SIMBAD"
  result: "Every event and every star is catalogued. No published link between them was found for these six."
reported_to: "Star Hunter report 194 (https://starhunter.fun/result/194); no astronomical authority yet"
---

## Plain-language summary
When gravity magnifies a far star, a star that beats should beat harder by the same factor. We found six known pulsing or eclipsing stars that did exactly that during a flare, so we know which star was magnified and what kind it is.

## Introduction
In crowded fields it is often unclear which star a lens magnified. A variable source removes the doubt and can break degeneracies in the lens model ([Wyrzykowski et al. 2006](https://arxiv.org/abs/astro-ph/0607134)). OGLE reports [more than a dozen](https://arxiv.org/abs/2611.25024) lensed binaries of its own.

## Methods
We matched 29,304 KMTNet events with OGLE's variable stars and fitted 166 light curves with the star's rhythm multiplied by 1 + k(A - 1), where A is the magnification. A pass needs k between 0.5 and 1.5, k = 1 within 25 in misfit of the best fit, and a gain above 100 over k = 0. The rule was set after a first look at the fits. Variable stars 0.8 to 2.2 arcsec away, where chance dominates, served as the control.

## Results
| Event | OGLE star | Kind | Period (days) | Peak | tE (days) | Highest magnification | k | Misfit gain |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| KMT-2018-BLG-2535 | OGLE-BLG-RRLYR-23912 | RR Lyrae (RRab) | 0.503622 | 2018-05-10 | 36.2 | 3.3 | 0.96 +/- 0.13 | 1,324 |
| KMT-2024-BLG-0789 | OGLE-BLG-DSCT-04646 | delta Scuti, two modes | 0.0655279 | 2024-05-11 | 16.7 | 8.7 | 0.96 +/- 0.02 | 6,900 |
| KMT-2022-BLG-0925 | OGLE-BLG-ECL-283302 | eclipsing binary | 0.720065 | 2022-06-25 | 35.7 | 3.5 | 0.96 +/- 0.01 | 31,586 |
| KMT-2024-BLG-2427 | OGLE-BLG-ECL-138559 | eclipsing binary | 1.0461 | 2024-09-09 | 25.5 | 3.1 | 0.97 +/- 0.07 | 2,373 |
| KMT-2025-BLG-1268 | OGLE-BLG-ECL-014166 | contact binary | 0.590383 | 2025-06-10 | 10.3 | 7.0 | 1.08 +/- 0.11 | 591 |
| KMT-2022-BLG-2714 | OGLE-BLG-ECL-288317 | eclipsing binary | 0.403541 | 2022-06-15 | 29.4 | 1.9 | 0.74 +/- 0.25 | 275 |

Ten of 45 close pairs pass, against 0 of 121 in the control. OGLE already flags four of the ten as lensed. A period search inside the flares alone returns the catalogue period best in all ten. The RR Lyrae star is 2.5 magnitudes farther than the median of 77 neighbours, or about 26 kpc if they lie at 8.2 kpc.

## Discussion
KMT-2022-BLG-2714 is the weakest (k = 0.74 +/- 0.25). KMT-2024-BLG-2427 passes without Earth's motion in the fit; allowing it for this 25-day event drives k to 1.7. For KMT-2025-BLG-1268 only 36 points lie high on the flare. We did not test two-body lenses or two sources, and no lens mass is measured. A spectrum of the RR Lyrae star would show whether it belongs to the far disc, the halo or the Sagittarius dwarf galaxy.

## Acknowledgements
This research has made use of publicly available data (https://kmtnet.kasi.re.kr/ulens/) from the KMTNet system operated by the Korea Astronomy and Space Science Institute (KASI) at three host sites of CTIO in Chile, SAAO in South Africa, and SSO in Australia. Data transfer from the host site to KASI was supported by the Korea Research Environment Open NETwork (KREONET). Reference: Kim et al. 2016, JKAS 49, 37. Variable stars: OGLE Collection of Variable Stars (Soszynski et al. 2014, Acta Astron. 64, 177; 2019, 69, 321; 2021, 71, 189; 2026, arXiv 2611.25024; Pietrukowicz et al. 2020, 70, 241).
