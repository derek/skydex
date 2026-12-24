---
id: gaia-dr4-microlensing-neighbour-light
name: "Gaia DR4 1987189837821654272"
batch_count: 132
short_description: "One in ten of Gaia's lensing events look like a close neighbour's light entering the camera"
claim: "Contaminant candidates: 132 of the 1,359 Gaia DR4 microlensing events with a gaia_source entry brighten in G only when a neighbour 0.2 to 1.0 arcsec away lies within 0.13 arcsec of the source along the scan, by an amount equal to the neighbour's flux (median ratio 1.09). Random neighbour directions give 12.4. None of the 132 coincides with an OGLE-IV early-warning event, against 56 of 113 close-pair events that brighten regardless of scan direction."
claim_type: "candidates: contaminants in a published catalogue"
kind: microlensing-contaminant-candidates
uat:
  - "Gravitational microlensing"
  - "Visual binary stars"
  - "Astronomical methods"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: "findings/assets/gaia-dr4-microlensing-neighbour-light/cutout.webp"
  cutout_label: "Pan-STARRS1 colour (N up, E left): two stars 0.79 arcsec apart"
  fov_arcsec: 15
  survey: auto
  blink_surveys: ["ps1", "dss2"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 340.147507
  dec_deg: 49.299096
  epoch_mjd: null
identifiers:
  - "Gaia DR4 1987189837821654272"
  - "GaiaDR4-ULENS-0768"
  - "Gaia DR4 4075991966152529024"
  - "Gaia DR4 5259294798082907904"
  - "Gaia DR4 5281198478449037312"
  - "Gaia DR4 5298934524418629120"
  - "Gaia DR4 5300280227888771712"
summary_rows:
  - label: events with a neighbour inside 1 arcsec
    value: "291 of 1,359"
    dim: "258 with enough visits to test"
  - label: explained by the neighbour's light
    value: "132"
    dim: "12.4 expected with neighbours turned to random directions"
  - label: rise against neighbour light let in
    value: "1.09 (middle half 0.98 to 1.22)"
    dim: "no free parameter per star"
  - label: jump returned at later line-ups
    value: "93 of 94 stars"
    dim: "outside the listed event"
  - label: also an OGLE event
    value: "0 of 132"
    dim: "56 of 113 for the other close pairs"
  - label: RP rise divided by G rise
    value: "0.07 (median)"
    dim: "0.85 for the other close pairs"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Extra light (1 = twice as bright)"
    invert_y: false
    series:
      - label: "Main camera (G), stars lined up along the scan"
        color: "#C65102"
        style: points
        points: [[2014.623, 0.896], [2014.624, 0.930], [2014.625, 0.915], [2014.625, 0.823], [2014.625, 0.981], [2014.626, 0.938], [2014.626, 0.894], [2015.356, 0.006], [2015.356, 0.156], [2015.617, 0.757], [2015.882, 0.584]]
      - label: "Main camera (G), stars apart"
        color: "#8A8A8A"
        style: points
        points: [[2014.901, 0.012], [2014.998, -0.011], [2014.998, 0.000], [2015.086, -0.317], [2015.154, 0.167], [2015.293, -0.018], [2015.293, 0.023], [2015.294, -0.011], [2015.559, 0.011], [2015.559, 0.014], [2015.737, 0.011], [2015.737, -0.006], [2015.765, 0.004], [2015.765, 0.013], [2015.936, -0.002], [2016.028, -0.044], [2016.188, -0.004], [2016.188, -0.009], [2016.328, 0.004], [2016.328, 0.001], [2016.399, -0.006], [2016.493, 0.002], [2016.493, 0.012], [2016.596, -0.014], [2016.597, -0.005], [2016.768, 0.043], [2016.768, 0.009], [2016.797, 0.002], [2016.797, -0.011], [2016.972, -0.003], [2016.973, 0.000], [2017.059, 0.005], [2017.059, -0.010], [2017.170, 0.005], [2017.171, 0.021], [2017.171, -0.003], [2017.224, 0.002], [2017.225, -0.012], [2017.362, -0.008], [2017.441, -0.226], [2017.634, -0.017], [2017.634, -0.000], [2017.797, -0.053], [2017.939, -0.135], [2017.939, -0.098], [2018.090, 0.036], [2018.090, 0.022], [2018.214, -0.005], [2018.214, 0.010], [2018.215, -0.007], [2018.215, 0.007], [2018.265, -0.007], [2018.265, -0.002], [2018.266, -0.019], [2018.266, -0.009], [2018.396, 0.006], [2018.481, 0.005], [2018.669, 0.006], [2018.670, 0.064], [2018.704, 0.002], [2018.826, -0.059], [2018.866, 0.003], [2018.866, -0.010], [2018.969, -0.013], [2019.047, -0.017], [2019.121, 0.004], [2019.122, -0.003], [2019.256, 0.003], [2019.256, -0.009], [2019.256, 0.031], [2019.311, -0.010], [2019.429, 0.010], [2019.520, 0.011], [2019.521, 0.002], [2019.631, 0.041], [2019.631, -0.006], [2019.769, 0.008], [2019.770, -0.002], [2019.823, -0.068], [2019.824, -0.085], [2019.935, -0.001], [2020.022, 0.006]]
      - label: "Red camera (RP), always sees both stars"
        color: "#2166AC"
        style: points
        points: [[2014.623, 0.026], [2014.624, -0.016], [2014.625, 0.720], [2014.625, -0.033], [2014.625, 0.019], [2014.626, 0.009], [2014.998, -0.038], [2015.293, -0.022], [2015.294, 0.032], [2015.356, -0.038], [2015.356, -0.055], [2015.617, -0.028], [2015.737, 0.014], [2015.882, -0.109], [2016.028, -0.017], [2016.328, -0.069], [2016.328, 0.069], [2016.399, 0.032], [2016.493, -0.014], [2016.596, 4.326], [2016.768, -0.008], [2016.797, 0.038], [2016.972, 0.012], [2016.973, -0.047], [2017.059, 0.031], [2017.170, -0.054], [2017.171, 0.001], [2017.171, 58.190], [2017.441, 0.043], [2017.634, 0.177], [2017.634, 0.038], [2017.797, -0.212], [2017.939, -0.098], [2017.939, -0.062], [2018.090, -0.009], [2018.090, -0.142], [2018.214, 0.002], [2018.214, 0.028], [2018.215, 0.009], [2018.265, 0.029], [2018.266, -0.019], [2018.669, -0.030], [2018.670, -0.026], [2018.826, -0.068], [2018.866, -0.114], [2018.866, 0.018], [2019.121, 0.036], [2019.122, 0.000], [2019.256, 110.098], [2019.256, 0.031], [2019.256, 0.010], [2019.311, 0.042], [2019.429, -0.018], [2019.823, -0.108], [2019.824, -0.046], [2020.022, -0.025]]
reproduce:
  command: "cd findings/code/gaia-dr4-microlensing-neighbour-light && python3 check_neighbours.py"
  files:
    - path: findings/code/gaia-dr4-microlensing-neighbour-light/check_neighbours.py
      label: "Applies the rule and the random-direction control, and prints every number quoted"
    - path: findings/code/gaia-dr4-microlensing-neighbour-light/results.csv
      label: "All 291 events with the cause found for each"
    - path: findings/code/gaia-dr4-microlensing-neighbour-light/events.csv
      label: "The 291 events, their neighbours and OGLE matches"
    - path: findings/code/gaia-dr4-microlensing-neighbour-light/visits_1.csv
      label: "Gaia light curves with scan directions, events 0 to 144"
    - path: findings/code/gaia-dr4-microlensing-neighbour-light/visits_2.csv
      label: "Gaia light curves with scan directions, events 145 to 290"
    - path: findings/code/gaia-dr4-microlensing-neighbour-light/README.md
      label: "How the input tables were made"
  repo: null
  data_inputs: "gaiadr4.vari_microlensing, gaia_source, commanded_scan_law and epoch photometry (ESA); OGLE-IV early-warning lists 2013 to 2019"
credit:
  observed_by: "Gaia (ESA, DPAC); OGLE-IV Early Warning System event lists (Udalski et al. 2015, Acta Astron. 65, 1; https://ogle.astrouw.edu.pl/ogle4/ews/ews.html)"
  measured_by: "Gaia DR4 microlensing table (Wyrzykowski et al. 2026, arXiv 2612.04044); Derek Gathright with Claude (scan-direction test)"
  found_by: "The events are Gaia's. Derek Gathright (@derek), with Claude (Anthropic), found the link to close neighbours in a Star Hunter darklens hunt. That close pairs give brightness changes with scan angle was shown by Holl et al. (2023)"
data:
  survey: "Gaia, OGLE, Pan-STARRS1"
  release: "Gaia DR4; OGLE-IV EWS 2013 to 2019; PS1 DR2"
  usage_rules: "Public archival data. OGLE: only the published event lists were matched; no OGLE photometry is used"
known_check:
  date: "2026-12-24"
  sources:
    - "Gaia DR4 microlensing paper (arXiv 2612.04044): text searched; gives a contamination estimate of 0.22 per cent, notes repeated outliers in three of these events and stray second-field light in two"
    - "Kaczmarek et al. 2026 (arXiv 2612.06217): warns of neighbour light in general; none of the 132 IDs appears"
    - "Gaia DR4 known issues page: no entry on this"
    - "Zenodo: December 2026 records on Gaia DR4 microlensing, titles and the two catalogue audits (25082084, 25082069); none describes this test"
    - "Skydex: every file searched for the 132 IDs; one is listed in an unrelated VISTA table"
    - "Web search and arXiv 2612.32202 (close pairs in DR4 images): nothing on these events"
    - "Couldn't check: SIMBAD"
  result: "No earlier report that these events follow a neighbour's light and the scan direction was found."
reported_to: "Star Hunter; not yet to the Gaia team"
---

## Plain-language summary
When one star passes in front of another, its gravity can briefly make the far star look brighter, and Gaia lists 1,359 such events. In 132 of them the extra light seems to come from a second star less than one arcsecond away, which Gaia's camera counted together with the first whenever its scan lined the two up.

## Introduction
Close pairs are known to give false brightness changes that depend on Gaia's scan direction ([Holl et al. 2023](https://doi.org/10.1051/0004-6361/202245353)). The Gaia DR4 microlensing paper ([Wyrzykowski et al. 2026](https://arxiv.org/abs/2612.04044)) puts contamination at a provisional 0.22 per cent, so we tested every listed event that has a Gaia neighbour within 1 arcsec.

## Methods
For each visit we projected the neighbour's catalogue position onto Gaia's published scan direction. We learnt how much neighbour light enters the G window only from visits outside the listed events, then asked whether that light alone gives the event. The control turned each neighbour to 200 random directions.

## Results
Of 258 testable events, 132 are explained by the neighbour; the control expects 12.4. Their G flux rises by a median 0.90 of the neighbour's flux when the pair is within 0.05 arcsec along the scan, and by 0.00 beyond 0.2 arcsec. RP, whose wide window always holds both stars, stays nearly flat.

| Check | Neighbour's light (132) | Brightens anyway (113) |
| --- | --- | --- |
| RP rise / G rise, median | 0.07 | 0.85 |
| Also an OGLE-IV event within 60 d | 0 | 56 |
| Same, in the bulge field | 0 of 44 | 51 of 67 |

The list includes the two largest Einstein radii highlighted in the DR4 paper (0768 and 0710) and the three events it notes for repeated bright outliers (0683, 0834 and 0991).

## Discussion
The match is statistical, so a few of the 132 could still be real events that peaked while the pair was lined up. Another 13 events are unclear and 33 had too few visits; neighbours beyond 1 arcsec or missing from Gaia were not tested, so 132 is not a full count. The Gaia team could settle each case by refitting the pixel windows with both stars, or anyone could with a light curve from another telescope during the event.
