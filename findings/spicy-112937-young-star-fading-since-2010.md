---
id: spicy-112937-young-star-fading-since-2010
name: "SPICY 112937"
short_description: "A young star in Cygnus whose visible light sank first, followed by the glow of its warm dust"
claim: "The young star candidate SPICY 112937 (2MASS J20340633+4137310), in the Cygnus X region, has faded for well over a decade. In visible light it went from r = 19.8 (mean of 2003 to 2006) to 20.95 in 2010 and 22.97 in about 2017, and z fell by 3.0 mag. At 3.4 and 4.6 um it was still at its old level in May 2010 (11.59 and 10.71), when z had already dropped by 2 mag. It then fell to 13.57 and 12.18 by 2014, and to about 15.6 and 14.2 in 2023 and 2024, so 2.5% and 4% of that light is left. SPHEREx saw no recovery in 2025 and 2026. Ordinary dust that explains the red fade would dim 3.4 and 4.6 um by only about 0.2 mag. The cause may be thick dust that covered the star and then its warm inner disc, or an inner disc that drained or cooled. No spectrum is known to us."
claim_type: "new behaviour of a catalogued young star candidate (candidate)"
status: candidate
kind: young-stellar-object-variable-event
uat:
  - "Young stellar objects"
  - "Protoplanetary disks"
  - "Circumstellar dust"
  - "Variable stars"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-25"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/spicy-112937-young-star-fading-since-2010/i-2003.webp"
      label: "SDSS i light, 2003"
    - src: "findings/assets/spicy-112937-young-star-fading-since-2010/i-2010-2014.webp"
      label: "Pan-STARRS i light, 2010 to 2014"
    - src: "findings/assets/spicy-112937-young-star-fading-since-2010/i-2020.webp"
      label: "ZTF i light, 2020"
  fov_arcsec: 40
  survey: auto
  blink_surveys: ["dss2"]
  scale_label: null
  figure: "findings/assets/spicy-112937-young-star-fading-since-2010/summary.webp"
  figure_caption: "Near-red photos of 2003, 2010 to 2014 and 2020; brightness by year in visible and infrared light; light by colour at four times."
coords:
  ra_deg: 308.526373
  dec_deg: 41.625310
  epoch_mjd: null
identifiers:
  - "SPICY 112937"
  - "2MASS J20340633+4137310"
  - "UGPS J203406.33+413731.0"
  - "IPHAS J203406.33+413731.1"
  - "WISEA J203406.34+413731.1"
  - "SSTCYGXC G080.5693+00.8443"
  - "PS1 157953085264340937"
  - "TIC 63456817"
