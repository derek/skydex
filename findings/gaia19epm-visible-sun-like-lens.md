---
id: gaia19epm-visible-sun-like-lens
name: "Gaia19epm"
short_description: "A lens moving with a bright Sun-like star (the star or a dim companion) seems to have magnified a far red star in 2019"
claim: "Candidate: the lens of the known microlensing event Gaia19epm (AT 2019sso, peak 21 September 2019) is the visible G 14.1 star at its position, Gaia DR4 2054551245900212096, 650 pc away, or a dim companion bound to it. With the star's own parallax and proper motion, one model fits Gaia and ZTF brightness and Gaia positions (chi-square 2061 for 2106 points). NEOWISE, not used in the fit, rose 46 percent on 21 October 2019 as the model needs. The lens weight from gravity alone is 0.73 Suns (0.56 to 0.94) with flat baselines but 0.39 (0.30 to 0.49) once slow brightness drifts are allowed; the star's light suggests about 0.94, so a lighter companion may be the lens. No high-resolution image exists in the Keck, Gemini, ESO or CADC archives."
claim_type: "candidate, archival photometry and astrometry"
status: candidate
kind: microlensing-lens
uat:
  - "Gravitational microlensing"
  - "Astrometric microlensing effect"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: "findings/assets/gaia19epm-visible-sun-like-lens/cutout.webp"
  cutout_label: "Pan-STARRS i, r, g (N up, E left)"
  fov_arcsec: 40
  survey: auto
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 304.850304
  dec_deg: 33.006723
  epoch_mjd: null
identifiers:
  - "Gaia19epm"
  - "AT 2019sso"
  - "Gaia DR4 2054551245900212096"
  - "TIC 426599296"
summary_rows:
  - label: "near star (the lens)"
    value: "G 14.07, 650 pc"
    dim: "Gaia DR4 parallax 1.535 +/- 0.016 mas"
  - label: "weight from gravity"
    value: "0.39 Suns (0.30 to 0.49)"
    dim: "slow drifts allowed; 0.73 (0.56 to 0.94) with flat baselines"
  - label: "weight from light"
    value: "0.94 Suns"
    dim: "TESS Input Catalog"
  - label: "infrared test"
    value: "+46 and +49 percent"
    dim: "3.4 and 4.6 micron, 21 October 2019; other 20 visits flat"
  - label: "lens size and time"
    value: "3.4 +/- 0.2 mas, 65 d"
    dim: "Einstein radius and crossing time, weight held near 1 Sun"
  - label: "how to settle it"
    value: "far star 140 +/- 11 mas away"
    dim: "position angle 146 deg on 1 January 2027, near equal in infrared"
