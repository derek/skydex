---
id: ngc-2363-v1-eruption-ended
name: "NGC 2363-V1"
short_description: "A giant star's eruption that began around 1993 ended between November 2006 and March 2010"
claim: "The luminous blue variable NGC 2363-V1, in the galaxy NGC 2366 (3.44 Mpc), began a giant eruption around 1993. Its published brightness stops in 2005. Archival Hubble images show it still bright in November 2006 (F814W = 18.29, F555W = 18.28, AB) and far fainter in March 2013 (F814W = 20.55) and October 2015 (F814W = 21.35, F555W = 20.85): 6% of the F814W light and 9% of the F555W light of 2006 were left. Pan-STARRS images rule out the eruption level by March 2010. In 2023 the star was fainter still at 336 and 438 nm than in 2013. It is still there, and blue. So the eruption lasted between 13 and 17 years. No spectrum after the end is known to us."
claim_type: "new behaviour of a known star (candidate)"
status: candidate
kind: luminous-blue-variable-eruption
uat:
  - "Luminous blue variable stars"
  - "Massive stars"
  - "Eruptive variable stars"
  - "Stellar mass loss"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-31"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/ngc-2363-v1-eruption-ended/near-infrared-2006.webp"
      label: "Hubble F814W, November 2006"
    - src: "findings/assets/ngc-2363-v1-eruption-ended/near-infrared-2013.webp"
      label: "Hubble F814W, March 2013"
    - src: "findings/assets/ngc-2363-v1-eruption-ended/near-infrared-2015.webp"
      label: "Hubble F814W, October 2015"
  fov_arcsec: 6
  survey: auto
  scale_label: "6\" across, same brightness scale"
  figure: "findings/assets/ngc-2363-v1-eruption-ended/then-and-now.webp"
  figure_caption: "Hubble images in three colours at three dates, 6 arcsec wide, north up, east left. Each row has one brightness scale. Streaks in the 2001 images are cosmic rays."
coords:
  ra_deg: 112.181195
  dec_deg: 69.189969
  epoch_mjd: null
identifiers:
  - "NGC 2363-V1"
  - "[DRR96] NGC 2363 V1"
summary_rows:
  - label: near-infrared light
    value: "F814W 18.29 (2006.86), 20.55 (2013.18), 21.35 (2015.77)"
    dim: "AB, Hubble; 6% left"
  - label: green light
    value: "F547M 17.7 to 18.0 (1996 to 2001); F555W 18.28 (2006.86), 20.85 (2015.77); F547M 20.39 (2013.18)"
    dim: "AB, Hubble; 9% left in F555W"
  - label: near-ultraviolet light
    value: "F336W 17.9 (1998 to 2001), 19.92 (2013.18), 20.63 (2023.17)"
  - label: before the eruption
    value: "V fainter than 21.5 in 1991 to 1992"
    dim: "Drissen, Roy & Robert 1997"
  - label: end of the eruption
    value: "after 11 November 2006, before 26 March 2010"
    dim: "Pan-STARRS z: 5 ± 16 uJy above the later level, where 166 uJy was lost between 2006 and 2015 in F814W"
  - label: control
    value: "41 neighbours within 20 arcsec: the largest loss was 25%, the median change 8%"
  - label: what it needs
    value: "a spectrum"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Magnitude (AB)"
    invert_y: true
    series:
      - label: "green, F547M and F555W"
        color: "#1B7F5C"
        style: points
        points: [[1996.019, 17.99], [1998.164, 17.68], [1998.930, 17.78], [1999.850, 17.92], [2000.130, 17.90], [2001.040, 17.91], [2001.320, 17.92], [2006.860, 18.28], [2013.180, 20.39], [2015.770, 20.85]]
      - label: "near infrared, F814W"
        color: "#B8432F"
        style: points
        points: [[2006.860, 18.29], [2013.180, 20.55], [2015.770, 21.35]]
      - label: "near ultraviolet, F336W"
        color: "#4B57B8"
        style: points
        points: [[1998.164, 17.88], [1998.930, 17.85], [1999.850, 17.92], [2000.130, 17.94], [2001.040, 17.89], [2001.320, 17.94], [2013.180, 19.92], [2023.170, 20.63]]
