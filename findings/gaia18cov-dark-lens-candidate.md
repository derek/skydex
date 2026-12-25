---
id: gaia18cov-dark-lens-candidate
name: "Gaia DR4 2929944672635931264 (Gaia18cov)"
short_description: "A lens weighed with Gaia at about 1.2 Suns that is too heavy to be an ordinary star yet is not seen: perhaps a dead star"
claim: "A joint fit to brightness and Gaia DR4 visit-by-visit positions weighs the lens of the known microlensing event Gaia18cov at 1.23 solar masses (68%: 0.81 to 1.54). A main-sequence star of that mass at the fitted distance would outshine all the light Gaia sees at the spot in 96% of solutions. When the lens is made to glow like a main-sequence star in the fit itself, the fit is worse by 18.9 in chi-square (9.8 for two equal stars). The lens is therefore a candidate white dwarf or neutron star. Unconfirmed; a close pair of fainter stars is not excluded."
claim_type: "candidate: dark lens in a known microlensing event"
kind: dark-lens-candidates
uat:
  - "Gravitational microlensing"
  - "Astrometric microlensing effect"
  - "White dwarf stars"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: "findings/assets/gaia18cov-dark-lens-candidate/cutout.webp"
  cutout_label: "Pan-STARRS colour (N up, E left)"
  fov_arcsec: 40
  survey: auto
  blink_surveys: ["dss2"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 108.615974
  dec_deg: -20.986320
  epoch_mjd: null
identifiers:
  - "Gaia DR4 2929944672635931264"
  - "Gaia18cov"
  - "AT 2018gfm"
  - "GaiaDR4-ULENS-0815"
summary_rows:
  - label: lens weight
    value: "1.23 (0.81 to 1.54) Suns"
    dim: "median, 68% range; two solutions, near 0.79 and 1.35"
  - label: lens distance
    value: "1.3 (1.0 to 1.6) kpc"
    dim: "from the fit and Gaia's source parallax"
  - label: expected light if an ordinary star
    value: "23 times all the light seen"
    dim: "median; dust from Gaia field stars included"
  - label: fit with a glowing lens
    value: "chi-square worse by 18.9; twin stars 9.8"
    dim: "same test on the published black-hole lens: 117.9 and 92.8"
  - label: position signal
    value: "chi-square gain 53.8"
    dim: "best of 1,500 shuffles: 16.1"
  - label: colour
    value: "source rose by 1.00 (blue) and 1.00 (red) times its normal light"
    dim: "Gaia BP and RP, errors 0.08 and 0.04; a lens lifts all colours alike"
  - label: control
    value: "4511290951726598656, 5.7 Suns"
    dim: "the published black-hole lens, found again by the same steps"
  - label: not settled
    value: "single dead star or two fainter stars"
    dim: "sharp images can test this"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Brightness (1 = normal)"
    invert_y: false
    series:
      - label: "Gaia G"
        color: "#333333"
        style: points
        points: [[2014.725, 1.006], [2014.822, 1.007], [2014.928, 0.996], [2014.972, 0.993], [2015.133, 0.998], [2015.193, 0.983], [2015.285, 0.994], [2015.286, 0.987], [2015.389, 1.005], [2015.704, 0.987], [2015.765, 1.023], [2015.852, 0.995], [2015.984, 0.997], [2015.988, 1.004], [2015.995, 1.005], [2015.998, 0.996], [2016.163, 1.009], [2016.234, 1.014], [2016.316, 0.995], [2016.428, 1.003], [2016.458, 1.004], [2016.595, 1.012], [2016.612, 1.006], [2016.804, 0.989], [2016.883, 1.052], [2017.193, 1.008], [2017.274, 0.993], [2017.345, 1.006], [2017.467, 1.002], [2017.484, 1.01], [2017.621, 0.999], [2017.651, 0.994], [2017.651, 1.018], [2017.762, 1.009], [2017.843, 1.008], [2017.913, 1.012], [2018.077, 1.028], [2018.08, 1.028], [2018.092, 1.036], [2018.095, 1.017], [2018.224, 1.086], [2018.313, 1.13], [2018.375, 1.134], [2018.648, 1.661], [2018.689, 1.597], [2018.792, 2.005], [2018.884, 1.864], [2018.943, 1.528], [2019.103, 1.104], [2019.148, 1.083], [2019.255, 1.059], [2019.351, 1.03], [2019.403, 1.016], [2019.403, 1.046], [2019.611, 1.028], [2019.612, 1.016], [2019.66, 1.023], [2019.661, 1.019], [2019.768, 1.009], [2019.862, 1.002], [2019.912, 1.011]]
      - label: "ZTF g (3-day means)"
        color: "#009E73"
        style: points
        points: [[2018.233, 1.054], [2018.239, 1.077], [2018.845, 2.027], [2018.853, 2.007], [2018.873, 1.922], [2018.888, 1.972], [2018.907, 1.763], [2018.957, 1.411], [2018.968, 1.17], [2019.15, 0.989], [2019.808, 1.105], [2019.825, 1.015], [2019.839, 1.011], [2019.874, 1.177], [2020.016, 0.979], [2020.017, 1.092], [2020.041, 0.997], [2020.065, 0.966], [2020.074, 0.988], [2020.081, 1.186], [2020.114, 1.076], [2020.122, 1.013], [2020.139, 1.078], [2020.153, 0.973], [2020.83, 0.889], [2020.842, 1.126], [2020.849, 0.908], [2020.866, 1.088], [2020.877, 0.966], [2020.882, 1.035], [2020.895, 1.03], [2020.898, 1.112], [2020.92, 0.949], [2020.928, 0.938], [2020.942, 0.884], [2020.955, 1.02], [2020.969, 0.929], [2021.009, 1.051], [2021.015, 0.925], [2021.024, 0.989], [2021.04, 1.028], [2021.049, 1.01], [2021.099, 0.889], [2021.105, 0.899], [2021.111, 0.911], [2021.13, 0.872], [2021.135, 0.989], [2021.146, 0.89], [2021.155, 1.303], [2021.168, 1.07], [2021.179, 0.988], [2021.207, 0.977], [2021.212, 0.944], [2021.217, 1.07], [2021.25, 1.113]]
      - label: "ZTF r (3-day means)"
        color: "#0072B2"
        style: points
        points: [[2018.845, 2.084], [2018.853, 2.061], [2018.888, 1.843], [2018.902, 1.651], [2018.957, 1.452], [2018.968, 1.501], [2018.978, 1.373], [2018.989, 1.327], [2018.992, 1.318], [2019.027, 1.235], [2019.152, 1.086], [2019.172, 1.044], [2019.202, 0.881], [2019.205, 1.017], [2019.825, 0.999], [2019.838, 0.94], [2019.847, 1.035], [2019.882, 1.026], [2019.961, 1.032], [2020.005, 1.038], [2020.016, 0.97], [2020.041, 1.016], [2020.065, 1.007], [2020.073, 1.054], [2020.082, 0.926], [2020.114, 0.949], [2020.122, 1.011], [2020.152, 1.102], [2020.835, 1.034], [2020.849, 0.948], [2020.867, 0.953], [2020.873, 1.035], [2020.88, 1.161], [2020.909, 0.964], [2020.92, 0.878], [2020.95, 0.893], [2020.958, 1.083], [2020.968, 0.934], [2020.988, 1.021], [2021.007, 1.03], [2021.025, 1.018], [2021.033, 1.032], [2021.041, 1.034], [2021.051, 1.007], [2021.099, 1.013], [2021.116, 0.958], [2021.13, 1.053], [2021.138, 1.022], [2021.146, 1.006], [2021.157, 0.932], [2021.168, 1.071], [2021.179, 0.99], [2021.212, 0.997], [2021.217, 0.99], [2021.237, 1.023], [2021.242, 1.032]]
      - label: "Lens curve"
        color: "#C2410C"
        style: line
        points: [[2014.634, 1.0], [2014.899, 1.0], [2015.165, 1.0], [2015.43, 1.0], [2015.695, 1.0], [2015.961, 1.0], [2016.226, 1.0], [2016.491, 1.0], [2016.757, 1.001], [2017.022, 1.001], [2017.287, 1.002], [2017.553, 1.004], [2017.818, 1.008], [2018.084, 1.034], [2018.111, 1.039], [2018.132, 1.045], [2018.154, 1.051], [2018.175, 1.057], [2018.196, 1.064], [2018.218, 1.071], [2018.239, 1.079], [2018.26, 1.088], [2018.282, 1.097], [2018.303, 1.106], [2018.324, 1.116], [2018.346, 1.126], [2018.367, 1.137], [2018.388, 1.148], [2018.41, 1.16], [2018.431, 1.173], [2018.452, 1.187], [2018.474, 1.203], [2018.495, 1.22], [2018.516, 1.24], [2018.538, 1.262], [2018.559, 1.288], [2018.58, 1.319], [2018.602, 1.354], [2018.623, 1.397], [2018.645, 1.447], [2018.666, 1.506], [2018.687, 1.577], [2018.709, 1.659], [2018.73, 1.753], [2018.751, 1.854], [2018.773, 1.954], [2018.794, 2.035], [2018.815, 2.077], [2018.837, 2.062], [2018.858, 1.99], [2018.879, 1.878], [2018.901, 1.751], [2018.922, 1.626], [2018.943, 1.515], [2018.965, 1.421], [2018.986, 1.343], [2019.007, 1.28], [2019.029, 1.23], [2019.05, 1.19], [2019.071, 1.158], [2019.093, 1.132], [2019.114, 1.112], [2019.135, 1.095], [2019.157, 1.082], [2019.178, 1.071], [2019.2, 1.062], [2019.221, 1.054], [2019.242, 1.048], [2019.264, 1.043], [2019.285, 1.039], [2019.306, 1.035], [2019.328, 1.032], [2019.349, 1.03], [2019.37, 1.028], [2019.425, 1.023], [2019.612, 1.014], [2019.798, 1.008], [2019.985, 1.004], [2020.172, 1.002], [2020.358, 1.001], [2020.545, 1.001], [2020.732, 1.001], [2020.918, 1.0], [2021.105, 1.0], [2021.292, 1.0], [2021.478, 1.0]]
reproduce:
  command: "cd findings/code/gaia18cov-dark-lens-candidate && python3 one_star.py 2929944672635931264 && python3 shine.py 2929944672635931264 0.34 && python3 glow.py 2929944672635931264 0.34"
  files:
    - path: findings/code/gaia18cov-dark-lens-candidate/one_star.py
      label: "Downloads the Gaia data for one star, weighs the lens, runs the tests and prints both directions"
    - path: findings/code/gaia18cov-dark-lens-candidate/shine.py
      label: "Asks whether an ordinary star of that weight would be seen"
    - path: findings/code/gaia18cov-dark-lens-candidate/glow.py
      label: "Fits a lens that glows like an ordinary star and compares it with a dark one"
    - path: findings/code/gaia18cov-dark-lens-candidate/ordinary_star_test.csv
      label: "Result of that test for three lenses"
    - path: findings/code/gaia18cov-dark-lens-candidate/weigh.py
      label: "The joint fit to brightness and positions"
    - path: findings/code/gaia18cov-dark-lens-candidate/run.py
      label: "Sets up and runs one fit"
    - path: findings/code/gaia18cov-dark-lens-candidate/vet.py
      label: "False-alarm tests and mass ranges"
    - path: findings/code/gaia18cov-dark-lens-candidate/angles.py
      label: "Direction from brightness alone and from positions alone"
    - path: findings/code/gaia18cov-dark-lens-candidate/extra.py
      label: "Reads the ZTF and VISTA light curves"
    - path: findings/code/gaia18cov-dark-lens-candidate/2929944672635931264_ztf.json
      label: "ZTF light curves of Gaia18cov (SNAD)"
    - path: findings/code/gaia18cov-dark-lens-candidate/5864320239699873280_vista.csv
      label: "VISTA light curve of the comparison lens 5864320239699873280 (VIRAC2)"
    - path: findings/code/gaia18cov-dark-lens-candidate/would_it_shine.csv
      label: "Expected light over light seen for seven lenses"
    - path: findings/code/gaia18cov-dark-lens-candidate/false_alarm_tests.csv
      label: "69 lenses put through every test"
    - path: findings/code/gaia18cov-dark-lens-candidate/direction_check.csv
      label: "72 lenses with both directions"
    - path: findings/code/gaia18cov-dark-lens-candidate/all_lenses_weighed.csv
      label: "All 637 events fitted"
  repo: null
  data_inputs: "Gaia DR4 vari_microlensing, gaia_source, epoch photometry and epoch astrometry (ESA); ZTF light curves (SNAD); VIRAC2 light curves (ESO)"
credit:
  observed_by: "Gaia (ESA, DPAC); ZTF; VISTA (ESO, VVV and VVVX surveys)"
  measured_by: "Gaia DR4 epoch data; Derek Gathright with Claude (joint fits and tests)"
  found_by: "The event was a Gaia alert and is in Gaia's DR4 microlensing list. Derek Gathright (@derek), with Claude (Anthropic), weighed the lens in a Star Hunter darklens hunt"
data:
  survey: "Gaia, ZTF, VISTA"
  release: "Gaia DR4; ZTF via SNAD; VIRAC2"
  usage_rules: "Gaia: ESA/Gaia/DPAC, CC BY-NC 3.0 IGO. ZTF: Bellm et al. 2019, Masci et al. 2019; SNAD: Malanchev et al. 2023. KMTNet light curves (Kim et al. 2016, JKAS 49, 37) enter some of the comparison fits. This research has made use of publicly available data (https://kmtnet.kasi.re.kr/ulens/) from the KMTNet system operated by the Korea Astronomy and Space Science Institute (KASI) at three host sites of CTIO in Chile, SAAO in South Africa, and SSO in Australia. Data transfer from the host site to KASI was supported by the Korea Research Environment Open NETwork (KREONET)."
known_check:
  date: "2026-12-25"
  sources:
    - "arXiv 2612.04044 (Gaia's own list paper): the event is GaiaDR4-ULENS-0815, but it is not in the online table of 192 lens weights, nor in the table of dark-lens candidates"
    - "Gaia DR4 vari_microlensing: that paper's formula with the published parameters gives 0.75 (0.52 to 1.18) Suns"
    - "Wicker et al. 2026 (arXiv 2611.24561): weights of 0.32 to 0.83 Suns that rest on Galaxy models and not on Gaia positions"
    - "arXiv 2612.06217 (black-hole lenses in Gaia DR4): not among the 28 weighed"
    - "SIMBAD (South African mirror): AT 2018gfm, one reference, ATel 15158: a Gemini spectrum of an A or F star (or a reddened B star), noted as 'Be star?'"
    - "Skydex: every file searched for the Gaia number and the alert name, no hit"
    - "Zenodo: 19 microlensing records from December 2026 searched, no hit"
    - "ZTF alerts: ZTF19aacvtoh, 170 alerts from 2019 to 2026, every one fainter than a reference picture taken during the event, so no second brightening"
    - "Couldn't check: VizieR at Strasbourg"
  result: "The event is known. No published weight from Gaia's positions, and no statement that the lens is dark, was found."
reported_to: "Star Hunter; no astronomical authority yet"
---

## Plain-language summary
An unseen object passed in front of a far star, and its gravity made the star brighter and nudged its position, which gives the object's weight. An ordinary star that heavy should be easy to see there, but it is not, so the object may be a dead star.

## Introduction
Lone white dwarfs and neutron stars are hard to weigh. [Gaia's fourth release](https://arxiv.org/abs/2612.04044) gives both the brightness and the tiny position shift of a lensed star, which together yield the lens mass. That paper weighs 192 lenses, but not this one. [Kaczmarek et al.](https://arxiv.org/abs/2612.06217) looked for black holes.

## Methods
We fitted one lens model, with the Earth's motion, to brightness and position for 637 Gaia events. The strongest 69 faced tests for luck, neighbour's light, scan-angle errors and dependence on single visits. We then asked whether a main-sequence star of the fitted mass and distance would be seen, dimmed by the dust Gaia measures there. Last, we refitted the data with a lens that glows like such a star and pulls the measured position towards itself.

## Results
| Quantity | Gaia18cov |
| --- | --- |
| Peak | October 2018 |
| Crossing time tE | 86 days |
| Lens mass | 1.23 (0.81 to 1.54) Suns |
| Lens distance | 1.3 kpc |
| Expected G if an ordinary star | 15.1 |
| Seen G, star and lens together | 18.5 |

ZTF follows the same lens curve. A glowing lens fits worse by 18.9 in chi-square, or by 12.2 if it is two magnitudes dimmer than normal.

## Discussion
There are two solutions, near 0.79 and 1.35 Suns. Two equal ordinary stars are the best alternative, worse by 9.8. The Gemini spectrum was noted as a possible Be star, a kind that can brighten by itself, but the equal rise in blue and red, the single smooth peak and the position shift all fit a lens. For one lens with an independent mass, Gaia19bld, our method came out about a third low.

A second lens, 5864320239699873280, first looked dark too. Gaia's paper already lists it at 0.40 (0.31 to 0.53) Suns, against our 0.58 (0.46 to 0.71), and an ordinary star explains it almost as well, so it is not claimed here. Sharp images could show whether anything glows beside Gaia18cov.