viewer_data:
  plot:
    mode: timeseries
    x_label: "MJD"
    y_label: "Brighter than usual (%)"
    invert_y: false
    series:
      - label: "Gaia red light"
        color: "#c0392b"
        style: points
        points: [[56962.44, 0.27, 0.42], [56991.6, 0.38, 0.42], [57018.35, -0.23, 0.42], [57018.42, 0.21, 0.41], [57067.41, 0.35, 0.42], [57067.58, 0.23, 0.42], [57067.66, -0.2, 0.42], [57067.83, 0.45, 0.42], [57086.09, 0.4, 0.42], [57086.16, -0.05, 0.42], [57086.34, -0.0, 0.42], [57086.41, -0.06, 0.42], [57128.58, -0.41, 0.42], [57161.56, 0.15, 0.42], [57229.26, -0.02, 0.41], [57229.33, 0.08, 0.41], [57284.95, 0.2, 0.41], [57338.66, -0.36, 0.41], [57338.74, -0.04, 0.42], [57371.22, 0.3, 0.41], [57395.4, -0.12, 0.41], [57395.47, -0.05, 0.42], [57445.96, -0.03, 0.42], [57446.13, -0.66, 0.41], [57467.71, 0.2, 0.41], [57467.89, -0.22, 0.42], [57467.96, 0.37, 0.41], [57505.37, -0.28, 0.43], [57505.45, 0.71, 0.42], [57540.85, -0.15, 0.42], [57561.68, -0.35, 0.41], [57606.79, 0.02, 0.42], [57606.87, -0.49, 0.41], [57616.3, 0.34, 0.43], [57616.37, 0.63, 0.42], [57616.55, 0.13, 0.42], [57660.74, 0.31, 0.41], [57660.81, 0.06, 0.42], [57680.99, -0.38, 0.42], [57714.96, 0.23, 0.41], [57715.03, -0.21, 0.41], [57751.44, -0.13, 0.42], [57751.51, -0.24, 0.41], [57772.77, 0.42, 0.42], [57823.56, -0.04, 0.42], [57823.74, -0.26, 0.41], [57848.57, -0.25, 0.41], [57882.23, 0.67, 0.42], [57919.95, 0.32, 0.41], [57937.7, -0.28, 0.42], [57937.78, -0.01, 0.41], [57983.46, 0.37, 0.41], [57983.64, 1.21, 0.42], [57983.71, -0.0, 0.41], [57993.72, 0.01, 0.41], [57993.89, -0.41, 0.42], [58036.59, -0.06, 0.41], [58036.66, 0.44, 0.41], [58132.37, -0.06, 0.42], [58132.54, 0.34, 0.42], [58132.79, -0.15, 0.41], [58150.8, -0.19, 0.42], [58150.88, 0.31, 0.41], [58151.05, -0.07, 0.41], [58151.13, 0.78, 0.42], [58200.79, -0.65, 0.42], [58200.86, -0.4, 0.41], [58228.54, 0.08, 0.41], [58228.61, -0.02, 0.41], [58258.78, 0.07, 0.42], [58258.85, -0.18, 0.41], [58298.74, -0.03, 0.41], [58298.81, 0.08, 0.41], [58313.74, 0.28, 0.42], [58313.82, -0.1, 0.41], [58359.68, -0.73, 0.41], [58371.76, -0.25, 0.41], [58371.93, -0.24, 0.42], [58412.63, -0.25, 0.41], [58412.71, 0.22, 0.41], [58438.7, 0.09, 0.41], [58513.67, -0.39, 0.42], [58513.84, 0.03, 0.42], [58513.92, -0.36, 0.42], [58514.09, 0.12, 0.42], [58514.17, 0.24, 0.42], [58530.85, -0.12, 0.41], [58530.93, 0.34, 0.42], [58531.18, 0.1, 0.42], [58577.91, -0.05, 0.42], [58608.33, 0.33, 0.42], [58608.4, 0.38, 0.41], [58677.28, 2.54, 0.42], [58677.35, 2.33, 0.42], [58699.38, 5.34, 0.42], [58699.45, 5.11, 0.42], [58699.63, 5.38, 0.42], [58717.4, 11.24, 0.42], [58717.47, 10.54, 0.42], [58717.65, 10.26, 0.42], [58717.72, 11.7, 0.42], [58765.22, 16.18, 0.43], [58765.3, 17.36, 0.42], [58795.27, 8.42, 0.42], [58820.81, 4.8, 0.42], [58860.41, 1.36, 0.42], [58860.48, 1.94, 0.42]]
      - label: "NEOWISE 3.4 micron"
        color: "#1F5FA8"
        style: points
        points: [[56789.14, 1.27, 0.95], [56970.78, 1.6, 0.87], [57152.25, 0.53, 0.93], [57329.87, 1.0, 0.97], [57517.98, -0.85, 0.98], [57688.93, 0.81, 0.95], [57882.09, -0.48, 0.9], [58050.33, 0.25, 0.72], [58249.0, 0.53, 0.76], [58413.23, -1.39, 0.78], [58613.48, 1.93, 1.18], [58777.32, 45.85, 1.04], [58977.55, 0.12, 1.01], [59141.89, 0.07, 1.12], [59344.85, -0.76, 1.36], [59508.48, -0.07, 1.11], [59708.96, -0.21, 0.91], [59872.81, -0.57, 0.76], [60073.31, -0.94, 0.76], [60237.16, -0.76, 0.83], [60440.06, -2.66, 1.04]]
      - label: "Lens model, Gaia red light"
        color: "#e08a7d"
        style: line
        points: [[56799.5, 0.0], [56874.5, 0.0], [56949.5, 0.0], [57024.5, 0.0], [57099.5, 0.0], [57174.5, 0.0], [57249.5, 0.0], [57324.5, 0.0], [57399.5, 0.0], [57474.5, 0.0], [57549.5, 0.0], [57624.5, 0.0], [57699.5, 0.0], [57774.5, 0.0], [57849.5, 0.0], [57924.5, 0.0], [57999.5, 0.0], [58074.5, 0.0], [58149.5, 0.0], [58224.5, 0.0], [58299.5, 0.01], [58374.5, 0.02], [58449.5, 0.04], [58457.5, 0.05], [58465.5, 0.05], [58473.5, 0.05], [58481.5, 0.06], [58489.5, 0.06], [58497.5, 0.07], [58505.5, 0.07], [58513.5, 0.08], [58521.5, 0.08], [58529.5, 0.09], [58537.5, 0.1], [58545.5, 0.11], [58553.5, 0.13], [58561.5, 0.14], [58569.5, 0.16], [58577.5, 0.19], [58585.5, 0.22], [58593.5, 0.26], [58601.5, 0.31], [58609.5, 0.37], [58617.5, 0.44], [58625.5, 0.54], [58633.5, 0.67], [58641.5, 0.83], [58649.5, 1.05], [58657.5, 1.34], [58665.5, 1.72], [58673.5, 2.24], [58681.5, 2.94], [58689.5, 3.89], [58697.5, 5.19], [58705.5, 6.95], [58713.5, 9.31], [58721.5, 12.36], [58729.5, 15.96], [58737.5, 19.38], [58745.5, 21.23], [58753.5, 20.62], [58761.5, 18.2], [58769.5, 15.26], [58777.5, 12.56], [58785.5, 10.34], [58793.5, 8.56], [58801.5, 7.14], [58809.5, 6.0], [58817.5, 5.07], [58825.5, 4.3], [58833.5, 3.65], [58841.5, 3.1], [58849.5, 2.62], [58857.5, 2.21], [58865.5, 1.86], [58873.5, 1.55], [58881.5, 1.29], [58889.5, 1.07], [58897.5, 0.88], [58905.5, 0.73], [58913.5, 0.6], [58921.5, 0.49], [58929.5, 0.41], [58937.5, 0.33], [58945.5, 0.28], [58953.5, 0.23], [58961.5, 0.19], [58969.5, 0.16], [58977.5, 0.14], [58985.5, 0.12], [58993.5, 0.1], [59001.5, 0.09], [59009.5, 0.07], [59017.5, 0.07], [59025.5, 0.06], [59033.5, 0.05], [59041.5, 0.05], [59049.5, 0.04], [59057.5, 0.04], [59065.5, 0.03], [59073.5, 0.03], [59081.5, 0.03], [59089.5, 0.03], [59097.5, 0.02], [59099.5, 0.02], [59174.5, 0.01], [59249.5, 0.01], [59324.5, 0.0], [59399.5, 0.0], [59474.5, 0.0], [59549.5, 0.0], [59624.5, 0.0], [59699.5, 0.0], [59774.5, 0.0], [59849.5, 0.0], [59924.5, 0.0], [59999.5, 0.0], [60074.5, 0.0], [60149.5, 0.0], [60224.5, 0.0], [60299.5, 0.0], [60374.5, 0.0], [60449.5, 0.0]]
      - label: "Lens model, 3.4 micron"
        color: "#7fa6d6"
        style: line
        points: [[56799.5, 0.0], [56874.5, 0.0], [56949.5, 0.0], [57024.5, 0.0], [57099.5, 0.0], [57174.5, 0.0], [57249.5, 0.0], [57324.5, 0.0], [57399.5, 0.0], [57474.5, 0.0], [57549.5, 0.0], [57624.5, 0.0], [57699.5, 0.0], [57774.5, 0.0], [57849.5, 0.0], [57924.5, 0.0], [57999.5, 0.01], [58074.5, 0.01], [58149.5, 0.01], [58224.5, 0.02], [58299.5, 0.04], [58374.5, 0.09], [58449.5, 0.16], [58457.5, 0.17], [58465.5, 0.18], [58473.5, 0.19], [58481.5, 0.21], [58489.5, 0.22], [58497.5, 0.24], [58505.5, 0.26], [58513.5, 0.28], [58521.5, 0.31], [58529.5, 0.34], [58537.5, 0.37], [58545.5, 0.41], [58553.5, 0.47], [58561.5, 0.53], [58569.5, 0.6], [58577.5, 0.69], [58585.5, 0.8], [58593.5, 0.94], [58601.5, 1.12], [58609.5, 1.33], [58617.5, 1.61], [58625.5, 1.97], [58633.5, 2.43], [58641.5, 3.04], [58649.5, 3.83], [58657.5, 4.88], [58665.5, 6.29], [58673.5, 8.18], [58681.5, 10.73], [58689.5, 14.21], [58697.5, 18.94], [58705.5, 25.37], [58713.5, 33.99], [58721.5, 45.13], [58729.5, 58.27], [58737.5, 70.74], [58745.5, 77.51], [58753.5, 75.25], [58761.5, 66.41], [58769.5, 55.68], [58777.5, 45.85], [58785.5, 37.72], [58793.5, 31.23], [58801.5, 26.06], [58809.5, 21.91], [58817.5, 18.52], [58825.5, 15.71], [58833.5, 13.34], [58841.5, 11.32], [58849.5, 9.58], [58857.5, 8.08], [58865.5, 6.78], [58873.5, 5.66], [58881.5, 4.71], [58889.5, 3.9], [58897.5, 3.22], [58905.5, 2.65], [58913.5, 2.18], [58921.5, 1.79], [58929.5, 1.48], [58937.5, 1.22], [58945.5, 1.01], [58953.5, 0.84], [58961.5, 0.71], [58969.5, 0.59], [58977.5, 0.5], [58985.5, 0.43], [58993.5, 0.37], [59001.5, 0.31], [59009.5, 0.27], [59017.5, 0.24], [59025.5, 0.21], [59033.5, 0.18], [59041.5, 0.16], [59049.5, 0.15], [59057.5, 0.13], [59065.5, 0.12], [59073.5, 0.11], [59081.5, 0.1], [59089.5, 0.09], [59097.5, 0.09], [59099.5, 0.08], [59174.5, 0.05], [59249.5, 0.03], [59324.5, 0.02], [59399.5, 0.01], [59474.5, 0.01], [59549.5, 0.0], [59624.5, 0.0], [59699.5, 0.0], [59774.5, 0.0], [59849.5, 0.0], [59924.5, 0.0], [59999.5, 0.0], [60074.5, 0.0], [60149.5, 0.0], [60224.5, 0.0], [60299.5, 0.0], [60374.5, 0.0], [60449.5, 0.0]]
