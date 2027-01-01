---
id: hd-1913-gaia-dr4-mass-limit
name: HD 1913
short_description: "The body behind a known single 21-hour dip of this bright star is not a star: Gaia DR4 limits it to about 31 Jupiters"
claim: "HD 1913 (TIC 231864125, V = 10.15) has a published lone-transit candidate: one 0.51%, 21.4 h dip in TESS sector 104 (Ryan 2026, Zenodo 24853835), whose mass was open. We fit Gaia DR4's 95 visits with an orbit that crosses the star at the time of the dip and find no matching wobble. That limits the body to under 31 Jupiter masses for orbits of 400 to 700 d and under 16 for 700 to 1,000 d (3 sigma, eccentricity up to 0.6), and excludes the smallest star. A giant planet or light brown dwarf fits; it is unconfirmed."
claim_type: measurement
status: candidate
kind: exoplanet-candidate
uat:
- Exoplanets
- Transit photometry
- Extrasolar gaseous giant planets
- Brown dwarfs
- A stars
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutout: findings/assets/hd-1913-gaia-dr4-mass-limit/cutout.webp
  cutout_label: "DSS2 colour (N up, E left); HD 1913 is the bright star in the centre"
  fov_arcsec: 240
  survey: dss2
  figure: findings/assets/hd-1913-gaia-dr4-mass-limit/figure.webp
  figure_caption: "Heaviest body Gaia DR4 allows for each orbit length (3 sigma). Shaded: the orbit length that the dip gives if the orbit is round."
coords:
  ra_deg: 5.754752
  dec_deg: -60.284044
  epoch_mjd: 57388.5
identifiers:
- HD 1913
- HIP 1817
- TIC 231864125
- TYC 8841-286-1
- Gaia DR4 4905374924351771520
- Gaia DR3 4905374924351771520
summary_rows:
- label: Mid-dip
  value: "BTJD 4182.416 ± 0.004"
  dim: "22 May 2026, 10:00 UTC (barycentric); sector 104"
- label: Depth and length
  value: "0.51%, 21.4 ± 0.3 h"
  dim: "the same in raw and cleaned light"
- label: Size
  value: "1.13 ± 0.04 Jupiter radii"
  dim: "radius ratio 0.0693 ± 0.0011, star 1.67 Suns"
- label: Orbit if round
  value: "575 d (95% range 400 to 1,030 d)"
  dim: "from the length of the dip; a stretched orbit can be shorter or longer"
- label: Weight limit
  value: "under 31 Jupiters (400-700 d), under 16 (700-1,000 d)"
  dim: "Gaia DR4 visits, 3 sigma, eccentricity up to 0.6"
- label: Second dip
  value: "none in 12 TESS sectors"
  dim: "rules out every period under 60 d and half of those from 200 to 400 d"
- label: Host star
  value: "A3m, 7,450 K, 321 pc"
  dim: "RUWE 0.94; spectral lines broadened by 87 km/s"
reproduce:
  command: python3 findings/code/hd-1913-gaia-dr4-mass-limit/analysis.py
  files:
  - path: findings/code/hd-1913-gaia-dr4-mass-limit/limit_chart.csv
    label: The numbers in the chart
  - path: findings/code/hd-1913-gaia-dr4-mass-limit/analysis.py
    label: "Recomputes every number (numpy, scipy, pandas; a minute)"
  - path: findings/code/hd-1913-gaia-dr4-mass-limit/results.json
    label: "Output of analysis.py"
  - path: findings/code/hd-1913-gaia-dr4-mass-limit/tess_dip_10min.csv
    label: "TESS light around the dip"
  - path: findings/code/hd-1913-gaia-dr4-mass-limit/tess_all_sectors_30min.csv
    label: "TESS light, all 12 sectors"
  - path: findings/code/hd-1913-gaia-dr4-mass-limit/gaia_dr4_visits.csv
    label: "Gaia DR4 position at each visit"
  - path: findings/code/hd-1913-gaia-dr4-mass-limit/gaia_mass_limits.csv
    label: "Weight limit for each trial orbit"
  - path: findings/code/hd-1913-gaia-dr4-mass-limit/dipsearch.py
    label: "The single-dip search"
  - path: findings/code/hd-1913-gaia-dr4-mass-limit/locate.py
    label: "Which star in the pixels lost the light"
  - path: findings/code/hd-1913-gaia-dr4-mass-limit/README.md
    label: "Where each file comes from"
  repo: null
  data_inputs: "TESS light of TIC 231864125 (SPOC, TESS-SPOC and QLP, MAST), sectors 1, 2, 28, 29, 68, 69, 95, 96 and 102 to 105; Gaia DR4 epoch astrometry"
credit:
  observed_by: "NASA TESS; ESA Gaia"
  measured_by: "Derek Gathright (@derek), with Claude (Anthropic)"
  found_by: "Dip and candidate: Thomas Ryan, with Claude (Anthropic), Zenodo 24853835, 4 December 2026. Gaia mass limit: Derek Gathright (@derek), with Claude (Anthropic)"
data:
  survey: "TESS"
  release: "Sector 104 (SPOC); Gaia DR4"
  usage_rules: "Public archive data"
