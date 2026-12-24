---
id: vhs-j031747-662947-ngc1313-red-variable
name: "VHS J031747.74-662947.0 in NGC 1313"
short_description: "A very red, very luminous star in the galaxy NGC 1313 whose red light swings more than tenfold"
claim: "Large-amplitude long-period variable candidate at the top of the giant branch in NGC 1313: the star at RA 49.449283, Dec -66.496438 (Hubble Source Catalog v3 79141081; Spitzer source SSTSL2 J031747.81-662946.8) had r = 23.46 +/- 0.21 in February 2016, r = 20.89 in January and February 2019, r = 23.27 +/- 0.15 from October 2023 to January 2024, below 23.4 (3 sigma) in January to March 2024, r = 22.18 +/- 0.05 in December 2024 to February 2025 and r = 22.99 +/- 0.20 in October 2025. In i it swung from 20.05 to 21.67. A star 0.91 arcsec away, fitted at the same time, stayed near r = 22.4 throughout. None of 481 other red stars in the galaxy changed as much between the 2013-2019 and 2023-24 stacks. Hubble saw it in 2004 with V - I = 3.36 (AB). At 4.3 Mpc it reached about M_i = -8.2. We found no earlier report that it varies. The period is not measured and there is no spectrum."
claim_type: "new behaviour of a catalogued source (candidate)"
status: candidate
kind: variable-star-candidate
uat:
  - "Long period variable stars"
  - "Red supergiant stars"
  - "Asymptotic giant branch stars"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/vhs-j031747-662947-ngc1313-red-variable/bright.webp"
      label: "DECam r, January 2019"
    - src: "findings/assets/vhs-j031747-662947-ngc1313-red-variable/faint.webp"
      label: "VST r, 7 January 2024"
  fov_arcsec: 14
  survey: auto
  blink_surveys: null
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 49.449283
  dec_deg: -66.496438
  epoch_mjd: null
identifiers:
  - "VHS J031747.74-662947.0"
  - "HSC v3 79141081"
  - "SSTSL2 J031747.81-662946.8"
  - "NGC_1313-388"
