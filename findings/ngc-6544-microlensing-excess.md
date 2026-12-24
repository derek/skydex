---
id: ngc-6544-microlensing-excess
name: "NGC 6544"
short_description: "Ten lensing flares within 3 arcmin of a globular cluster where one is expected: its stars are probably the lenses"
claim: "Candidate excess of microlensing towards the globular cluster NGC 6544: the public KMTNet (2015 to 2025) and OGLE EWS (2011 to 2025) lists hold 10 separate events within 3 arcmin of its centre against 1.05 expected from the 5 to 25 arcmin ring (Poisson chance 1.7e-7; 22 clusters tested). Lensing by cluster stars is the likely cause. Which single events are cluster lenses is not proven."
claim_type: "statistical excess of catalogued events at a catalogued cluster"
kind: microlensing-excess
uat:
  - "Gravitational microlensing"
  - "Globular star clusters"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: "findings/assets/ngc-6544-microlensing-excess/cutout.webp"
  cutout_label: "VISTA/VVV J, Y, Z colour (N up, E left)"
  fov_arcsec: 411
  survey: auto
  blink_surveys: ["dss2"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 271.8338
  dec_deg: -24.9982
  epoch_mjd: null
identifiers:
  - "NGC 6544"
  - "KMT-2021-BLG-3273"
  - "OGLE-2015-BLG-1174"
  - "OGLE-2015-BLG-0068"
  - "OGLE-2011-BLG-1461"
  - "OGLE-2017-BLG-1525"
  - "OGLE-2013-BLG-1134"
  - "OGLE-2013-BLG-0372"
  - "KMT-2019-BLG-0083"
  - "OGLE-2019-BLG-0160"
  - "Gaia DR4 4065788390847394816"
  - "KMT-2018-BLG-1880"
  - "OGLE-2018-BLG-0845"
  - "KMT-2018-BLG-1882"
  - "OGLE-2018-BLG-0705"
  - "Gaia DR4 4065788390847393536"
summary_rows:
  - label: "events within 3 arcmin"
    value: "10"
    dim: "1.05 expected from the ring around it"
  - label: "each survey alone"
    value: "OGLE 9, KMTNet 4"
    dim: "0.49 and 0.69 expected; three events are in both"
  - label: "random places"
    value: "2 of 56,399"
    dim: "overlapping circles at least as unusual"
  - label: "background stars"
    value: "1.15 times"
    dim: "their density inside 3 arcmin against outside"
  - label: "other clusters"
    value: "21 tested"
    dim: "none stands out after counting the number tested"
  - label: "not settled"
    value: "which events are cluster lenses"
    dim: "one was argued to be in a 2020 thesis"
viewer_data:
  plot:
    mode: scatter
    x_label: "Distance from the cluster centre (arcmin)"
    y_label: "Events per square arcmin"
    invert_y: false
    series:
      - label: "KMTNet and OGLE events"
        color: "#D55E00"
        style: points
        points: [[0.5, 0.6366, 0.4502], [1.5, 0.4244, 0.2122], [2.5, 0.2546, 0.1273], [3.5, 0.0455, 0.0455], [5, 0.0477, 0.0276], [7, 0.0227, 0.0161], [9, 0.0265, 0.0153], [11.5, 0.0231, 0.0103], [14.5, 0.0183, 0.0082], [18, 0.0398, 0.0094], [22.5, 0.0509, 0.0085]]
      - label: "Average of the 5 to 25 arcmin ring"
        color: "#6B6B6B"
        style: line
        points: [[0, 0.0371], [25, 0.0371]]
reproduce:
  command: "cd findings/code/ngc-6544-microlensing-excess && python3 cluster_lenses.py"
  files:
    - path: findings/code/ngc-6544-microlensing-excess/cluster_lenses.py
      label: "Whole analysis, downloads included (about a minute)"
    - path: findings/code/ngc-6544-microlensing-excess/weigh.py
      label: "Light-curve model with the Earth's motion"
    - path: findings/code/ngc-6544-microlensing-excess/flares_near_ngc6544.csv
      label: "The events within 10 arcmin, with notes"
    - path: findings/code/ngc-6544-microlensing-excess/all_clusters.csv
      label: "Counts for all 22 clusters"
    - path: findings/code/ngc-6544-microlensing-excess/radius_profile.csv
      label: "Event density against distance"
    - path: findings/code/ngc-6544-microlensing-excess/random_places.csv
      label: "Counts at random places with a similar background"
  repo: null
  data_inputs: "KMTNet event lists 2015 to 2025 and one pySIS light curve; OGLE EWS event names, places and dates 2011 to 2025; VIRAC2 (ESO); Baumgardt globular cluster table"
credit:
  observed_by: "KMTNet (KASI); OGLE (University of Warsaw)"
  measured_by: "KMTNet and OGLE event lists; Derek Gathright with Claude (counts and fits)"
  found_by: "KMTNet and OGLE found the events. Derek Gathright (@derek), with Claude (Anthropic), found the excess in a Star Hunter darklens hunt"
data:
  survey: "KMTNet, OGLE EWS"
  release: "KMTNet seasons 2015 to 2025, marked public; OGLE EWS lists as of 24 December 2026"
  usage_rules: "KMTNet asks for Kim et al. 2016, JKAS 49, 37 and the acknowledgement below. No OGLE photometry is shown or fitted here; its event lists are cited as Udalski et al. 2015, Acta Astron. 65, 1."
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: all findings searched for NGC 6544 and the event names; no lensing entry"
    - "arXiv and web search for NGC 6544 with microlensing, and for the event names"
    - "De Luca & Jetzer (arXiv 1001.1634): earlier search of other clusters, no clear evidence"
    - "Tsirulik 2020 (Zenodo 4075565): weighs OGLE-2018-BLG-0705 and argues its lens is in NGC 6544"
    - "AAVSO VSX: no variable star within 11 arcsec of nine of the events; the tenth is Gaia18cgp, the lensing event itself"
    - "Couldn't check: SIMBAD"
  result: "All events are catalogued and one lens was already tied to the cluster. No report of the excess was found."
reported_to: "Star Hunter report 197 (https://starhunter.fun/result/197); no astronomical authority yet"
---

## Plain-language summary
When a star passes in front of a more distant one, its gravity makes the far star flare up for a few weeks. Ten such flares have been listed right behind the star cluster NGC 6544, where about one is expected. The cluster's own stars are probably doing the bending.

## Introduction
Lenses in a globular cluster have a known distance and motion, so they can be weighed ([Paczynski 1994](https://arxiv.org/abs/astro-ph/9407096)). One lens in M22 is confirmed ([Pietrukowicz et al. 2012](https://arxiv.org/abs/1112.0562)). A search of OGLE-III events near other clusters found [no clear evidence](https://arxiv.org/abs/1001.1634). NGC 6544 is close (2.58 kpc) and moves about 14 mas per year against the bulge, which favours lensing.

## Methods
We merged 29,304 KMTNet and 21,267 OGLE events, counting 8,477 found by both once, and dropped 10 false alerts on one KMTNet camera column. For each of 22 clusters we compared events within 3 arcmin with the 5 to 25 arcmin ring. The same count was made at random places over 12 arcmin from any cluster. VIRAC2 motions separate cluster stars from the stars behind them.

## Results
| Test | Events | Expected | Chance |
| --- | --- | --- | --- |
| Both lists | 10 | 1.05 | 1.7e-7 |
| OGLE alone | 9 | 0.49 | 3.2e-9 |
| KMTNet alone | 4 | 0.69 | 5.5e-3 |
| Closest approach within 1 Einstein radius | 7 | 0.94 | 5.9e-5 |

The density falls from 0.64 to 0.05 per square arcmin between the centre and 4 arcmin. Background stars are only 1.15 times denser inside 3 arcmin. Even if events followed all stars, cluster members included (2.15 times), the chance would be 1.2e-4.

A [2020 thesis](https://zenodo.org/records/4075565) used Spitzer to weigh the lens of KMT-2018-BLG-1882 (OGLE-2018-BLG-0705): 0.74 +/- 0.05 Suns at 2.2 +/- 0.1 kpc, moving with the cluster. For KMT-2019-BLG-0083, whose magnified giant moves with the bulge, a cluster lens would weigh 0.15 Suns (0.13 to 0.17). Its light curve allows the cluster's direction (misfit +2.7) and disfavours directions at right angles (+37 and +47), but it also allows no measurable Earth-motion signal.

## Discussion
A rough rate estimate gives 2 to 4 cluster lenses plus one ordinary event, so ten is on the high side. Luck, or more faint or dark stars than assumed, could explain that. The 3 arcmin radius was chosen after a first look at 1 to 8 arcmin. At OGLE-2017-BLG-1525 the catalogued star itself moves with the cluster and may be the lens. Sharp images some years after each event could show the lenses moving away with the cluster.

## Acknowledgements
This research has made use of publicly available data (https://kmtnet.kasi.re.kr/ulens/) from the KMTNet system operated by the Korea Astronomy and Space Science Institute (KASI) at three host sites of CTIO in Chile, SAAO in South Africa, and SSO in Australia. Data transfer from the host site to KASI was supported by the Korea Research Environment Open NETwork (KREONET). Reference: Kim et al. 2016, JKAS 49, 37. OGLE Early Warning System: Udalski et al. 2015, Acta Astron. 65, 1 (https://ogle.astrouw.edu.pl/ogle4/ews/ews.html).
