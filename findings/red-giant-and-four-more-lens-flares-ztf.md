---
id: red-giant-and-four-more-lens-flares-ztf
name: "2MASS J18192319-1440204 and four more unlisted lens candidates"
batch_count: 5
short_description: "A red giant and four more stars that flared once, as if unseen objects passed in front and magnified them"
claim: "Candidate gravitational microlensing events, five of them, found in ZTF alerts of 2025 and 2026 and on none of the lens lists we checked. Red giant 2MASS J18192319-1440204 = ZTF20abdyrlp = Gaia DR4 4146298141223594368 (about 5 times brighter on 18 August 2026, crossing time about 62 days), AT 2026kgb = ZTF26aasjnoi = Gaia DR4 4286421724151031808 (at least 23 times, 17 April 2026, 14 days), AT 2025xay = ZTF25abmkaii = Gaia DR4 4262263770038566144 (about 45 times, 4 September 2025, 70 to 137 days), AT 2026apnr = ZTF26abdgtui = Gaia DR4 4121329159911040000 (about 7.5 times, 21 July 2026, 56 days) and AT 2026lib = ZTF26aatgtph (about 40 times, 5 May 2026, crossing time poorly set). A single lens beats a free lopsided bump by 19 to 469 in misfit with one parameter fewer. SPHEREx saw the red giant brighten by nearly the same factor out to 4.8 micron. Not confirmed; no spectra."
claim_type: "candidate, archival photometry search"
status: candidate
kind: microlensing-candidate
uat:
  - "Gravitational microlensing"
  - "Red giant stars"
  - "Time domain astronomy"
  - "Sky surveys"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutout: "findings/assets/red-giant-and-four-more-lens-flares-ztf/cutout.webp"
  cutout_label: "The red giant at rest, Pan-STARRS colour (N up, E left)"
  fov_arcsec: 40
  survey: auto
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 274.846594
  dec_deg: -14.672402
  epoch_mjd: null
identifiers:
  - "Gaia DR4 4146298141223594368"
  - "2MASS J18192319-1440204"
  - "ZTF20abdyrlp"
  - "Gaia DR4 4286421724151031808"
  - "AT 2026kgb"
  - "ZTF26aasjnoi"
  - "Gaia DR4 4262263770038566144"
  - "AT 2025xay"
  - "ZTF25abmkaii"
  - "Gaia DR4 4121329159911040000"
  - "AT 2026apnr"
  - "ZTF26abdgtui"
  - "AT 2026lib"
  - "ZTF26aatgtph"
summary_rows:
  - label: "Red giant, Serpens"
    value: "5 times brighter, crossing about 62 days"
    dim: "peak 18 August 2026; G 17.2, K 8.1"
  - label: "AT 2026kgb, Ophiuchus"
    value: "at least 23 times, 14 days"
    dim: "peak 17 April 2026; G 18.9 at rest; the top was missed"
  - label: "AT 2025xay, Aquila"
    value: "about 45 times, 70 to 137 days"
    dim: "peak 4 September 2025; r 21.0 at rest"
  - label: "AT 2026apnr, Ophiuchus"
    value: "about 7.5 times, 56 days"
    dim: "peak 21 July 2026"
  - label: "AT 2026lib, Sagittarius"
    value: "about 40 times"
    dim: "peak 5 May 2026; r 21.6 at rest; crossing time poorly set"
  - label: "lens against plain bump"
    value: "better by 37, 469, 115, 49 and 19"
    dim: "misfit (robust chi-square), same order as above"
  - label: "control"
    value: "1 of 289 typed outbursts reached 10"
    dim: "it reached 15; exploding stars and outbursts with a fair fit"
