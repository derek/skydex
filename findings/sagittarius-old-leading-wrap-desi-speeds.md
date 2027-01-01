---
id: sagittarius-old-leading-wrap-desi-speeds
name: "Nearest stretch of the old leading wrap of the Sagittarius stream: 101 DESI stars on one run of speeds, faster than the main model"
short_description: "Stars below the Milky Way's disc move like an old loop of the Sagittarius stream, faster than its main model says."
claim: "Simulations predict how the older (second) wrap of the Sagittarius stream's leading arm moves across the sky after it passes down through the Milky Way's disc. Of 151 DESI DR1 stars chosen by that sky motion alone at RA 40 to 75, 101 lie on one run of line-of-sight speeds; 9.2 are expected from neighbouring halo stars. Of 49 SDSS stars that DESI did not observe, 22 lie on the same run; 1.9 are expected. The speed is +214 +- 17 km/s at RA 55. That is 73 to 93 km/s above the simulation that includes the Large Magellanic Cloud. The wrap itself was reported before, farther along; this nearest stretch, about 8 to 10 kpc from the Sun, and its speeds are what is new here."
claim_type: "measurement: line-of-sight speeds of part of a known stellar stream"
kind: stellar-stream
hunt: new-stellar-streams
uat:
- Stellar streams
- Stellar kinematics
- Milky Way stellar halo
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: '2027-01-01'
status: candidate
coords:
  ra_deg: 53.5527
  dec_deg: -4.4826
viewer: data-plot
images:
  cutout: null
  figure: findings/assets/sagittarius-old-leading-wrap-desi-speeds/speeds.webp
  figure_caption: "Speed against place for stars chosen by sky motion alone. Orange: DESI stars on the run. Open diamonds: SDSS stars on the run. Grey: DESI stars with the same motion and another speed. Blue lines: simulations of Vasiliev and others 2021."
identifiers:
- Sagittarius stream
- Via Machinae VM3-A candidate 48
- Gaia DR3 3202623079586592000
summary_rows:
- label: DESI, chosen by sky motion alone
  value: "101 of 151 stars on one run"
  dim: "RA 40 to 75; 9.2 expected from neighbours"
- label: SDSS, no star in common
  value: "22 of 49 stars on the same run"
  dim: "1.9 expected"
- label: Speed at RA 55
  value: "+214 +- 17 km/s"
  dim: "from the Sun; rises 21 +- 11 km/s per 10 degrees"
- label: Against the model with the Large Magellanic Cloud
  value: "+73 and +93 km/s"
  dim: "RA 40 to 55 and 55 to 75, each +- 5"
- label: Distance
  value: "about 8 to 10 kpc"
  dim: "spectra 8 to 9, Gaia DR4 parallaxes 10.1 +- 1.2"
reproduce:
  command: python3 findings/code/sagittarius-old-leading-wrap-desi-speeds/recount.py
  files:
  - path: findings/code/sagittarius-old-leading-wrap-desi-speeds/speeds-chart.csv
    label: The numbers in the chart
  - path: findings/code/sagittarius-old-leading-wrap-desi-speeds/recount.py
    label: Recounts the stars on the run and their offset from both models
  - path: findings/code/sagittarius-old-leading-wrap-desi-speeds/desi.csv
    label: DESI stars with the predicted motion, and the comparison stars
  - path: findings/code/sagittarius-old-leading-wrap-desi-speeds/sdss.csv
    label: The same for SDSS stars that are not in DESI
  - path: findings/code/sagittarius-old-leading-wrap-desi-speeds/README.md
    label: Columns and how the stars were chosen
  repo: null
  data_inputs: "DESI DR1 Milky Way Survey; SPDist (VizieR I/370); SpecDis (VizieR J/AJ/170/171); SDSS stellar parameters; Gaia DR3 and DR4; Vasiliev and others 2021 simulations (Zenodo 4300977)."
