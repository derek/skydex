---
id: wise-j161946-492722-infrared-microlensing
name: "WISE J161946.48-492722.27"
short_description: "A giant star hidden by dust lit up eightfold in 2018, equally at three infrared wavelengths: probably a gravity lens"
claim: "Candidate microlensing event seen only in the infrared: the reddened star 2MASS 16194650-4927222 in Norma rose by at least 2.28 mag in early March 2018, by the same amount at 3.4 and 4.6 micron (NEOWISE), and VISTA saw the same rise at 2.15 micron. A single lens fits when the Earth's motion is included (chi-square 59.2 for 61 points; Einstein time about 142 days). One lens passing two source stars fits about as well, so the lens weight (about 0.2 Suns, model dependent) is uncertain. There is no spectrum."
claim_type: "candidate, archival photometry"
status: candidate
kind: microlensing-event-candidate
uat:
  - "Gravitational microlensing"
  - "Infrared astronomy"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: "findings/assets/wise-j161946-492722-infrared-microlensing/cutout.webp"
  cutout_label: "VISTA/VVVX Ks, 5 April 2018, while bright (N up, E left)"
  fov_arcsec: 40
  survey: auto
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 244.943737
  dec_deg: -49.456186
  epoch_mjd: null
identifiers:
  - "WISE J161946.48-492722.27"
  - "2MASS 16194650-4927222"
  - "GLIMPSE G333.7850+00.5154"
  - "VIRAC2 15267521000826"
summary_rows:
  - label: "rise"
    value: "2.28 and 2.19 mag"
    dim: "at 3.4 and 4.6 micron, +/- 0.05, early March 2018"
  - label: "second telescope"
    value: "1.12, 0.58, 0.53 mag"
    dim: "VISTA at 2.15 micron, 5 April, 11 and 12 May 2018"
  - label: "rest of the record"
    value: "flat"
    dim: "2014 to 2024, half-yearly scatter 0.02 to 0.03 mag"
  - label: "one-lens fit"
    value: "tE 142 d (126 to 174)"
    dim: "microlens parallax 0.21 (0.17 to 0.28); 68 percent ranges"
  - label: "Earth's motion"
    value: "chi-square better by 112.5"
    dim: "largest of 300 fakes without it: 44.6"
  - label: "not excluded"
    value: "two source stars, one lens"
    dim: "chi-square 61.7 against 59.2"
  - label: "missing"
    value: "a spectrum"
    dim: "Ks 10.4 now; an ordinary giant would rule out an outburst"
