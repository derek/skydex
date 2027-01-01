---
id: hd-18955-eclipse-timing-brown-dwarf
name: HD 18955
short_description: "A bright pair of stars eclipses off schedule, and Gaia sees it sway: a likely brown dwarf circles both"
claim: "HD 18955 (IR Eri, V = 8.45, 51 pc) is a known 43.3 d double-lined pair, eccentricity 0.76. TESS caught five eclipses, 12.4% and 5.8% deep and 4.0 h long. The two of October 2020 come 24 min off a steady clock through those of 2018 and 2026, and the gap between the two kinds of eclipse changed by 11 min. Gaia DR4 visits show the pair swaying by 0.5 mas. One unseen body fits both: about 26 Jupiter masses (24 to 26 across versions of the fit), 980 d, eccentricity 0.35, 2.4 au, within about 5 degrees of the pair's own plane. Fitted without the 2020 eclipses, the model places them 1.4 and 0.1 min from the measured times. Unconfirmed: five eclipses, and no light from the body."
claim_type: candidate
kind: circumbinary-brown-dwarf-candidate
uat:
- Eclipsing binary stars
- Trinary stars
- Brown dwarfs
- Astrometric binary stars
- Spectroscopic binary stars
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutout: findings/assets/hd-18955-eclipse-timing-brown-dwarf/cutout.webp
  cutout_label: "DSS2 colour (N up, E left); HD 18955 is the bright star in the centre"
  fov_arcsec: 180
  survey: dss2
  figure: findings/assets/hd-18955-eclipse-timing-brown-dwarf/figure.webp
  figure_caption: "Top: the three times star A was hidden, against a steady clock. Middle: eclipse times and the three-body model. Bottom: Gaia DR4 visits after the pair's own orbit is taken off, with the same model."
coords:
  ra_deg: 45.63618
  dec_deg: -15.27262
  epoch_mjd: 51544.5
identifiers:
- HD 18955
- HIP 14157
- IR Eri
- TIC 98827212
- Gaia DR4 5154084145316239744
- Gaia DR3 5154084145316239744
summary_rows:
- label: Eclipses
  value: "12.4% (star A hidden) and 5.8% (star B hidden), 4.0 h each"
  dim: "TESS sectors 4, 31 and 109; the shallower comes 3.0 d after the deeper"
- label: Off the clock
  value: "24.0 min late in sector 31"
  dim: "against a steady clock through sectors 4 and 109; timing errors 0.03 to 0.17 min"
- label: Unseen body
  value: "25.6 ± 0.4 Jupiter masses, 980 ± 2 d, eccentricity 0.35 ± 0.015"
  dim: "one version of the fit; other versions give 24 to 26 and 977 to 980 d"
- label: Gaia sway
  value: "left over: 0.28 mas without the body, 0.05 mas with it"
  dim: "64 visits; chi-squared 1454 falls to 44; shuffled visits gain 386 at most"
- label: Blind forecast of sector 31
  value: "1.4 min early and 0.1 min late"
  dim: "model fitted without those two eclipses; its own spread is 2.5 and 1.2 min"
- label: The two stars
  value: "1.00 and 0.89 Suns; radii 0.92 and 0.78"
  dim: "1.04 and 0.93 Suns if Gaia's catalogue distance is imposed"
- label: Next eclipses (UTC, barycentric)
  value: "2027-01-04 00:48, 02-13 08:52, 02-16 08:31, 03-28 16:46"
  dim: "good to between 1 and 8 min"
reproduce:
  command: python3 findings/code/hd-18955-eclipse-timing-brown-dwarf/analysis.py
  files:
  - path: findings/code/hd-18955-eclipse-timing-brown-dwarf/clock_chart.csv
    label: The numbers in the chart
  - path: findings/code/hd-18955-eclipse-timing-brown-dwarf/analysis.py
    label: "Recomputes every number (needs rebound and reboundx)"
  - path: findings/code/hd-18955-eclipse-timing-brown-dwarf/trio.py
    label: "Three-body model and fit"
  - path: findings/code/hd-18955-eclipse-timing-brown-dwarf/pairmodel.py
    label: "Star discs with limb darkening"
  - path: findings/code/hd-18955-eclipse-timing-brown-dwarf/clock.py
    label: "Every eclipse time of the model"
  - path: findings/code/hd-18955-eclipse-timing-brown-dwarf/figure.py
    label: "Draws the figure"
  - path: findings/code/hd-18955-eclipse-timing-brown-dwarf/fits.json
    label: "Best fit, and the fit without sector 31"
  - path: findings/code/hd-18955-eclipse-timing-brown-dwarf/results.json
    label: "Output of analysis.py"
  - path: findings/code/hd-18955-eclipse-timing-brown-dwarf/tess_eclipses.csv
    label: "TESS light around the five eclipses"
  - path: findings/code/hd-18955-eclipse-timing-brown-dwarf/gaia_visits.csv
    label: "Gaia DR4 positions, one row per visit"
  - path: findings/code/hd-18955-eclipse-timing-brown-dwarf/next_eclipses.csv
    label: "Coming eclipses, BJD and UTC"
  - path: findings/code/hd-18955-eclipse-timing-brown-dwarf/README.md
    label: "Where each file comes from"
  repo: null
  data_inputs: "TESS light and full-frame pixels of TIC 98827212, sectors 4, 31, 108 and 109 (MAST); Gaia DR4 epoch astrometry; speeds from Fekel et al. 2004 and HERMES; PIONIER positions from Halbwachs et al. 2016"
