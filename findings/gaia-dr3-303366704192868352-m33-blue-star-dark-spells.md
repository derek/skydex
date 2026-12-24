---
id: gaia-dr3-303366704192868352-m33-blue-star-dark-spells
name: "Gaia DR3 303366704192868352"
short_description: "A hot blue star in M33 that went dark in 2024 and again in 2025, in ultraviolet and visible light"
claim: "Candidate deeply obscured hot massive star in M33: Gaia DR3 303366704192868352 (LGGS J013415.72+303433.2, V = 20.06, B-V = -0.18) was steady in CFHT, Pan-STARRS, Gaia and ZTF data covering 2003-2005 and 2010-2023. It then lost about 90% of its own light from June to October 2024, was mostly back in December 2024, had faded again by August 2025, and was at full light in September-November 2026. ZTF and Las Cumbres photos agree, in green and red, and Swift shows the ultraviolet nearly vanished too, in June 2024 and October-November 2025. A star that only cooled is ruled out, but the colours can't tell dust from a solid screen. The cause is unknown; something passing in front is our best guess. A second measurement from the raw photos, made without knowing the first result, found the same two fades. We found no spectrum and no earlier report of the fades."
claim_type: "new behaviour of a catalogued source (candidate)"
status: candidate
kind: variable-star-candidate
uat:
  - "Triangulum Galaxy"
  - "Massive stars"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/gaia-dr3-303366704192868352-m33-blue-star-dark-spells/dark.webp"
      label: "Las Cumbres green, Sep to Oct 2025"
    - src: "findings/assets/gaia-dr3-303366704192868352-m33-blue-star-dark-spells/bright.webp"
      label: "Las Cumbres green, Sep to Nov 2026"
  fov_arcsec: 30
  survey: auto
  blink_surveys: ["dss2", "ps1"]
  scale_label: null
  figure: "findings/assets/gaia-dr3-303366704192868352-m33-blue-star-dark-spells/figure.webp"
  figure_caption: "Left: the star's own light since 2023 from ZTF, Las Cumbres and Swift. Right: light left in autumn 2025 by wavelength, measured twice; the errors allow both even dimming and ordinary dust."
coords:
  ra_deg: 23.565429
  dec_deg: 30.575842
  epoch_mjd: null
identifiers:
  - "Gaia DR3 303366704192868352"
  - "LGGS J013415.72+303433.2"
  - "PS1 144690235651471649"
  - "TIC 620670884"
