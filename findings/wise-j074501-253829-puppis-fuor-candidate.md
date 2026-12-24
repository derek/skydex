---
id: wise-j074501-253829-puppis-fuor-candidate
name: "WISE J074501.11-253829.6"
short_description: "A hidden star in Puppis that became over 100 times brighter around 2012 and still shines"
claim: "FU Orionis-type outburst candidate: WISE J074501.11-253829.6 = Gaia DR3 5613994603508007680, a known variable of unknown type 1.2 arcsec from the cold clump HIGALBM241.6431-0.6556, rose by about 6 mag in Pan-STARRS z between October 2010 and October 2013 and has faded only slowly since; SPHEREx still finds it 4.4 mag brighter at K in 2025-26 than 2MASS did in 1999. A nebula beside it lit up at the same time, and the far-infrared glow of its cold dust rose at least about sixfold between AKARI (2006-07) and Herschel (November 2012). Gaia DR4 shows no titanium oxide bands, unlike cool giants. We found no report of the outburst; a sharper near-infrared spectrum is needed to tell the outburst type."
claim_type: "new behaviour of a catalogued source (candidate)"
status: candidate
kind: eruptive-young-star-candidate
uat:
  - "FU Orionis stars"
  - "Young stellar objects"
  - "Eruptive variable stars"
moving: false
known_host: true
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/wise-j074501-253829-puppis-fuor-candidate/panstarrs-2010.webp"
      label: "Pan-STARRS z, March 2010"
    - src: "findings/assets/wise-j074501-253829-puppis-fuor-candidate/panstarrs-2012.webp"
      label: "Pan-STARRS z, April 2012"
    - src: "findings/assets/wise-j074501-253829-puppis-fuor-candidate/panstarrs-2013.webp"
      label: "Pan-STARRS z, October 2013"
    - src: "findings/assets/wise-j074501-253829-puppis-fuor-candidate/decam-2017.webp"
      label: "DECam z, January 2017"
  fov_arcsec: 60
  survey: auto
  blink_surveys: ["dss2", "ps1", "unwise"]
  scale_label: null
  figure: "findings/assets/wise-j074501-253829-puppis-fuor-candidate/dust-and-spectrum.webp"
  figure_caption: "Top: the star is dark in the AKARI 90 um map (2006-07) and bright in the Herschel 70 um map (November 2012), beside a steady neighbour. Bottom: Gaia DR4 red light. A cool giant has deep titanium oxide bands; this star and FU Orionis do not."
coords:
  ra_deg: 116.254631
  dec_deg: -25.641553
  epoch_mjd: null
identifiers:
  - "WISE J074501.11-253829.6"
  - "Gaia DR3 5613994603508007680"
  - "2MASS J07450111-2538295"
  - "GDS_J0745011-253829"
  - "ASASSN-V J074501.11-253829.8"
  - "TIC 126774258"
  - "ZTF19aalkisk"
  - "SSTGLMA G241.6432-00.6559"