credit:
  observed_by: "DESI; SDSS; Gaia (ESA)"
  found_by: "The old wrap in the south: Penarrubia and Petersen 2021 (arXiv:2106.11984). Candidate 48: the Via Machinae team 2026 (arXiv:2612.27468). Speeds of this stretch: @derek, with Claude."
data:
  survey: "DESI DR1; SDSS; Gaia DR4"
  release: "DESI Data Release 1; SDSS SEGUE spectra; Gaia Data Releases 3 and 4"
  usage_rules: "Public data, with credit to each survey. DESI DR1 and the simulations are CC BY 4.0. Gaia: ESA Gaia mission, processed by DPAC."
known_check:
  date: '2027-01-01'
  sources:
  - "Penarrubia and Petersen 2021 (arXiv:2106.11984): second wraps in SEGUE giants and blue stars"
  - "Ramos and others 2022 (arXiv:2112.02105): searched for the older leading arm in Gaia"
  - "Johnson and others 2020 (arXiv:2007.14408): H3 survey, spread-out metal-poor Sagittarius stars"
  - "Via Machinae 2026 (arXiv:2612.27468): candidate 48, no measured speed"
  - "Skydex: text search for the stream, and a search for 733 star numbers"
  - "Web and arXiv searches for the stream with DESI, H3 and Gaia data"
  result: "The older leading wrap is known near RA 30, from Penarrubia and Petersen. Ramos and others found it only where it crosses the trailing arm and looked for the rest without success. No published run of speeds found for RA 40 to 75."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/sagittarius-old-leading-wrap-desi-speeds/speeds-chart.csv", "x": "ra", "y": ["desi_on", "sdss_on", "desi_off"], "line": ["model_lmc", "model_nolmc"]}
    mode: "scatter"
    x_label: "Right ascension (degrees)"
    y_label: "Speed away from the Sun (km/s)"
    series:
      - label: "DESI, on the run"
        style: points
        points:
          [[33.7, 130], [33.55, 118], [35.27, 174], [44.47, 153], [37.39, 144], [60.24, 272], [64.75, 192], [36.01, 219],
           [31.42, 183], [25.66, 216], [63.85, 158], [34.14, 200], [65.91, 270], [33.41, 109], [41.81, 157], [49.48, 235],
           [66.21, 250], [61.31, 253], [48.31, 258], [59.72, 162], [40.84, 226], [61.38, 226], [66.16, 236], [35.13, 209],
           [60.82, 265], [68.49, 239], [51.07, 229], [54.99, 272], [70.97, 242], [63.1, 293], [44.67, 221], [49, 254],
           [51.33, 176], [69.19, 237], [41.48, 133], [52.71, 259], [49.85, 237], [67.08, 261], [37, 108], [60.06, 278],
           [67.1, 234], [52.41, 192], [39.06, 221], [31.48, 96], [38.43, 119], [67.48, 260], [32.21, 95], [42.38, 210],
           [48.93, 246], [47.4, 208], [41.76, 175], [56.02, 243], [32.36, 150], [48.02, 168], [41.62, 187], [44.65, 258],
           [27.06, 148], [52.16, 228], [43.49, 147], [71.51, 282], [29.05, 166], [33.25, 168], [56, 259], [39.37, 212],
           [46.74, 273], [56.11, 231], [70.5, 204], [28.08, 127], [35.99, 204], [37.48, 121], [34, 150], [30.77, 211],
           [48.9, 250], [28.34, 101], [68.02, 198], [38.5, 134], [48.63, 224], [51.19, 170], [38.77, 180], [37.55, 105],
           [61.32, 235], [43.92, 267], [26.41, 137], [32.38, 166], [53.2, 218], [44.33, 212], [39.62, 194], [31.04, 181],
           [56.92, 209], [47.8, 192], [49.68, 210], [38.09, 171], [37.95, 140], [68.1, 172], [40.33, 123], [50.18, 197],
           [34.97, 155], [27.95, 143], [53.85, 184], [52.68, 213], [72.46, 217], [35.74, 113], [67.62, 235], [49.37, 213],
           [32.19, 173], [37.97, 99], [68.11, 213], [62.19, 258], [44.78, 217], [26.05, 198], [33.45, 95], [43.08, 158],
           [52.42, 186], [47.13, 116], [31.57, 180], [31.12, 167], [37.01, 180], [59.02, 160], [41.53, 115], [70.83, 226],
           [36.87, 120], [37.54, 202], [66.36, 220], [26.73, 95], [42.26, 166], [62.52, 251], [38.37, 151], [68.62, 189],
           [51.04, 224], [33.16, 149], [64.17, 260], [58.35, 285], [71.8, 258], [60.73, 267], [62.63, 267], [35.53, 126],
           [53.55, 232], [66.29, 252], [65.92, 252], [38.08, 96], [48.07, 194], [46.56, 199], [39.67, 174], [57.69, 205],
           [29.2, 203], [35.25, 175], [62.39, 228], [39.07, 145], [61.57, 257], [39.66, 197], [36.08, 219], [35.38, 131],
           [52.66, 179], [37.79, 150], [61.37, 200], [36.27, 201], [48.46, 282], [58.34, 253], [38.53, 184], [51.89, 193],
           [43.05, 214], [35.57, 169], [33.24, 189], [46.9, 226], [42.87, 192], [35.25, 186], [36.16, 99]]
      - label: "SDSS, on the run"
        style: points
        points:
          [[44.78, 191], [42.94, 173], [44.74, 162], [47.2, 169], [48.11, 227], [47.57, 188], [49.44, 250], [45.77, 132],
           [45.81, 156], [45.81, 256], [47.83, 125], [47.85, 262], [46.95, 185], [46.99, 236], [50.53, 214], [52.91, 181],
           [53.13, 184], [55.44, 241], [55.44, 193], [55.48, 202], [62.82, 252], [74.83, 215]]
      - label: "DESI, same motion, other speed"
        style: points
        points:
          [[43.46, -69], [71.58, 120], [41.3, -8], [45.54, 51], [48.94, 73], [42.65, 93], [53.06, 111], [44.49, 103],
           [53.4, -14], [47.39, 1], [47.19, -36], [49.09, 44], [45.8, -87], [61, 70], [42.29, -44], [43.77, 66],
           [60.36, 49], [50.98, -89], [57.26, 8], [42.55, -75], [46.37, -70], [45.38, 61], [40.71, 96], [42.51, 31],
           [50.17, 76], [43.23, 2], [48.05, 22], [45.27, 106], [43.56, -28], [46.01, 75], [69.89, 156], [44.7, 108],
           [42.56, -118], [51.7, 46], [50.9, 28], [47.94, 20], [49.84, 25], [40.47, -218], [62.99, -1], [48.54, 41],
           [48.1, 30], [65.21, 81], [43.95, 53], [58.5, -103], [48.57, 36], [47.06, 43], [44.6, -156], [40.95, -173],
           [42.26, 10], [42.69, -80]]
      - label: "Model with the Large Magellanic Cloud"
        style: line
        points:
          [[27, 140], [32.11, 139], [37.22, 137], [42.33, 136], [47.44, 137], [52.56, 140], [62.78, 148], [67.89, 151],
           [73, 155]]
      - label: "Model without it"
        style: line
        points:
          [[27, 206], [37.22, 204], [42.33, 204], [47.44, 205], [73, 225]]