summary_rows:
  - label: first dark spell
    value: "12 +/- 2% of normal"
    dim: "star alone, ZTF green, late June to late October 2024"
  - label: second dark spell
    value: "7 +/- 8% of normal"
    dim: "star alone, ZTF green, mid August to mid October 2025"
  - label: second telescope
    value: "9 +/- 8% and 17 +/- 6%"
    dim: "Las Cumbres green, same two spells"
  - label: ultraviolet
    value: "5 +/- 5% and 19 +/- 6%"
    dim: "Swift, June 2024 and October-November 2025"
  - label: now
    value: "103 +/- 4%"
    dim: "Las Cumbres green, September to November 2026"
  - label: main doubt
    value: "no spectrum; cause unknown"
    dim: "three lights blend from the ground"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Brightness (% of normal, neighbours included)"
    invert_y: false
    series:
      - label: "CFHT g (star alone)"
        color: "#7A3E9D"
        style: points
        points: [[2003.642, 100.7, 2.1], [2003.693, 104.5, 2.0], [2003.802, 97.2, 2.0], [2003.884, 96.0, 5.0], [2003.961, 102.7, 5.0], [2004.629, 104.2, 2.0], [2004.714, 101.8, 2.0], [2004.794, 99.9, 4.5], [2004.87, 100.0, 2.0], [2004.972, 96.2, 2.0], [2005.577, 99.0, 2.2], [2020.615, 99.8, 2.0]]
      - label: "Gaia G"
        color: "#0072B2"
        style: points
        points: [[2015.04, 106.1, 6.0], [2015.134, 97.9, 8.0], [2015.529, 95.8, 3.0], [2015.637, 109.4, 8.0], [2016.101, 122.1, 8.0], [2016.161, 97.9, 8.0], [2016.564, 98.4, 8.0], [2016.942, 99.6, 4.9], [2017.164, 94.5, 4.7], [2017.55, 101.9, 8.0], [2017.676, 101.8, 3.0], [2017.959, 101.7, 3.0], [2018.476, 117.4, 4.0], [2018.702, 94.6, 3.0], [2018.988, 92.3, 3.0], [2019.532, 101.7, 3.0], [2019.966, 108.7, 8.0]]
      - label: "ZTF g"
        color: "#1B6E53"
        style: points
        points: [[2018.452, 91.2, 5.4], [2018.577, 100.9, 3.1], [2018.691, 100.9, 3.0], [2018.86, 98.2, 3.0], [2019.018, 99.1, 3.0], [2019.119, 105.7, 4.7], [2019.492, 103.8, 3.0], [2019.585, 101.4, 3.0], [2019.763, 101.9, 3.0], [2019.875, 100.0, 3.0], [2020.066, 96.4, 3.0], [2020.141, 85.5, 8.1], [2020.548, 98.2, 3.0], [2020.645, 101.9, 3.0], [2020.792, 101.9, 3.0], [2020.954, 99.1, 3.0], [2021.079, 100.0, 3.0], [2021.559, 100.5, 3.0], [2021.695, 100.0, 3.0], [2021.838, 100.9, 3.0], [2022.127, 99.3, 14.2], [2022.508, 96.4, 4.7], [2022.608, 101.9, 3.0], [2022.759, 97.3, 3.0], [2022.898, 95.5, 3.0], [2023.065, 88.7, 4.3], [2023.554, 96.8, 3.0], [2023.658, 95.5, 3.0], [2023.799, 95.5, 3.0], [2023.942, 87.1, 3.0], [2023.996, 87.9, 9.1], [2024.05, 79.1, 5.1], [2024.108, 75.9, 3.0], [2024.494, 44.3, 3.0], [2024.53, 39.8, 3.0], [2024.603, 39.8, 3.0], [2024.668, 42.7, 3.0], [2024.717, 47.9, 7.5], [2024.825, 43.7, 3.0], [2024.874, 60.9, 3.0], [2024.926, 87.9, 3.5], [2024.989, 83.9, 4.2], [2025.151, 69.8, 6.5], [2025.652, 33.4, 3.0], [2025.703, 54.0, 5.9], [2025.751, 40.5, 4.4]]
      - label: "ZTF r"
        color: "#C0392B"
        style: points
        points: [[2018.584, 97.7, 3.5], [2018.682, 100.9, 3.0], [2018.866, 99.1, 5.1], [2018.994, 100.0, 6.6], [2019.117, 72.9, 5.4], [2019.456, 94.2, 6.0], [2019.594, 100.5, 3.0], [2019.76, 99.1, 3.4], [2019.896, 100.0, 3.9], [2020.072, 103.8, 4.0], [2020.132, 97.9, 10.3], [2020.555, 99.5, 3.5], [2020.641, 100.0, 3.0], [2020.801, 100.0, 3.0], [2020.95, 93.8, 3.1], [2021.07, 101.9, 4.3], [2021.436, 105.7, 7.4], [2021.561, 102.3, 3.1], [2021.699, 98.2, 4.8], [2021.838, 100.9, 3.5], [2022.452, 99.1, 3.1], [2022.601, 97.3, 3.0], [2022.763, 100.9, 3.0], [2022.902, 97.3, 3.0], [2023.046, 94.6, 4.3], [2023.409, 103.8, 5.5], [2023.522, 95.1, 3.1], [2023.656, 93.8, 3.0], [2023.795, 97.3, 3.0], [2023.938, 94.6, 7.0], [2023.998, 88.0, 5.5], [2024.534, 48.1, 3.0], [2024.608, 45.5, 3.0], [2024.666, 29.9, 3.0], [2024.825, 47.0, 3.0], [2024.874, 53.8, 4.6], [2024.924, 87.5, 5.4], [2024.984, 93.8, 4.2], [2025.646, 45.3, 4.9]]
      - label: "Las Cumbres g"
        color: "#222222"
        style: points
        points: [[2021.019, 97.0, 4.4], [2023.471, 99.2, 1.4], [2023.79, 109.8, 12.3], [2024.016, 92.5, 13.9], [2024.624, 35.1, 4.2], [2024.703, 52.9, 7.1], [2024.897, 67.1, 3.8], [2024.916, 81.4, 2.6], [2025.002, 61.9, 14.8], [2025.737, 43.2, 4.4], [2025.777, 51.1, 7.2], [2025.956, 72.3, 3.5], [2026.695, 103.6, 3.9], [2026.755, 101.4, 4.5], [2026.799, 107.9, 7.2], [2026.849, 92.8, 7.8]]
      - label: "Las Cumbres r"
        color: "#E08A00"
        style: points
        points: [[2022.875, 96.4, 6.5], [2023.472, 94.2, 4.0], [2023.757, 100.3, 14.1], [2023.792, 105.1, 14.3], [2024.53, 34.8, 12.7], [2024.624, 32.8, 8.6], [2024.703, 42.8, 13.3], [2024.916, 87.0, 5.3], [2025.728, 40.9, 6.1], [2025.815, 53.6, 6.1], [2025.967, 54.9, 9.5], [2026.179, 92.7, 12.0], [2026.696, 101.6, 8.2], [2026.755, 113.4, 8.6]]
      - label: "ZTF g (single photos)"
        color: "#4FA58A"
        style: points
        points: [[2024.124, 83.3, 8.0], [2024.515, 41.9, 3.6], [2025.96, 71.7, 5.9], [2026.055, 71.9, 7.9]]
      - label: "ZTF r (single photos)"
        color: "#E27D72"
        style: points
        points: [[2024.185, 62.6, 9.5], [2024.418, 40.0, 5.3], [2024.522, 29.5, 5.2], [2025.96, 64.0, 7.3], [2026.061, 74.7, 7.0], [2026.407, 80.0, 7.4], [2026.487, 85.0, 7.8]]
