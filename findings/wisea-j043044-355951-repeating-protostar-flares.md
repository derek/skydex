---
id: wisea-j043044-355951-repeating-protostar-flares
name: "WISEA J043044.23+355951.0 (SSTgbs J0430442+355951)"
short_description: "A buried baby star in the California Cloud that flared in 2017 and 2022 and is brightening again in 2026"
claim: "Candidate repeating accretion bursts: the listed Class I protostar SSTgbs J0430442+355951 rose from 26 to 216 mJy at 4.6 um in 2017, fell back to 28 mJy, rose to 250 mJy in 2022, and rose again from 82 to 187 mJy between February and August 2026. From 2 to 5 um the 2026 rise is a nearly even 2.3 to 2.8 times, which clearing dust alone does not explain. The flares are 4 to 5 years apart, but a strict period is not established. The star's variability and its 2017 flare were already published; the 2022 and 2026 flares are the new part. No resolved spectrum exists."
claim_type: "new behaviour of a catalogued variable (candidate)"
status: candidate
kind: young-stellar-object-variable-event
uat:
  - "Protostars"
  - "Young stellar objects"
  - "Eruptive variable stars"
  - "Stellar accretion"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/wisea-j043044-355951-repeating-protostar-flares/wise-2014.webp"
      label: "WISE 4.6 um, February 2014 (quiet)"
    - src: "findings/assets/wisea-j043044-355951-repeating-protostar-flares/wise-2017.webp"
      label: "WISE 4.6 um, September 2017 (flare)"
    - src: "findings/assets/wisea-j043044-355951-repeating-protostar-flares/wise-2020.webp"
      label: "WISE 4.6 um, February 2020 (quiet)"
    - src: "findings/assets/wisea-j043044-355951-repeating-protostar-flares/wise-2022.webp"
      label: "WISE 4.6 um, September 2022 (flare)"
  fov_arcsec: 90
  survey: auto
  blink_surveys: ["unwise", "2mass", "dss2"]
  scale_label: null
  figure: "findings/assets/wisea-j043044-355951-repeating-protostar-flares/spectrum.webp"
  figure_caption: "SPHEREx spectrum before and during the 2026 rise. The gap is about the same in every colour, and ices cut deep dips."
coords:
  ra_deg: 67.684309
  dec_deg: 35.9975
  epoch_mjd: null
identifiers:
  - "WISEA J043044.23+355951.0"
  - "SSTgbs J0430442+355951"
  - "IRAS 04274+3553"
  - "PN PM 1-13"
summary_rows:
  - label: first flare
    value: "26 to 216 mJy at 4.6 um, September 2017"
    dim: "8 times; already published (Park et al. 2021)"
  - label: second flare
    value: "28 to 250 mJy, 2022"
    dim: "9 times; back to 64 mJy by February 2024"
  - label: third flare
    value: "82 to 187 mJy, February to August 2026"
    dim: "SPHEREx; may still be rising"
  - label: colour
    value: "2.3 times brighter at 2.2 um, 2.3 at 4.5 um"
    dim: "clearing dust would give 4 to 6 times at 2.2 um"
  - label: ices
    value: "deep dips at 3.0 um (water) and 4.27 um (carbon dioxide)"
    dim: "as deep during the 2026 rise as before it, within the scatter"
  - label: control
    value: "neighbour star steady to 0.01 mag in SPHEREx (W2 6.51 to 6.52)"
    dim: "WISE gives 6.53 for the same star"
  - label: how common
    value: "11 of 167 other strongly variable young stars flared this much at least twice"
    dim: "NEOWISE, 2014 to 2024, rises above 1.5 mag"
  - label: what it needs
    value: "a near-infrared spectrum now, during the flare"
    dim: "about 4.6 mJy near 2.3 um in August 2026"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Brightness at 4.6 um (mJy)"
    invert_y: false
    series:
      - label: "WISE and NEOWISE"
        color: "#0B6E99"
        style: points
        points: [[2010.15, 19.9], [2010.68, 27.2], [2014.16, 26.7], [2014.68, 27.0], [2015.14, 20.4], [2015.67, 24.7], [2016.12, 31.0], [2016.68, 43.6], [2017.13, 141.6], [2017.67, 216.4], [2018.11, 165.0], [2018.68, 48.8], [2019.1, 38.1], [2019.67, 28.1], [2020.11, 28.3], [2020.67, 36.0], [2021.11, 75.5], [2021.68, 103.2], [2022.1, 225.6], [2022.67, 250.4], [2023.11, 164.7], [2023.67, 78.5], [2024.11, 63.5]]
      - label: "SPHEREx, averaged over the same band"
        color: "#C2410C"
        style: points
        points: [[2025.66, 83.0], [2026.14, 81.5], [2026.67, 186.6]]
