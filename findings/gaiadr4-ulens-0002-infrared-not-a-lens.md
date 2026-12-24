---
id: gaiadr4-ulens-0002-infrared-not-a-lens
name: "GaiaDR4-ULENS-0002 (Navysia)"
short_description: "A star listed as gravity-lensed kept glowing in infrared for years, so the lens two papers weighed is likely not there"
claim: "Candidate correction: the 2015 brightening of Gaia DR4 4135677580466393216 (GaiaDR3-ULENS-002, GaiaDR4-ULENS-0002, lens name Navysia) is probably not microlensing. NEOWISE rose 65 percent at 3.4 micron on the day Gaia saw 31 percent (3 September 2015), and was still up 34 percent in March 2016 when Gaia was up 6 percent. Lensing with steady blended light needs a fixed ratio between bands. The excess fades to zero by late 2018. ASAS-SN also puts the optical peak about 50 days before the published lens model. The published lens masses, 0.065 Suns (arXiv 2612.04044) and 0.70 Suns (arXiv 2612.06217), would then not apply. The cause of the flare is unknown."
claim_type: "candidate, reanalysis of archival photometry"
status: candidate
kind: variable-star-candidate
uat:
  - "Gravitational microlensing"
  - "Late-type giant stars"
  - "Eruptive variable stars"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: "findings/assets/gaiadr4-ulens-0002-infrared-not-a-lens/cutout.webp"
  cutout_label: "Pan-STARRS i, r, g (N up, E left)"
  fov_arcsec: 60
  survey: auto
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 258.071717
  dec_deg: -16.867717
  epoch_mjd: null
identifiers:
  - "Gaia DR4 4135677580466393216"
  - "GaiaDR4-ULENS-0002"
  - "GaiaDR3-ULENS-002"
  - "ATO J258.0717-16.8677"
  - "WISEA J171217.21-165203.7"
  - "TIC 434833182"
summary_rows:
  - label: "star"
    value: "G 13.7 giant, about 4 kpc"
    dim: "Gaia DR4 parallax 0.246 +/- 0.012 mas, 5,013 K"
  - label: "3 September 2015"
    value: "+31 percent visible, +65 infrared"
    dim: "Gaia G and NEOWISE 3.4 micron, same day"
  - label: "March 2016"
    value: "+6 percent visible, +34 infrared"
    dim: "visits 6 days apart"
  - label: "neighbour stars"
    value: "17, never more than 2.1 percent"
    dim: "same NEOWISE pictures, 21 visits"
  - label: "extra light"
    value: "4,600 K, then 3,200, then about 2,000"
    dim: "single glowing surface, March 2015 to August 2016"
  - label: "published lens weights"
    value: "0.065 and 0.70 Suns"
    dim: "arXiv 2612.04044 and 2612.06217"