viewer_data:
  plot:
    made_from: {"file": "findings/code/red-giant-and-four-more-lens-flares-ztf/red_giant_flare.csv", "x": "mjd", "y": ["times_brighter"], "err": "times_err", "by": "light"}
    mode: "scatter"
    x_label: "MJD"
    y_label: "Red giant, times brighter than at rest"
    series:
      - label: "ZTF near-infrared"
        style: points
        points:
          [[61150.48, 0.988, 0.026], [61154.41, 1.008, 0.026], [61162.46, 1.121, 0.035], [61163.46, 1.174, 0.063], [61168.46, 1.182, 0.032], [61169.46, 1.148, 0.029], [61170.39, 1.161, 0.029], [61171.39, 1.135, 0.029],
           [61172.47, 1.132, 0.029], [61173.42, 1.152, 0.029], [61174.42, 1.158, 0.029], [61175.37, 1.139, 0.029], [61181.33, 1.162, 0.03], [61182.35, 1.117, 0.028], [61183.39, 1.114, 0.028], [61185.4, 1.142, 0.029],
           [61186.44, 1.141, 0.031], [61195.44, 1.224, 0.035], [61197.4, 1.243, 0.032], [61198.42, 1.251, 0.033], [61199.44, 1.245, 0.032], [61200.46, 1.286, 0.033], [61201.44, 1.287, 0.033], [61202.38, 1.316, 0.033],
           [61203.31, 1.272, 0.033], [61204.31, 1.323, 0.034], [61207.44, 1.32, 0.035], [61208.31, 1.34, 0.034], [61209.44, 1.358, 0.036], [61210.36, 1.374, 0.036], [61211.31, 1.389, 0.035], [61212.31, 1.4, 0.036],
           [61214.38, 1.417, 0.036], [61216.31, 1.405, 0.035], [61217.31, 1.462, 0.037], [61218.34, 1.462, 0.038], [61222.44, 1.546, 0.054], [61224.38, 1.597, 0.041], [61225.33, 1.615, 0.041], [61226.33, 1.559, 0.039],
           [61228.35, 1.635, 0.041], [61229.3, 1.668, 0.042], [61230.31, 1.705, 0.042], [61231.27, 1.699, 0.042], [61232.25, 1.769, 0.044], [61233.31, 1.803, 0.045], [61235.27, 1.845, 0.046], [61236.32, 1.878, 0.047],
           [61237.25, 1.947, 0.049], [61238.34, 1.982, 0.05], [61240.19, 2.065, 0.052], [61243.29, 2.299, 0.058], [61244.36, 2.334, 0.059], [61245.21, 2.374, 0.06], [61246.21, 2.543, 0.065], [61254.29, 3.374, 0.085],
           [61255.32, 3.588, 0.09], [61256.31, 3.749, 0.094], [61257.23, 3.833, 0.096], [61258.28, 4.031, 0.101], [61261.19, 4.512, 0.113], [61269.26, 5.335, 0.134], [61270.3, 5.246, 0.132], [61281.25, 3.821, 0.097],
           [61282.18, 3.991, 0.1], [61285.2, 3.505, 0.089], [61287.15, 3.426, 0.086], [61288.15, 3.308, 0.083], [61298.15, 2.382, 0.06], [61306.13, 1.932, 0.049], [61308.13, 1.86, 0.048], [61334.11, 1.351, 0.037],
           [61339.1, 1.317, 0.043]]
      - label: "ZTF red"
        style: points
        points:
          [[61145.44, 0.939, 0.196], [61150.42, 0.784, 0.187], [61151.4, 1.402, 0.339], [61153.41, 1.031, 0.266], [61154.48, 0.924, 0.188], [61158.4, 1.337, 0.421], [61159.51, 0.4, 0.771], [61161.43, 1.584, 0.57],
           [61162.44, 0.718, 0.572], [61168.4, 1.039, 0.396], [61169.5, 2.231, 0.819], [61170.45, 1.358, 0.19], [61171.44, 1.007, 0.206], [61172.44, 0.789, 0.194], [61173.48, 0.748, 0.21], [61174.44, 1.31, 0.214],
           [61175.44, 0.884, 0.17], [61176.4, 1.573, 0.241], [61179.42, 1.435, 0.359], [61180.44, 1.117, 0.342], [61181.41, 1.086, 0.219], [61184.36, 1.376, 0.277], [61185.36, 1.156, 0.242], [61195.36, 0.893, 0.577],
           [61196.44, 1.323, 0.423], [61197.36, 1.084, 0.244], [61198.37, 0.77, 0.296], [61199.49, 0.89, 0.841], [61200.42, 0.733, 0.318], [61201.4, 0.897, 0.23], [61204.38, 1.191, 0.198], [61206.38, 1.549, 0.263],
           [61207.4, 1.251, 0.295], [61209.36, 1.132, 0.299], [61210.38, 1.399, 0.231], [61211.36, 1.018, 0.208], [61212.4, 1.21, 0.224], [61213.29, 1.064, 0.269], [61214.36, 1.063, 0.198], [61215.3, 1.323, 0.276],
           [61217.27, 1.643, 0.444], [61218.27, 1.102, 0.548], [61223.32, 1.613, 0.367], [61224.31, 0.962, 0.342], [61226.29, 1.071, 0.218], [61227.34, 1.398, 0.255], [61228.31, 2.058, 0.226], [61229.27, 1.646, 0.207],
           [61230.34, 2.014, 0.216], [61231.25, 1.726, 0.189], [61232.3, 1.769, 0.194], [61233.27, 1.754, 0.226], [61235.29, 1.895, 0.182], [61236.29, 1.826, 0.221], [61237.3, 1.853, 0.179], [61238.37, 1.968, 0.243],
           [61240.29, 1.889, 0.203], [61241.21, 1.991, 0.255], [61242.23, 1.958, 0.292], [61243.25, 2.004, 0.246], [61244.29, 2.076, 0.271], [61245.27, 2.295, 0.318], [61246.27, 2.086, 0.405], [61251.25, 2.362, 0.351],
           [61254.33, 3.042, 0.354], [61255.29, 3.888, 0.283], [61256.3, 3.258, 0.271], [61257.25, 3.614, 0.253], [61260.25, 4.034, 0.242], [61261.26, 4.124, 0.284], [61263.21, 4.582, 0.291], [61264.21, 4.147, 0.242],
           [61267.23, 5.142, 0.25], [61269.17, 3.999, 0.219], [61270.17, 4.578, 0.216], [61271.17, 4.829, 0.253], [61278.29, 4.209, 0.676], [61281.28, 4.097, 0.552], [61283.19, 3.583, 0.298], [61284.21, 3.526, 0.287],
           [61285.21, 3.057, 0.284], [61286.15, 3.45, 0.223], [61297.17, 2.39, 0.309]]
      - label: "SPHEREx 4.8 micron"
        style: points
        points:
          [[61283.16, 4.33, 0.15]]
      - label: "SPHEREx 1.1 micron"
        style: points
        points:
          [[61284.72, 3.55, 0.18]]