summary_rows:
  - label: brightest
    value: "r = 20.89, Jan to Feb 2019"
    dim: "nine DECam photos, five nights"
  - label: faintest
    value: "r fainter than 23.4 (3 sigma), Jan to Mar 2024"
    dim: "four VST photos; i = 21.67 then, so not gone"
  - label: colour
    value: "V - I = 3.36 (AB)"
    dim: "Hubble, 27 May 2004"
  - label: control
    value: "0 of 481 other red stars changed as much"
    dim: "largest other loss 64%, against 84%"
  - label: what it needs
    value: "a spectrum and monthly i photos"
    dim: "to give its type and its period"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Flux (1 = AB magnitude 22.5)"
    invert_y: false
    series:
      - label: "Star, r"
        color: "#C0392B"
        style: points
        points: [[2003.956, 0.70, 0.06], [2016.160, 0.45, 0.13], [2016.160, 0.41, 0.13], [2016.160, 0.37, 0.13], [2019.008, 4.12, 0.10], [2019.008, 4.45, 0.09], [2019.011, 4.58, 0.08], [2019.013, 4.39, 0.12], [2019.013, 4.45, 0.11], [2019.013, 4.43, 0.11], [2019.147, 4.47, 0.10], [2019.147, 4.33, 0.10], [2019.147, 4.31, 0.10], [2023.750, 0.06, 0.44], [2023.791, 0.70, 0.12], [2023.887, 0.05, 0.28], [2023.906, 0.58, 0.24], [2023.928, 0.54, 0.13], [2023.980, -0.15, 0.49], [2023.983, 2.04, 0.72], [2024.016, 0.31, 0.13], [2024.063, -0.18, 0.30], [2024.085, 0.40, 0.31], [2024.107, 0.17, 0.15], [2024.164, -0.06, 0.24], [2024.799, 0.61, 0.22], [2024.832, 0.85, 0.14], [2024.860, 0.94, 0.13], [2024.879, 0.56, 0.33], [2024.917, 1.23, 0.12], [2024.947, 1.29, 0.21], [2024.980, 1.33, 0.11], [2024.999, 1.36, 0.13], [2025.022, 1.59, 0.21], [2025.107, 1.49, 0.25], [2025.797, 0.64, 0.12], [2026.014, 0.06, 0.38], [2026.077, 0.10, 0.69], [2026.197, -0.10, 0.69]]
      - label: "Star, i"
        color: "#7B3F00"
        style: points
        points: [[2007.561, 4.82, 0.15], [2019.008, 9.13, 0.10], [2019.011, 10.26, 0.11], [2019.024, 8.94, 0.12], [2019.024, 10.15, 0.14], [2019.024, 10.63, 0.15], [2019.024, 9.10, 0.11], [2023.750, 4.24, 0.36], [2023.887, 3.39, 0.26], [2023.906, 3.17, 0.29], [2023.980, 2.78, 0.56], [2023.983, 1.71, 0.80], [2024.063, 2.77, 0.58], [2024.085, 2.45, 0.48], [2024.164, 1.39, 0.49], [2024.879, 2.49, 0.66], [2024.980, 5.18, 0.23], [2025.022, 4.36, 0.33], [2025.107, 5.38, 0.53], [2025.802, 3.23, 0.24], [2025.816, 3.88, 0.13]]
      - label: "Neighbour 0.9 arcsec away, r"
        color: "#4C6A92"
        style: points
        points: [[2003.956, 1.06, 0.04], [2016.160, 1.27, 0.12], [2016.160, 1.18, 0.12], [2016.160, 1.17, 0.12], [2019.008, 0.85, 0.09], [2019.008, 0.83, 0.08], [2019.011, 0.85, 0.07], [2019.013, 0.83, 0.12], [2019.013, 0.69, 0.10], [2019.013, 0.91, 0.11], [2019.147, 1.08, 0.09], [2019.147, 1.09, 0.10], [2019.147, 1.09, 0.10], [2023.750, 1.11, 0.45], [2023.791, 1.27, 0.11], [2023.887, 1.51, 0.26], [2023.906, 0.79, 0.25], [2023.928, 0.88, 0.12], [2023.980, 1.28, 0.52], [2023.983, -0.78, 0.72], [2024.016, 1.00, 0.12], [2024.063, 1.43, 0.29], [2024.085, 1.60, 0.31], [2024.107, 1.22, 0.14], [2024.164, 0.98, 0.23], [2024.799, 1.23, 0.21], [2024.832, 0.94, 0.14], [2024.860, 1.14, 0.12], [2024.879, 1.31, 0.30], [2024.917, 1.17, 0.11], [2024.947, 1.05, 0.20], [2024.980, 1.00, 0.10], [2024.999, 1.07, 0.12], [2025.022, 0.93, 0.21], [2025.107, 0.71, 0.25], [2025.797, 0.68, 0.10], [2026.014, 1.65, 0.27], [2026.077, 0.52, 0.54], [2026.197, 0.17, 0.52]]
reproduce:
  command: "python3 findings/code/vhs-j031747-662947-ngc1313-red-variable/analyze.py"
  files:
    - path: findings/code/vhs-j031747-662947-ngc1313-red-variable/analyze.py
      label: "Seasonal means and the comparison with other red stars"
    - path: findings/code/vhs-j031747-662947-ngc1313-red-variable/brightness_history.csv
      label: "Every brightness measurement, with the neighbour and the control ratio of each photo"
    - path: findings/code/vhs-j031747-662947-ngc1313-red-variable/comparison_red_stars.csv
      label: "482 red stars of NGC 1313, 2013-2019 against 2023-24"
    - path: findings/code/vhs-j031747-662947-ngc1313-red-variable/psf_fit.py
      label: "Star-shape fit used on every photo"
    - path: findings/code/vhs-j031747-662947-ngc1313-red-variable/scene_fit.py
      label: "Joint fit of the star and its neighbours at their Hubble positions (needs the downloaded photos)"
    - path: findings/code/vhs-j031747-662947-ngc1313-red-variable/eso_photos.py
      label: "Download, position solving and fit of the raw ESO photos"
  repo: null
  data_inputs: "DECam photos (Legacy Surveys DR10 and single exposures); ESO VST stack and raw OmegaCAM, FORS1 and FORS2 photos; Hubble Source Catalog v3; Las Cumbres Observatory archive"