credit:
  observed_by: "NASA TESS; ESA Gaia; the published speeds and interferometry"
  measured_by: "Derek Gathright (@derek), with Claude (Anthropic)"
  found_by: "Orbit of the pair: Fekel et al. 2004, Halbwachs et al. 2016. Eclipses and third body: Derek Gathright (@derek), with Claude (Anthropic)"
data:
  survey: "TESS, Gaia"
  release: "TESS sectors 4, 31, 109; Gaia DR4"
  usage_rules: "Public archive data"
known_check:
  date: "2027-01-01"
  sources:
  - "Gaia DR4 tables for exoplanet candidates, multiple orbits, accelerations, resolved pairs and eclipsing binaries: only the 43.3 d orbit of the pair"
  - "AAVSO VSX, TESS-EB, TOI, CTOI, Prsa et al. 2022, Kostov et al. 2022 and 2025"
  - "SIMBAD and the titles of its papers; OpenAlex by HD, HIP, TIC and Gaia number"
  - "arXiv 2612.06171 (Gaia DR4 brown dwarfs), 2312.09151 (newest orbit)"
  - "Skydex, by HD, HIP, TIC and Gaia number"
  result: "The pair and its orbit are known, and Halbwachs et al. 2016 forecast that it should eclipse. We found no published eclipse, timing or third body. Earlier hints: the live TESS eclipsing-binary site has a blank, unconfirmed row for the star, and Kervella et al. 2022 list a change in its motion between Hipparcos and Gaia. Not checked: NASA ADS full text, and five Zenodo record sets that refused our requests."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/hd-18955-eclipse-timing-brown-dwarf/clock_chart.csv", "x": "hours", "y": ["light_2018", "light_2020", "light_2026"], "line": ["model_2018", "model_2020"]}
    mode: "scatter"
    x_label: "Hours from the time a steady clock gives"
    y_label: "Light, Oct 2018"
    series:
      - label: "Light, Oct 2018"
        style: points
        points:
          [[-4.589, 1.00022], [-4.489, 1.0002], [-4.389, 1.00014], [-4.289, 1.00036], [-4.189, 1.00035], [-4.089, 0.99981], [-3.989, 0.99981], [-3.872, 1.00037],
           [-3.806, 0.9999], [-3.672, 1.0004], [-3.589, 0.99971], [-3.472, 1.00021], [-3.389, 0.99963], [-3.289, 0.99851], [-3.172, 1.00049], [-3.106, 1.00035],
           [-2.972, 1.00005], [-2.889, 1.00041], [-2.789, 1.00008], [-2.689, 1.00014], [-2.589, 1.00036], [-2.489, 1.00042], [-2.389, 1.00051], [-2.289, 1.00013],
           [-2.189, 1.00044], [-2.089, 1], [-1.989, 0.99921], [-1.906, 0.99683], [-1.756, 0.98976], [-1.689, 0.98501], [-1.589, 0.9782], [-1.489, 0.97022],
           [-1.406, 0.96258], [-1.289, 0.95264], [-1.189, 0.94382], [-1.072, 0.93322], [-0.972, 0.92426], [-0.889, 0.91735], [-0.789, 0.90912], [-0.706, 0.90255],
           [-0.572, 0.89421], [-0.489, 0.88934], [-0.389, 0.88443], [-0.289, 0.87961], [-0.172, 0.87679], [-0.089, 0.87634], [0.011, 0.87544], [0.111, 0.87658],
           [0.211, 0.87844], [0.328, 0.88159], [0.411, 0.88571], [0.511, 0.89071], [0.611, 0.89663], [0.694, 0.90171], [0.811, 0.91188], [0.911, 0.91934],
           [1.011, 0.92785], [1.111, 0.93681], [1.211, 0.94523], [1.311, 0.95408], [1.428, 0.96414], [1.494, 0.97002], [1.611, 0.97924], [1.711, 0.98681],
           [1.811, 0.99283], [1.911, 0.99719], [2.011, 0.99964], [2.111, 1.00028], [2.211, 1.00009], [2.311, 1.00017], [2.411, 1.0003], [2.511, 1.00036],
           [2.611, 1.00008], [2.711, 1.00014], [2.811, 1.00011], [2.911, 0.99993], [3.011, 1.00007], [3.111, 0.99989], [3.211, 1.00039], [3.311, 1.0001],
           [3.411, 0.99988], [3.511, 1.00035], [3.611, 1.00032], [3.711, 0.9999], [3.811, 0.99898], [3.911, 0.99967], [4.011, 1.00001], [4.111, 0.9999],
           [4.211, 0.99986], [4.311, 0.99996], [4.411, 1.00065], [4.511, 1.00004]]
      - label: "Light, Oct 2020"
        style: points
        points:
          [[-4.476, 1.00016], [-4.309, 0.99963], [-4.142, 0.99973], [-3.976, 1.00034], [-3.809, 0.99981], [-3.642, 1.00001], [-3.476, 0.99987], [-3.309, 0.99987],
           [-3.142, 1.00015], [-2.976, 1.00006], [-2.809, 1.00029], [-2.642, 1.00001], [-2.476, 1.00009], [-2.309, 0.99992], [-2.142, 1.00009], [-1.976, 1.00003],
           [-1.809, 1.00006], [-1.642, 0.99951], [-1.476, 0.9958], [-1.309, 0.98666], [-1.142, 0.97441], [-0.976, 0.96099], [-0.809, 0.9467], [-0.642, 0.9318],
           [-0.476, 0.91767], [-0.309, 0.90512], [-0.142, 0.89397], [0.024, 0.88569], [0.191, 0.87954], [0.358, 0.87734], [0.524, 0.878], [0.691, 0.88134],
           [0.858, 0.88904], [1.024, 0.89872], [1.191, 0.91077], [1.358, 0.92438], [1.524, 0.93854], [1.691, 0.95385], [1.858, 0.96821], [2.024, 0.98117],
           [2.191, 0.99149], [2.358, 0.99843], [2.524, 0.9997], [2.691, 0.99975], [2.858, 0.99978], [3.024, 0.99984], [3.191, 0.99976], [3.358, 1.00026],
           [3.524, 1.00012], [3.691, 0.99994], [3.858, 1.00002], [4.024, 0.99991], [4.191, 0.99965], [4.358, 1.00005], [4.524, 1.00002]]
      - label: "Light, Oct 2026"
        style: points
        points:
          [[-4.493, 1.00025], [-4.382, 1.00019], [-4.299, 0.99981], [-4.216, 0.9999], [-4.105, 1.00016], [-3.993, 1.0002], [-3.882, 1.00033], [-3.799, 0.99981],
           [-3.716, 1.00015], [-3.605, 0.9998], [-3.493, 1.00031], [-3.382, 1.00037], [-3.299, 0.99959], [-3.216, 0.99995], [-3.104, 1.00006], [-2.993, 1.00022],
           [-2.882, 0.99991], [-2.799, 1.00019], [-2.716, 1.0003], [-2.604, 1.00031], [-2.493, 0.99979], [-2.382, 1.00019], [-2.299, 0.99977], [-2.216, 0.99991],
           [-2.104, 1.00016], [-1.993, 0.99938], [-1.882, 0.99597], [-1.799, 0.99204], [-1.716, 0.98669], [-1.604, 0.97881], [-1.493, 0.97043], [-1.382, 0.96117],
           [-1.299, 0.9545], [-1.216, 0.94676], [-1.104, 0.9367], [-0.993, 0.92703], [-0.882, 0.91731], [-0.799, 0.91094], [-0.716, 0.90461], [-0.604, 0.89773],
           [-0.493, 0.89109], [-0.382, 0.88632], [-0.299, 0.88322], [-0.215, 0.88051], [-0.104, 0.87839], [0.007, 0.87735], [0.118, 0.8786], [0.201, 0.87977],
           [0.285, 0.88223], [0.396, 0.88667], [0.507, 0.89154], [0.618, 0.8981], [0.701, 0.90386], [0.785, 0.90964], [0.896, 0.91873], [1.007, 0.92811],
           [1.118, 0.93768], [1.201, 0.94542], [1.285, 0.9526], [1.396, 0.96239], [1.507, 0.97172], [1.618, 0.98036], [1.701, 0.98619], [1.785, 0.99144],
           [1.896, 0.99669], [2.007, 0.99989], [2.118, 0.99999], [2.201, 1.00038], [2.285, 0.9997], [2.396, 0.99968], [2.507, 0.99981], [2.618, 1.00005],
           [2.701, 0.9998], [2.785, 1.00003], [2.896, 1.0003], [3.007, 0.99998], [3.118, 0.99991], [3.201, 0.99999], [3.285, 1.00009], [3.396, 0.99994],
           [3.507, 0.99997], [3.618, 0.99972], [3.701, 0.99976], [3.785, 1.00006], [3.896, 0.99992], [4.007, 1.00016], [4.118, 0.99988], [4.201, 1.00029],
           [4.285, 0.99986], [4.396, 1.00011], [4.507, 1.00016]]
      - label: "Model, 2018"
        style: line
        points:
          [[-4.589, 1], [-2.089, 1], [-1.989, 0.9994], [-1.906, 0.99713], [-1.756, 0.98955], [-1.689, 0.98524], [-1.589, 0.97799], [-1.489, 0.97003],
           [-1.406, 0.963], [-1.289, 0.95275], [-1.072, 0.93332], [-0.972, 0.92455], [-0.889, 0.91752], [-0.789, 0.90948], [-0.706, 0.90322], [-0.572, 0.89427],
           [-0.489, 0.88945], [-0.389, 0.88451], [-0.289, 0.88061], [-0.172, 0.87742], [-0.089, 0.87615], [0.011, 0.87567], [0.111, 0.87641], [0.211, 0.87832],
           [0.328, 0.88196], [0.411, 0.8855], [0.511, 0.89066], [0.611, 0.89673], [0.694, 0.90239], [0.811, 0.91119], [0.911, 0.91933], [1.011, 0.9279],
           [1.111, 0.93675], [1.311, 0.95469], [1.428, 0.96487], [1.494, 0.97047], [1.611, 0.97964], [1.711, 0.98668], [1.811, 0.99267], [1.911, 0.99727],
           [2.011, 0.99976], [2.111, 1], [4.511, 1]]
      - label: "Model, 2020"
        style: line
        points:
          [[-4.476, 1], [-1.809, 1], [-1.642, 0.99986], [-1.476, 0.99583], [-1.309, 0.98672], [-1.142, 0.97469], [-0.976, 0.96092], [-0.642, 0.93155],
           [-0.476, 0.91748], [-0.309, 0.90471], [-0.142, 0.89385], [0.024, 0.8854], [0.191, 0.87981], [0.358, 0.87734], [0.524, 0.87814], [0.691, 0.88213],
           [0.858, 0.88914], [1.024, 0.8988], [1.191, 0.91066], [1.358, 0.92414], [1.524, 0.9386], [1.691, 0.95338], [1.858, 0.96771], [2.024, 0.98077],
           [2.191, 0.99156], [2.358, 0.9986], [2.524, 1], [4.524, 1]]