reproduce:
  command: "python3 findings/code/gaia-dr3-303366704192868352-m33-blue-star-dark-spells/analyze.py"
  files:
    - path: findings/code/gaia-dr3-303366704192868352-m33-blue-star-dark-spells/analyze.py
      label: "Brightness by period, for the blend and for the star alone"
    - path: findings/code/gaia-dr3-303366704192868352-m33-blue-star-dark-spells/isearch.py
      label: "Search of the ZTF bulk light curves"
    - path: findings/code/gaia-dr3-303366704192868352-m33-blue-star-dark-spells/ph12.py
      label: "Fixed-place brightness on Las Cumbres photos"
    - path: findings/code/gaia-dr3-303366704192868352-m33-blue-star-dark-spells/lco12.py
      label: "Las Cumbres cut-outs"
    - path: findings/code/gaia-dr3-303366704192868352-m33-blue-star-dark-spells/cfph12.py
      label: "CFHT brightness of the star and its neighbours"
    - path: findings/code/gaia-dr3-303366704192868352-m33-blue-star-dark-spells/cf12.py
      label: "CFHT cut-outs"
    - path: findings/code/gaia-dr3-303366704192868352-m33-blue-star-dark-spells/v12lib.py
      label: "Functions of the vanished-star search"
    - path: findings/code/gaia-dr3-303366704192868352-m33-blue-star-dark-spells/brightness_history.csv
      label: "All telescopes, in time steps"
    - path: findings/code/gaia-dr3-303366704192868352-m33-blue-star-dark-spells/brightness_by_period.csv
      label: "Averages by period"
    - path: findings/code/gaia-dr3-303366704192868352-m33-blue-star-dark-spells/ztf_nights.csv
      label: "ZTF brightness night by night"
    - path: findings/code/gaia-dr3-303366704192868352-m33-blue-star-dark-spells/las_cumbres_photos.csv
      label: "Las Cumbres brightness photo by photo"
    - path: findings/code/gaia-dr3-303366704192868352-m33-blue-star-dark-spells/cfht_photos.csv
      label: "CFHT brightness photo by photo"
    - path: findings/code/gaia-dr3-303366704192868352-m33-blue-star-dark-spells/where_the_lost_light_was.csv
      label: "Position of the lost light, arcseconds from the star"
    - path: findings/code/gaia-dr3-303366704192868352-m33-blue-star-dark-spells/colour_test.py
      label: "Even dimming against dust, for each period"
    - path: findings/code/gaia-dr3-303366704192868352-m33-blue-star-dark-spells/swift_uvot.py
      label: "Swift ultraviolet measurements"
    - path: findings/code/gaia-dr3-303366704192868352-m33-blue-star-dark-spells/plate_test.py
      label: "Tautenburg plate stacks and prediction test"
    - path: findings/code/gaia-dr3-303366704192868352-m33-blue-star-dark-spells/dig12.py
      label: "Fixed-place brightness on single ZTF and CFH12K photos"
    - path: findings/code/gaia-dr3-303366704192868352-m33-blue-star-dark-spells/ph12b.py
      label: "The photo fit used by dig12.py"
    - path: findings/code/gaia-dr3-303366704192868352-m33-blue-star-dark-spells/tau12.py
      label: "Tautenburg plate magnitudes"
    - path: findings/code/gaia-dr3-303366704192868352-m33-blue-star-dark-spells/plates12.py
      label: "Tautenburg plate cut-outs"
    - path: findings/code/gaia-dr3-303366704192868352-m33-blue-star-dark-spells/closer_look_measurements.csv
      label: "Swift, new ZTF, CFH12K and plate results"
    - path: findings/code/gaia-dr3-303366704192868352-m33-blue-star-dark-spells/ztf_new_photos.csv
      label: "New ZTF measurements photo by photo"
  repo: null
  data_inputs: "ZTF DR24 bulk light curves (IRSA); Las Cumbres Observatory public archive; ZTF science photos (IRSA); Swift UVOT (HEASARC); Tautenburg plates (APPLAUSE); CFHT CFH12K and MegaCam (CADC); Hubble PHATTER photometry; Gaia DR4 epoch photometry; Pan-STARRS (MAST)"
