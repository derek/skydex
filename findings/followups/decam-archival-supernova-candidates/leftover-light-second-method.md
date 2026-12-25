---
parent: decam-archival-supernova-candidates
id: leftover-light-second-method
title: "A second method also finds light left at DGB01-001 more than a year after its peak"
kind: follow-up
author: "Derek Gathright (@derek), with Claude (Anthropic)"
date: "2026-12-25"
summary: "We repeated James Guillochon's test for late light with a different subtraction method. Light is left at the event's place in r and i on 17 December 2015 and in z on 13 February 2016. A VST photo adds a new point: g = 22.65 on 16 February 2015."
evidence:
  - label: "17 December 2015"
    value: "r 0.59 ± 0.08 nanomaggy, i 0.39 ± 0.12, g 0.24 ± 0.06. None of 18, 23 and 37 control positions near similar galaxies is as bright."
  - label: "13 February 2016"
    value: "z 1.10 ± 0.34 nanomaggy. None of 27 control positions is as bright."
  - label: "Stricter error"
    value: "Quiet-season photos scatter by 0.19 (r), 0.08 (i), 0.14 (g) and 0.23 (z) at the same spot. With the larger error in each band, the excess is 3.1σ, 3.2σ, 1.7σ and 3.3σ."
  - label: "New point, 16 February 2015"
    value: "g 0.87 ± 0.13 nanomaggy (g = 22.65 ± 0.17), VST ATLAS, 91 rest-frame days after 13 October 2014."
  - label: "Dwarf galaxy at the spot"
    value: "None seen to r = 24.4 and i = 24.5 (3σ), about absolute magnitude −16.8 at redshift 0.373. A smaller one is still possible."
  - label: "Spectrum of the galaxy"
    value: "None found in DESI DR1, NED, SIMBAD or the ESO archive. Euclid DR1 does not cover this place."
images:
  figure: findings/followups/decam-archival-supernova-candidates/assets/leftover-light-second-method/figure.webp
  figure_caption: "Top: late photos minus photos of 2017 and 2018, 11″ wide. Bottom: the same test on every photo; diamonds are the late ones."
reproduce:
  command: "python3 findings/followups/decam-archival-supernova-candidates/code/leftover-light-second-method/late_light.py"
  data_inputs: "Python 3 with numpy, scipy, pandas, astropy and requests. The script downloads public DECam chips and one catalogue file from Legacy Surveys DR10; vst_photos.py adds two VST photos from the ESO archive."
  files:
    - path: findings/followups/decam-archival-supernova-candidates/code/leftover-light-second-method/late_light.py
      label: "Repeats the late-light test and the chip-edge test"
    - path: findings/followups/decam-archival-supernova-candidates/code/leftover-light-second-method/leftover_light.csv
      label: "Every photo, its result and its controls"
    - path: findings/followups/decam-archival-supernova-candidates/code/leftover-light-second-method/chip_edge_test.csv
      label: "Brightness of faint sources against chip position"
    - path: findings/followups/decam-archival-supernova-candidates/code/leftover-light-second-method/vst_photos.py
      label: "Same test on the two VST photos"
    - path: findings/followups/decam-archival-supernova-candidates/code/leftover-light-second-method/vst_photos.csv
      label: "Results for the two VST photos"
---

## Why we looked again

[James Guillochon's follow-up](https://skydex.org/decam-archival-supernova-candidates#followup-hydrogen-rich-superluminous-test) found possible light at DGB01-001 more than a year after the event, and gave clear reasons for caution. The question, the dates and the idea of testing similar galaxies are his. We measured the same photos in another way.

## Late light

He matched the sharpness of two photos with a fitted kernel. We used no fit. We blurred each photo with the star shape of the other, then subtracted. Planted test stars came back at the right brightness.

- The excess is there against each of three separate reference photos in every band.
- It lies about 0.3 arcsec from the 2014 position and 1.8 arcsec from the galaxy's centre.
- He saw a leftover at the galaxy's centre in r. We see none that matters (−0.12 nanomaggy).
- He had no clear detection in i. Ours is 0.39 ± 0.12, against his 0.25 ± 0.17, so the two agree.

**What stays open.** These are the same photos, so this tests the method and not the camera. The g result is not decisive: a photo of December 2016 shows as much (0.26). In r, photos of September 2014 and December 2016 also read about 0.25 higher than those of 2017 and 2018. We found no other usable DECam photo from that winter: of nine more exposures listed near this place between February 2015 and February 2016, eight miss the spot, and the ninth, in Y, is too shallow.

**Brightness.** At redshift 0.373 the r light is near absolute magnitude −18, about 5% of the peak, 313 rest-frame days after 13 October 2014. The light is weaker in i than in r and z. Broad hydrogen lines would do that, because Hβ falls in r and Hα in z at this redshift. The errors are too large to claim it, but it is a reason to favour the hydrogen-rich reading.

## A new point in February 2015

The public VST ATLAS survey took a g photo of this place on 16 February 2015. Neither study had used it. The same method gives g = 22.65 ± 0.17, 52 days after the last DECam g photo (g = 21.6). As a check, it gives 3.31 ± 0.32 nanomaggy for the VST r photo of 20 September 2014, against 3.03 ± 0.21 in the finding.

## 30 September 2014

The earlier follow-up finds our g-band point 8 to 9% too bright because of the calibration near the chip's edge. We could not reproduce that in the Legacy Surveys version of the photo. There, 31 faint sources near the same edge are 1.9 ± 1.5% too bright, and our second method gives 8.26 ± 0.07 nanomaggy against 8.21 before. He may have used another version of the photo, which we could not download. Until that is settled, treat this point as uncertain by up to 9%.

## A correction to the finding

The finding labelled the photo of 17 December 2015 "gone". That was wrong: a trace is probably left. We changed the label.

Claude did the analysis and the drafting.