reproduce:
  command: "python3 findings/code/ngc-2363-v1-eruption-ended/recheck.py"
  files:
    - path: findings/code/ngc-2363-v1-eruption-ended/recheck.py
      label: "Recomputes the numbers from the tables beside it"
    - path: findings/code/ngc-2363-v1-eruption-ended/v1_hubble_brightness.csv
      label: "The star in every Hubble image used, 1996 to 2023, with image names"
    - path: findings/code/ngc-2363-v1-eruption-ended/v1_panstarrs_differences.csv
      label: "Pan-STARRS single images of 2010 to 2012 against later ones"
    - path: findings/code/ngc-2363-v1-eruption-ended/neighbour_stars.csv
      label: "Neighbour stars, 2006 and 2015"
    - path: findings/code/ngc-2363-v1-eruption-ended/hst.py
      label: "Downloads Hubble images and measures stars"
    - path: findings/code/ngc-2363-v1-eruption-ended/measure.py
      label: "Lines up the images, corrects the apertures, compares Pan-STARRS images"
  repo: null
  data_inputs: "Hubble Advanced Products (single visit mosaics) from MAST: programmes 6096, 7391, 8403, 8601, 8769, 8781, 10605, 13041, 14149, 17151; Pan-STARRS1 single-epoch warp images"
credit:
  observed_by: "NASA/ESA Hubble Space Telescope; Pan-STARRS1"
  measured_by: "The finders, on public images"
  found_by: "The star and its eruption: Drissen, Roy & Robert 1997 (ApJ 474, L35). The end of the eruption: Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter vanishedstar hunt"
data:
  survey: "Hubble (WFPC2, ACS, WFC3), Pan-STARRS1 3Pi"
  release: "Hubble Advanced Products, read 31 December 2026; Pan-STARRS DR2"
  usage_rules: "Public archival data; cite MAST and each programme"
known_check:
  date: "2026-12-31"
  sources:
    - "Skydex: every finding, by position and name"
    - "SIMBAD (mirror): the 1996 to 2025 papers on the star, by title"
    - "Pustilnik & Perepelitsyna 2025 (A&A 695, L7): says no light curve after 2005 is published, and that neither the length of the eruption nor what followed is known"
    - "James et al. 2016 (ApJ 816, 40), who took the 2013 images: describe the eruption as under way (last part of the paper not read)"
    - "Oey et al. 2023 (ApJ 958, L10): marks the star in a far-ultraviolet image, says nothing of an end"
    - "VizieR: 311 catalogue tables; VSX; a copy of the Transient Name Server list; Gaia DR3"
    - "Web searches by name"
  result: "The star and its eruption are well known. No report of its end was found."
reported_to: "Star Hunter report 239; no astronomical authority yet"
---

## Plain-language summary
Some of the heaviest stars go through eruptions in which they shine many times brighter and throw off gas. The most famous one is Eta Carinae, in the 1840s. In the mid 1990s astronomers caught such an eruption in a small galaxy about 11 million light-years away. The published record stops around 2005, with the star still bright. Archived Hubble images show what came next. The star was still bright in late 2006. By 2013 it was down to about an eighth of that light, and it went on fading. It survived the eruption and is still there.

## Introduction
NGC 2363-V1 is one of very few giant eruptions of a luminous blue variable followed with modern telescopes, and it happened in a galaxy poor in heavy elements. How long such eruptions last bears on how much mass a star loses. A 2025 paper on a similar star, DDO68-V1, noted that neither the length of this eruption nor its aftermath was known.

## Methods
The star came out of an automatic comparison of old and new Hubble images of 182 nearby galaxies. We measured it in 26 Hubble images in a 0.12 arcsec aperture. Isolated stars in each image gave the correction to total light. Broad-band images of 2000, where the star is overexposed, were left out. Images from Pan-STARRS were matched in sharpness and scale to later ones and subtracted. All magnitudes are AB.

## Results
- **Bright until late 2006.** The green light was within about 0.6 mag of its 1998 peak.
- **Down by early 2010.** Pan-STARRS saw no excess in March and October 2010.
- **Slow fading since.** F814W fell another 0.8 mag from 2013 to 2015, and F336W 0.7 mag from 2013 to 2023.
- **Near its old level.** At 20.85 in 2015 it is close to the limit of 21.5 set before the eruption.
- **Still blue.** In 2013, F336W was brighter than F814W by 0.6 mag.

## Discussion
**A measuring fault: excluded.** The fall shows in three cameras and in every colour, and 41 neighbours stayed level.

**A foreground star or a different star: excluded.** The place agrees to a few hundredths of an arcsec, and it is the same blue star with strong hydrogen light in 2013.

**Dust alone: unlikely.** Dust would redden the star, and it stayed blue. A part of the fade could still be dust.

**The star got hotter and shifted its light to the far ultraviolet: possible in part.** With a simple blackbody, the total light also fell, from about 1.5 to 0.3 million Suns. That is a rough figure, because a very hot star hides most of its light from these filters.

**Weak points.** There are no images between November 2006 and March 2010, so the shape of the fall is unknown. The March 2010 limit rests on a single Pan-STARRS image. WFPC2 brightnesses carry a scale error of about 0.2 mag.

## Open questions
- What is the star now? A spectrum would show whether its wind has thinned and how hot it is.
- Did it fall quickly or slowly? Other telescopes may have caught NGC 2366 between 2006 and 2010.
- Is there a shell of new dust? Infrared images could show it.