credit:
  observed_by: "ZTF, Las Cumbres Observatory, Swift, CFHT, Tautenburg Observatory, Hubble, ESA Gaia, Pan-STARRS"
  measured_by: "Survey catalogues; Derek Gathright with Claude (Las Cumbres and CFHT image measurements)"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter vanished-star hunt"
data:
  survey: "ZTF, Las Cumbres, Swift, Tautenburg plates, CFHT, Hubble, Gaia, Pan-STARRS"
  release: "ZTF DR24 (to October 2025); Las Cumbres to November 2026; Gaia DR4; Hubble PHATTER; Pan-STARRS"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-24"
  sources:
    - "VizieR: 430 tables whose sky coverage includes the star, each queried alone; only B/assocdata/obscore failed"
    - "AAVSO VSX; Gaia DR3 and DR4 variability and orbit tables; a copy of the TNS supernova list (Fink)"
    - "Skydex: search of the public repository for the star's Gaia number"
    - "ALeRCE (ZTF alerts): no object within 15 arcsec"
    - "Web, arXiv, OpenAlex and Astronomer's Telegram searches for the star's name and for similar events in M33; NED; Gaia Science Alerts (27,078 alerts, none within 20 arcsec)"
    - "Recent M33 papers searched for this star: LBV candidates (arXiv 2603.10508), LBV distribution (2503.16349), evolved massive stars (2507.19249), Wolf-Rayet stars (2610.33163)"
    - "SIMBAD (IDIA mirror in South Africa, 24 December 2026): the star is not listed under its LGGS or Gaia DR3 name, and nothing is listed within 9 arcsec; none of the papers on the 7 objects within 20 arcsec has a title about such fades"
    - "Not checked: live TNS (refused us), other alert brokers"
  result: "No earlier report of the dark spells found. The source is catalogued as a blue star (Massey et al. 2006, LGGS). Gaia DR4 flags it as variable, but its 64 visits from 2015 to 2019 show no dips. Hartman et al. 2006 list a variable (221029) 0.86 arcsec away, seen in g only; we did not fetch its light curve, and our CFHT measurements from the same years show no dark spell."
reported_to: "Star Hunter; no astronomical authority yet"
---

## Plain-language summary
A hot blue star in the Triangulum galaxy shone steadily in every survey we could check from 2003 to 2023. In 2024 it lost about nine tenths of its light for months, came back, and then did it again in 2025. It is bright again now. Two telescope networks saw it, and a space telescope shows its ultraviolet light went too. Something may be passing in front of the star, but we don't know what.

## Introduction
Hot massive stars vary, but rarely lose nearly all their light and recover. Long, deep dips are known in a few stars in our own galaxy, such as ASASSN-24fw (about eight months, 4.1 magnitudes, the same in every colour; arXiv 2507.03080), and are put down to dusty material around an unseen companion.

## Methods
We searched ZTF DR24 bulk light curves near M33 for stars that lost light after 2023. For this star we corrected each night with steady stars on the same chip quadrant (93 in green, 207 in red). We then measured 216 good Las Cumbres photos at the star's fixed place, divided by comparison stars, so faint light still counts.

From the ground the star blends with two neighbours seen by Hubble: a small gas cloud 0.6 arcsec away and a red star 1.3 arcsec away. We measured their share on sharp CFHT photos with positions fixed from Hubble: 34% of the blend in green, 40% in red.

**Ultraviolet.** Swift's telescope photographed the spot in 2007-2019, on 9-17 June 2024, and from 15 October to 6 November 2025. We matched 63 to 79 comparison stars, subtracted each dark-spell picture from the normal one, and fitted a star shape at the star's place. Nine normal measurements scatter by 5.8%, which is added to the errors.

