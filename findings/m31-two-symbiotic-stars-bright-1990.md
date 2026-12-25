---
id: m31-two-symbiotic-stars-bright-1990
name: "M31SyS J004421.89+415125.6 and M31SyS J004353.59+415323.3"
short_description: "Two star pairs in Andromeda: unseen in 1985, bright in the early 1990s, under 3% of that light left in 2022"
claim: "Candidate symbiotic novae in M31: two known symbiotic stars had unreported outbursts around 1990. M31SyS J004421.89+415125.6 was fainter than B = 21.1 on plates of 1984 to 1985, B = 19.59 in September 1990, still B = 19.5 to 19.7 in 1995 to 1996, then B = 21.24 by 2000 to 2002, 23.2 to 23.5 in October 2016 and 23.5 to 23.8 in July 2022. M31SyS J004353.59+415323.3 was not seen on eight plates of 1984 to 1987 (five reach B = 20.8 to 21.3), was B = 20.15 in September 1990 and 19.8 to 20.6 on all five plates of 1992, 24.3 to 24.5 in 2016, and was not detected in July 2022. No spectrum from the bright years was found."
claim_type: "new behaviour of catalogued sources (candidate)"
status: candidate
kind: variable-star-candidate
uat:
  - "Symbiotic novae"
  - "Symbiotic binary stars"
  - "Andromeda Galaxy"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/m31-two-symbiotic-stars-bright-1990/first-1985.webp"
      label: "First star, Tautenburg blue plate, Sep 1985"
    - src: "findings/assets/m31-two-symbiotic-stars-bright-1990/first-1992.webp"
      label: "First star, Tautenburg blue plate, Sep 1992"
    - src: "findings/assets/m31-two-symbiotic-stars-bright-1990/first-2016.webp"
      label: "First star, CFHT MegaCam g, Oct 2016"
    - src: "findings/assets/m31-two-symbiotic-stars-bright-1990/second-1985.webp"
      label: "Second star, Tautenburg blue plate, Sep 1985"
    - src: "findings/assets/m31-two-symbiotic-stars-bright-1990/second-1992.webp"
      label: "Second star, Tautenburg blue plate, Sep 1992"
    - src: "findings/assets/m31-two-symbiotic-stars-bright-1990/second-2016.webp"
      label: "Second star, CFHT MegaCam g, Oct 2016"
  fov_arcsec: 40
  survey: auto
  blink_surveys: ["dss2", "ps1"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 11.09125
  dec_deg: 41.857139
  epoch_mjd: null
identifiers:
  - "M31SyS J004421.89+415125.6"
  - "LGGS J004421.90+415125.7"
  - "PS1 158220110911399133"
  - "M31V J00442188+4151255"
  - "M31SyS J004353.59+415323.3"
  - "PS1 158260109732098439"
  - "M31V J00435354+4153232"
summary_rows:
  - label: before
    value: "not seen, B > 21.1 and B > 21.3"
    dim: "Tautenburg plates, 1984 to 1985"
  - label: bright phase
    value: "B 19.59 and B 20.15"
    dim: "Magnier 1992 catalogue, photos of Sep 1990; all five plates of 1992 show both stars"
  - label: peak power
    value: "M_B about -5.1 and -4.5"
    dim: "for 785 kpc and Galactic dust only; PU Vul's flat peak was near M_V -5.6"
  - label: October 2016
    value: "B 23.2 to 23.5 and B 24.3 to 24.5"
    dim: "2.7 to 3.5% and 1.8 to 2.3% of the 1990 light"
  - label: July 2022
    value: "B 23.5 to 23.8 and not detected"
    dim: "2.1 to 2.7% of the 1990 light; second star fainter than about B 24.3"
  - label: how common
    value: "3 of 28 known symbiotic stars in M31"
    dim: "were brighter than B 21 in 1990; the third is M31SyS J003857.17+403132.2"
  - label: main doubt
    value: "cause is inferred"
    dim: "no spectrum from the bright years"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Blue magnitude B"
    invert_y: true
    series:
      - label: "First star, seen on plates and in catalogues"
        color: "#0072B2"
        style: points
        points: [[1990.72, 19.59, 0.03], [1992.6, 19.83, 0.32], [1992.65, 20.02, 0.36], [1992.73, 19.76, 0.44], [1992.74, 19.54, 0.38], [1992.75, 19.53, 0.29], [1995.9, 19.52, 0.27], [1996.95, 19.69, 0.3], [2001.0, 21.24, 0.03]]
      - label: "First star, CFHT; error is the colour assumption"
        color: "#56B4E9"
        style: points
        points: [[2004.6, 22.37, 0.17], [2004.73, 22.39, 0.16], [2005.82, 22.64, 0.17], [2009.7, 22.61, 0.16], [2016.77, 23.37, 0.14], [2022.56, 23.65, 0.14]]
      - label: "Second star, seen on plates and in catalogues"
        color: "#D55E00"
        style: points
        points: [[1990.72, 20.15, 0.15], [1992.6, 20.27, 0.21], [1992.65, 19.77, 0.26], [1992.73, 20.06, 0.56], [1992.74, 20.36, 0.2], [1992.75, 20.55, 0.29], [2001.5, 22.63, 0.07]]
      - label: "Second star, CFHT; error is the colour assumption"
        color: "#E69F00"
        style: points
        points: [[2004.61, 23.47, 0.16], [2004.73, 23.42, 0.16], [2005.82, 23.86, 0.17], [2009.67, 24.33, 0.17], [2016.77, 24.39, 0.14]]
reproduce:
  command: "python3 findings/code/m31-two-symbiotic-stars-bright-1990/analyze.py"
  files:
    - path: findings/code/m31-two-symbiotic-stars-bright-1990/analyze.py
      label: "Prints every brightness number quoted here"
    - path: findings/code/m31-two-symbiotic-stars-bright-1990/plate_brightness.csv
      label: "Both stars and twelve comparison stars on plates, with limits"
    - path: findings/code/m31-two-symbiotic-stars-bright-1990/digital_brightness.csv
      label: "Both stars on CFHT photos, 2003 to 2022"
    - path: findings/code/m31-two-symbiotic-stars-bright-1990/published_brightness.csv
      label: "Brightness from published catalogues"
    - path: findings/code/m31-two-symbiotic-stars-bright-1990/symbiotic_stars_1990_and_2000.csv
      label: "All 35 listed M31 symbiotic stars in 1990 and 2000"
    - path: findings/code/m31-two-symbiotic-stars-bright-1990/plates15.py
      label: "Reads the Tautenburg plate scans"
    - path: findings/code/m31-two-symbiotic-stars-bright-1990/tau15.py
      label: "Measures a star and the limit on a plate"
    - path: findings/code/m31-two-symbiotic-stars-bright-1990/cfht15.py
      label: "Measures a star on digital photos"
    - path: findings/code/m31-two-symbiotic-stars-bright-1990/cfm.py
      label: "Runs it on every CFHT photo"
  repo: null
  data_inputs: "Tautenburg Schmidt plates (APPLAUSE DR4; numbers in plate_brightness.csv), CFHT MegaCam photos (CADC; numbers in digital_brightness.csv), VizieR II/208, J/AJ/131/2478, J/A+A/459/321 and J/ApJS/240/21. The large image files are not included."
credit:
  observed_by: "Tautenburg Observatory, McGraw-Hill 1.3 m (Kitt Peak), Local Group Galaxies Survey, CFHT, Isaac Newton Telescope"
  measured_by: "Derek Gathright with Claude (plates and CFHT photos); published catalogues"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter vanished-star hunt"
data:
  survey: "APPLAUSE, Magnier 1992, LGGS, CFHT"
  release: "APPLAUSE DR4; public CADC archive; VizieR"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-25"
  sources:
    - "Skydex: every finding, by name and position"
    - "VizieR: 310 of 311 tables covering the first star and 245 of 246 covering the second, each queried alone; only B/assocdata/obscore failed"
    - "New Online Database of Symbiotic Variables: both listed, no outburst recorded"
    - "Mikolajewska et al. 2014 (arXiv 1406.3080), full text"
    - "M31 nova catalogues of Pietsch 2007, Henze 2008 and Shafter 2011: nearest listed nova over 200 arcsec from either star"
    - "VSX and two web searches"
    - "NED: both positions listed only as emission-line or H II region candidates"
    - "USNO-B1.0: lists the first star at B2 19.33 and R2 18.52 on second-epoch Palomar plates (mean epoch 1991.0) and not on the first-epoch plates"
    - "SIMBAD, by name only, from a stored copy at the CfA name resolver (25 Dec 2026): both are typed as variable stars, with 6 and 5 references; the reference lists could not be read"
    - "Not checked: the SIMBAD reference lists and a position search (the main site is offline and the mirror refused every connection on 24 and 25 Dec 2026); the 1999 to 2003 light curves of Vilardell et al. 2006 (CDS file server offline)"
  result: "Both stars are known symbiotic stars (Mikolajewska et al. 2014) and low-level variables (Vilardell et al. 2006). No source found reports that they were bright around 1990 or their fade."
reported_to: "Star Hunter; no astronomical authority yet"
---

## Plain-language summary
Two star pairs in the Andromeda galaxy were too faint to see in 1985, shone brightly in the early 1990s, and had faded to 2 to 3% of that light by 2016. They look like very slow eruptions on small dead stars.

## Introduction
In a symbiotic star, a hot white dwarf feeds on a red giant. Rare ones, called symbiotic novae, flare up and stay bright for years or decades. Both stars were classed as symbiotic in 2014 from their spectra (Mikolajewska et al.).

## Methods
We compared 485,388 entries of a 1990 catalogue of Andromeda (Magnier et al. 1992) with Kitt Peak photos from 2000 to 2002 and with Pan-STARRS. The same search found novae M31N 1990-09a and 1990-09d again. We then measured the two best faders on Tautenburg blue plates and CFHT photos. A star counts as seen on a plate when under 2.5% of empty spots there are as bright.

## Results
| When | First star, B | Second star, B |
| --- | --- | --- |
| 1984 to 1985 (5 plates) | not seen, > 21.1 | not seen, > 21.1 |
| Aug to Sep 1987 (3 plates) | faint hint near 21.2 | not seen, > 21.0 |
| Sep 1990 | 19.59 | 20.15 |
| Aug to Sep 1992 (5 plates) | 19.5 to 20.0 | 19.8 to 20.6 |
| Nov 1995, Dec 1996 | 19.5, 19.7 | faint hint near 21 |
| about 2001 | 21.24 | 22.63 |
| 2004 | 22.2 to 22.6 | 23.3 to 23.6 |
| Oct 2016 | 23.2 to 23.5 | 24.3 to 24.5 |
| Jul 2022 | 23.5 to 23.8 | not detected, > 24.3 |

Ranges for CFHT cover assumed colours B-V of 0.2 to 0.8. Six comparison stars near B 19.6, close to the first star, changed by 0.3 mag or less between plates before and after 1990. Blending with neighbours cannot explain the bright phase, because the same plates show nothing there in 1984 and 1985.

For the first star, the three plates of 1987 each give a weak signal near B 21.2 (chances of empty sky being as bright: 3.0, 5.8 and 3.3%; about 0.1% together), while the five plates of 1984 to 1985 give none, so its rise had probably begun by 1987. The second star shows nothing in 1987. Its two plates of 1995 and 1996 give a weak hint near B 21 (about 4% together), so it had probably begun to fade by then.

## Discussion
Of the 28 listed symbiotic stars in Andromeda covered by the 1990 photos, three were brighter than B 21: these two and M31SyS J003857.17+403132.2, which was bright from at least 1953. At 785 kpc, with Galactic dust only, the 1990 values are M_B about -5.1 (M_V -5.2, B-V 0.17) and M_B about -4.5 (M_V -5.0, B-V 0.46). That is close to the flat peak of the symbiotic nova PU Vul (M_V near -5.6 from V 8.6 and the distance and reddening of Kato et al. 2011, 2012), which lasted about eight years and showed a similar yellow-white colour. The first star stayed bright for at least six years and rose over about three. Our best guess is therefore symbiotic novae, but a long, bright active phase of the ordinary kind cannot be ruled out without a spectrum from the bright years. New spectra would show whether the white dwarfs are still changing.