summary_rows:
  - label: red light
    value: "r 19.78 (2003 to 2006), 20.95 (2010), 22.97 (about 2017), 22.5 to 22.9 (2019 to 2025)"
    dim: "SDSS, IPHAS, UVEX, Pan-STARRS, Subaru, ZTF"
  - label: near-red light
    value: "z 17.37 (2003), 19.40 (2010), 20.40 (about 2017)"
  - label: "3.4 um"
    value: "11.59 (May 2010), 13.57 (2014), 14.99 (late 2017), about 15.6 (2023 to 2024)"
    dim: "4.0 mag lost, 2.5% left"
  - label: "4.6 um"
    value: "10.71 (May 2010), 12.18 (2014), 13.24 (late 2017), about 14.2 (2023 to 2024)"
    dim: "3.45 mag lost, 4% left"
  - label: order
    value: "visible light first, dust glow later"
    dim: "in 2010, z was already 2.0 mag down and 4.6 um unchanged since Spitzer, about 2007"
  - label: no return
    value: "fainter than J 17.5, H 16.6, K 15.3, 3.4 um 14.2 and 4.6 um 13.3 in 2025 to 2026"
    dim: "SPHEREx, compared with three empty spots"
  - label: dust test
    value: "ordinary dust allows about 0.2 mag at 3.4 and 4.6 um; 3.4 and 2.5 were seen by late 2017"
  - label: control
    value: "390 neighbours in visible light and 810 in NEOWISE; median change at most 0.04 mag"
    dim: "no neighbour lost more than 1 mag at both 3.4 and 4.6 um"
  - label: how unusual
    value: "1 of 168 other strongly variable young stars lost as much at both 3.4 and 4.6 um from 2014 to 2024"
  - label: what it needs
    value: "a deep near-infrared image or spectrum, and its brightness from 5 to 30 um"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Magnitude"
    invert_y: true
    series:
      - label: "red light, r (AB)"
        color: "#D55E00"
        style: points
        points: [[2003.497, 19.54], [2003.718, 20.05], [2004.606, 19.77], [2006.551, 19.77], [2010.627, 20.95], [2011.638, 21.38], [2013.590, 21.35], [2017.700, 22.97], [2019.570, 22.54], [2020.507, 22.53], [2022.563, 22.91], [2025.563, 22.79]]
      - label: "near-red light, i (AB)"
        color: "#8A4F7D"
        style: points
        points: [[2003.497, 18.32], [2003.718, 18.70], [2004.606, 18.41], [2010.596, 19.75], [2011.635, 20.00], [2013.592, 20.95], [2017.700, 21.20], [2020.542, 21.21]]
      - label: "near-red light, z (AB)"
        color: "#666666"
        style: points
        points: [[2003.497, 17.21], [2003.718, 17.53], [2010.646, 19.40], [2011.368, 19.60], [2012.657, 19.36], [2013.446, 19.85], [2017.700, 20.40]]
      - label: "3.4 um, WISE and NEOWISE"
        color: "#0072B2"
        style: points
        points: [[2010.400, 11.59], [2014.395, 13.57], [2014.883, 13.83], [2015.385, 13.82], [2015.867, 14.30], [2016.382, 14.09], [2016.854, 14.47], [2017.387, 14.08], [2017.844, 14.99], [2018.384, 14.70], [2018.832, 14.88], [2019.381, 14.74], [2019.829, 14.78], [2020.387, 14.69], [2020.833, 15.26], [2021.384, 15.20], [2021.830, 15.13], [2022.381, 15.13], [2022.828, 15.32], [2023.386, 15.19], [2023.832, 15.64], [2024.383, 15.56]]
      - label: "4.6 um, WISE and NEOWISE"
        color: "#009E73"
        style: points
        points: [[2010.400, 10.71], [2014.395, 12.18], [2014.883, 12.29], [2015.385, 12.31], [2015.867, 12.77], [2016.382, 12.68], [2016.854, 12.86], [2017.387, 12.66], [2017.844, 13.24], [2018.384, 13.26], [2018.832, 13.38], [2019.381, 13.19], [2019.829, 13.30], [2020.387, 13.23], [2020.833, 13.68], [2021.384, 13.74], [2021.830, 13.68], [2022.381, 13.81], [2022.828, 13.65], [2023.386, 13.68], [2023.832, 14.32], [2024.383, 14.00]]
reproduce:
  command: "python3 findings/code/spicy-112937-young-star-fading-since-2010/recheck.py"
  files:
    - path: findings/code/spicy-112937-young-star-fading-since-2010/recheck.py
      label: "Recomputes the numbers from the tables beside it"
    - path: findings/code/spicy-112937-young-star-fading-since-2010/star_history.csv
      label: "Every brightness of the star used here, 1998 to 2025, with its source"
    - path: findings/code/spicy-112937-young-star-fading-since-2010/fade_by_colour.csv
      label: "Fade by colour, and what ordinary dust would do"
    - path: findings/code/spicy-112937-young-star-fading-since-2010/light_by_colour.csv
      label: "Light by colour at four times"
    - path: findings/code/spicy-112937-young-star-fading-since-2010/star_ztf_by_year.csv
      label: "The star in ZTF photos, by year"
    - path: findings/code/spicy-112937-young-star-fading-since-2010/star_ztf_by_photo.csv
      label: "The star in ZTF, photo by photo"
    - path: findings/code/spicy-112937-young-star-fading-since-2010/star_spherex_limits.csv
      label: "SPHEREx limits, 2025 to 2026, with three empty spots"
    - path: findings/code/spicy-112937-young-star-fading-since-2010/star_spherex_by_image.csv
      label: "The star and the empty spots in each SPHEREx image"
    - path: findings/code/spicy-112937-young-star-fading-since-2010/neighbour_stars_visible.csv
      label: "Neighbour stars, 2003 to 2017, in visible light"
    - path: findings/code/spicy-112937-young-star-fading-since-2010/neighbour_stars_wise.csv
      label: "Neighbour stars in NEOWISE, 2014 to 2024"
    - path: findings/code/spicy-112937-young-star-fading-since-2010/other_variable_young_stars.csv
      label: "Change of 168 other strongly variable young stars"
    - path: findings/code/spicy-112937-young-star-fading-since-2010/closer_look_26_tables.py
      label: "Builds the tables"
    - path: findings/code/spicy-112937-young-star-fading-since-2010/closer_look_26_figures.py
      label: "Draws the pictures"
    - path: findings/code/spicy-112937-young-star-fading-since-2010/fit_wise_pictures.py
      label: "Downloads and fits the NEOWISE pictures"
    - path: findings/code/spicy-112937-young-star-fading-since-2010/fit_ztf_photos.py
      label: "Fits the star in ZTF photos"
    - path: findings/code/spicy-112937-young-star-fading-since-2010/fit_spherex_images.py
      label: "Fits the star in SPHEREx images"
    - path: findings/code/spicy-112937-young-star-fading-since-2010/hunt3.py
      label: "Catalogue readers and the fitting code"
  repo: null
  data_inputs: "SDSS, Pan-STARRS, IPHAS and UVEX (IGAPS), 2MASS, UKIDSS, UKIRT, Spitzer, WISE and Subaru catalogues (VizieR); NEOWISE single exposures; ZTF photos; SPHEREx images"