---

## Plain-language summary
HD 18955 looks like one star, a little too faint for the naked eye. It is two orange-yellow stars that circle each other every 43 days on a stretched path. TESS shows that each hides part of the other for four hours. The eclipses keep bad time: they run up to half an hour early or late. Gaia also sees the pair swing from side to side. One unseen body, about 26 times as heavy as Jupiter, would explain both.

## Introduction
Eclipses are a clock. If a third body tugs on the pair, the clock runs early and late. Gaia's positions show the same tug in another way. Few bodies can be tested with both.

## Methods
We searched TESS 2-minute light of bright stars for one-off dips. Sector 4 showed one here, and full-frame pixels gave four more. We fitted the eclipse light, the published speeds and star-to-star positions, and 64 Gaia visits at once, with three bodies moving under gravity and relativity.

## Results
| Check | Result |
|---|---|
| TESS clock: four known eclipsing stars in the same sectors | on time to 0.5 min |
| Where the light is lost | within 0.4 arcsec of the star |
| Brightest neighbour | about 2 arcmin away, 50 times fainter |
| Weight from eclipse times alone, Gaia's sway left free | 25.6 Jupiters; Gaia's sway agrees to 2% |
| Round outer orbit | ruled out (chi-squared worse by 1050) |
| Outer orbit running the other way | worse by 67 |
| Three bodies followed for 300 years | stable |

## Discussion
- **Not a dim star:** if the body gave noticeable light, Gaia's sway would be smaller than its pull on the clock implies. The two agree, and the weight is far under the 75 to 80 Jupiters a star needs.
- **Weakest point:** only three visits by TESS caught eclipses, so the body's year and stretch lean on Gaia's five years.
- **Distance:** the fit prefers 19.46 mas and lighter stars. Imposing Gaia's catalogue value makes both stars about 4% heavier.
- **Starspots** could shift a mid-eclipse by a fraction of a minute, not by 24.
- **Next:** time any two eclipses in 2027. A small telescope is enough. A steady clock and this model differ by up to half an hour.