reproduce:
  command: "python3 findings/code/wisea-j043044-355951-repeating-protostar-flares/verify.py"
  files:
    - path: findings/code/wisea-j043044-355951-repeating-protostar-flares/verify.py
      label: "Recomputes the quoted numbers from the tables"
    - path: findings/code/wisea-j043044-355951-repeating-protostar-flares/pick_history.csv
      label: "Brightness history, WISE and SPHEREx"
    - path: findings/code/wisea-j043044-355951-repeating-protostar-flares/pick_spherex_readings.csv
      label: "SPHEREx readings, with neighbour stars and empty spots"
    - path: findings/code/wisea-j043044-355951-repeating-protostar-flares/pick_spectrum.csv
      label: "The SPHEREx spectrum before and during the 2026 rise"
    - path: findings/code/wisea-j043044-355951-repeating-protostar-flares/control_histories.csv
      label: "NEOWISE histories of 168 variable young stars"
    - path: findings/code/wisea-j043044-355951-repeating-protostar-flares/rhythm_test_168_young_stars.csv
      label: "The rhythm test on those stars"
    - path: findings/code/wisea-j043044-355951-repeating-protostar-flares/nursery_patches.csv
      label: "The 356 patches searched"
    - path: findings/code/wisea-j043044-355951-repeating-protostar-flares/bright_spots_1176.csv
      label: "Spots brighter than WISE predicts"
    - path: findings/code/wisea-j043044-355951-repeating-protostar-flares/regions.py
      label: "The nursery regions"
    - path: findings/code/wisea-j043044-355951-repeating-protostar-flares/base17.py
      label: "Reads NEOWISE year 11"
    - path: findings/code/wisea-j043044-355951-repeating-protostar-flares/aw17.py
      label: "Reads AllWISE"
    - path: findings/code/wisea-j043044-355951-repeating-protostar-flares/erupt.py
      label: "Reads the public NEOWISE copy"
    - path: findings/code/wisea-j043044-355951-repeating-protostar-flares/s3list.py
      label: "Lists the SPHEREx pictures"
    - path: findings/code/wisea-j043044-355951-repeating-protostar-flares/s3pos.py
      label: "Reads picture positions and dates"
    - path: findings/code/wisea-j043044-355951-repeating-protostar-flares/scan.py
      label: "Finds sources in one SPHEREx picture"
    - path: findings/code/wisea-j043044-355951-repeating-protostar-flares/runscan.py
      label: "Runs the scan"
    - path: findings/code/wisea-j043044-355951-repeating-protostar-flares/weed17.py
      label: "Removes false brightenings"
    - path: findings/code/wisea-j043044-355951-repeating-protostar-flares/conf17.py
      label: "Second look in other pictures"
    - path: findings/code/wisea-j043044-355951-repeating-protostar-flares/ser17.py
      label: "Follows each spot through 2025-26"
    - path: findings/code/wisea-j043044-355951-repeating-protostar-flares/show17.py
      label: "Ranks the changes"
    - path: findings/code/wisea-j043044-355951-repeating-protostar-flares/nw.py
      label: "NEOWISE history of one spot"
    - path: findings/code/wisea-j043044-355951-repeating-protostar-flares/ctl.py
      label: "Histories of the comparison stars"
    - path: findings/code/wisea-j043044-355951-repeating-protostar-flares/cut17.py
      label: "SPHEREx cut-outs of one spot"
    - path: findings/code/wisea-j043044-355951-repeating-protostar-flares/s3cut.py
      label: "Reads part of one SPHEREx picture"
    - path: findings/code/wisea-j043044-355951-repeating-protostar-flares/sp15.py
      label: "Fits the star with its neighbours"
    - path: findings/code/wisea-j043044-355951-repeating-protostar-flares/hunt3.py
      label: "Helpers"
    - path: findings/code/wisea-j043044-355951-repeating-protostar-flares/pics17.py
      label: "WISE pictures"
  repo: null
  data_inputs: "AllWISE and NEOWISE-R single exposures, SPHEREx level 2 pictures (NASA/IPAC IRSA, public AWS copies); young-star list J/ApJ/920/132 (VizieR)"
