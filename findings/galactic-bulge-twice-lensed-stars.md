---
id: galactic-bulge-twice-lensed-stars
name: "Gaia DR4 4044193364007000448 (KMT-2016-BLG-0336, KMT-2024-BLG-0119)"
batch_count: 5
short_description: "Five places toward the Galactic centre that brightened like a gravitational lens twice, years apart"
claim: "Five candidate repeating microlensing sources toward the Galactic bulge, found by matching 29,304 KMTNet events (2015 to 2025) with each other. At each place two separate peaks, 281 to 2,670 days apart, follow single-lens curves in data from three telescopes. The brightest is the giant Gaia DR4 4044193364007000448 (I = 16.4), with peaks in December 2016 and on 29 March 2024. No published report linking the two events was found for any of the five."
claim_type: "candidates: new links between catalogued events"
kind: repeating-microlensing-candidates
uat:
  - "Gravitational microlensing"
  - "Galactic bulge"
  - "Time domain astronomy"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: "findings/assets/galactic-bulge-twice-lensed-stars/cutout.webp"
  cutout_label: "DECaPS colour (N up, E left)"
  fov_arcsec: 30
  survey: auto
  blink_surveys: ["dss2"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 269.545160
  dec_deg: -30.541121
  epoch_mjd: null
identifiers:
  - "Gaia DR4 4044193364007000448"
  - "OGLE-2016-BLG-1765"
  - "KMT-2016-BLG-0336"
  - "KMT-2017-BLG-1499"
  - "KMT-2024-BLG-0119"
  - "KMT-2016-BLG-2395"
  - "KMT-2018-BLG-0260"
  - "KMT-2021-BLG-2104"
  - "KMT-2022-BLG-1022"
  - "KMT-2019-BLG-1857"
  - "KMT-2025-BLG-2330"
  - "KMT-2016-BLG-1701"
  - "KMT-2021-BLG-1335"
summary_rows:
  - label: events compared
    value: "29,304"
    dim: "KMTNet, 2015 to 2025"
  - label: pairs within 0.15 arcsec
    value: "61"
    dim: "none in 24 luck trials"
  - label: published repeats found again
    value: "7"
    dim: "a check of the method"
  - label: new candidates
    value: "5"
    dim: "plus 1 weak case, listed in the table"
  - label: lead star, crossing times
    value: "27 to 74 days, then 15.8 +/- 0.5"
    dim: "the first peak fell while the Sun was in the way"
  - label: lead star in infrared (VISTA Ks)
    value: "+0.031 mag Jul 2016, +0.035 mag Mar 2017"
    dim: "lens curve predicts 0.020 and 0.036; nightly scatter 0.009"
  - label: not settled
    value: "same star or close neighbours"
    dim: "adaptive-optics images would help"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Brightness (1 = normal)"
    invert_y: false
    series:
      - label: "KMTNet I, 2016 and 2017 (3-day means)"
        color: "#0072B2"
        style: points
        points: [[2016.141, 0.993], [2016.146, 1.0], [2016.154, 1.005], [2016.162, 0.999], [2016.17, 1.001], [2016.179, 1.004], [2016.188, 0.999], [2016.196, 1.001], [2016.202, 1.002], [2016.211, 1.0], [2016.219, 1.002], [2016.228, 1.002], [2016.236, 1.001], [2016.243, 1.002], [2016.252, 1.003], [2016.26, 1.004], [2016.268, 1.003], [2016.276, 1.005], [2016.285, 1.002], [2016.291, 1.004], [2016.301, 1.003], [2016.309, 1.001], [2016.318, 1.005], [2016.325, 1.003], [2016.334, 1.0], [2016.342, 0.999], [2016.347, 0.995], [2016.36, 1.008], [2016.369, 1.003], [2016.375, 1.007], [2016.384, 1.017], [2016.39, 1.013], [2016.401, 1.009], [2016.408, 1.011], [2016.415, 1.007], [2016.422, 1.018], [2016.433, 1.004], [2016.44, 1.008], [2016.449, 1.005], [2016.458, 1.004], [2016.465, 1.005], [2016.474, 1.003], [2016.483, 1.005], [2016.492, 1.007], [2016.496, 1.007], [2016.506, 1.011], [2016.515, 1.019], [2016.523, 1.017], [2016.532, 1.019], [2016.539, 1.021], [2016.548, 1.024], [2016.555, 1.022], [2016.563, 1.026], [2016.573, 1.026], [2016.581, 1.024], [2016.589, 1.029], [2016.597, 1.029], [2016.605, 1.031], [2016.613, 1.033], [2016.622, 1.038], [2016.63, 1.039], [2016.638, 1.047], [2016.646, 1.047], [2016.654, 1.052], [2016.662, 1.05], [2016.67, 1.06], [2016.68, 1.062], [2016.686, 1.061], [2016.696, 1.066], [2016.703, 1.071], [2016.712, 1.077], [2016.721, 1.084], [2016.728, 1.091], [2016.737, 1.103], [2016.745, 1.113], [2016.753, 1.125], [2016.762, 1.141], [2016.769, 1.153], [2016.777, 1.168], [2016.786, 1.188], [2016.795, 1.209], [2016.801, 1.222], [2017.112, 1.103], [2017.127, 1.111], [2017.143, 1.086], [2017.147, 1.086], [2017.155, 1.081], [2017.164, 1.068], [2017.172, 1.064], [2017.181, 1.061], [2017.189, 1.053], [2017.196, 1.052], [2017.206, 1.046], [2017.213, 1.047], [2017.222, 1.039], [2017.231, 1.04], [2017.239, 1.035], [2017.247, 1.036], [2017.254, 1.033], [2017.262, 1.03], [2017.27, 1.028], [2017.279, 1.027], [2017.287, 1.021], [2017.296, 1.02], [2017.304, 1.018], [2017.312, 1.018], [2017.32, 1.016], [2017.328, 1.013], [2017.336, 1.012], [2017.344, 1.013], [2017.352, 1.009], [2017.358, 1.006], [2017.37, 1.008], [2017.376, 1.009], [2017.386, 1.012], [2017.393, 1.013], [2017.402, 1.015], [2017.41, 1.012], [2017.418, 1.013], [2017.427, 1.01], [2017.435, 1.007], [2017.444, 1.007], [2017.45, 1.004], [2017.459, 1.01], [2017.467, 1.007], [2017.475, 1.008], [2017.484, 1.012], [2017.494, 1.006], [2017.5, 1.006], [2017.508, 1.012], [2017.517, 1.008], [2017.526, 1.004], [2017.533, 1.006], [2017.543, 1.002], [2017.55, 1.001], [2017.558, 1.001], [2017.566, 1.0], [2017.574, 1.001], [2017.583, 1.002], [2017.591, 1.001], [2017.599, 1.004], [2017.607, 1.002], [2017.616, 1.0], [2017.624, 1.002], [2017.632, 1.003], [2017.64, 1.002], [2017.648, 1.001], [2017.657, 1.003], [2017.666, 1.001], [2017.672, 1.001], [2017.681, 0.999], [2017.688, 1.003], [2017.697, 0.997], [2017.706, 1.0], [2017.714, 1.001], [2017.723, 1.006], [2017.73, 1.003], [2017.737, 1.003], [2017.747, 1.0], [2017.755, 1.007], [2017.764, 1.0], [2017.772, 1.001], [2017.778, 1.002], [2017.788, 1.0], [2017.796, 0.998], [2017.801, 0.995]]
      - label: "Gaia G"
        color: "#8E44AD"
        style: points
        points: [[2014.692, 1.0], [2014.785, 1.0], [2015.155, 1.0], [2015.228, 0.997], [2015.295, 1.007], [2015.671, 1.001], [2015.752, 1.01], [2015.812, 1.003], [2016.183, 1.003], [2016.269, 1.01], [2016.7, 1.078], [2016.793, 1.18], [2016.836, 1.317], [2017.092, 1.149], [2017.097, 1.145], [2017.1, 1.135], [2017.211, 1.028], [2017.315, 1.02], [2017.341, 1.022], [2017.597, 1.002], [2017.598, 1.001], [2017.623, 1.008], [2017.729, 0.999], [2017.841, 1.001], [2017.849, 0.992], [2017.851, 1.002], [2018.106, 1.002], [2018.239, 0.988], [2018.617, 0.993], [2018.67, 1.002], [2018.758, 0.961], [2019.129, 1.005], [2019.188, 0.996], [2019.638, 1.005], [2019.701, 0.999], [2019.78, 0.988]]
      - label: "KMTNet I, 2024 (1.5-day means)"
        color: "#009E73"
        style: points
        points: [[2024.14, 1.031], [2024.143, 1.045], [2024.147, 1.054], [2024.152, 1.05], [2024.156, 1.055], [2024.16, 1.067], [2024.163, 1.082], [2024.168, 1.076], [2024.171, 1.106], [2024.176, 1.112], [2024.18, 1.126], [2024.185, 1.153], [2024.188, 1.16], [2024.192, 1.195], [2024.196, 1.226], [2024.2, 1.25], [2024.205, 1.295], [2024.209, 1.356], [2024.213, 1.402], [2024.217, 1.456], [2024.221, 1.538], [2024.225, 1.601], [2024.229, 1.673], [2024.233, 1.729], [2024.238, 1.775], [2024.242, 1.782], [2024.246, 1.761], [2024.251, 1.69], [2024.254, 1.661], [2024.258, 1.578], [2024.262, 1.527], [2024.266, 1.458], [2024.27, 1.391], [2024.275, 1.342], [2024.278, 1.302], [2024.283, 1.249], [2024.286, 1.228], [2024.291, 1.187], [2024.295, 1.157], [2024.299, 1.144], [2024.303, 1.122], [2024.307, 1.112], [2024.311, 1.09], [2024.316, 1.079], [2024.32, 1.068], [2024.323, 1.08], [2024.328, 1.054], [2024.333, 1.047], [2024.336, 1.036], [2024.34, 1.037], [2024.344, 1.025], [2024.348, 1.022], [2024.353, 1.01], [2024.356, 1.013], [2024.362, 1.0], [2024.365, 1.004], [2024.369, 0.998], [2024.373, 1.007], [2024.377, 1.001], [2024.381, 1.004], [2024.385, 1.004], [2024.389, 1.001], [2024.393, 1.001], [2024.402, 1.005], [2024.406, 1.008], [2024.41, 1.005], [2024.414, 1.011], [2024.419, 1.009], [2024.422, 1.006], [2024.428, 0.986], [2024.431, 1.015], [2024.434, 1.008], [2024.439, 1.012], [2024.442, 1.01], [2024.448, 1.015], [2024.451, 1.011], [2024.455, 1.007], [2024.459, 1.005], [2024.463, 1.005], [2024.468, 1.003], [2024.471, 1.023], [2024.477, 1.001], [2024.48, 1.006], [2024.484, 0.998], [2024.488, 0.997], [2024.492, 0.999], [2024.497, 0.996], [2024.5, 0.994], [2024.504, 0.999], [2024.508, 1.004], [2024.513, 0.999], [2024.517, 1.005], [2024.521, 0.999], [2024.525, 0.997], [2024.529, 1.005], [2024.533, 1.005], [2024.538, 1.002], [2024.541, 1.001], [2024.545, 0.995], [2024.555, 0.999], [2024.558, 1.005], [2024.562, 1.005], [2024.566, 1.006], [2024.57, 1.009], [2024.574, 1.002], [2024.578, 1.0], [2024.583, 0.995], [2024.586, 0.997], [2024.59, 0.99], [2024.597, 1.001], [2024.599, 0.994], [2024.602, 0.999], [2024.607, 0.998], [2024.611, 0.997], [2024.615, 0.993], [2024.62, 0.998], [2024.622, 0.989], [2024.627, 0.994], [2024.632, 0.992], [2024.635, 0.987], [2024.64, 0.999], [2024.644, 1.002], [2024.648, 0.997], [2024.652, 1.003], [2024.656, 1.003], [2024.661, 1.006], [2024.665, 0.999], [2024.669, 1.005], [2024.673, 1.007], [2024.677, 1.001], [2024.681, 1.011], [2024.685, 1.009], [2024.689, 1.004], [2024.693, 1.011], [2024.696, 1.005], [2024.703, 1.007], [2024.706, 1.011], [2024.71, 1.003], [2024.714, 0.998], [2024.718, 0.987], [2024.722, 1.004], [2024.726, 1.0], [2024.729, 1.005], [2024.734, 1.004], [2024.738, 0.998], [2024.742, 1.004], [2024.747, 1.0], [2024.751, 0.957], [2024.755, 0.998], [2024.759, 1.001], [2024.763, 1.003], [2024.768, 1.015], [2024.77, 1.013], [2024.776, 1.012], [2024.779, 1.014], [2024.783, 1.008], [2024.789, 1.014], [2024.792, 1.007], [2024.796, 1.005], [2024.8, 1.01], [2024.804, 1.013]]
      - label: "Lens curve, first event"
        color: "#C2410C"
        style: line
        points: [[2014.663, 1.0], [2014.827, 1.0], [2014.991, 1.0], [2015.155, 1.0], [2015.32, 1.0], [2015.484, 1.0], [2015.648, 1.0], [2015.812, 1.0], [2015.977, 1.001], [2016.141, 1.001], [2016.305, 1.004], [2016.47, 1.01], [2016.579, 1.024], [2016.601, 1.029], [2016.623, 1.035], [2016.645, 1.043], [2016.667, 1.053], [2016.689, 1.065], [2016.71, 1.081], [2016.732, 1.102], [2016.754, 1.129], [2016.776, 1.163], [2016.798, 1.207], [2016.82, 1.261], [2016.842, 1.327], [2016.864, 1.4], [2016.886, 1.472], [2016.908, 1.529], [2016.93, 1.552], [2016.951, 1.533], [2016.973, 1.479], [2016.995, 1.407], [2017.017, 1.334], [2017.039, 1.267], [2017.061, 1.212], [2017.083, 1.167], [2017.105, 1.132], [2017.127, 1.105], [2017.149, 1.083], [2017.17, 1.067], [2017.192, 1.054], [2017.214, 1.044], [2017.236, 1.036], [2017.258, 1.029], [2017.28, 1.024], [2017.291, 1.022], [2017.51, 1.005], [2017.729, 1.001], [2017.948, 1.001], [2018.167, 1.0], [2018.386, 1.0], [2018.605, 1.0], [2018.824, 1.0], [2019.043, 1.0], [2019.262, 1.0], [2019.481, 1.0], [2019.7, 1.0]]
      - label: "Lens curve, second event"
        color: "#C2410C"
        style: line
        points: [[2023.971, 1.001], [2023.999, 1.002], [2024.026, 1.003], [2024.053, 1.004], [2024.081, 1.008], [2024.108, 1.015], [2024.136, 1.03], [2024.163, 1.068], [2024.168, 1.082], [2024.174, 1.098], [2024.179, 1.119], [2024.185, 1.144], [2024.19, 1.176], [2024.196, 1.215], [2024.201, 1.264], [2024.207, 1.324], [2024.212, 1.396], [2024.218, 1.48], [2024.223, 1.572], [2024.229, 1.663], [2024.234, 1.737], [2024.24, 1.775], [2024.245, 1.765], [2024.251, 1.709], [2024.256, 1.626], [2024.261, 1.532], [2024.267, 1.443], [2024.272, 1.364], [2024.278, 1.297], [2024.283, 1.242], [2024.289, 1.198], [2024.294, 1.162], [2024.3, 1.133], [2024.305, 1.11], [2024.311, 1.091], [2024.316, 1.076], [2024.322, 1.063], [2024.327, 1.053], [2024.368, 1.017], [2024.409, 1.007], [2024.45, 1.003], [2024.491, 1.002], [2024.533, 1.001], [2024.574, 1.001], [2024.615, 1.0], [2024.656, 1.0], [2024.697, 1.0], [2024.738, 1.0], [2024.779, 1.0]]
reproduce:
  command: "cd findings/code/galactic-bulge-twice-lensed-stars && python3 repeat_search.py && python3 fit_pairs.py && python3 vista_check.py"
  files:
    - path: findings/code/galactic-bulge-twice-lensed-stars/repeat_search.py
      label: "Downloads the public KMTNet event lists, finds the repeats and runs the luck control"
    - path: findings/code/galactic-bulge-twice-lensed-stars/fit_pairs.py
      label: "Downloads the KMTNet light curves, fits each peak, and fits the lead's first peak with Gaia"
    - path: findings/code/galactic-bulge-twice-lensed-stars/vista_check.py
      label: "Compares VISTA infrared data of the lead star with the lens curve"
    - path: findings/code/galactic-bulge-twice-lensed-stars/lensfit.py
      label: "The lens, bell-curve and lopsided-curve fits used by fit_pairs.py"
    - path: findings/code/galactic-bulge-twice-lensed-stars/twice_lensed_pairs.csv
      label: "The six pairs, graded, with dates, crossing times and Gaia numbers"
    - path: findings/code/galactic-bulge-twice-lensed-stars/all_peak_fits.csv
      label: "Fits to 150 peaks at the 82 places"
    - path: findings/code/galactic-bulge-twice-lensed-stars/repeat_pairs.csv
      label: "All 89 event pairs within 2 arcsec"
  repo: null
  data_inputs: "KMTNet event lists and pySIS light curves; Gaia DR4 source table and epoch photometry (ESA); VIRAC2 light curves (ESO)"
credit:
  observed_by: "KMTNet (KASI); Gaia (ESA, DPAC); VISTA (ESO, VVV and VVVX surveys)"
  measured_by: "KMTNet pySIS photometry; Derek Gathright with Claude (matching and fits)"
  found_by: "Each single event was found by KMTNet; OGLE also listed two of the first events. Derek Gathright (@derek), with Claude (Anthropic), linked the pairs in a Star Hunter darklens hunt"
data:
  survey: "KMTNet, Gaia, VISTA"
  release: "KMTNet public releases of 2015 to 2025; Gaia DR4; VIRAC2"
  usage_rules: "Only KMTNet years marked public (2015 to 2025) are used; its policy asks for Kim et al. 2016, JKAS 49, 37 and the acknowledgement below. No OGLE photometry is used, because the OGLE EWS page asks to be contacted before publication."
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: every finding searched for the event names and the Gaia number; only the lead's first event appears, in a sample table"
    - "Oliveira et al. 2025 (arXiv 2504.21085), 107 double-bump events: several of our repeats match, none of these five"
    - "Yang et al. 2026 (arXiv 2610.13942): counts 31 OGLE and KMTNet pairs within 2 arcsec but names only three, so some of these five may be among the rest"
    - "KMTNet event pages: none links its event to the other peak"
    - "Web searches for the event names: no paper on the pairs"
    - "VSX: lead star not listed. Gaia DR3 flags it as variable"
    - "Couldn't check: SIMBAD, MOA"
  result: "All single events are catalogued. No published link between the two peaks was found for any of the five."
reported_to: "Star Hunter; no astronomical authority yet"
---

## Plain-language summary
When something passes in front of a far star, its gravity makes that star look brighter for a few weeks. It should happen once. At these five places it happened twice, so there may be two lenses travelling together, a pair of background stars, or two unrelated lenses.

## Introduction
Repeating events can reveal wide pairs that are otherwise unseen. [Oliveira et al.](https://arxiv.org/abs/2504.21085) listed 107 double events in OGLE data, and [Yang et al.](https://arxiv.org/abs/2610.13942) studied three that repeat across surveys.

## Methods
We matched KMTNet events within 2 arcsec that peaked over 200 days apart. Shifting one copy of the list by 12 to 25 arcsec gave the luck level. We fitted each peak at the 82 places with a single-lens curve, a bell curve and a lopsided curve. The first peak of the lead fell while the Sun hid it, so its width depends on blended light: 49.5 days if all the light Gaia sees is the lensed star, 27 to 74 days otherwise.

## Results
| First event | Second event | I | Days apart | tE (days) | Grade |
| --- | --- | --- | --- | --- | --- |
| KMT-2016-BLG-0336 | KMT-2024-BLG-0119 | 16.4 | 2,670 | 27 to 74, 15.8 | strong |
| KMT-2016-BLG-2395 | KMT-2018-BLG-0260 | about 20 | 785 | 19.2, 18.2 | strong |
| KMT-2021-BLG-2104 | KMT-2022-BLG-1022 | 19.2 | 281 | 16.6, 6.8 | good |
| KMT-2019-BLG-1857 | KMT-2025-BLG-2330 | 18.6 | 2,229 | 49, 66 | medium |
| KMT-2016-BLG-1701 | KMT-2021-BLG-1335 | 18.7 | 1,934 | 19.1, 26.8 | medium |

The V to I ratio of the extra light stayed the same on the way up and down in all five, as lensing requires.

VISTA infrared data, not used in the fits, cover the lead star on 75 nights from 2010 to March 2017. The only two nights near the 2016 event are 0.031 and 0.035 mag brighter than normal, against 0.020 and 0.036 predicted and a nightly scatter of 0.009.

## Discussion
KMTNet assigns events to the nearest catalogue star, so equal positions do not prove one star. The lead is the only bright Gaia star within 1.6 arcsec. In the last pair the lensed light differs by a factor of about 2.1, so two neighbours are possible. The 2025 peak was seen only on its way up. Some repeats could be two unrelated lenses. High-resolution images would test for neighbours.

## Acknowledgements
This research has made use of publicly available data (https://kmtnet.kasi.re.kr/ulens/) from the KMTNet system operated by the Korea Astronomy and Space Science Institute (KASI) at three host sites of CTIO in Chile, SAAO in South Africa, and SSO in Australia. Data transfer from the host site to KASI was supported by the Korea Research Environment Open NETwork (KREONET). OGLE event names follow the [OGLE EWS](https://ogle.astrouw.edu.pl/ogle4/ews/ews.html) (Udalski et al. 2015, Acta Astron. 65, 1).