summary_rows:
  - label: rise in deep red light
    value: "19.9 to 13.8 (Pan-STARRS z), 2010 to October 2013"
    dim: "6.1 mag; the 2013 value is one exposure. y rose 5.4 mag, i rose 5.0 mag by January 2013"
  - label: rise in the infrared
    value: "2.7 mag at 3.4 um, 2.4 mag at 4.6 um, 2010 to October 2014"
    dim: "WISE, NEOWISE; the 3.4 um peak is slightly saturated"
  - label: now
    value: "9.72 at K, 8.92 at 3.4 um, 8.14 at 4.6 um"
    dim: "SPHEREx, October 2025 to October 2026; K was 14.09 in 1999 (2MASS)"
  - label: dust test
    value: "rise of 5.25 (J), 4.94 (H), 4.37 (K) mag"
    dim: "clearing dust alone would need 10.9 at J; the colours allow 0.6 to 1.05 mag at K"
  - label: nebula
    value: "none in 2010, clear from April 2012"
    dim: "6.5 arcsec south of the star; a shallow November 2011 image, near a gap edge, shows none either"
  - label: far-infrared rise
    value: "10.3 Jy at 70 um in November 2012; nothing seen in 2006-07"
    dim: "Herschel against AKARI: up at least 11 times at 65 um and 6 times at 90 um; six neighbouring sources look alike in both"
  - label: optical spectrum
    value: "no titanium oxide: band depth -0.01 at 710 nm"
    dim: "Gaia DR4; nine known FU Orionis stars -0.10 to 0.05, 27 of 42 nearby pulsing stars 0.25 to 0.80; the other 15 are carbon-rich or lack deep bands"
  - label: power before the rise
    value: "at most about 90 Suns at 5.6 kpc, 1.2 to 500 um"
    dim: "a giant of 1,000 Suns would have to be at least about 19 kpc away"
  - label: company
    value: "cold clump HIGALBM241.6431-0.6556, 1.2 arcsec away"
    dim: "listed at 5.6 kpc; Class I source in the GLIMPSE360 list of Winston et al. (2020)"
  - label: velocity
    value: "98 +- 5 (Gaia DR3), 76 +- 4 km/s (DR4)"
    dim: "the clump moves at about 86 km/s; a circular orbit at 5.6 kpc gives 79 km/s"
  - label: spectrum
    value: "water vapour, CO, water ice and CO2 ice dips"
    dim: "SPHEREx, 0.95 to 2.42 um: misfit 21 against Gaia18dvy behind dust, 198 against an M7 giant behind dust (30 degrees of freedom); a giant in warm dust gives 18, so this alone does not decide"
  - label: control
    value: "13 neighbours, 2010 to 2024: typical change 0.04 mag"
    dim: "largest 0.37 mag, a red star 102 arcsec away"
  - label: what it needs
    value: "a near-infrared spectrum"
    dim: "it is bright enough for a small telescope"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Magnitude"
    invert_y: true
    series:
      - label: "Deep red, 0.87 um (Pan-STARRS z)"
        color: "#6D3FA0"
        style: points
        points: [[2010.24, 19.77], [2010.24, 19.71], [2010.83, 19.82], [2010.83, 20.45], [2011.87, 17.08], [2012.28, 14.89], [2012.28, 14.91], [2013.81, 13.84]]
      - label: "Red, 0.78 um (Gaia RP)"
        color: "#1B6E53"
        style: points
        points: [[2015.13, 14.15], [2015.58, 14.33], [2016.01, 14.45], [2016.6, 14.55], [2017.01, 14.69], [2017.49, 14.71], [2018.06, 14.86], [2018.5, 14.83], [2019.1, 14.84], [2019.61, 14.89], [2020.04, 14.9]]
      - label: "3.4 um (WISE, NEOWISE)"
        color: "#0B6FA4"
        style: points
        points: [[2010.3, 10.61], [2010.82, 10.48], [2014.83, 7.87], [2015.29, 8.09], [2015.82, 8.27], [2016.27, 8.35], [2016.83, 8.51], [2017.27, 8.56], [2017.83, 8.64], [2018.26, 8.7], [2018.82, 8.63], [2019.25, 8.71], [2019.83, 8.77], [2020.25, 8.73], [2020.82, 8.77], [2021.25, 8.85], [2021.82, 8.91], [2022.25, 8.91], [2022.83, 8.89], [2023.26, 8.91], [2023.82, 8.89], [2024.25, 8.89]]
      - label: "4.6 um (WISE, NEOWISE)"
        color: "#C2410C"
        style: points
        points: [[2010.3, 9.56], [2010.82, 9.48], [2014.83, 7.12], [2015.29, 7.34], [2015.82, 7.59], [2016.27, 7.65], [2016.83, 7.78], [2017.27, 7.86], [2017.83, 7.94], [2018.26, 8.01], [2018.82, 7.94], [2019.25, 8.01], [2019.83, 8.11], [2020.25, 8.04], [2020.82, 8.07], [2021.25, 8.17], [2021.82, 8.23], [2022.25, 8.23], [2022.83, 8.19], [2023.26, 8.2], [2023.82, 8.15], [2024.25, 8.16]]
      - label: "SPHEREx, 3.4 um band"
        color: "#4A6FA5"
        style: points
        points: [[2025.81, 8.89], [2026.29, 8.92], [2026.81, 8.94]]
      - label: "SPHEREx, 4.6 um band"
        color: "#8A5A00"
        style: points
        points: [[2025.81, 8.12], [2026.29, 8.14], [2026.81, 8.17]]