known_check:
  date: "2027-01-01"
  sources:
  - "Ryan 2026 (Zenodo 24853835, all versions to 1.3.0), which reports the dip"
  - "ExoFOP (live page: no TOI, no CTOI), NASA Exoplanet Archive, AAVSO VSX, TESS-EB (live)"
  - "Gaia DR4 two-body orbits and exoplanet candidates; SIMBAD (ordinary star, 20 papers)"
  - "634 files from Zenodo records on TESS single transits and planet candidates"
  - "Skydex, by HD, TIC and Gaia number"
  result: "The dip is known: Ryan published it on 4 December 2026 with the same depth and length. That note says Gaia's speeds are too rough to exclude a 0.08 Sun companion, and does not use Gaia's visit positions. We found no earlier mass limit from them. Not checked: NASA ADS full text, and about 130 Zenodo files over 15 MB."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/hd-1913-gaia-dr4-mass-limit/limit_chart.csv", "x": "period_d", "y": ["limit_worst", "limit_round"]}
    mode: "scatter"
    x_label: "Orbit length (days)"
    y_label: "Heaviest body allowed, any tested orbit (Jupiters)"
    series:
      - label: "Heaviest body allowed, any tested orbit (Jupiters)"
        style: points
        points:
          [[100, 77.76], [105, 56.13], [110, 55.72], [115, 54.87], [120, 55.74], [125, 48.56], [130, 47.3], [135, 53.22],
           [140, 50.02], [145, 46.49], [150, 41.55], [155, 47.27], [160, 47.44], [165, 44.7], [170, 43.96], [175, 46.67],
           [180, 42.42], [185, 49.61], [190, 46.34], [195, 34.53], [200, 36.65], [220, 31.61], [240, 32.66], [260, 26.31],
           [280, 31.5], [300, 37.41], [320, 33.47], [340, 26.52], [360, 31.63], [380, 27.81], [400, 24.47], [420, 23.85],
           [440, 26.89], [460, 28.98], [480, 30.95], [500, 27.23], [520, 28.16], [540, 24.36], [560, 23.22], [580, 19.73],
           [600, 17.37], [620, 16.23], [640, 16.76], [660, 16.4], [680, 14.46], [700, 14.71], [720, 15.4], [740, 15.04],
           [760, 15.08], [780, 15.3], [800, 14.37], [820, 16.08], [840, 15.12], [860, 14.79], [880, 15.35], [900, 14.74],
           [920, 13.53], [940, 13.78], [960, 14.95], [980, 15.06], [1000, 13.71], [1050, 12.86], [1100, 11.45], [1150, 12.96],
           [1200, 11.76], [1250, 10.64], [1300, 10.27], [1350, 9.6], [1400, 10.71], [1450, 10.83], [1500, 10.18]]
      - label: "Heaviest body allowed, round orbit (Jupiters)"
        style: points
        points:
          [[100, 55.5], [105, 37.24], [110, 38.22], [115, 43.96], [120, 34.33], [125, 33.26], [130, 37.84], [135, 37.22],
           [140, 36.44], [145, 28.19], [150, 33.91], [155, 23.72], [160, 27.83], [165, 31.66], [170, 34.29], [175, 34.4],
           [180, 34.13], [185, 40.12], [190, 36.23], [195, 27.07], [200, 24.15], [220, 24.32], [240, 23.93], [260, 18.04],
           [280, 17.5], [300, 28.79], [320, 24.74], [340, 18.55], [360, 22.01], [380, 21.62], [400, 15.72], [420, 17.97],
           [440, 21.19], [460, 13.96], [480, 25.04], [500, 11.3], [520, 23.5], [540, 13.36], [560, 17.8], [580, 15.81],
           [600, 11.17], [620, 13.47], [640, 12.31], [660, 11.9], [680, 11.18], [700, 10.35], [720, 11.72], [740, 11.69],
           [760, 11.91], [780, 11.53], [800, 12.01], [820, 11.81], [840, 11.25], [860, 11.49], [880, 11.34], [900, 11.3],
           [920, 11.3], [940, 10.08], [960, 10.07], [980, 10.74], [1000, 10.86], [1050, 9.63], [1100, 7.14], [1150, 9.42],
           [1200, 9.71], [1250, 8.28], [1300, 5.77], [1350, 7.51], [1400, 8.01], [1450, 8.03], [1500, 8.02]]
---

## Plain-language summary
HD 1913 is a white star about 1,050 light-years away. In May 2026 it lost half a percent of its light for 21 hours, as if something a little wider than Jupiter crossed it. Small stars, brown dwarfs and giant planets are all about that wide, so the dip alone cannot say which it was. A star would tug HD 1913 back and forth. Gaia watched its position for five years and saw no such tug.

## Introduction
Thomas Ryan published the dip on 4 December 2026 in a list of lone TESS transits. We came across it on our own in a search for stars that dim once, and found that note in our last check. Its author could not tell a planet from a small star, because Gaia's speeds of this fast-spinning star are too rough.

## Methods
We fitted a dark disc to the dip, searched all 12 TESS sectors for a second one, and fitted Gaia DR4's visit positions with a straight path, parallax and an edge-on orbit that crosses the star at mid-dip. We did this for 1,065 orbits of 100 to 1,500 d with eccentricity 0, 0.3 and 0.6.

## Results
| Check | Result |
|---|---|
| Smallest star (0.075 Suns), orbits of 200 to 1,000 d | excluded by at least 7.8 sigma |
| The same, 100 to 200 d | excluded by at least 3.1 sigma |
| 30-Jupiter bodies planted in the visits | recovered at the right size |
| Size from the dip | 1.13 ± 0.04 Jupiter radii |
| Second dip in 12 sectors | none; no period under 60 d is possible |
| Which star in the TESS pixels | HD 1913, within 0.1 pixel (2 arcsec) |

## Discussion
- **Still a candidate.** The dip was seen once and the period is unknown.
- **The limit assumes the body orbits HD 1913.** A faint eclipsing pair hidden in the star's own point of light would leave no wobble either. A sharp image would test that.
- **More stretched orbits** than eccentricity 0.6 were not tried.
- **A weak hint:** the visits fit slightly better with a 480 d orbit and about 15 Jupiter masses. Random noise does as well in a few percent of trials, so we claim nothing from it.
- **Next:** a sharp image, and a watch for the next dip.
