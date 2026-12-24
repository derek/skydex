---
id: gaia-dr4-two-dark-lens-candidates
name: "Gaia DR4 2929944672635931264 (Gaia18cov)"
batch_count: 2
short_description: "Two lenses weighed with Gaia that are too heavy to be ordinary stars yet are not seen: likely dead stars"
claim: "Joint fits to brightness and Gaia DR4 visit-by-visit positions weigh the lenses of two known microlensing events at 1.23 (68%: 0.81 to 1.54) and 0.58 (0.46 to 0.71) solar masses. A main-sequence star of that mass at the fitted distance would outshine all the light Gaia sees at the spot in 96% and 88% of solutions, and fits in the light that was not magnified in 0.2% and 0.4%. The lenses are therefore candidate white dwarfs (or, for the first, a neutron star). Unconfirmed; close pairs of fainter stars are not excluded."
claim_type: "candidates: dark lenses in known microlensing events"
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
  cutout: "findings/assets/gaia-dr4-two-dark-lens-candidates/cutout.webp"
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
  - "Gaia DR4 5864320239699873280"
summary_rows:
  - label: lens weights
    value: "1.23 (0.81 to 1.54) and 0.58 (0.46 to 0.71) Suns"
    dim: "medians, 68% ranges; Gaia18cov first"
  - label: lens distances
    value: "1.3 (1.0 to 1.6) and 0.54 (0.39 to 0.72) kpc"
    dim: "from the fits and Gaia's source parallaxes"
  - label: expected light if ordinary stars
    value: "23 and 3.2 times all the light seen"
    dim: "medians; dust from Gaia field stars included"
  - label: position signal
    value: "chi-square gain 53.8 and 55.4"
    dim: "best of 1,500 shuffles each: 16.1 and 21.6"
  - label: direction of motion, brightness against position
    value: "differ by 6 and 8 degrees"
    dim: "25 of 29 comparable lenses agree within 30 degrees; 7.3 expected by luck"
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
  command: "cd findings/code/gaia-dr4-two-dark-lens-candidates && python3 one_star.py 2929944672635931264 && python3 shine.py 2929944672635931264 0.34 && python3 one_star.py 5864320239699873280 && python3 shine.py 5864320239699873280 0.44"
  files:
    - path: findings/code/gaia-dr4-two-dark-lens-candidates/one_star.py
      label: "Downloads the Gaia data for one star, weighs the lens, runs the tests and prints both directions"
    - path: findings/code/gaia-dr4-two-dark-lens-candidates/shine.py
      label: "Asks whether an ordinary star of that weight would be seen"
    - path: findings/code/gaia-dr4-two-dark-lens-candidates/weigh.py
      label: "The joint fit to brightness and positions"
    - path: findings/code/gaia-dr4-two-dark-lens-candidates/run.py
      label: "Sets up and runs one fit"
    - path: findings/code/gaia-dr4-two-dark-lens-candidates/vet.py
      label: "False-alarm tests and mass ranges"
    - path: findings/code/gaia-dr4-two-dark-lens-candidates/angles.py
      label: "Direction from brightness alone and from positions alone"
    - path: findings/code/gaia-dr4-two-dark-lens-candidates/extra.py
      label: "Reads the ZTF and VISTA light curves"
    - path: findings/code/gaia-dr4-two-dark-lens-candidates/2929944672635931264_ztf.json
      label: "ZTF light curves of Gaia18cov (SNAD)"
    - path: findings/code/gaia-dr4-two-dark-lens-candidates/5864320239699873280_vista.csv
      label: "VISTA light curve of the second star (VIRAC2)"
    - path: findings/code/gaia-dr4-two-dark-lens-candidates/would_it_shine.csv
      label: "Expected light over light seen for seven lenses"
    - path: findings/code/gaia-dr4-two-dark-lens-candidates/false_alarm_tests.csv
      label: "69 lenses put through every test"
    - path: findings/code/gaia-dr4-two-dark-lens-candidates/direction_check.csv
      label: "72 lenses with both directions"
    - path: findings/code/gaia-dr4-two-dark-lens-candidates/all_lenses_weighed.csv
      label: "All 637 events fitted"
  repo: null
  data_inputs: "Gaia DR4 vari_microlensing, gaia_source, epoch photometry and epoch astrometry (ESA); ZTF light curves (SNAD); VIRAC2 light curves (ESO)"