reproduce:
  command: "cd findings/code/red-giant-and-four-more-lens-flares-ztf && python3 fit_lens.py"
  files:
    - path: findings/code/red-giant-and-four-more-lens-flares-ztf/red_giant_flare.csv
      label: The numbers in the chart
    - path: findings/code/red-giant-and-four-more-lens-flares-ztf/fit_lens.py
      label: "Refits all fourteen flares as a lens and as a plain bump (seconds; numpy, scipy, pandas)"
    - path: findings/code/red-giant-and-four-more-lens-flares-ztf/ztf_nightly.csv
      label: "Nightly ZTF brightness of the fourteen stars"
    - path: findings/code/red-giant-and-four-more-lens-flares-ztf/flares.csv
      label: "Positions, names and fits: five strong, five weaker, four already reported"
    - path: findings/code/red-giant-and-four-more-lens-flares-ztf/spherex_red_giant.csv
      label: "SPHEREx brightness of the red giant, each picture"
    - path: findings/code/red-giant-and-four-more-lens-flares-ztf/red_giant_models.csv
      label: "Extra effects tested on the red giant, and how often flicker fakes them"
    - path: findings/code/red-giant-and-four-more-lens-flares-ztf/search_counts.csv
      label: "How many objects passed each step"
    - path: findings/code/red-giant-and-four-more-lens-flares-ztf/zlist.py
      label: "The list of ZTF objects, for reading"
    - path: findings/code/red-giant-and-four-more-lens-flares-ztf/fit1.py
      label: "First cut for single flares, for reading"
    - path: findings/code/red-giant-and-four-more-lens-flares-ztf/all1.py
      label: "Lens against bump for every single flare, for reading"
    - path: findings/code/red-giant-and-four-more-lens-flares-ztf/al2.py
      label: "Joins the results with types and names, for reading"
  repo: null
  data_inputs: "ZTF alerts and forced photometry (ALeRCE, Fink); ZTF data release light curves (SNAD); SPHEREx spectral images; 2MASS; Pan-STARRS; Gaia DR4"
links:
  - label: "Star Hunter report 269, with pictures and tables"
    url: "https://starhunter.fun/result/269"
  - label: "KATS survey pages on lens candidates (Xingming Observatory)"
    url: "https://xjltp.china-vo.org/?s=Microlensing"
credit:
  observed_by: "ZTF; SPHEREx (NASA/JPL-Caltech); Gaia (ESA, DPAC); 2MASS; Pan-STARRS"
  measured_by: "ZTF; Derek Gathright with Claude (search, fits and SPHEREx brightness)"
  found_by: "ZTF recorded the flares. AT 2026kgb and AT 2026lib were first reported to the Transient Name Server as unknown lights by M. Ning (DCAP), the second also by ATLAS. Broker software tagged AT 2025xay (ALeRCE) and AT 2026apnr (Fink) as possible lenses. Derek Gathright (@derek), with Claude (Anthropic), fitted and tested them in a Star Hunter darklens hunt"
data:
  survey: "ZTF, SPHEREx, Gaia, 2MASS, Pan-STARRS"
  release: "ZTF alerts to December 2026; SPHEREx quick release; Gaia DR4"
  usage_rules: "Public archives; acknowledgements below. No OGLE, KMTNet or MOA brightness data were used."
