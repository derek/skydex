---
id: four-fading-blue-stars-m83-ngc6946-ic5332
name: "Four very bright blue stars that faded in M83, NGC 6946 and IC 5332 (J133703.38-295437.9 and three more)"
batch_count: 4
short_description: "Hubble saw four very bright blue stars fade by 80 to 92%; two show the light of a luminous blue variable"
claim: "Archival Hubble images show four very luminous blue stars that lost much of their F814W light and are still there: J133703.38-295437.9 in M83 (19.2 in 2010, 21.1 in 2026), J133708.06-295435.5 in M83 (19.1 in 2012, 20.9 in 2026), J203519.41+601045.7 in NGC 6946 (21.2 in 2010, 23.2 in 2019) and J233425.69-360651.0 in IC 5332 (20.6 in 2001, 23.3 in 2020). The two in M83 are listed as star clusters, which cannot fade like this. Archival MUSE spectra exist for two: the first M83 star shows strong broad hydrogen emission and Fe II lines, and the IC 5332 star shows strong hydrogen and [N II] 5755 emission. They may be luminous blue variables after an outburst. That is a candidate reading, not a proven one."
claim_type: "candidate"
status: candidate
kind: luminous-blue-variable-candidates
uat:
  - "Luminous blue variable stars"
  - "Massive stars"
  - "Emission line stars"
  - "Variable stars"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-31"
viewer: figure
images:
  cutouts:
    - src: "findings/assets/four-fading-blue-stars-m83-ngc6946-ic5332/m83-1-2010.webp"
      label: "J133703.38-295437.9, Hubble F814W, 2010"
    - src: "findings/assets/four-fading-blue-stars-m83-ngc6946-ic5332/m83-1-2026.webp"
      label: "J133703.38-295437.9, Hubble F814W, 2026"
  fov_arcsec: 4
  survey: auto
  figure: "findings/assets/four-fading-blue-stars-m83-ngc6946-ic5332/four-stars.webp"
  figure_caption: "Each row: one star in F814W then and now (4 arcsec wide, one brightness scale per row), and its brightness by year in three colour groups."
coords:
  ra_deg: 204.264081
  dec_deg: -29.910516
  epoch_mjd: null
identifiers:
  - "J133703.38-295437.9"
  - "J133708.06-295435.5"
  - "J203519.41+601045.7"
  - "J233425.69-360651.0"
  - "Gaia DR3 6175799381192662528"
  - "Gaia DR3 6175799415551578240"
summary_rows:
  - label: "J133703.38-295437.9, M83"
    value: "F814W 20.5 (1995), 21.0 (2004), 19.2 (2010), 20.0 (2012), 21.1 (2026)"
    dim: "listed as cluster n5236-258; MUSE 2017: broad H-alpha, equivalent width about 79 Å, Fe II"
  - label: "J133708.06-295435.5, M83"
    value: "F814W 20.7 (1995), 19.9 (2004), 19.7 (2010), 19.1 (2012), 20.9 (2026)"
    dim: "listed as cluster n5236-262; no spectrum"
  - label: "J203519.41+601045.7, NGC 6946"
    value: "F814W 21.2 (2010), 23.1 (2018), 23.2 (2019)"
    dim: "bright in the H-alpha filter in 2019; no spectrum"
  - label: "J233425.69-360651.0, IC 5332"
    value: "F814W 20.6 (2001), 23.3 (2020)"
    dim: "MUSE 2018: strong H-alpha and [N II] 5755; listed as an H II region"
  - label: control
    value: "neighbours stayed level (median change at most 2%); 0 of 278 in NGC 6946 fell below half"
    dim: "M83 fields: 3 of 266 and 4 of 358; IC 5332: 5 of 57"
  - label: what they need
    value: "spectra now, and new images"
reproduce:
  command: "python3 findings/code/four-fading-blue-stars-m83-ngc6946-ic5332/recheck.py"
  files:
    - path: findings/code/four-fading-blue-stars-m83-ngc6946-ic5332/recheck.py
      label: "Recomputes the numbers from the tables beside it"
    - path: findings/code/four-fading-blue-stars-m83-ngc6946-ic5332/four_stars_hubble_brightness.csv
      label: "The four stars in every Hubble image used, 1995 to 2026, with image names"
    - path: findings/code/four-fading-blue-stars-m83-ngc6946-ic5332/neighbour_stars.csv
      label: "Neighbour stars, old and new images"
    - path: findings/code/four-fading-blue-stars-m83-ngc6946-ic5332/muse_spectra.csv
      label: "The two MUSE spectra"
    - path: findings/code/four-fading-blue-stars-m83-ngc6946-ic5332/hst.py
      label: "Downloads Hubble images and measures stars"
    - path: findings/code/four-fading-blue-stars-m83-ngc6946-ic5332/measure.py
      label: "Lines up the images, corrects the apertures, takes the spectra"
    - path: findings/code/four-fading-blue-stars-m83-ngc6946-ic5332/muse.py
      label: "Reads the part of a MUSE cube around a star"
  repo: null
  data_inputs: "Hubble Advanced Products (single visit mosaics) from MAST; ESO MUSE cubes ADP.2017-05-24T19:54:10.563 and ADP.2018-09-08T01:00:45.449"