reproduce:
  command: "cd findings/code/gaia19epm-visible-sun-like-lens && python3 gaia19epm_lens.py"
  files:
    - path: findings/code/gaia19epm-visible-sun-like-lens/gaia19epm_lens.py
      label: "Refits everything and prints the main numbers (under a minute)"
    - path: findings/code/gaia19epm-visible-sun-like-lens/light_points.csv
      label: "Gaia and ZTF brightness used"
    - path: findings/code/gaia19epm-visible-sun-like-lens/gaia_position_points.csv
      label: "Gaia DR4 positions along each scan"
    - path: findings/code/gaia19epm-visible-sun-like-lens/neowise_visits.csv
      label: "NEOWISE, one row per visit"
    - path: findings/code/gaia19epm-visible-sun-like-lens/field_control.csv
      label: "150 other stars tried as the lens"
    - path: findings/code/gaia19epm-visible-sun-like-lens/turned_motion.csv
      label: "The star's motion turned to wrong directions"
    - path: findings/code/gaia19epm-visible-sun-like-lens/fake_flares.csv
      label: "Weights recovered from 30 fake flares"
    - path: findings/code/gaia19epm-visible-sun-like-lens/tested_stars.csv
      label: "The 35 events searched"
  repo: null
  data_inputs: "Gaia DR4 epoch photometry and epoch astrometry; ZTF light curves; NEOWISE-R single exposures"