viewer_data:
  plot:
    mode: timeseries
    x_label: "MJD"
    y_label: "Brighter than usual by (mag)"
    invert_y: false
    series:
      - label: "NEOWISE 3.4 micron"
        color: "#1F5FA8"
        style: points
        points: [[56721.56, 0.012, 0.021], [56900.66, 0.011, 0.016], [56903.65, 0.018, 0.018], [57083.57, 0.009, 0.016], [57262.54, 0.012, 0.016], [57447.82, -0.012, 0.017], [57450.71, 0.002, 0.017], [57621.35, 0.019, 0.019], [57814.74, -0.003, 0.017], [57981.82, 0.279, 0.016], [58179.03, 2.273, 0.033], [58186.39, 2.019, 0.053], [58342.27, 0.134, 0.022], [58350.08, 0.138, 0.064], [58546.09, 0.037, 0.021], [58709.5, 0.028, 0.046], [58910.38, 0.016, 0.016], [59073.54, 0.018, 0.037], [59274.46, -0.04, 0.023], [59279.19, -0.039, 0.064], [59437.79, -0.009, 0.021], [59641.53, 0.018, 0.03], [59804.93, -0.016, 0.019], [60005.75, -0.022, 0.028], [60168.92, -0.026, 0.02], [60369.95, -0.035, 0.046], [60373.14, 0.001, 0.027]]
      - label: "NEOWISE 4.6 micron"
        color: "#C4511C"
        style: points
        points: [[56721.56, 0.028, 0.016], [56900.66, 0.024, 0.016], [56903.65, 0.028, 0.018], [57083.57, -0.004, 0.016], [57262.54, 0.011, 0.017], [57447.82, 0.032, 0.017], [57450.71, 0.025, 0.016], [57621.35, -0.005, 0.017], [57814.74, 0.067, 0.022], [57981.82, 0.296, 0.019], [58179.03, 2.191, 0.032], [58186.39, 1.99, 0.053], [58342.27, 0.111, 0.016], [58350.08, 0.069, 0.064], [58546.09, 0.037, 0.018], [58709.5, -0.015, 0.019], [58910.38, -0.009, 0.016], [59073.54, -0.035, 0.019], [59274.46, -0.012, 0.017], [59279.19, 0.035, 0.064], [59437.79, -0.029, 0.017], [59641.53, 0.003, 0.021], [59804.93, -0.068, 0.026], [60005.75, -0.001, 0.016], [60168.92, -0.025, 0.016], [60369.95, 0.024, 0.046], [60373.14, 0.011, 0.041]]
      - label: "VISTA 2.15 micron"
        color: "#5B3A8E"
        style: points
        points: [[57925.15, 0.111, 0.022], [58213.39, 1.131, 0.035], [58249.09, 0.591, 0.04], [58250.25, 0.536, 0.025], [58651.29, 0.011, 0.02], [58704.15, 0.021, 0.02], [58706.14, -0.001, 0.02]]
      - label: "One lens, with the Earth's motion"
        color: "#444444"
        style: line
        points: [[56699.5, 0.0], [56759.5, 0.0], [56819.5, 0.0], [56879.5, 0.0], [56939.5, 0.0], [56999.5, 0.0], [57059.5, 0.0], [57119.5, 0.001], [57179.5, 0.001], [57239.5, 0.001], [57299.5, 0.001], [57359.5, 0.002], [57419.5, 0.002], [57479.5, 0.003], [57539.5, 0.005], [57599.5, 0.007], [57659.5, 0.011], [57719.5, 0.015], [57779.5, 0.02], [57799.5, 0.024], [57814.5, 0.027], [57829.5, 0.031], [57844.5, 0.037], [57859.5, 0.045], [57874.5, 0.055], [57889.5, 0.069], [57904.5, 0.087], [57919.5, 0.11], [57934.5, 0.14], [57949.5, 0.178], [57964.5, 0.223], [57979.5, 0.276], [57994.5, 0.337], [58009.5, 0.403], [58024.5, 0.474], [58039.5, 0.55], [58054.5, 0.632], [58059.5, 0.661], [58063.5, 0.685], [58067.5, 0.709], [58071.5, 0.735], [58075.5, 0.761], [58079.5, 0.789], [58083.5, 0.818], [58087.5, 0.848], [58091.5, 0.88], [58095.5, 0.914], [58099.5, 0.951], [58103.5, 0.989], [58107.5, 1.031], [58111.5, 1.076], [58115.5, 1.124], [58119.5, 1.176], [58123.5, 1.233], [58127.5, 1.295], [58131.5, 1.363], [58135.5, 1.438], [58139.5, 1.52], [58143.5, 1.61], [58147.5, 1.71], [58151.5, 1.818], [58155.5, 1.935], [58159.5, 2.055], [58163.5, 2.171], [58167.5, 2.266], [58171.5, 2.315], [58175.5, 2.299], [58179.5, 2.22], [58183.5, 2.097], [58187.5, 1.954], [58191.5, 1.807], [58195.5, 1.665], [58199.5, 1.532], [58203.5, 1.409], [58207.5, 1.296], [58211.5, 1.192], [58215.5, 1.098], [58219.5, 1.011], [58223.5, 0.931], [58227.5, 0.858], [58231.5, 0.791], [58235.5, 0.73], [58239.5, 0.673], [58243.5, 0.622], [58247.5, 0.574], [58251.5, 0.531], [58255.5, 0.491], [58259.5, 0.454], [58274.5, 0.342], [58289.5, 0.261], [58304.5, 0.203], [58319.5, 0.161], [58334.5, 0.131], [58349.5, 0.108], [58364.5, 0.092], [58379.5, 0.08], [58394.5, 0.071], [58409.5, 0.064], [58424.5, 0.058], [58439.5, 0.053], [58454.5, 0.049], [58469.5, 0.045], [58484.5, 0.041], [58499.5, 0.037], [58514.5, 0.033], [58529.5, 0.029], [58544.5, 0.025], [58559.5, 0.022], [58574.5, 0.019], [58589.5, 0.016], [58599.5, 0.014], [58659.5, 0.008], [58719.5, 0.005], [58779.5, 0.004], [58839.5, 0.003], [58899.5, 0.002], [58959.5, 0.002], [59019.5, 0.001], [59079.5, 0.001], [59139.5, 0.001], [59199.5, 0.001], [59259.5, 0.001], [59319.5, 0.0], [59379.5, 0.0], [59439.5, 0.0], [59499.5, 0.0], [59559.5, 0.0], [59619.5, 0.0], [59679.5, 0.0], [59739.5, 0.0], [59799.5, 0.0], [59859.5, 0.0], [59919.5, 0.0], [59979.5, 0.0], [60039.5, 0.0], [60099.5, 0.0], [60159.5, 0.0], [60219.5, 0.0], [60279.5, 0.0], [60339.5, 0.0]]