---

## Plain-language summary

The Milky Way is pulling apart a small neighbour, the Sagittarius galaxy. Its lost stars trail around us in long loops. The newest loops are well mapped. The older ones, lost about two billion years ago in the models, are much harder to see.

**We clocked a stretch of one of those older loops, the part closest to us, just below the Milky Way's disc.** Computer models say how its stars should drift across the sky. We picked stars by that drift alone and then looked at their speeds. Two thirds share one run of speeds. A second telescope, with different stars, shows the same run.

The stars move faster than the leading model says. That could help to weigh the Milky Way and its neighbour, the Large Magellanic Cloud.

The loop itself is not new: others reported it in 2021, farther along. No astronomer has checked this result.

## Results

| Test, stars chosen by sky motion alone | On the run | Expected by chance |
|---|---|---|
| DESI, RA 40 to 75 | **101 of 151** | 9.2 |
| DESI, RA 55 to 75 | 48 of 56 | 6.2 |
| SDSS stars not in DESI, RA 40 to 75 | **22 of 49** | 1.9 |

| Part | Stars | Minus model with the Cloud | Minus model without it |
|---|--:|--:|--:|
| RA 25 to 40 | 66 | +37 +- 5 km/s | -35 +- 6 km/s |
| RA 40 to 55 | 53 | +73 +- 5 km/s | +5 +- 5 km/s |
| RA 55 to 75 | 48 | +93 +- 5 km/s | +26 +- 5 km/s |