credit:
  observed_by: "SDSS, Pan-STARRS, INT (IGAPS), Subaru, ZTF, 2MASS, UKIRT, Spitzer, WISE/NEOWISE, SPHEREx"
  measured_by: "Survey catalogues; fits on NEOWISE, ZTF and SPHEREx pictures by the finders"
  found_by: "The star is in several lists of young stars. Its long fade: Derek Gathright (@derek), with Claude (Anthropic), in Star Hunter vanishedstar hunts"
data:
  survey: "SDSS, Pan-STARRS, IGAPS, Subaru, ZTF, 2MASS, UKIDSS, Spitzer, WISE/NEOWISE, SPHEREx"
  release: "SDSS DR12; Pan-STARRS DR1 and DR2; ZTF to 2025; NEOWISE to 2024; SPHEREx quick release, 2025 to 2026"
  usage_rules: "Public archival data; cite each survey"
known_check:
  date: "2026-12-25"
  sources:
    - "Skydex: every finding, by position and name"
    - "SIMBAD (mirror): young star candidate, one paper"
    - "VizieR: 362 catalogue tables, and VSX"
    - "Gaia Science Alerts"
    - "arXiv 2501.03929, 2503.13971 and 2601.21013: not in their text"
    - "OpenAlex, Zenodo and web searches by name"
    - "NED: only as an infrared source without a type"
    - "Not checked: Gaia DR4, and the per-star tables that go with arXiv 2501.03929 and 2503.13971"
  result: "The star is catalogued as a young star candidate with a disc. No report of the fade was found."
reported_to: "Star Hunter report 231; no astronomical authority yet"
---

## Plain-language summary
Young stars are surrounded by a disc of gas and dust, and the inner part of the disc glows in infrared light. This young star has been fading for well over ten years. First its visible light sank, while the warm dust still glowed as before. Then the glow went down too, step by step, until only a few percent was left. Something may be covering the star and then its inner disc, or the inner disc itself may be going away.

## Introduction
SPICY 112937 is listed as a young star with a disc, in the crowded Cygnus X region. Many young stars flicker or dim for months. A fade that lasts more than a decade and takes both the star and almost all of its warm dust glow is much rarer. The order of events helps to tell the causes apart.

## Methods
The star came from a comparison of Spitzer (about 2007) with NEOWISE (2024). We collected its brightness from public catalogues since 1998. We fitted it in stacked NEOWISE pictures for each visit from 2014 to 2024, because it became too faint for the single-exposure list. We also fitted it in 100 ZTF photos and in SPHEREx images of 2025 and 2026, together with empty spots nearby. The ZTF photos are a sample of those available, not all of them. Visible magnitudes are on the AB system, the others on the Vega system.

## Results
- **Visible light went first.** By 2010 it was 1.2 mag down in r and 2.0 mag in z.
- **The dust glow was still steady then.** In May 2010 the 4.6 um light was the same as in about 2007. Pan-STARRS saw the z light already 2 mag down in the same weeks.
- **Then the glow fell in steps,** between 2010 and 2014, in 2017 and in late 2020.
- **No return.** SPHEREx shows nothing at the old brightness. Its limits are looser than the last NEOWISE values.
- **Controls.** Neighbours stayed level in visible and infrared light.

## Discussion
**Ordinary thin dust in front: excluded as the only cause.** It would dim 4.6 um by about 0.2 mag, and 3.45 was seen.

**Thick dust: possible, and our best guess.** Dust raised from a warped or lifted disc could cover the star first and the warm inner disc later. The small visible light left over would then be light scattered around the cover. Covering the glow with ordinary dust would need about 70 mag of visual extinction.

**The inner disc drained or cooled: possible.** Then the star itself should stay visible, unless dust covers it too.

**Only less gas falling onto the star: unlikely.** The star's own near-red light fell by 3 mag as well.

**A measuring fault: unlikely.** Several telescopes agree and neighbours stayed level.

**Weak points.** There is no spectrum. A bright star lies 40 arcsec away and faint ones about 7 arcsec away. The Subaru and Spitzer dates are approximate. The last infrared values have errors of 0.13 to 0.23 mag.

## Open questions
- Is the star still shining behind a cover? A deep K-band image or spectrum could show it.
- Where did the energy go? If dust absorbs it, the star should glow at 5 to 30 um.
- Will the light return, as it does when a clump of dust moves on?