reproduce:
  command: "cd findings/code/wise-j161946-492722-infrared-microlensing && python3 lens_fits.py"
  files:
    - path: findings/code/wise-j161946-492722-infrared-microlensing/lens_fits.py
      label: "All fits, the leave-one-out tests and the 300 fakes (under a minute)"
    - path: findings/code/wise-j161946-492722-infrared-microlensing/lensmodel.py
      label: "Light-curve model with the Earth's motion"
    - path: findings/code/wise-j161946-492722-infrared-microlensing/vista_rings.py
      label: "VISTA brightness from the outer rings of a saturated star (needs 1.3 GB of ESO photos)"
    - path: findings/code/wise-j161946-492722-infrared-microlensing/galaxy.py
      label: "Milky Way model that weighs the lens"
    - path: findings/code/wise-j161946-492722-infrared-microlensing/wise_lens_search.py
      label: "One-lens fits to every light that came and went"
    - path: findings/code/wise-j161946-492722-infrared-microlensing/data/wise_lens_fits.csv
      label: "Result for all 278 lights"
    - path: findings/code/wise-j161946-492722-infrared-microlensing/data/posterior.csv
      label: "Samples of the one-lens fit"
    - path: findings/code/wise-j161946-492722-infrared-microlensing/data/dust.csv
      label: "Dust against distance in this direction"
    - path: findings/code/wise-j161946-492722-infrared-microlensing/data/joined.csv
      label: "The 61 points used in the fits"
    - path: findings/code/wise-j161946-492722-infrared-microlensing/data/vista_rise.csv
      label: "VISTA rise, photo by photo"
  repo: null
  data_inputs: "NEOWISE-R single-exposure table (IRSA); VVVX Ks tiles (ESO, programme 198.B-2004); 2MASS; Marshall et al. 2006 dust table"
credit:
  observed_by: "NEOWISE (NASA/JPL-Caltech); VISTA/VVVX (ESO)"
  measured_by: "NEOWISE-R catalogue; Derek Gathright with Claude (VISTA photometry and fits)"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic), in Star Hunter eruptingstar and darklens hunts"
data:
  survey: "NEOWISE, VVVX"
  release: "NEOWISE-R 2014 to 2024; ESO Phase 3 VVVX tiles 2016 to 2019"
  usage_rules: "Public archives; acknowledgements below"
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: all findings searched for the names; no entry"
    - "Husseiniova et al. 2021 (1,959 VVV microlensing events) and Kaczmarek et al. 2022: not listed"
    - "OGLE Galactic disc events (Mroz et al. 2020), Gaia alerts, AAVSO VSX, TNS: not listed"
    - "arXiv search for microlensing found in NEOWISE: no paper found"
    - "Couldn't check: SIMBAD (down), MOA alerts"
  result: "The star is catalogued. No report of the 2018 brightening was found."
reported_to: "Star Hunter report 204 (https://starhunter.fun/result/204); no astronomical authority yet"
---

## Plain-language summary
Thick dust hides this giant star from ordinary telescopes. In early 2018 it became about eight times brighter in infrared light, then went back to exactly where it was. The likely cause is another star passing in front of it, whose gravity worked like a magnifying glass.

## Introduction
Lensing surveys mostly watch in visible light, so they miss stars behind heavy dust. NEOWISE looked at the whole sky every six months for ten years. We searched its record near the Galactic plane for lights that came and went, then kept those with one smooth peak and no colour change.

## Methods
We used 240 NEOWISE readings from 21 visits, averaged per visit. The star saturates on VISTA, so we measured its outer rings of light (1.4 to 4.1 arcsec) against about 90 2MASS neighbours in 16 photos from 2017 to 2019. We fitted one lens, one lens with the Earth's motion, and one lens passing two source stars.

## Results
| Date | 3.4 micron | 4.6 micron | 2.15 micron |
| --- | --- | --- | --- |
| 27 June 2017 | | | 0.10 +/- 0.02 |
| September 2017 | 0.28 | 0.29 | |
| Early March 2018 | 2.28 | 2.19 | |
| 5 April 2018 | | | 1.12 +/- 0.04 |
| 11 May 2018 | | | 0.58 +/- 0.04 |
| September 2018 | 0.14 | 0.11 | |
| 2019 (three nights) | 0.04 | 0.04 | 0.00 +/- 0.01 |

Fitting NEOWISE alone forecasts VISTA rises of 0.13, 1.26, 0.64 and 0.62 mag. VISTA measured 0.10, 1.12, 0.58 and 0.53, within the 95 percent ranges or at their edge.

DECam shows nothing at the star's place in r or i (fainter than about 22 in i). A visible star 0.6 arcsec away (Gaia DR3 5935607763281500800) is a different object. The infrared colours match a reddened giant with no dust excess out to 8 micron.

The same search over 278 lights that came and went returned the known lens Gaia22bpl, and five more single, colourless peaks with too few visits to judge (see the table in the code folder).

## Discussion
An outburst usually changes colour and leaves dust or a slow tail. None is seen, but only a spectrum can settle it. No telescope caught the climb between September 2017 and March 2018, so the top may have been higher. A Milky Way model gives a lens of about 0.2 Suns (0.1 to 0.6), most likely an ordinary dim star. If the two-source model is right, that weight does not hold. A lens with a companion was not tested.

## Acknowledgements
This publication makes use of data products from NEOWISE, a project of the Jet Propulsion Laboratory/California Institute of Technology, funded by NASA, and from 2MASS, a joint project of the University of Massachusetts and IPAC/Caltech, funded by NASA and the NSF. It is based on data products created from observations collected at the European Organisation for Astronomical Research in the Southern Hemisphere under ESO programme 198.B-2004.