credit:
  observed_by: "NASA/ESA Hubble Space Telescope; ESO VLT/MUSE (PHANGS-MUSE for IC 5332)"
  measured_by: "The finders, on public images and spectra"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter vanishedstar hunt. The two M83 sources are in the cluster list of Larsen 2004 (A&A 416, 537); the glow at the IC 5332 star is in the PHANGS-MUSE lists"
data:
  survey: "Hubble (WFPC2, ACS, WFC3), ESO VLT/MUSE"
  release: "Hubble Advanced Products and ESO Phase 3, read 31 December 2026"
  usage_rules: "Public archival data; cite MAST, ESO and each programme"
known_check:
  date: "2026-12-31"
  sources:
    - "Skydex: every finding, by position and name (m83-ngc-4449-bright-stars-that-changed holds other stars in M83)"
    - "SIMBAD (mirror): two star clusters in M83, an H II region in IC 5332, nothing in NGC 6946"
    - "VizieR tables near each star; VSX; a copy of the Transient Name Server list; Gaia DR3"
    - "Della Bruna et al. 2022: list of Wolf-Rayet stars in M83, neither star is in it"
    - "Web searches for luminous blue variables in the three galaxies"
  result: "Known as sources, not as fading stars. The first M83 star is also listed as a yellow supergiant candidate (Tranin 2025). No report of the fades was found."
reported_to: "Star Hunter report 239; no astronomical authority yet"
---

## Plain-language summary
A few of the heaviest stars, called luminous blue variables, are unstable. They swell and brighten for years, then shrink back. We compared old and new Hubble images of nearby galaxies and found four very bright blue stars that faded a lot. All four are still there. Two were on lists of star clusters, but a cluster of thousands of stars cannot lose most of its light in 15 years. Older spectra of two of the stars show glowing gas close around them, as unstable giant stars have.

## Introduction
Only a few dozen such stars are known outside our neighbourhood, and outbursts are seldom seen from start to end. Hubble's archive now covers up to 30 years, enough to look for them.

## Methods
An automatic comparison of 1,021 pairs of Hubble images in 182 galaxies flagged very bright stars that lost at least 75% of their light. The two M83 stars were added from the same check with other image pairs. We removed cosmic rays, moving foreground stars and badly lined-up images, and looked at each survivor. Brightness is in a 0.12 arcsec aperture, corrected to total light with isolated stars. Magnitudes are AB.

## Results
- **M83, first star.** It rose fivefold between 2004 and 2010 and was back at its old level in 2026. In 2017 it had broad hydrogen emission and Fe II lines at 5018 and 5317 Å.
- **M83, second star.** It rose slowly from 1995 to 2012 and then fell. In 2012 it had a strong Balmer jump, like a warm supergiant.
- **NGC 6946.** It lost 84% from 2010 to 2019 and stands out in the hydrogen filter.
- **IC 5332.** It lost about 92% from 2001 to 2020. In 2018 its spectrum showed strong hydrogen, He I and [N II] 5755, a sign of dense gas rich in nitrogen.

## Discussion
**Measuring fault: excluded for all four.** The fades show in several images, and neighbours stayed level.

**Star clusters: excluded for the two in M83.** A cluster cannot vary like this. A star inside a small cluster remains possible.

**Supernovae or novae: unlikely.** The stars stayed bright for years and are still there.

**Foreground stars: unlikely.** None moved, and the two spectra have the speeds of their galaxies.

**Luminous blue variables: our best guess for the first M83 star and the IC 5332 star.** For the other two there is no spectrum.

**Weak points.** The IC 5332 star has only two dates in broad filters. The spectra are not from the bright state. An eruption that ended and a slower change of size cannot be told apart yet.

## Open questions
- What do the spectra look like now?
- Will they brighten again?
- How bright were they before Hubble? Old photographic plates may tell for M83.
