---
id: spherex-j180312-232805-dusty-nova-2026
name: "SPHEREx J180312.96-232805.4"
short_description: "A star hidden by dust that flared up in early 2026 and was still bright in September, with no report that we could find"
claim: "Dust-obscured classical nova candidate: SPHEREx J180312.96-232805.4 (l 6.711, b -0.635) rose about 300 times at 4 to 5 um, from no more than a 7 mJy blend of neighbours (to 10 September 2025) to a median of 2100 mJy (20 March to 1 April 2026), and faded to 750 mJy by late August 2026. Its warm dust glow grew within the March visit, and it shows excess light at Paschen alpha and Brackett alpha in two visits. No resolved spectrum exists; a stellar merger or a young star's outburst is not fully excluded."
claim_type: "new transient (candidate)"
status: candidate
kind: nova-candidate
uat:
  - "Classical novae"
  - "Novae"
  - "Transient sources"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/spherex-j180312-232805-dusty-nova-2026/wise-2010.webp"
      label: "WISE 4.6 um, 2010"
    - src: "findings/assets/spherex-j180312-232805-dusty-nova-2026/wise-2024.webp"
      label: "WISE 4.6 um, 2024"
    - src: "findings/assets/spherex-j180312-232805-dusty-nova-2026/spherex-2025-08.webp"
      label: "SPHEREx, 29 August 2025"
    - src: "findings/assets/spherex-j180312-232805-dusty-nova-2026/spherex-2026-03.webp"
      label: "SPHEREx, 29 March 2026"
    - src: "findings/assets/spherex-j180312-232805-dusty-nova-2026/spherex-2026-09.webp"
      label: "SPHEREx, 1 September 2026"
  fov_arcsec: 120
  survey: auto
  blink_surveys: ["dss2", "2mass", "unwise"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 270.80401
  dec_deg: -23.46816
  epoch_mjd: null
identifiers:
  - "SPHEREx J180312.96-232805.4"
summary_rows:
  - label: eruption
    value: "between 10 September 2025 and 20 March 2026"
    dim: "SPHEREx did not look at the spot in between"
  - label: before
    value: "no WISE source within 8.5 arcsec, no VISTA star within 1.2 arcsec"
    dim: "the VISTA star at 1.2 arcsec has Ks 17.0; the position is good to about 0.2 arcsec"
  - label: brightest seen
    value: "about 3.2 Jy at 4.4 to 4.6 um on 31 March and 1 April 2026"
    dim: "about magnitude 4.3 at 4.6 um; about 8.2 at 2.15 um on 29 March"
  - label: growing dust glow
    value: "602 to 1350 mJy at 3.75 um in under 7 days"
    dim: "1.63 um changed little (85 and 102 mJy six days apart)"
  - label: hydrogen light
    value: "Paschen alpha 3.2 and 1.7 times the light around it, spring and late summer"
    dim: "single low-resolution readings; Brackett alpha 1.4 and 1.25 times"
  - label: fade
    value: "2.8 times fainter by late August 2026, about 30% more by 22 September"
    dim: "medians at 4 to 5 um"
  - label: control
    value: "six neighbour stars steady within 9%"
    dim: "in the same pictures; see neighbour_control.csv"
  - label: what it needs
    value: "a near-infrared spectrum when the spot leaves the Sun's glare in early 2027"
    dim: "a nova would show broad hydrogen and helium lines"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Brightness (mJy)"
    invert_y: false
    series:
      - label: "4.0 to 5.0 um"
        color: "#C2410C"
        style: points
        points: [[2025.645, 4.5], [2025.645, 4.2], [2025.650, 4.7], [2025.654, 15.0], [2025.658, 7.1], [2025.659, 8.7], [2025.675, 20.0], [2025.678, 10.0], [2025.683, 7.6], [2025.685, 7.6], [2026.230, 2012.6], [2026.234, 2000.1], [2026.235, 2045.1], [2026.238, 1993.7], [2026.240, 2199.2], [2026.243, 2664.4], [2026.246, 3132.1], [2026.248, 3152.2], [2026.648, 819.0], [2026.653, 767.1], [2026.658, 758.0], [2026.660, 734.1], [2026.663, 715.8], [2026.669, 640.3], [2026.723, 475.1], [2026.725, 579.0]]
      - label: "3.0 to 3.8 um"
        color: "#6D3FA0"
        style: points
        points: [[2025.681, 8.1], [2025.685, 16.0], [2025.692, 15.7], [2026.214, 601.5], [2026.223, 851.8], [2026.229, 956.8], [2026.233, 1350.5], [2026.241, 1307.3], [2026.664, 644.8], [2026.671, 426.4], [2026.677, 509.4]]
      - label: "2.0 to 2.5 um"
        color: "#0B6FA4"
        style: points
        points: [[2025.654, 5.1], [2025.659, 8.6], [2025.675, 3.9], [2025.677, 11.2], [2025.692, 5.6], [2026.218, 349.1], [2026.229, 554.4], [2026.240, 265.5], [2026.243, 503.5], [2026.246, 711.9], [2026.658, 84.5], [2026.661, 179.0], [2026.663, 145.8], [2026.675, 152.7]]
      - label: "1.5 to 1.8 um"
        color: "#1B6E53"
        style: points
        points: [[2025.645, 3.4], [2025.645, 2.7], [2025.658, 2.5], [2025.659, 1.3], [2025.678, 0.1], [2025.685, 4.1], [2026.228, 85.1], [2026.235, 44.0], [2026.237, 85.9], [2026.246, 102.5], [2026.648, 24.3], [2026.658, 12.2], [2026.661, 13.9], [2026.669, 8.4], [2026.723, 11.1], [2026.725, 17.2]]
reproduce:
  command: "python3 findings/code/spherex-j180312-232805-dusty-nova-2026/verify.py"
  files:
    - path: findings/code/spherex-j180312-232805-dusty-nova-2026/verify.py
      label: "Recomputes the quoted numbers from the tables"
    - path: findings/code/spherex-j180312-232805-dusty-nova-2026/sagittarius_light_all_readings.csv
      label: "Every SPHEREx reading of the light"
    - path: findings/code/spherex-j180312-232805-dusty-nova-2026/neighbour_control.csv
      label: "Six neighbour stars in the same pictures"
    - path: findings/code/spherex-j180312-232805-dusty-nova-2026/spherex_pictures.csv
      label: "The 538 pictures searched"
    - path: findings/code/spherex-j180312-232805-dusty-nova-2026/candidates_920.csv
      label: "The 920 spots followed through 2025 and 2026"
    - path: findings/code/spherex-j180312-232805-dusty-nova-2026/scan.py
      label: "Compares a SPHEREx picture with what WISE predicts"
    - path: findings/code/spherex-j180312-232805-dusty-nova-2026/weed2.py
      label: "Removes ordinary explanations"
    - path: findings/code/spherex-j180312-232805-dusty-nova-2026/conf.py
      label: "Measures one spot in other SPHEREx pictures"
    - path: findings/code/spherex-j180312-232805-dusty-nova-2026/ts.py
      label: "Follows spots through 2025 and 2026"
    - path: findings/code/spherex-j180312-232805-dusty-nova-2026/lc.py
      label: "All SPHEREx colours at one spot"
    - path: findings/code/spherex-j180312-232805-dusty-nova-2026/spec.py
      label: "Wavelength and light-loss correction for each reading"
    - path: findings/code/spherex-j180312-232805-dusty-nova-2026/erupt14_cells.py
      label: "The closer look, cell by cell"
  repo: null
  data_inputs: "SPHEREx level 2 pictures (IRSA, AWS), NEOWISE-R single exposures and AllWISE (IRSA, AWS), VIRAC2, 2MASS, Gaia DR3, GLIMPSE and Pan-STARRS (VizieR)"
credit:
  observed_by: "SPHEREx (NASA), with WISE, NEOWISE and VISTA before the eruption"
  measured_by: "Derek Gathright with Claude (SPHEREx photometry)"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter eruptingstar hunt"
data:
  survey: "SPHEREx, NEOWISE-R, VVV"
  release: "SPHEREx DR1 and quick releases 2 and 3 (August 2025 to November 2026); NEOWISE 2014 to 2024"
  usage_rules: "Public archival data from IRSA. The VISTA catalogue VIRAC2 is based on observations made with ESO Telescopes at the La Silla Paranal Observatory. We acknowledge ESA Gaia, DPAC and the Photometric Science Alerts Team (http://gsaweb.ast.cam.ac.uk/alerts)."
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: every finding, by position"
    - "VSX (VizieR copy), supernova lists (Rochester, TNS copy at Fink), Gaia supernova classes, Gaia Photometric Science Alerts, ZTF and Rubin alerts at Fink"
    - "Koji Mukai's list of recent Galactic novae (updated 14 December 2026), the CBAT transient page, infrared nova telegrams of 2026"
    - "VizieR: GLOSTAR, 2SXPS, Chandra, XMM slew and eROSITA catalogues, and web search"
    - "Couldn't check: SIMBAD, the live TNS site, ZTF light curves, VLASS pictures, ATLAS and ASAS-SN photometry, and microlensing survey pages"
  result: "No report of this light was found. The nearest TNS entry is 0.8 degrees away."
reported_to: "Star Hunter report 205; no astronomical authority yet"
---

## Plain-language summary
In early 2026 a star flared up near the centre of our Galaxy on the sky, about 300 times brighter than anything seen at that spot before. Thick dust hides it, so it shines almost only in infrared light. It is probably a nova, a dead star that flares when gas stolen from its partner explodes. We found no report of it, and it was still bright in September 2026.

## Introduction
The WISE telescope, which had watched the whole infrared sky since 2010, was switched off in August 2024. A star hidden by dust that erupts now can go unnoticed. NASA's SPHEREx telescope takes public pictures of the whole sky at similar colours, so we compared the two.

## Methods
We took the newest SPHEREx picture at 3.8 to 4.4 um for each part of the Milky Way band, 538 pictures from May to November 2026. From NEOWISE's last year and AllWISE we predicted how each picture should look, and flagged spots more than 2.3 times brighter. After removing flaws and ordinary stars, 920 spots were left. We measured each of them in SPHEREx pictures from 2025 and 2026. The search found three known outbursts by itself: Nova Sct 2026 No. 2, the symbiotic star DDE 175 and TCP J19145161+0800063. For the brightest unreported light we then measured all 324 SPHEREx pictures of the spot, in all six colour bands.

## Results
| When | Readings | 4 to 5 um, median (mJy) |
| --- | --- | --- |
| 24 August to 10 September 2025 | 108 | 7 (blend of faint neighbours) |
| 20 March to 1 April 2026 | 106 | 2123 |
| 25 August to 5 September 2026 | 105 | 748 |
| 22 September 2026 | 4 | 527 (two readings) |

**Colour.** In spring the light rose from about 10 mJy at 1.2 um to 3000 mJy at 5 um. A simple model of hot gas plus warm dust, both behind cold dust, gives a dust temperature near 970 K in spring and 670 K in late summer. The model is rough and does not fix how much dust lies in front.

**Growth.** At 3.75 um it doubled in under a week in March, while 1.63 um changed little. That is what new, warm dust does.

**Hydrogen.** The reading at Paschen alpha stands 3.2 times above the colours around it in spring and 1.7 times in late summer. The light was changing during the spring visit, so the spring factor may be nearer 2. Brackett alpha is also high, by 1.4 and 1.25 times.

**Controls.** Six neighbour stars changed by 9% or less in the same pictures. The position stayed within 0.4 arcsec between visits.

## Discussion
A nova fits best: a rise of at least 8.5 magnitudes at 2.15 um over the nearest VISTA star, hot hydrogen, dust that formed within weeks, and a fade within months. Gravitational lensing is ruled out by the colour changes. An old pulsating star is ruled out because nothing was there for 15 years. A young star's outburst is unlikely, because such stars rarely rise this much and usually stay bright for longer. A merger of two stars can also form dust, and is the main alternative. The distance is unknown. A near-infrared spectrum would settle it.

## Left out
One spring picture at 4.41 um is not used, because its coordinates are off by about 3 pixels and the light falls outside the measured area. The readings at 1.13 and 1.28 um also look high, as oxygen and hydrogen lines would make them, but the scatter there is too large to count them.