credit:
  observed_by: "WISE and NEOWISE (NASA), SPHEREx (NASA), Spitzer Gould Belt survey"
  measured_by: "Derek Gathright with Claude (SPHEREx photometry and the comparisons); WISE brightnesses are from the survey's lists"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter eruptingstar hunt"
data:
  survey: "AllWISE, NEOWISE-R, SPHEREx"
  release: "NEOWISE 2014 to 2024; SPHEREx pictures of August 2025 to October 2026"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: every finding, by name and position"
    - "AAVSO VSX and the published list of outbursting young stars (OYCAT): not listed"
    - "The 230 VizieR tables with a source at the position (Harvard copy)"
    - "Papers on variable protostars, searched for its names: arXiv 2107.10751, 2312.05753, 2312.10827, 2501.03929, 2503.13971, 2601.21013, 2604.15089, 2605.13189, 2605.19413"
    - "Couldn't check: SIMBAD"
  result: "A Class I protostar of the Auriga-California cloud (Broekhoven-Fiene et al. 2014, arXiv 1402.6329). Park et al. 2021 (arXiv 2107.10751) call it an irregular variable and plot its 2017 brightening. No report of the 2022 and 2026 flares or of a repeat was found."
reported_to: "Star Hunter report 218; no astronomical authority yet"
---

## Plain-language summary
A baby star buried in the California Cloud keeps flaring up. In infrared light it became about 8 times brighter in 2017, faded, became 9 times brighter in 2022, and faded again. In August 2026 it was rising once more. Growing stars may flare like this when a lump of gas falls onto them. The first flare was already known. The repeats seem to be unreported, and the present one can be watched as it happens.

## Introduction
Young stars gather part of their gas in bursts. A few protostars burst again and again. Repeats matter, because they may point to something that stirs the disc on a schedule, such as a companion, and because the next burst can be planned for. Bursts that last a year or two and return after several years are hard to spot, since few surveys watch in the infrared for that long.

## Methods
We searched 356 sky patches on star nurseries away from the Milky Way's midline. We compared SPHEREx pictures of July to November 2026 (3.8 to 4.4 um) with the last year of NEOWISE and with AllWISE, and kept spots at least 0.9 mag brighter than expected and seen again in other pictures. For this star we then measured all six SPHEREx bands in 280 readings, fitting it together with its neighbours, and took half-yearly medians from WISE.

As a test, the same search picked up three events that were already known: a 2026 nova in Scutum, the young star Gaia21bkw, and the 2026 outburst of 2MASS J16001844-2230114.

## Results
| When | 4.6 um (mJy) |
| --- | --- |
| 2010 | 20 to 27 |
| 2014 to 2015 | 26 |
| September 2017 | 216 |
| 2019 to 2020 | 28 |
| September 2022 | 250 |
| February 2024 | 64 |
| August 2025 | 83 |
| February 2026 | 82 |
| August 2026 | 187 |

**An earlier bright spell.** The Spitzer list gives 123 mJy at 4.5 um, over four times the quiet level. We could not find the exact date, so it is not on the plot.

**The rhythm.** The two WISE flares peak 5 years apart. A single wave of 1,815 days explains 85% of the 2014 to 2024 changes. Random wandering light curves match that about once in 700 tries. That is not proof: we looked at many stars, and one other young star of 167, in Orion, has a similar rhythm.

## Discussion
- **Bursts of infalling gas fit best.** The star is a listed protostar with deep ices, and it brightened by about the same factor from 2 to 5 um.
- **Clearing dust alone fits badly.** Matching 2.3 times at 4.5 um would need 4 to 6 times at 2.2 um; 2.3 was seen. In WISE, 3.4 and 4.6 um also change together (slope 1.05). Light scattered around the dust could soften this test.
- **A pulsating old giant fits badly.** The spectrum has deep ices, and the star sits in a dense clump.
- **It is not a clock.** The wave fitted to 2010 to 2024 forecast 8.0 mag for August 2026. SPHEREx found 7.4, and also a brighter star than forecast in 2025. So the gap to the third flare is probably shorter than five years.

## Left out
The third flare's peak has not been seen, so we quote no height or date for it. An old label as a possible planetary nebula (PN PM 1-13) does not fit the protostar evidence.
