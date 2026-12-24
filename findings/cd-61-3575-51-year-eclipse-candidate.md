---
id: cd-61-3575-51-year-eclipse-candidate
name: "CD-61 3575 (Hen 3-814)"
short_description: "Red supergiant that lost half its blue light in 1931-33 and again in 1982-84: probably a 51-year eclipse"
claim: "Long-period eclipsing binary candidate: on Harvard plates (DASCH DR7) the M2 Ia-Iab supergiant CD-61 3575, which has a known B-type companion, was 0.77 mag fainter in blue light from before 1931.15 to 1933.2 (40 nights) and 0.84 mag fainter from 1982 to 1984.1 (10 nights), and near its usual level on the other plates from the 1890s to 1989. If these are successive eclipses of the B star by the supergiant, the period is 50.9 yr (95% range 50.8 to 51.0) and the next begins about 2032.2. The companion's share of the light in the Gaia DR3 spectrum predicts a fade of about the observed size. This came from a search for Betelgeuse-like mass ejections, and it shows that an eclipse can pass for one. On red-sensitive plates the 1982-84 fade was only about 0.19 mag, where ordinary dust in front of the whole star would give about 0.5. Only two fades have been seen and no orbit has been measured, so a disc or dust hiding only the companion is not excluded."
claim_type: "new behaviour of a catalogued source (candidate)"
status: candidate
kind: long-period-eclipsing-binary-candidate
hunt: episodic-mass-ejections-massive-stars
uat:
  - "Eclipsing binary stars"
  - "M supergiant stars"
  - "Stellar mass loss"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-23"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/cd-61-3575-51-year-eclipse-candidate/plate-1930-normal.webp"
      label: "Harvard plate b54238, 19 May 1930, normal"
    - src: "findings/assets/cd-61-3575-51-year-eclipse-candidate/plate-1932-faded.webp"
      label: "Harvard plate b55892, 30 March 1932, faded"
    - src: "findings/assets/cd-61-3575-51-year-eclipse-candidate/plate-1934-normal.webp"
      label: "Harvard plate b58032, 19 March 1934, normal"
  fov_arcsec: 360
  survey: auto
  blink_surveys: ["dss2", "unwise"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 191.067241
  dec_deg: -61.939220
  epoch_mjd: null
identifiers:
  - "CD-61 3575"
  - "Gaia DR3 6055427493901807104"
  - "TIC 434362356"
  - "TYC 8992-314-1"
  - "Hen 3-814"
  - "SS73 35"
  - "ASAS J124416-6156.4"
  - "IRAS 12413-6139"
summary_rows:
  - label: first fade
    value: "1931.15 or earlier to 1933.2"
    dim: "0.77 mag, 40 nights; last bright plate 1930.56"
  - label: second fade
    value: "between 1981.3 and 1982.3, to 1984.1"
    dim: "0.84 mag, 10 nights"
  - label: neighbours in the same plates
    value: "within 0.07 mag (first), 0.11 (second)"
    dim: "28 stars; one reached +0.23 in the second"
  - label: second fade in red light
    value: "0.19 +- 0.05 mag (12 comparison stars: -0.08 to +0.09)"
    dim: "dust would give about 0.5; hiding the companion about 0.1"
  - label: speed change, Gaia DR4 2014-2020
    value: "+0.39 +- 0.16 km/s per year"
    dim: "no orbit shown: 22 of 52 similar supergiants drift as much"
  - label: period if both are eclipses
    value: "50.9 yr (50.8 to 51.0)"
    dim: "from two fades only"
  - label: next fade
    value: "begins about 2032.2, middle 2033.8"
    dim: "95% range for the start 2032.0 to 2032.6"
  - label: companion's share of the light
    value: "77% at 390-430 nm, 48% at 430-470 nm"
    dim: "Gaia DR3 spectrum against similar supergiants"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Blue magnitude"
    invert_y: true
    series:
      - label: "DASCH plates, half-year medians"
        color: "#0B6FA4"
        style: points
        points: [[1896.32, 11.91], [1899.32, 12.12], [1900.32, 11.97], [1901.34, 12.06], [1902.33, 12.12], [1902.65, 12.05], [1903.31, 12.07], [1904.31, 12.06], [1905.29, 11.99], [1906.35, 12.2], [1907.4, 12.13], [1908.39, 12.19], [1908.51, 12.17], [1909.35, 12.04], [1913.36, 12.16], [1914.44, 11.95], [1915.34, 12.05], [1917.34, 12.18], [1918.34, 12.2], [1919.42, 12.23], [1919.58, 12.2], [1920.37, 12.19], [1922.38, 12.17], [1923.34, 12.05], [1924.37, 12.16], [1924.53, 12.06], [1925.4, 12.27], [1925.59, 12.18], [1926.38, 12.13], [1926.53, 12.09], [1928.3, 12.04], [1928.54, 12.09], [1929.23, 12.07], [1930.25, 12.03], [1931.36, 12.79], [1931.54, 12.99], [1932.32, 12.97], [1932.56, 12.69], [1933.3, 12.33], [1934.32, 12.24], [1935.34, 12.19], [1935.53, 12.14], [1936.34, 12.17], [1936.53, 12.09], [1937.31, 12.08], [1937.7, 12.06], [1938.3, 12.12], [1938.62, 12.13], [1939.32, 12.23], [1939.63, 12.2], [1940.3, 12.25], [1940.56, 12.23], [1941.33, 12.25], [1941.55, 12.2], [1942.32, 12.24], [1942.52, 12.16], [1943.27, 12.13], [1943.7, 12.21], [1944.28, 12.06], [1944.63, 12.08], [1945.3, 12.13], [1945.58, 12.09], [1946.32, 12.06], [1946.54, 12.1], [1947.33, 12.15], [1947.53, 12.12], [1948.29, 12.2], [1948.64, 12.11], [1949.31, 12.07], [1949.57, 12.13], [1950.31, 12.1], [1950.56, 12.06], [1951.14, 12.14], [1952.28, 12.09], [1953.21, 11.97], [1954.41, 11.88], [1971.32, 12.1], [1979.23, 11.86], [1981.16, 12.2], [1982.37, 12.91], [1983.25, 13.0], [1984.21, 12.19], [1984.68, 12.17], [1985.27, 12.04], [1986.24, 11.96], [1987.31, 11.98], [1987.6, 12.2], [1988.33, 11.87], [1988.73, 12.37], [1989.26, 12.08]]
      - label: "28 plates measured again"
        color: "#C2410C"
        style: points
        points: [[1934.21, 12.32], [1934.21, 12.23], [1934.22, 12.24], [1933.41, 12.27], [1934.35, 12.37], [1934.45, 12.25], [1985.39, 12.2], [1985.44, 12.01], [1985.52, 12.35], [1930.08, 12.32], [1930.33, 12.14], [1930.38, 12.49], [1930.38, 12.39], [1930.1, 12.4], [1930.4, 12.14], [1930.46, 12.04], [1979.4, 12.49], [1981.19, 12.27], [1981.25, 12.29], [1932.24, 13.27], [1932.34, 12.95], [1932.56, 12.72], [1932.26, 13.48], [1932.27, 13.2], [1932.29, 13.18], [1982.46, 13.23], [1983.11, 13.37], [1983.42, 12.92]]
reproduce:
  command: "python3 findings/code/cd-61-3575-51-year-eclipse-candidate/recheck.py"
  files:
    - path: findings/code/cd-61-3575-51-year-eclipse-candidate/recheck.py
      label: "Downloads the star and 20 neighbours from DASCH and measures both fades again (about 10 seconds)"
    - path: findings/code/cd-61-3575-51-year-eclipse-candidate/plate_history.csv
      label: "Every plate reading used"
    - path: findings/code/cd-61-3575-51-year-eclipse-candidate/plate_remeasurement.csv
      label: "28 plates measured again with our own aperture photometry"
    - path: findings/code/cd-61-3575-51-year-eclipse-candidate/red_plate_test.csv
      label: "Red-light dimming in 1982-84, this star and 12 comparison stars"
    - path: findings/code/cd-61-3575-51-year-eclipse-candidate/redmag.py
      label: "Red-plate image sizes turned into magnitudes"
    - path: findings/code/cd-61-3575-51-year-eclipse-candidate/gaia_dr4_light.csv
      label: "Gaia DR4 brightness, visit by visit"
    - path: findings/code/cd-61-3575-51-year-eclipse-candidate/gaia_dr4_speed.csv
      label: "Gaia DR4 radial velocities, visit by visit"
    - path: findings/code/cd-61-3575-51-year-eclipse-candidate/gaia_dr4_speed_controls.csv
      label: "Velocity drifts of 52 other cool supergiants"
    - path: findings/code/cd-61-3575-51-year-eclipse-candidate/neighbour_stars.csv
      label: "28 neighbours in the same two windows"
    - path: findings/code/cd-61-3575-51-year-eclipse-candidate/flagged_events.csv
      label: "All 49 flagged events in 740 supergiants, with verdicts"
    - path: findings/code/cd-61-3575-51-year-eclipse-candidate/stars_searched.csv
      label: "The 889 stars, 740 with usable histories"
    - path: findings/code/cd-61-3575-51-year-eclipse-candidate/planted_fades.csv
      label: "Share of planted fades recovered, by decade"
    - path: findings/code/cd-61-3575-51-year-eclipse-candidate/ordinary_star_control.csv
      label: "The 106 control stars"
    - path: findings/code/cd-61-3575-51-year-eclipse-candidate/det.py
      label: "Cleaning and fade rule used in the search"
    - path: findings/code/cd-61-3575-51-year-eclipse-candidate/inj.py
      label: "Planted-fade test"
    - path: findings/code/cd-61-3575-51-year-eclipse-candidate/phot.py
      label: "Aperture photometry on the plate cut-outs"
    - path: findings/code/cd-61-3575-51-year-eclipse-candidate/dec.py
      label: "Hot-companion test on the Gaia spectrum"
    - path: findings/code/cd-61-3575-51-year-eclipse-candidate/tim.py
      label: "Fit of the eclipse times"
  repo: null
  data_inputs: "DASCH DR7 light curves and plate cut-outs (StarGlass API), Gaia DR3 XP sampled spectra (VizieR I/355), Gaia DR4 epoch photometry and radial velocities, Messineo & Brown 2019 (J/AJ/158/20)"
credit:
  observed_by: "Harvard College Observatory plate stacks, digitized by DASCH; Gaia; ASAS; AAVSO observers"
  measured_by: "DASCH DR7 photometry; Derek Gathright with Claude (plate remeasurement and spectrum test)"
  found_by: "The B-type companion was already known (Pantaleoni Gonzalez et al. 2020 and references there). Derek Gathright (@derek), with Claude (Anthropic), found the two fades in a Star Hunter hunt"
data:
  survey: "DASCH, Gaia DR3, Gaia DR4, ASAS-3, AAVSO"
  release: "DASCH DR7; Gaia DR3; Gaia DR4"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: every finding, by name and catalogue number"
    - "AAVSO VSX: semiregular variable (SRC), 160 d, no eclipses"
    - "GCVS: not listed; Gaia DR3: long-period variable, not eclipsing; Gaia DR3 and DR4 orbits: none"
    - "VizieR: the 205 catalogue tables whose sky coverage includes the star, each queried alone; all answered"
    - "Pantaleoni Gonzalez et al. 2020 (arXiv 2001.11680): listed as M2 Ia ep + B, with no period or eclipse note"
    - "Jadlovsky 2026 talk (Zenodo 22143474): listed as a VV Cephei-type star, no eclipses mentioned"
    - "arXiv 2509.25168 on hidden eclipsing companions of red supergiants: star not mentioned"
    - "Couldn't check: SIMBAD (both copies down); Astronomy & Astrophysics 705, A187 (2026)"
  result: "Known red supergiant with a B-type companion. No published report of either fade or of an eclipse period was found."
reported_to: "Star Hunter; no astronomical authority yet"
---

## Plain-language summary
This red supergiant lost about half of its blue light for two years, starting in 1931, and did the same again about 51 years later. It has a much hotter, bluer companion. The simplest explanation is that the giant hides the companion once every orbit. If so, it will happen again from about 2032.

## Introduction
Betelgeuse dimmed in 2019-20 after it threw off gas that turned to dust. We looked for similar fades in cool supergiants over a century of plates. An eclipse by a supergiant can look much the same, so each fade had to be tested for one.

## Methods
We took 889 class I K and M stars from [Messineo & Brown 2019](https://doi.org/10.3847/1538-3881/ab1cbd); 740 had usable DASCH histories. A fade had to reach 0.5 mag over 150 days, with at least 5 nights, and 4 times the star's own scatter. The rule found the known eclipsers AZ Cas and VV Cep without help, flagged no fade in 106 ordinary stars, and recovered 35% of planted 1 mag, 170-day fades (61-67% in the 1930s and 1940s). We then measured 28 plate images of this star again ourselves.

## Results
| Window | DASCH | Our remeasurement | 28 neighbours |
| --- | --- | --- | --- |
| Outside the fades | 12.1 | 12.0 to 12.5 (19 plates) | steady |
| 1931.2-1933.1 | 0.77 mag fainter | 12.7 to 13.5 (6 plates) | -0.07 to +0.07 mag |
| 1982.3-1984.1 | 0.84 mag fainter | 12.9 to 13.4 (3 plates) | -0.11 to +0.23 mag |

In the Gaia DR3 spectrum the star is far brighter below 500 nm than similar single supergiants. Removing that extra light would dim it by 0.4 to 0.7 mag at 390-500 nm and by only about 0.03 mag in V. The plates also record light below 390 nm, where the companion dominates, so a somewhat deeper fade is expected. Fractions of the 51-year period would need other fades that the plates do not show.

**Red light.** On 28 red-sensitive plates we turned image sizes into magnitudes with 12 comparison stars. The 1982-84 fade was 0.19 +- 0.05 mag, against about 0.5 for ordinary dust in front of the whole star and 0.1 for a hidden companion.

**Speed.** Gaia DR4 velocities (60 visits) drift by +0.39 +- 0.16 km/s per year. A circular 51-year orbit with assumed masses of 15 and 10 Suns predicts about -0.5. But 22 of 52 similar supergiants drift as much, so this neither shows nor excludes an orbit.

**After 1989.** AAVSO (1989-2000), ASAS-3 (2000-09) and Gaia (2014-20) show no fade. They exclude a dust fade like 1982, but an eclipse would change V by only 0.03 mag and Gaia BP by 0.1. Single blue checks (Tycho 1990-93, APASS, the 2014-17 Gaia spectrum) also look normal.

## Discussion
Two events cannot prove a period. The second rests on 10 nights from one plate series, plates are nearly missing from 1954 to 1969, and no spectrum exists from inside either fade. The red plates argue against dust in front of the whole star, but a disc or cloud that hides only the companion is still possible. Radial velocities over a decade or more could test the orbit, and blue photometry from 2031 would settle it.

Full hunt report: https://starhunter.fun/result/169