reproduce:
  command: "python3 findings/code/wise-j074501-253829-puppis-fuor-candidate/verify.py"
  files:
    - path: findings/code/wise-j074501-253829-puppis-fuor-candidate/verify.py
      label: "Recomputes the quoted numbers from the tables"
    - path: findings/code/wise-j074501-253829-puppis-fuor-candidate/analyze.py
      label: "Fetches the brightness history again from Pan-STARRS, WISE and NEOWISE"
    - path: findings/code/wise-j074501-253829-puppis-fuor-candidate/closer_look.py
      label: "Recomputes the nebula, spectrum, motion and distance numbers"
    - path: findings/code/wise-j074501-253829-puppis-fuor-candidate/cloud_light.csv
      label: "Light of the nebula and the star, 2010 to 2017"
    - path: findings/code/wise-j074501-253829-puppis-fuor-candidate/spectra_compared.csv
      label: "Spectrum beside Gaia18dvy, a red giant and a red dwarf"
    - path: findings/code/wise-j074501-253829-puppis-fuor-candidate/spectrum_match.csv
      label: "Fit of every comparison spectrum, with and without warm dust"
    - path: findings/code/wise-j074501-253829-puppis-fuor-candidate/explanations.py
      label: "Recomputes the far-infrared rise, titanium oxide and power numbers"
    - path: findings/code/wise-j074501-253829-puppis-fuor-candidate/far_infrared.csv
      label: "AKARI and Herschel light of the star and of six neighbours"
    - path: findings/code/wise-j074501-253829-puppis-fuor-candidate/gaia_bands.csv
      label: "Band depths in Gaia DR4 spectra: this star, known outbursts, pulsing stars"
    - path: findings/code/wise-j074501-253829-puppis-fuor-candidate/explanations.csv
      label: "Every explanation tested, with the verdict and the reason"
    - path: findings/code/wise-j074501-253829-puppis-fuor-candidate/hunt3.py
      label: "Functions for downloads and SPHEREx fits"
    - path: findings/code/wise-j074501-253829-puppis-fuor-candidate/erupt.py
      label: "The comparison of catalogue stars in one patch"
    - path: findings/code/wise-j074501-253829-puppis-fuor-candidate/since2010.py
      label: "The comparison with 2010"
    - path: findings/code/wise-j074501-253829-puppis-fuor-candidate/pick_history.csv
      label: "WISE, NEOWISE and SPHEREx half-year values"
    - path: findings/code/wise-j074501-253829-puppis-fuor-candidate/pick_panstarrs.csv
      label: "Pan-STARRS single detections"
    - path: findings/code/wise-j074501-253829-puppis-fuor-candidate/pick_gaia_dr4.csv
      label: "Gaia DR4 visit-by-visit brightness"
    - path: findings/code/wise-j074501-253829-puppis-fuor-candidate/pick_ztf.csv
      label: "ZTF brightness by quarter year"
    - path: findings/code/wise-j074501-253829-puppis-fuor-candidate/pick_spherex.csv
      label: "SPHEREx measurements"
    - path: findings/code/wise-j074501-253829-puppis-fuor-candidate/spectrum_binned_with_neighbour.csv
      label: "Spectrum of the star and of an ordinary neighbour"
    - path: findings/code/wise-j074501-253829-puppis-fuor-candidate/dust_test.csv
      label: "Rise in five bands against clearing dust"
    - path: findings/code/wise-j074501-253829-puppis-fuor-candidate/neighbours_2010_to_now.csv
      label: "Neighbouring stars, 2010 to 2024"
    - path: findings/code/wise-j074501-253829-puppis-fuor-candidate/brighter_since_2010_136_stars.csv
      label: "All 136 stars that stayed brighter, with verdicts"
    - path: findings/code/wise-j074501-253829-puppis-fuor-candidate/patches.csv
      label: "The 450 patches searched"
  repo: null
  data_inputs: "AKARI far-infrared all-sky maps, Herschel Hi-GAL maps (ESA archive), WISE and NEOWISE-R single exposures (IRSA, AWS), Pan-STARRS DR2 (MAST), Gaia DR4 (ESA), ZTF and SPHEREx public images (IRSA, AWS), 2MASS, VPHAS+ (ESO), DECaPS (DECam), IRTF Spectral Library"
credit:
  observed_by: "Pan-STARRS1, WISE and NEOWISE, Gaia, ZTF, SPHEREx, 2MASS, AKARI, Herschel (Hi-GAL), Spitzer (GLIMPSE360), VPHAS+, DECaPS"
  measured_by: "Survey catalogues; Derek Gathright with Claude (SPHEREx photometry)"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter eruptingstar hunt"