**Gaps in 2024 and 2026.** We measured 103 single ZTF photos that the bulk light curves leave out or that are newer than them, against 60 comparison stars each.

**Older light.** We measured three CFHT CFH12K photos (2001-02) and 37 scanned Tautenburg plates (1963-96). For the plates we predicted what the star should look like if normal, or at a tenth of its light, from the CFH12K photos blurred to plate sharpness.

## Results
| When | ZTF green, star alone % | ZTF red % | Las Cumbres green % | Las Cumbres red % |
| --- | --- | --- | --- | --- |
| 2018-2023 | 99 +/- 1 | 97 +/- 1 | 99 +/- 2 | 95 +/- 5 |
| Late Jun-late Oct 2024 | 12 +/- 2 | 5 +/- 7 | 9 +/- 8 | -8 +/- 10 |
| Dec 2024 | 79 +/- 4 | 86 +/- 6 | 71 +/- 5 | 78 +/- 9 |
| Mid Aug-mid Oct 2025 | 7 +/- 8 | 9 +/- 8 | 17 +/- 6 | 5 +/- 9 |
| Dec 2025 | - | - | 58 +/- 5 | 25 +/- 16 |
| Sep-Nov 2026 | - | - | 103 +/- 4 | 113 +/- 9 |

The errors leave out the uncertainty of the neighbours' share, which could move every dark value by several percent.

**The ultraviolet went too.** Star alone, Swift: 5 +/- 5% left in June 2024, 19 +/- 6% in October-November 2025 (mean of three filters). A second measurement gives -12 +/- 9% and 7 +/- 7%. The zero level is uncertain by about 15% more, so read both as "nearly gone".

**A blind repeat.** Separate code, run on the raw photos without being told what we had found, gave 9 +/- 6% (green) and 8 +/- 12% (red) for May-October 2024, 10 +/- 9% and 12 +/- 13% for June-November 2025, and 101 +/- 7% in green for August-November 2026. None of 40 comparison stars faded as much. At least three quarters of the star's light was lost each time; the exact depth depends on the neighbours' share.

**The colour is not decisive.** Our own values prefer even dimming to Milky Way dust (chi2 6.8 against 16.9 for 12 values in autumn 2025), but the repeat finds no preference, and dust in M33 does not follow the Milky Way law (doi 10.3847/1538-4357/ae5702). We draw no conclusion from it.

**Shape of the fades.** The first began slowly: 64 +/- 5% in green by early February 2024, already dark by late May or June (0 +/- 9%, ZTF red), and back from about 15% to 82% between late October and early December 2024. The second ended slowly: 57 +/- 9% (green) and 40 +/- 12% (red) in December 2025, 67 +/- 12% (red) in May-June 2026 and full light by September 2026. Las Cumbres V photos show it still bright on 2-3 December 2026 (117 +/- 23% of its old catalogue light, against 34 +/- 16% in July-October 2025).

**The star is what faded, not a neighbour.** The lost green light in 2025 sat within 0.1 +/- 0.1 arcsec of the star, and what remained sat on the gas cloud.

**No earlier dips.** The star alone was steady in 53 CFHT photos from 2003-2004 and 8 from 2020. Pan-STARRS (2010-14) and 64 Gaia visits (2015-19) also show it at normal brightness. Hubble saw it bright in 1998, 2007 and 2017, and Swift in 2007-2019. The CFH12K photos of 2001-02 agree within their 7 to 23% scale error. On the plates, every season from 1963 to 1996 matches a star at normal light, and the full stack is at least 3.8 sigma from a star at a tenth of it. A half-light spell could hide there. Between observations, short spells could also have been missed.

## Discussion
Something passing in front of the star is our best guess: a dusty disc around a companion, or clumps thrown off by the star. Thin dust, thick dust and a solid edge all fit. A star that only cooled would have kept or gained visible light, which did not happen.

**No simple rhythm.** The spells are about 1.2 years apart, but any strict repeat shorter than 6.4 years would have shown an earlier dark spell.

**What we can't exclude:** a rare change in the star itself, or a shell thrown off by it. The colours (U-B = -0.995) say it is hot, but we found no spectrum, and its place in M33 rests on its colours, brightness and position. Warm dust can't be tested with old infrared surveys, because this patch of M33 is too crowded for their sharpness.

A spectrum now, while the star is bright, would show its type and any companion or disc. JWST programme 9622 has planned infrared pictures that cover this spot, which could show leftover warm dust.