links:
  - label: "Star Hunter report 215, with pictures and tables"
    url: "https://starhunter.fun/result/215"
credit:
  observed_by: "Gaia (ESA, DPAC); ZTF (Palomar); NEOWISE (NASA/JPL-Caltech); Pan-STARRS"
  measured_by: "Gaia DR4, ZTF and NEOWISE catalogues; Derek Gathright with Claude (fits)"
  found_by: "The event was found by Gaia Science Alerts. Derek Gathright (@derek), with Claude (Anthropic), tested the visible star as its lens in a Star Hunter darklens hunt"
data:
  survey: "Gaia, ZTF, NEOWISE"
  release: "Gaia DR4; ZTF public light curves; NEOWISE-R 2014 to 2024"
  usage_rules: "Public archives; acknowledgements below"
known_check:
  date: "2026-12-26"
  sources:
    - "Skydex: every finding searched for the Gaia, TIC and event names; none appears"
    - "Gaia DR4 microlensing list, Gaia alerts and AAVSO VSX: the event is listed, as microlensing"
    - "Gaia DR4 lensing paper (arXiv 2612.04044): in its tables; its fits leave out a visible lens"
    - "ZTF lensing paper (arXiv 2112.07684) and web searches: no work on this lens found"
    - "Keck (NIRC2, OSIRIS, HIRES), Gemini, ESO and CADC archives and ExoFOP, 26 December 2026: no high-resolution image or spectrum"
    - "Couldn't check: SIMBAD (Strasbourg and the South African mirror refused), the live TNS page, MAST search, NOIRLab"
  result: "The event and the star are both catalogued. No report that the star or a companion of it is the lens was found."