data:
  survey: "WISE, NEOWISE-R, Pan-STARRS1, Gaia, ZTF, SPHEREx, 2MASS"
  release: "WISE 2010; NEOWISE 2014 to 2024; Pan-STARRS DR2; Gaia DR4; SPHEREx public images to October 2026"
  usage_rules: "Public archival data. This work has made use of data from the ESA mission Gaia, processed by the Gaia DPAC. Based in part on data products from observations made with ESO Telescopes at the La Silla Paranal Observatory (VPHAS+)."
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: every finding, by name and position"
    - "VSX, Gaia DR3 and DR4 variability, TOI, CTOI and TESS eclipsing binaries"
    - "VizieR: 204 catalogue tables whose sky coverage includes the star"
    - "The published list of eruptive young stars (JKAS 58, 209) and the text of about 20 papers on infrared outbursts"
    - "OpenAlex full-text search and Zenodo, by eight names; web search"
    - "SIMBAD's label, through the VarWISE catalogue (SIMBAD itself did not answer): long-period variable candidate"
    - "arXiv 2504.21237: its 717 stars all come from the SPICY catalogue, which does not hold this star"
    - "Couldn't check: the WISE Transients Project alerts (arXiv 2611.38160), which have no public address yet and probably include this star"
  result: "Known as a variable: VSX lists it as GDS_J0745011-253829, type VAR, and ASAS-SN and Gaia lists treat it as a long-period red variable (29.5 days). ZTF sends unclassified alerts for it (ZTF19aalkisk). Known as a Class I infrared source. No report of the 2011 to 2013 outburst was found."
reported_to: "Star Hunter report 198; no astronomical authority yet"
---

## Plain-language summary
A faint star hidden in a dusty cloud became more than 100 times brighter in deep red light between 2011 and 2013, and it still shines today. Baby stars may gain part of their weight in feeding bursts that look like this.

## Introduction
In FU Orionis outbursts, gas from a young star's disc falls onto it much faster than usual, and the star can stay bright for decades. This star was in catalogues only as a variable of unknown type. WISE, whose survey led us to it, was switched off during the rise.

## Methods
We compared 2024 with 2010 WISE and NEOWISE data for 14,087,800 stars in 450 Milky Way patches; 136 stayed at least 0.5 mag brighter, and this is one of them. We then read Pan-STARRS, Gaia, ZTF and SPHEREx, which were not used to find it. As a check, the same method recovers the known outburst Gaia18dvy, and 13 neighbours of this star stayed steady, with a typical change of 0.04 mag.

## Results
| When | z (0.87 um) | 3.4 um | 4.6 um |
| --- | --- | --- | --- |
| 2010 | 19.9 | 10.54 | 9.52 |
| November 2011 | 17.1 | | |
| April 2012 | 14.9 | | |
| October 2013 | 13.8 | | |
| October 2014 | | 7.87 | 7.12 |
| Early 2024 | | 8.89 | 8.16 |
| 2025 to 2026 | | 8.92 | 8.14 |

One z reading from October 2012 (13.13) is left out, because its own aperture value disagrees (17.5).

**Dust.** Clearing dust would have brightened J far more than K. The rises were 5.25 and 4.37 mag, so dust explains at most about 1 mag at K.

**Nebula.** A cloud south of the star is absent in 2010 and clear from April 2012, at about 3% of the star's r light.

**Cold dust.** AKARI saw nothing here at 65 and 90 um in 2006-07. Herschel measured 10.3 Jy at 70 um in November 2012. Six other compact sources look alike in both. The far-infrared light rose at least 6 to 11 times, so the total power rose.

**Spectra.** Gaia DR4 shows no titanium oxide bands, like nine known FU Orionis stars and unlike M-type giants. From 0.95 to 2.42 um, SPHEREx shows water vapour and matches Gaia18dvy behind 0.45 mag of extra dust at K. Another FU Orionis star, V582 Aurigae, does not match.

**Rhythm.** The listed periods (29.5 and 289 days) do not stand out in Gaia DR4 once the slow fade is removed.

## Discussion
A pulsing giant, bare or wrapped in dust, does not fit: no titanium oxide, too little light before the rise, and a heavy reservoir of cold dust that brightened. Clearing dust alone cannot raise the far-infrared light. Novae, lensing and active galaxies fail on colour, duration or position. A stellar merger is very unlikely but not excluded. The open question is the kind of young-star outburst: FU Orionis type or a shorter one. The distance rests on the clump (5.6 kpc); the Gaia DR4 velocity (76 km/s) agrees, but it differs from the DR3 value by 22 km/s. A near-infrared spectrum with CO bands would settle the type.