viewer_data:
  plot:
    mode: timeseries
    x_label: "MJD"
    y_label: "Brighter than usual (%)"
    invert_y: false
    series:
      - label: "Gaia, white light"
        color: "#3a3a3a"
        style: points
        points: [[56944.6, 6.7, 1.2], [57075.6, 21.9, 1.2], [57106.2, 37.6, 1.2], [57125.9, 51.8, 1.2], [57268.7, 31.1, 1.2], [57302.7, 21.1, 1.2], [57318.6, 16.0, 1.2], [57451.0, 6.1, 1.2], [57486.9, 5.6, 1.2], [57499.4, 3.5, 1.2], [57596.1, 1.9, 1.2], [57606.2, 0.2, 1.2], [57644.5, 0.1, 1.2], [57778.7, 1.3, 1.2], [57792.3, 1.6, 1.2], [57826.6, 1.4, 1.2], [57968.9, 0.1, 1.2], [57987.8, 0.6, 1.2], [58020.4, -1.8, 1.2], [58152.0, 0.4, 1.2], [58202.2, -1.6, 1.2], [58343.7, -0.2, 1.2], [58368.1, -2.0, 1.2], [58395.9, -1.8, 1.2], [58526.7, -0.1, 1.2], [58577.5, 0.5, 1.2], [58712.6, -0.9, 1.2], [58739.8, -0.4, 1.2], [58764.7, -2.2, 1.2]]
      - label: "ASAS-SN, green light"
        color: "#2a7f9e"
        style: points
        points: [[57055.7, 11.2, 4.5], [57070.6, 19.8, 4.5], [57071.6, 18.5, 4.5], [57073.6, 16.3, 4.5], [57077.6, 13.9, 4.5], [57078.6, 11.0, 4.5], [57080.6, 18.9, 4.5], [57082.6, 14.5, 4.5], [57083.6, 18.3, 4.5], [57103.6, 29.7, 4.5], [57105.6, 27.5, 4.5], [57106.6, 31.6, 4.5], [57108.6, 32.3, 4.5], [57109.6, 35.1, 4.5], [57110.6, 35.5, 4.5], [57112.6, 37.5, 4.5], [57113.6, 36.8, 4.5], [57132.5, 54.7, 4.5], [57136.5, 55.3, 4.5], [57137.5, 52.5, 4.5], [57155.5, 48.6, 4.5], [57161.5, 45.3, 4.5], [57164.5, 38.3, 4.5], [57168.4, 37.9, 4.5], [57173.4, 39.8, 4.5], [57178.4, 27.3, 4.5], [57179.4, 40.9, 4.5], [57184.4, 30.9, 4.5], [57189.4, 31.6, 4.5], [57191.4, 32.1, 4.5], [57194.4, 35.6, 4.5], [57200.3, 27.5, 4.5], [57206.4, 31.6, 4.5], [57209.3, 28.2, 4.5], [57216.3, 33.3, 4.5], [57222.3, 27.1, 4.5], [57228.3, 28.1, 4.5], [57235.3, 26.6, 4.5], [57240.3, 26.1, 4.5], [57243.3, 25.0, 4.5], [57434.7, -4.3, 4.5], [57436.7, 0.6, 4.5], [57437.7, -3.3, 4.5], [57456.3, 2.9, 4.5], [57457.3, 6.4, 4.5], [57462.6, -0.5, 4.5], [57480.4, 2.9, 4.5], [57484.3, 0.8, 4.5], [57485.3, 5.0, 4.5], [57486.3, 6.9, 4.5], [57493.5, -2.5, 4.5], [57500.5, 0.6, 4.5], [57513.5, -0.9, 4.5], [57523.5, -4.1, 4.5], [57528.4, -2.9, 4.5], [57534.3, 0.5, 4.5], [57536.3, 2.2, 4.5], [57537.5, -6.4, 4.5], [57541.5, -6.8, 4.5], [57548.3, 1.0, 4.5], [57566.4, -7.8, 4.5], [57573.2, 3.7, 4.5], [57581.3, -2.5, 4.5], [57582.3, 1.8, 4.5], [57591.1, 4.8, 4.5], [57595.1, 2.3, 4.5], [57600.3, -2.7, 4.5], [57604.1, 2.7, 4.5], [57606.3, -0.4, 4.5], [57607.1, 1.6, 4.5], [57608.1, -2.8, 4.5], [57616.1, 6.3, 4.5], [57619.1, 2.5, 4.5], [57621.1, 5.6, 4.5], [57622.1, 2.5, 4.5], [57623.1, 6.5, 4.5], [57633.1, 2.9, 4.5], [57634.1, 0.7, 4.5], [57635.0, 2.0, 4.5], [57643.1, -4.4, 4.5], [57644.0, 0.4, 4.5], [57648.0, 5.3, 4.5], [57652.1, 1.2, 4.5], [57653.1, 2.7, 4.5], [57656.0, -2.0, 4.5], [57658.0, 2.7, 4.5], [57661.0, 0.9, 4.5], [57664.0, -3.0, 4.5], [57671.0, 9.7, 4.5], [57782.4, 1.6, 4.5], [57783.4, 8.3, 4.5], [57784.4, 0.1, 4.5], [57785.4, 6.3, 4.5], [57786.4, 8.2, 4.5], [57787.4, 2.8, 4.5], [57788.4, -6.8, 4.5], [57789.4, -1.2, 4.5], [57790.4, 3.0, 4.5], [57798.4, 12.3, 4.5], [57800.4, 5.7, 4.5], [57807.4, 4.5, 4.5], [57808.4, 2.1, 4.5], [57812.3, -0.4, 4.5], [57813.4, 2.4, 4.5], [57820.4, 3.0, 4.5], [57825.6, -6.0, 4.5], [57828.6, -0.3, 4.5], [57845.6, 0.0, 4.5], [57847.3, 2.0, 4.5], [57850.2, 1.2, 4.5], [57851.4, 2.9, 4.5], [57852.5, -3.3, 4.5], [57855.2, 13.8, 4.5], [57862.6, 0.0, 4.5], [57864.3, 6.7, 4.5], [57867.3, 0.6, 4.5], [57870.2, 6.6, 4.5], [57872.2, 3.1, 4.5], [57876.2, 1.4, 4.5], [57878.4, 0.1, 4.5], [57880.5, -1.5, 4.5], [57889.2, -4.2, 4.5], [57890.2, -10.2, 4.5], [57893.2, -12.7, 4.5], [57900.5, 1.1, 4.5], [57902.5, -5.5, 4.5], [57904.3, 3.9, 4.5], [57906.1, -16.7, 4.5], [57908.3, 3.2, 4.5], [57916.2, -6.9, 4.5], [57925.4, -4.1, 4.5], [57928.4, -1.1, 4.5], [57934.2, 0.7, 4.5], [57937.1, -12.3, 4.5], [57944.3, 2.4, 4.5], [57948.3, -4.0, 4.5], [57950.3, -1.5, 4.5], [57953.3, -6.6, 4.5], [57958.2, -1.7, 4.5], [57960.3, -5.5, 4.5], [57964.1, -14.6, 4.5], [57971.3, 0.6, 4.5], [57974.3, -5.5, 4.5], [57980.2, -7.7, 4.5], [57981.1, -12.8, 4.5], [57984.0, -11.7, 4.5], [58001.1, -4.8, 4.5], [58003.0, -13.1, 4.5], [58007.0, -3.6, 4.5], [58016.1, -10.3, 4.5], [58019.0, -7.5, 4.5], [58028.0, -6.2, 4.5], [58033.0, -5.7, 4.5], [58147.4, -12.0, 4.5], [58148.4, 6.1, 4.5], [58149.4, 4.3, 4.5], [58150.4, 4.6, 4.5], [58153.4, -1.7, 4.5], [58162.4, 1.0, 4.5], [58165.3, 2.8, 4.5], [58167.4, 0.2, 4.5], [58171.3, 4.7, 4.5], [58173.4, 3.5, 4.5], [58174.3, 6.0, 4.5], [58175.4, 6.0, 4.5], [58181.3, 4.4, 4.5], [58182.3, -4.1, 4.5], [58189.4, 1.9, 4.5], [58190.4, 1.1, 4.5], [58191.4, 1.2, 4.5], [58193.4, 6.4, 4.5], [58194.3, -1.5, 4.5], [58195.3, 0.9, 4.5], [58196.4, 2.9, 4.5], [58198.4, -0.2, 4.5], [58199.3, 1.5, 4.5], [58200.4, -0.4, 4.5], [58202.4, -1.7, 4.5], [58203.4, 1.5, 4.5], [58204.2, 3.4, 4.5], [58205.3, -3.3, 4.5], [58216.3, 0.3, 4.5], [58217.4, 0.7, 4.5], [58224.6, -5.5, 4.5], [58225.3, 0.6, 4.5], [58228.4, 3.9, 4.5], [58232.5, -2.3, 4.5], [58234.5, -0.4, 4.5], [58235.4, 2.3, 4.5], [58245.3, 3.8, 4.5], [58247.5, 2.4, 4.5], [58282.4, -8.3, 4.5], [58283.4, -3.3, 4.5], [58284.4, -2.9, 4.5], [58285.4, -3.3, 4.5], [58298.4, -6.6, 4.5], [58306.0, 1.7, 4.5], [58307.4, -0.3, 4.5], [58308.3, 0.5, 4.5], [58309.3, 2.5, 4.5], [58310.2, -1.6, 4.5], [58312.3, -4.3, 4.5], [58316.3, -0.7, 4.5], [58332.3, -5.0, 4.5], [58340.2, -3.3, 4.5], [58341.2, -1.0, 4.5], [58342.2, -0.4, 4.5], [58345.2, -0.1, 4.5], [58358.1, -5.5, 4.5], [58364.1, 6.2, 4.5], [58365.1, 0.1, 4.5], [58366.1, -0.8, 4.5], [58367.0, 0.5, 4.5], [58370.1, 3.8, 4.5], [58371.1, 2.0, 4.5], [58383.0, 1.6, 4.5], [58385.0, 1.9, 4.5]]
      - label: "NEOWISE 3.4 micron"
        color: "#c0392b"
        style: points
        points: [[56727.6, 4.9, 1.2], [56909.7, 20.0, 1.2], [57089.6, 38.5, 1.2], [57268.6, 65.2, 1.2], [57456.6, 33.7, 1.2], [57627.5, 20.7, 1.2], [57820.8, 16.5, 1.2], [57988.0, 7.9, 1.2], [58185.2, 3.6, 1.2], [58348.8, 1.1, 1.2], [58552.1, -0.5, 1.2], [58715.6, -0.5, 1.2], [58916.3, 0.1, 1.2], [59079.9, -1.7, 1.2], [59283.3, -0.5, 1.2], [59446.8, -0.3, 1.2], [59647.6, 1.2, 1.2], [59811.0, -1.9, 1.2], [60011.8, 1.1, 1.2], [60175.3, 1.0, 1.2], [60378.9, 0.7, 1.2]]
      - label: "NEOWISE 4.6 micron"
        color: "#8e4a9e"
        style: points
        points: [[56727.6, 5.9, 1.8], [56909.7, 19.0, 1.8], [57089.6, 37.7, 1.8], [57268.6, 67.7, 1.8], [57456.6, 41.8, 1.8], [57627.5, 27.6, 1.8], [57820.8, 20.8, 1.8], [57988.0, 10.3, 1.8], [58185.2, 5.2, 1.8], [58348.8, 0.6, 1.8], [58552.1, 0.1, 1.8], [58715.6, 0.6, 1.8], [58916.3, -0.5, 1.8], [59079.9, -0.7, 1.8], [59283.3, -2.1, 1.8], [59446.8, -1.9, 1.8], [59647.6, 0.3, 1.8], [59811.0, -1.5, 1.8], [60011.8, 1.3, 1.8], [60175.3, 0.8, 1.8], [60378.9, 1.9, 1.8]]