The model with the Cloud also puts the stars 2 to 2.8 kpc farther away than we find. The model without it fits better here, but its authors made the other one because it fits the rest of the stream.

**Chemistry.** The stars are poor in iron: median [Fe/H] -1.75, against -1.41 for their neighbours, with a wide spread. That suits stars lost early from a small galaxy.

**A proposed new stream.** Via Machinae candidate 48 lies at RA 54 to 70, with a predicted speed of +116 to +129 km/s. Seven of the 17 DESI stars on its listed stars move at +227 to +269 km/s, on this run. So candidate 48 is probably at least partly a piece of the Sagittarius stream.

## Methods

- **Stars.** DESI DR1, [Fe/H] below -0.8, 4 to 16 kpc away in two distance lists that agree within half.
- **Motion.** Within 1.5 mas a year of the motion in the Vasiliev and others 2021 simulations. Speed was not used.
- **Comparison.** Stars of the same area whose motion differs by 2.5 to 5 mas a year.
- **The run.** A straight line plus a background shaped like the comparison stars. "On the run" means within twice the spread of 42 km/s.
- **SDSS.** The run fitted to DESI was used as the prediction, unchanged.

## Tests

| Test | Outcome |
|---|---|
| Two random halves of the DESI stars, fitted separately | +220 and +208 km/s at RA 55 |
| Gaia DR4 motions, newer than those used | 158 of 167 stars still match |
| Turning sense: stars circling in Sagittarius's plane, against the reverse | 261 against 35 |
| Distance from Gaia DR4 parallaxes, RA 40 and up | 10.1 +- 1.2 kpc, against 8 to 9 from spectra |
| Counting only, without comparing speeds | **Not useful:** sky motion alone already gives most of the excess in turning sense, so the speeds carry the result |

## What speaks against it

- **We saw the group first.** A few of these stars caught our eye at candidate 48. The choice by motion came after, so only the SDSS stars are a clean second test.
- **The distance is uncertain by 10 to 20 percent.** The offset from the models depends on it only slightly, because the speeds are measured directly.
- **The models are not forecasts for this part.** They were fitted to the younger stream. An offset may say more about the model than about the Milky Way.
- **Penarrubia and Petersen** found speeds lower than the model near RA 30. We find higher ones there, +37 km/s. We have not explained the difference. Their stars are farther along and were chosen in another way.
- Another swallowed galaxy on a similar orbit cannot be ruled out star by star.
- About one in eleven of the listed stars at RA 40 to 75 is probably an ordinary halo star.

## What would settle it

A new simulation fitted to these speeds together with the younger stream. Detailed chemistry of the brighter stars, such as Gaia DR3 3202623079586592000 (G 17.3, +236 km/s), would test whether they came from one galaxy.

Made with AI help. No journal has reviewed it.