credit:
  observed_by: "Gaia (ESA, DPAC); ZTF; VISTA (ESO, VVV and VVVX surveys)"
  measured_by: "Gaia DR4 epoch data; Derek Gathright with Claude (joint fits and tests)"
  found_by: "Both events are in Gaia's DR4 microlensing list, and the first was a Gaia alert. Derek Gathright (@derek), with Claude (Anthropic), weighed the lenses in a Star Hunter darklens hunt"
data:
  survey: "Gaia, ZTF, VISTA"
  release: "Gaia DR4; ZTF via SNAD; VIRAC2"
  usage_rules: "Gaia: ESA/Gaia/DPAC, CC BY-NC 3.0 IGO. ZTF: Bellm et al. 2019, Masci et al. 2019; SNAD: Malanchev et al. 2023. KMTNet light curves (Kim et al. 2016, JKAS 49, 37) enter some of the comparison fits. This research has made use of publicly available data (https://kmtnet.kasi.re.kr/ulens/) from the KMTNet system operated by the Korea Astronomy and Space Science Institute (KASI) at three host sites of CTIO in Chile, SAAO in South Africa, and SSO in Australia. Data transfer from the host site to KASI was supported by the Korea Research Environment Open NETwork (KREONET)."
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: every file searched for both Gaia numbers and for Gaia18cov, no hit"
    - "Wicker et al. 2026 (arXiv 2611.24561): lists Gaia18cov, with weights of 0.32 to 0.83 Suns that rest on Galaxy models and not on Gaia positions"
    - "arXiv 2612.06217 (black-hole lenses in Gaia DR4): neither star is among the 28 weighed"
    - "arXiv 2612.04044 (Gaia's own list paper): neither star is named in the text. Its online table of weights could not be opened and may hold rough values for both"
    - "Zenodo: 19 microlensing records from December 2026 searched for both numbers, no hit"
    - "Web searches for both numbers and the alert name: nothing on a dark lens"
    - "ZTF alerts: Gaia18cov is ZTF19aacvtoh, 170 alerts from 2019 to 2026, every one fainter than a reference picture taken during the event, so no second brightening"
    - "Couldn't check: SIMBAD, VizieR at Strasbourg"
  result: "Both events are known. No published statement that either lens is dark was found."
reported_to: "Star Hunter; no astronomical authority yet"
---

## Plain-language summary
An unseen object passed in front of each of two far stars, and its gravity made the star brighter and nudged its position, which gives the object's weight. An ordinary star that heavy should be easy to see there, but it is not, so each object may be a dead star.

## Introduction
Lone white dwarfs and neutron stars are hard to weigh. [Gaia's fourth release](https://arxiv.org/abs/2612.04044) gives both the brightness and the tiny position shift of a lensed star, which together yield the lens mass. [Kaczmarek et al.](https://arxiv.org/abs/2612.06217) used this to look for black holes.

## Methods
We fitted one lens model, with the Earth's motion, to brightness and position for 637 Gaia events. The strongest 69 faced tests for luck, neighbour's light, scan-angle errors and dependence on single visits. We then put a main-sequence star of the fitted mass at the fitted distance, dimmed by the dust Gaia measures for field stars there, and compared its light with what Gaia sees.

## Results
| Star | Peak | tE (days) | Mass (Suns) | Distance (kpc) | Expected G | Seen G |
| --- | --- | --- | --- | --- | --- | --- |
| Gaia18cov | Oct 2018 | 86 | 1.23 (0.81 to 1.54) | 1.3 | 15.1 | 18.5 |
| 5864320239699873280 | Sep 2016 | 71 | 0.58 (0.46 to 0.71) | 0.54 | 17.1 | 18.4 |

Seen G is the light of the lensed star and the lens together. ZTF and VISTA data follow the same lens curves. The published black-hole lens passes the same steps at 5.7 Suns, while four other lenses of 0.5 to 1.1 Suns could be ordinary stars.

## Discussion
Gaia18cov has two solutions, near 0.79 and 1.35 Suns. Two equal ordinary stars could hide in the unmagnified light in 7% and 13% of solutions, or in 44% and 85% if the lens gave nearly all the light, which the brightness fits disfavour. Metal-poor stars are fainter and would weaken the case. The direction check is partly built in, because Gaia used the brightness direction when it measured the lens size we first selected on. For one lens with an independent mass, Gaia19bld, our method came out about a third low. Sharp images in the coming years could show whether anything glows beside each star.