reproduce:
  command: "cd findings/code/gaiadr4-ulens-0002-infrared-not-a-lens && python3 not_a_lens.py"
  files:
    - path: findings/code/gaiadr4-ulens-0002-infrared-not-a-lens/not_a_lens.py
      label: "Every check, prints the main numbers (seconds; numpy and scipy)"
    - path: findings/code/gaiadr4-ulens-0002-infrared-not-a-lens/gaia_visits.csv
      label: "Gaia DR4 brightness per visit"
    - path: findings/code/gaiadr4-ulens-0002-infrared-not-a-lens/neowise_visits.csv
      label: "NEOWISE, one row per half-yearly visit"
    - path: findings/code/gaiadr4-ulens-0002-infrared-not-a-lens/neowise_neighbours.csv
      label: "17 neighbour stars in the same infrared pictures"
    - path: findings/code/gaiadr4-ulens-0002-infrared-not-a-lens/asassn_v.csv
      label: "ASAS-SN V brightness"
    - path: findings/code/gaiadr4-ulens-0002-infrared-not-a-lens/gaia_positions.csv
      label: "Gaia DR4 positions along each scan"
    - path: findings/code/gaiadr4-ulens-0002-infrared-not-a-lens/harvard_plates.csv
      label: "Harvard plate brightness, 1890s to 1970s"
    - path: findings/code/gaiadr4-ulens-0002-infrared-not-a-lens/infrared_test_all_events.csv
      label: "Infrared test for this star and nine other events"
  repo: null
  data_inputs: "Gaia DR4 epoch photometry and epoch astrometry; NEOWISE-R single exposures; ASAS-SN photometry database; DASCH DR7"