reported_to: "Star Hunter report 215 (https://starhunter.fun/result/215); no astronomical authority yet"
---

## Plain-language summary
Gravity bends light, so a star passing in front of another can magnify it. Usually nobody sees the star in front. In September 2019 a bright star like our Sun seemed to brighten by about 14 percent, and more in redder light. The best explanation is that it, or a dim companion travelling with it, passed almost exactly in front of a far red star and magnified that one.

## Introduction
When a lens is a visible star with a measured distance and motion, the flare can be predicted and the star can be weighed. Gaia's own fits do not include light from the lens. We asked which of 35 nearer stars on Gaia's DR4 lensing list could be the lens themselves. This was the clearest.

## Methods
One physical model holds both stars. The near star keeps the parallax and motion that Gaia's positions allow; the far star gets loose limits from its neighbours. The model must match brightness in nine light curves and the wobble of the blended light. The infrared data were looked at only afterwards.

## Results
| Test | Result |
| --- | --- |
| Visible star as the lens | chi-square 2061 for 2106 points |
| Unseen lens, four more free numbers | 2056 |
| Brightness only, without the Earth's motion | worse by 71 |
| Star's motion reversed, brightness only | worse by 350 |
| Other field stars that fit the brightness as well | 3 of 150 |
| NEOWISE 3.4 micron, model against flat | 10 against 644, 21 visits |
| Second look: random Milky Way lenses that copy the brightness as well as the star's prediction | about 1 in 100 |
| Second look: far star moved 15 mas or more from the visible star | worse by 11 to 27 |
| Second look: lens weight with slow drifts allowed | 0.39 Suns (0.30 to 0.49) |
| Second look: fake flares made with 0.94 Suns, fitted the same way | read 0.81 (0.53 to 1.05) |

If the lens is left unseen and free, the flare still lands 5 +/- 2 mas from the visible star. The chance of a similar red star lying that close by luck is about 2 in 100 million.

The far star gives 4 percent of the blue light, 13 percent of the red and about half of the infrared, as a dust-reddened giant would. What is left in the infrared matches a star like the Sun at 650 pc.

## Discussion
The brightness alone would accept a few other stars, so the case rests on position, motion, weight and infrared together. A second look on 26 December 2026 found that the star's brightness drifts slowly (about half a percent per thousand days). With those drifts allowed, the lens weighs 0.39 Suns (0.30 to 0.49) by its gravity, and holding it at the star's 0.94 Suns makes the fit worse by 8 to 11. So the lens may be a dim companion (a red dwarf or white dwarf) that travels with the bright star. Gaia's positions show no orbit wobble, which rules out a dark companion of 0.3 Suns or more with a period from about 2 months to 8 years, except near one year. The far star has never been seen separately.

One image would settle it. The stars separate by 19 mas per year. Adaptive optics in the K band should show two stars of similar brightness 0.14 arcsec apart. If only one is there, this claim is wrong. Spectra of the bright star spread over months would test for a companion.

## Acknowledgements
We acknowledge ESA Gaia, DPAC and the Photometric Science Alerts Team (http://gsaweb.ast.cam.ac.uk/alerts). This work has made use of data from ESA's Gaia mission, processed by DPAC. Based on observations obtained with the Samuel Oschin Telescope at Palomar as part of the Zwicky Transient Facility project. This publication makes use of data products from NEOWISE, a project of JPL/Caltech, funded by NASA.