known_check:
  date: "2027-01-01"
  sources:
    - "Transient Name Server (daily copy) and Rochester list: four of the five listed, type unknown, no lens named; the red giant's flare is not listed"
    - "KATS survey site, searched by name: none of the five. It names four other flares that this search also found"
    - "Brokers: ALeRCE tags AT 2025xay and Fink tags AT 2026apnr as lens candidates by machine; both sort the red giant as a long-period variable"
    - "VSX and SIMBAD: the red giant is a long-period variable candidate; AT 2026kgb is a possible active galaxy in VSX (AGN:); the others are not listed"
    - "Lens lists: Gaia DR4 lensing table, Gaia alerts, OGLE and KMTNet event lists: none has them"
    - "Skydex: searched by Gaia number, name and position: none. Web searches: nothing found"
    - "Could not check: MOA events, live Transient Name Server pages, ATLAS"
  result: "No report naming or testing these five flares as lenses was found, beyond the automatic broker tags."
reported_to: "Star Hunter report 269 (https://starhunter.fun/result/269); no astronomical authority yet"
---

## Plain-language summary
When an unseen object passes almost exactly in front of a distant star, its gravity works like a magnifying glass. The star brightens smoothly, once, by the same factor in every colour, then goes back to normal. We found five flares from 2025 and 2026 that look like this. The brightest is a swollen red giant in Serpens. Such giants often pulsate, so alert software had filed it as an ordinary variable star.

## Introduction
Most lens searches skip stars already listed as variable, and skip lights already logged as unknown transients. We looked at both groups in the public ZTF alerts.

## Methods
We took 73,182 recent ZTF alert objects and kept the 11,485 that flared once. Each was fitted twice: as a single lens, and as a bump free to choose its height, rise time, fall time and pointedness. We looked at every untyped flare that favoured a lens by more than 6. For the red giant we then measured SPHEREx infrared pictures, which the search never used.

## Results
| Star | Peak | Times brighter | Crossing time (days) | Lens better by |
| --- | --- | --- | --- | --- |
| Red giant | 18 Aug 2026 | 5 | 61.5 (60 to 90 with infrared) | 37 |
| AT 2026kgb | 17 Apr 2026 | at least 23 | 14.1 (12 to 17) | 469 |
| AT 2025xay | 4 Sep 2025 | about 45 | 78 (70 to 137) | 115 |
| AT 2026apnr | 21 Jul 2026 | 7.5 | 56 (50 to 76) | 49 |
| AT 2026lib | 5 May 2026 | about 40 | poorly set | 19 |

**Tests that held up**
- **Infrared.** Twelve days after its peak the red giant was 4.33 +/- 0.15 times brighter than at rest at 4.8 micron. At 1.1 micron it was 3.55 +/- 0.18 times brighter on day 14. ZTF gives about 3.8 in the near-infrared. Pulsating giants change far less at 4.8 micron than in red light.
- **History.** ZTF saw the red giant steady from 2018 to 2025, and 87 Gaia visits from 2014 to 2019 show a flicker of about 5 percent.
- **Colour.** The flares of AT 2026kgb, AT 2025xay and AT 2026apnr have the same height in each ZTF colour within about 20 percent.
- **Control.** Among 289 typed exploding stars and outbursts with a fair fit, one favoured a lens by more than 10: a type II supernova, by 15.
- **Known lenses.** The search found four flares that the KATS survey had already reported as lens candidates, without being told.

## Discussion
What passed in front is open for all five. For the red giant the curve hints that the star's own disc was partly resolved and that the Earth's motion mattered. But when we added the star's own flicker to made-up flares, similar hints appeared in several of 24 tries, so we do not weigh the lens.

Limits: only ZTF covers the peaks of the other four. The very top of AT 2026kgb was missed, and two neighbours lie within 3 arcsec of it. Green light from AT 2026lib runs slightly low before the peak. AT 2026lib is the weakest case, close to the best impostor in the control. A spectrum of each star at rest would settle what kind of star flared.

Five weaker flares are in the table. A plain bump fits them nearly as well, so they are leads only.

## Acknowledgements
Based on observations obtained with the Samuel Oschin 48-inch Telescope as part of the Zwicky Transient Facility project, supported by the National Science Foundation and an international collaboration. This publication makes use of data products from SPHEREx, a joint project of JPL and Caltech funded by NASA, from 2MASS, and from ESA's Gaia mission, processed by DPAC. We acknowledge ESA Gaia, DPAC and the Photometric Science Alerts Team (http://gsaweb.ast.cam.ac.uk/alerts). We used the ALeRCE and Fink brokers, the SNAD viewer and Pan-STARRS1 images from MAST. OGLE event list: Udalski et al. 2015, Acta Astron. 65, 1. KMTNet event list: Kim et al. 2016, JKAS 49, 37.