links:
  - label: "Star Hunter report 225, with pictures and tables"
    url: "https://starhunter.fun/result/225"
  - label: "Gaia DR4 lensing catalogue paper"
    url: "https://arxiv.org/abs/2612.04044"
  - label: "Dark lens candidates in Gaia DR4"
    url: "https://arxiv.org/abs/2612.06217"
  - label: "Gaia DR3 lensing paper"
    url: "https://arxiv.org/abs/2206.06121"
credit:
  observed_by: "Gaia (ESA, DPAC); NEOWISE and WISE (NASA/JPL-Caltech); ASAS-SN; Harvard plates (DASCH); Pan-STARRS"
  measured_by: "Gaia DR4, NEOWISE, ASAS-SN and DASCH catalogues; Derek Gathright with Claude (comparison and fits)"
  found_by: "The brightening was catalogued by ATLAS and Gaia. Derek Gathright (@derek), with Claude (Anthropic), found the infrared mismatch in a Star Hunter darklens hunt"
data:
  survey: "Gaia, NEOWISE, ASAS-SN, DASCH"
  release: "Gaia DR4; NEOWISE-R 2014 to 2024; ASAS-SN photometry database (to 2018); DASCH DR7"
  usage_rules: "Public archives; acknowledgements below"
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: every finding searched; the star is only in the data file of gaia-dr4-microlensing-bh-vim-harmonic-audit, which tested its positions as a lens"
    - "Gaia DR3 lensing paper: calls it most likely a genuine lensing event, from quiet ZTF data after 2018"
    - "Gaia DR4 lensing paper and arXiv 2612.06217: list it as a lens; their text does not mention infrared data for it"
    - "SIMBAD and AAVSO VSX: a variable star, no detail; ATLAS called it a long-period variable in 2018"
    - "Zenodo and web searches: nothing on the infrared glow"
  result: "The star and its flare are catalogued. No report of the infrared mismatch was found."