credit:
  observed_by: "DECam, ESO VST and VLT, Hubble, Las Cumbres Observatory, VISTA, Spitzer, NEOWISE"
  measured_by: "Derek Gathright with Claude (star-shape fits to archival photos); Hubble Source Catalog"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter vanished-star hunt"
data:
  survey: "DECam Legacy Surveys, ESO archive (VST, VLT), Hubble, Las Cumbres"
  release: "Legacy Surveys DR10; public ESO photos to 26 October 2025; Las Cumbres photos to December 2026"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: every finding, by name and position"
    - "VizieR: the 262 catalogue tables whose sky coverage includes the star, each queried alone (all answered)"
    - "VSX; Gaia DR3 and DR4 (the star is not in Gaia)"
    - "Transient Name Server copy and Rochester supernova list"
    - "Maravelias et al. 2026 (J/A+A/709/A218); Khan 2017 Spitzer list; SPIRITS variables (arXiv 1901.07179), which did not cover NGC 1313; NGC 1313 Cepheids (arXiv 1602.07841, abstract: 26 Cepheids of 3 to 14 days)"
    - "Web search; SIMBAD and NED did not answer"
  result: "Catalogued only as a point source (Hubble, VISTA, Spitzer). Maravelias et al. 2026 give a machine label of luminous blue variable at probability 0.45 from Spitzer colours alone, which its very red Hubble colour does not support. No report of variability was found."
reported_to: "Star Hunter; no astronomical authority yet"
---

## Plain-language summary
A very cool, very bright star in the galaxy NGC 1313, about 14 million light years away, gave more than ten times as much red light in early 2019 as in 2016 or in late 2023. It faded further to spring 2024 and then grew brighter again by early 2025. It has not vanished: it still shines in near-infrared light. The best guess is a huge star that slowly swells and shrinks.

## Introduction
The coolest and most luminous giants pulsate over a year or more, and molecules in their outer layers can block most of their red light at minimum. O'Grady et al. 2020 (arXiv 2008.06563) described a dozen such stars in the Magellanic Clouds like HV 2112, whose V light swings by more than 2.5 magnitudes, and suggested that they may be super-AGB stars, close to the mass limit for core collapse. SPIRITS found luminous infrared variables in other galaxies, but NGC 1313 was not among them.

## Methods
In a search for vanished stars we compared DECam pictures of 2013-2019 with a VST stack of 2023-24 in ten southern galaxies. This star lost 84% of its red light. We then fitted the star and its neighbours, at their Hubble positions, in single photos from DECam, VST, FORS and Las Cumbres. Up to 40 steady red stars tie the photos to one scale.

## Results

| Season | r | i |
| --- | --- | --- |
| Dec 2003 | 22.88 +/- 0.11 | |
| Jul 2007 | | 20.79 |
| Feb 2016 | 23.46 +/- 0.21 | |
| Jan-Feb 2019 | 20.89 +/- 0.01 | 20.05 |
| Oct 2023 to mid Jan 2024 | 23.27 +/- 0.15 | 21.17 |
| late Jan to Mar 2024 | > 23.4 | 21.67 +/- 0.15 |
| Dec 2024 to Feb 2025 | 22.18 +/- 0.05 | 20.76 |
| Oct 2025 | 22.99 +/- 0.20 | 21.07 |

Hubble measured V = 24.64 and I = 21.28 (AB) on 27 May 2004. The swing is larger in r than in i, as expected when molecular bands deepen in a cooling star.

**Is it the camera?** The neighbour 0.91 arcsec away stayed near r = 22.4. Of 481 other red stars, the middle 95% ran from a 15% gain to a 26% loss, and the largest loss was 64%.

## Discussion
A failed supernova is ruled out, since the star came back. A single eruption does not fit well either, because the star was seen in 2003-07, before the 2019 peak, and rose again in 2024-25. A quasar would not be this red or have its infrared colours. A pulsating star of this brightness in our own Galaxy would lie about two million light years away, far outside it.

**What we cannot say.** Long gaps leave the period unmeasured. The 2019 maximum was about three times brighter in r than the 2025 one, so the pulses are uneven or dust plays a part. The type (red supergiant or super-AGB star) needs a spectrum. The raw ESO photos were fitted without flat-fielding: steady stars scatter by 10 to 30% in them, and the FORS filters differ slightly from the others. Las Cumbres photos of 2026 are too shallow to detect the star in r.
