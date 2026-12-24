---
id: hd-54786-two-sudden-fades-1930-1946
name: "HD 54786 (LY CMa, MAXI J0709-159)"
short_description: "The blue supergiant behind an X-ray transient suddenly lost half its light in early 1930 and again in 1946"
claim: "On Harvard plates (DASCH DR7) the B1/2Ib emission-line star HD 54786, the optical counterpart of the fast X-ray transient MAXI J0709-159, faded by 0.82 mag in blue light within about six weeks at the end of 1929, stayed low until about March 1930 and was back near normal by 1932. It faded by 0.83 mag again in March-April 1946 and had recovered by late 1946. Several cameras recorded each fade and 44 neighbour stars stayed steady. At its lowest the star was 0.3 to 0.4 mag fainter than its steady faint level of 1962-84 and 2000-04, so loss of its light-emitting gas disc alone does not explain the fades. Any strict period that joins them also predicts a fade in late 1913, and none is seen. Material thrown off by the star and passing in front of it is a possible cause, but no colour or spectrum exists from either fade."
claim_type: "new behaviour of a catalogued source (candidate)"
status: candidate
kind: massive-star-fading-candidate
hunt: episodic-mass-ejections-massive-stars
uat:
  - "Be stars"
  - "High mass x-ray binary stars"
  - "Stellar mass loss"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/hd-54786-two-sudden-fades-1930-1946/plate-1930-faded.webp"
      label: "Harvard plate rh01796, 1 January 1930, faded"
    - src: "findings/assets/hd-54786-two-sudden-fades-1930-1946/plate-1946-faded.webp"
      label: "Harvard plate rb14257, 3 March 1946, faded"
    - src: "findings/assets/hd-54786-two-sudden-fades-1930-1946/plate-1947-normal.webp"
      label: "Harvard plate rb14927, 19 March 1947, normal"
  fov_arcsec: 720
  survey: auto
  blink_surveys: ["dss2", "unwise"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 107.404083
  dec_deg: -16.096333
  epoch_mjd: null
identifiers:
  - "HD 54786"
  - "LY CMa"
  - "MAXI J0709-159"
  - "Gaia DR3 2935943990338336000"
  - "HIP 34569"
  - "TYC 5964-504-1"
  - "MWC 837"
summary_rows:
  - label: first fade
    value: "0.82 mag, 11 nights"
    dim: "drop starts between 1929.92 and 1929.95, lowest 1930.0 to 1930.2"
  - label: second fade
    value: "0.83 mag, 8 nights"
    dim: "already falling by 1946.07, lowest 1946.17 to 1946.3, recovered by 1946.9"
  - label: neighbours on the same plates
    value: "scatter 0.06 mag in both windows"
    dim: "44 stars; extremes -0.22 and +0.14"
  - label: usual level
    value: "8.85 on plates of 1927-34"
    dim: "faint level 9.28 (1962-84 plates; ASAS-3 V 9.29 in 2000-04)"
  - label: strict repeats
    value: "ruled out"
    dim: "16.2 years or any fraction of it needs a fade near 1913.9"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Blue magnitude"
    invert_y: true
    series:
      - label: "Half-year medians"
        color: "#0B6FA4"
        style: points
        points: [[1898.92, 8.66], [1899.29, 8.67], [1899.84, 9.15], [1900.27, 9.07], [1900.91, 8.97], [1901.17, 8.86], [1901.89, 8.9], [1902.21, 8.84], [1902.9, 8.83], [1903.16, 8.9], [1903.88, 8.76], [1904.23, 8.8], [1904.88, 8.81], [1905.14, 8.75], [1905.85, 8.74], [1906.19, 8.78], [1906.89, 8.79], [1907.14, 8.92], [1907.95, 8.98], [1908.19, 8.94], [1908.93, 8.85], [1909.14, 8.97], [1909.9, 8.89], [1910.14, 8.98], [1910.91, 8.78], [1911.16, 8.7], [1911.88, 8.8], [1912.16, 8.83], [1912.88, 8.74], [1913.14, 8.85], [1913.88, 8.9], [1914.2, 8.92], [1914.93, 8.87], [1915.18, 8.83], [1915.84, 8.87], [1916.22, 8.91], [1916.87, 8.9], [1917.24, 8.95], [1917.82, 8.9], [1918.25, 8.88], [1918.9, 8.89], [1919.18, 8.84], [1919.9, 8.91], [1920.15, 8.87], [1920.86, 8.81], [1921.15, 8.99], [1921.89, 8.88], [1922.21, 8.87], [1922.88, 8.86], [1923.16, 8.8], [1923.87, 8.88], [1924.05, 8.86], [1924.88, 8.86], [1925.11, 8.79], [1926.08, 8.93], [1926.92, 8.87], [1927.13, 8.84], [1927.85, 8.89], [1928.16, 8.95], [1928.93, 8.77], [1929.09, 8.71], [1929.88, 9.02], [1930.12, 9.63], [1930.87, 9.18], [1931.14, 9.13], [1931.88, 9.03], [1932.12, 8.79], [1932.84, 8.91], [1933.16, 8.81], [1933.77, 8.93], [1934.19, 8.76], [1935.06, 8.59], [1935.91, 8.64], [1936.19, 8.84], [1936.94, 8.79], [1937.21, 8.79], [1937.9, 8.66], [1938.14, 8.74], [1938.87, 8.69], [1939.2, 8.69], [1939.92, 8.69], [1940.07, 8.71], [1940.87, 8.69], [1941.16, 8.68], [1941.86, 8.64], [1942.17, 8.73], [1942.89, 8.78], [1943.14, 8.73], [1943.92, 8.62], [1944.18, 8.71], [1944.95, 8.63], [1945.12, 8.4], [1945.81, 8.6], [1946.15, 9.29], [1946.88, 8.75], [1947.14, 8.85], [1947.76, 9.06], [1948.19, 8.68], [1948.92, 8.75], [1949.2, 8.89], [1949.88, 8.6], [1950.83, 8.78], [1951.15, 8.62], [1952.13, 8.88], [1974.91, 9.3], [1976.1, 9.26], [1977.13, 9.34], [1978.17, 9.32], [1981.12, 9.07], [1982.93, 9.33], [1983.12, 9.32], [1983.89, 9.36], [1984.13, 9.21], [1985.15, 9.44], [1986.13, 9.31], [1987.21, 9.25], [1987.83, 9.02], [1988.21, 8.98], [1988.86, 9.13], [1989.26, 8.97]]
      - label: "Single plates near the fades"
        color: "#C2410C"
        style: points
        points: [[1929.8, 8.9], [1929.85, 9.02], [1929.91, 9.05], [1929.92, 9.02], [1929.95, 9.41], [1930.0, 9.66], [1930.01, 9.6], [1930.01, 9.48], [1930.01, 9.72], [1930.01, 9.65], [1930.03, 9.91], [1930.14, 9.85], [1930.16, 9.94], [1930.2, 9.45], [1930.24, 9.33], [1930.25, 9.52], [1930.32, 9.3], [1930.78, 9.09], [1930.86, 9.21], [1930.89, 9.12], [1930.89, 9.2], [1930.94, 9.2], [1931.01, 9.41], [1931.04, 9.1], [1931.04, 9.45], [1931.05, 9.1], [1931.06, 9.17], [1931.07, 9.14], [1931.1, 9.32], [1931.11, 8.87], [1931.16, 9.38], [1945.82, 8.6], [1945.85, 8.49], [1945.85, 8.43], [1945.95, 8.86], [1945.95, 8.73], [1945.98, 9.12], [1946.0, 9.12], [1946.01, 8.91], [1946.06, 8.43], [1946.07, 8.58], [1946.07, 9.25], [1946.1, 9.29], [1946.1, 9.07], [1946.14, 8.9], [1946.16, 9.49], [1946.17, 9.56], [1946.21, 9.58], [1946.23, 9.84], [1946.24, 9.44], [1946.24, 9.65], [1946.31, 9.49], [1946.32, 9.37], [1946.76, 8.96], [1946.81, 8.78], [1946.81, 8.58], [1946.84, 8.64], [1946.87, 8.66], [1946.88, 8.59], [1946.89, 8.77], [1946.89, 8.83], [1946.92, 9.04], [1946.96, 9.06], [1946.96, 8.83], [1946.96, 8.66], [1947.05, 8.9], [1947.06, 9.15], [1947.06, 8.6], [1947.07, 8.85], [1947.11, 8.81], [1947.14, 8.58], [1947.16, 8.99], [1947.21, 8.85], [1947.22, 8.94], [1947.22, 9.05], [1947.27, 8.48]]
      - label: "Camera mf, left out of the search"
        color: "#4D7C0F"
        style: points
        points: [[1929.91, 8.88], [1929.93, 9.3], [1929.97, 9.54], [1930.01, 9.94], [1930.16, 9.65], [1930.25, 9.4], [1930.31, 9.25], [1930.37, 9.51], [1930.39, 8.99]]
reproduce:
  command: "python3 findings/code/hd-54786-two-sudden-fades-1930-1946/recheck.py"
  files:
    - path: findings/code/hd-54786-two-sudden-fades-1930-1946/recheck.py
      label: "Downloads the star and its neighbours from DASCH and measures both fades again (about 15 seconds)"
    - path: findings/code/hd-54786-two-sudden-fades-1930-1946/plate_history.csv
      label: "Every plate reading used"
    - path: findings/code/hd-54786-two-sudden-fades-1930-1946/neighbour_stars.csv
      label: "44 neighbours in the same two windows"
    - path: findings/code/hd-54786-two-sudden-fades-1930-1946/plate_remeasurement.csv
      label: "33 plates measured again with our own photometry"
    - path: findings/code/hd-54786-two-sudden-fades-1930-1946/flagged_events.csv
      label: "All 180 flagged events, with how many cameras agree"
    - path: findings/code/hd-54786-two-sudden-fades-1930-1946/planted_fades.csv
      label: "Planted-fade test, one row per planted fade"
    - path: findings/code/hd-54786-two-sudden-fades-1930-1946/ordinary_star_control.csv
      label: "The 574 control stars"
    - path: findings/code/hd-54786-two-sudden-fades-1930-1946/scan.py
      label: "The search"
    - path: findings/code/hd-54786-two-sudden-fades-1930-1946/det.py
      label: "Cleaning and fade rule"
    - path: findings/code/hd-54786-two-sudden-fades-1930-1946/inj2.py
      label: "Planted-fade test code"
  repo: null
  data_inputs: "DASCH DR7 light curves and plate cut-outs (StarGlass API), ASAS-3, Gaia DR4 epoch photometry, Skiff B/mk spectral types, Messineo & Brown 2019 (J/AJ/158/20)"
credit:
  observed_by: "Harvard College Observatory plate stacks, digitized by DASCH; Gaia; ASAS"
  measured_by: "DASCH DR7 photometry; Derek Gathright with Claude (plate remeasurement)"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter hunt"
data:
  survey: "DASCH, ASAS-3, Gaia DR4"
  release: "DASCH DR7; Gaia DR4"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: every finding, by name and catalogue number"
    - "AAVSO VSX: HMXB+GCAS, range 8.88 to 9.31, so both fades fall outside it"
    - "Gaia DR4 two-body orbits: none"
    - "Papers on the X-ray source: Sugizaki et al. 2022 (arXiv 2207.01969), Bhattacharyya et al. 2022 (ApJL 933 L34), arXiv 2404.13303 and 2503.21118. Earliest photometry quoted is ASAS-3; no mention of plates or of either fade"
    - "DASCH study of X-ray binaries (arXiv 1303.1179): star not included"
    - "Couldn't check: SIMBAD, ASAS-SN, KWS (under maintenance)"
  result: "Known variable Be star and X-ray source. No published report of either fade was found."
reported_to: "Star Hunter; no astronomical authority yet"
---

## Plain-language summary
This hot blue star sits next to an unseen compact partner that gave off an X-ray flash in January 2022. Old glass photographs show that it lost about half its blue light within weeks, twice: in early 1930 and in spring 1946. Something may have passed in front of it, perhaps gas it had thrown off. That is not proven.

## Introduction
The hunt asks how often massive stars throw off material and fade. Most searches look at cool supergiants since 2010. We searched hot and cool ones over a century of plates.

## Methods
We took 3,874 class I, Wolf-Rayet and luminous blue variable stars; 3,213 had usable DASCH histories. A fade had to reach 0.5 mag in a 150-day window and 4 times the star's own scatter, or 3 times in a 500-day window. We then counted the cameras that agree.

- **Known events found blind:** the 1946 fade of rho Cas, VY CMa, an eclipse of V383 Sco, and Nova Aquilae 1918.
- **Ordinary stars:** no fade in 574.
- **Planted fades recovered:** 28% (0.85 mag, about 110 days), 40% (1 mag, 170 days), 54% (1 mag, 4.3 years).

## Results
| Window | DASCH | 44 neighbours | Our remeasurement |
| --- | --- | --- | --- |
| 1929.99-1930.26 | 0.82 mag fainter | median -0.02, scatter 0.06 | 9.89 (11 plates) against 9.04 (11 plates) |
| 1946.14-1946.33 | 0.83 mag fainter | median -0.01, scatter 0.06 | 9.75 (5 plates) against 9.40 (6 plates) |

Cameras ac, rh and rb show the 1930 fade. So does mf, which our quality cut had left out: 8.88, 9.30, 9.54, 9.94, then back to 9.25 by April 1930. Cameras ac, am, b, bi, fa and rb show the 1946 fade. Our own photometry is rough (0.15 to 0.4 mag per plate): it supports the first fade clearly and the second only weakly.

From 1962 to 1984 and 2000 to 2004 the star held steady near 9.3, probably its level with little or no disc. Gaia saw it brighten from 9.2 to 8.85 between 2017 and 2019. No modern data show it as faint as in 1930.

## Discussion
A plate fault would hit the neighbours and would not appear on several cameras. A regular eclipse is ruled out by about 25 plates from 1913.75 to 1914.4. A one-off passage of a dust cloud, a disc seen edge-on for a while, or an ejected shell all remain possible. Zero points of the later plates are tied only through the DASCH catalogue, so the 0.3 to 0.4 mag excess is less certain than the fades themselves. Colours or a spectrum during a new fade would settle the cause.

Full hunt report: https://starhunter.fun/result/175