reported_to: "Star Hunter report 225 (https://starhunter.fun/result/225); no astronomical authority yet"
---

## Plain-language summary
A gravity lens is an unseen object whose gravity magnifies a star behind it. It brightens all colours by the same amount, and they fade together. This giant star flared in 2015 and is on Gaia's lens lists, and two papers weighed the object in front of it. In infrared light, though, the star peaked later and glowed for three years. That looks like a flare of the star itself, so there may be no lens to weigh.

## Introduction
Few stars line up far from the Milky Way band, so false lenses should stand out there. We checked the 20 events on Gaia's DR4 lens list that lie more than 12 degrees from it. This one, at 13 degrees, is the second brightest event on the whole list.

## Methods
Brightness from Gaia, ASAS-SN and NEOWISE was divided by the star's quiet level and compared on the same dates. Neighbour stars in the same infrared pictures and nine other listed lenses served as controls. We then fitted the best single lens, with free steady light in every band and the Earth's motion.

## Results
| Test | Result |
| --- | --- |
| Best single lens, 3.4 micron | misfit 680 for 21 visits |
| Best single lens, 4.6 micron | misfit 515 for 21 visits |
| 17 neighbour stars | never change by more than 2.1 percent |
| Other lenses with a clear infrared rise | 4 of 4 return to normal in step |
| Extra light against the star's position | -0.26 +/- 0.20 and 0.05 +/- 0.14 mas |
| Harvard plates, 1890s to 1970s | no earlier flare this strong seen, with long gaps |

The lens-only prediction also fails in visible light: ASAS-SN watched the peak during a gap in Gaia's visits. It came about 50 days earlier and roughly half as high as the published model needs.

## Discussion
What flared is unknown. The star has been quiet since: ZTF yearly averages from 2018 to 2026 agree to about 2 percent. The cooling glow could be gas or dust thrown off, perhaps after the star swallowed a companion, but that is only an idea. Two hidden source stars with very different colours, each lensed at its own time, are not strictly excluded. Gaia's speed for the star is unusually uncertain, which may hint at a companion. A spectrum now, or any taken in 2015 or 2016, would help most.

Other weighed lenses bright enough for NEOWISE deserve the same one-minute test.

## Acknowledgements
This work has made use of data from ESA's Gaia mission, processed by DPAC. This publication makes use of data products from WISE and NEOWISE, projects of JPL/Caltech, funded by NASA. ASAS-SN: Shappee et al. 2014, Jayasinghe et al. 2019. DASCH is a project of the Harvard College Observatory. Pan-STARRS1 images come from MAST.
