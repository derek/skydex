---
id: magellanic-xray-binaries-1922-1953-plate-variability
name: "RX J0535.0-6700 and 29 other Magellanic X-ray binaries"
batch_count: 30
short_description: "Old glass plates show massive stars with a dead companion changed far more often than similar stars"
claim: "On Harvard plates (DASCH DR7) from 1922 to 1953, 30 of 88 firmly classed Magellanic high-mass X-ray binaries (34%) show more than 0.10 mag of year-to-year scatter beyond the noise, against 3 of 52 doubtful ones (6%), 20 of 202 Be stars not known in X-rays (10%) and 60 of 2,226 other O and B stars (3%). The lead star, RX J0535.0-6700, brightened by 0.45 mag in 1934 and 0.42 mag in 1945 on plates we measured again. Growing and emptying gas discs around the massive stars would explain this, but there are no spectra from those years. These stars were already known to vary in modern data; the candidate result is the 1922-1953 record and the contrast between the groups."
claim_type: "archival variability of catalogued sources (candidate)"
status: candidate
kind: high-mass-x-ray-binary-variability
hunt: episodic-mass-ejections-massive-stars
uat:
  - "High mass x-ray binary stars"
  - "Be stars"
  - "Magellanic Clouds"
  - "Stellar mass loss"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/magellanic-xray-binaries-1922-1953-plate-variability/a15041.webp"
      label: "Harvard plate a15041, November 1930, normal"
    - src: "findings/assets/magellanic-xray-binaries-1922-1953-plate-variability/a16724.webp"
      label: "Harvard plate a16724, January 1934, bright"
    - src: "findings/assets/magellanic-xray-binaries-1922-1953-plate-variability/a19851.webp"
      label: "Harvard plate a19851, November 1937, normal"
    - src: "findings/assets/magellanic-xray-binaries-1922-1953-plate-variability/a25079.webp"
      label: "Harvard plate a25079, September 1945, bright"
  fov_arcsec: 145
  survey: auto
  blink_surveys: ["dss2"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 83.774908
  dec_deg: -67.004379
  epoch_mjd: null
identifiers:
  - "RX J0535.0-6700"
  - "Gaia DR3 4660245713290392448"
  - "TIC 277100743"
  - "GRV 0535-6702"
  - "LMC V3394"
summary_rows:
  - label: firm X-ray pairs that changed a lot
    value: "30 of 88 (34%)"
    dim: "21 of 63 with a known pulsar"
  - label: doubtful X-ray pairs
    value: "3 of 52 (6%)"
    dim: "Fisher p = 6e-5 against the firm ones"
  - label: Be stars not known in X-rays
    value: "20 of 202 (10%)"
    dim: "p = 1.5e-6 against the firm pairs"
  - label: other O and B stars
    value: "60 of 2,226 (3%)"
    dim: "ordinary field stars 14 of 311"
  - label: lead star, 1934
    value: "0.45 mag brighter"
    dim: "7 plates against 22 before and after"
  - label: lead star, 1945
    value: "0.42 mag brighter"
    dim: "12 plates against 16 before and after"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Blue magnitude"
    invert_y: true
    series:
      - label: "RX J0535.0-6700, DASCH plates, three-month medians"
        color: "#0B6FA4"
        style: points
        points: [[1904.92, 14.78], [1923.7, 14.67], [1923.85, 14.69], [1924.13, 14.66], [1925.68, 14.84], [1925.89, 14.73], [1927.87, 14.94], [1928.91, 14.75], [1929.03, 14.79], [1930.93, 14.72], [1931.21, 14.78], [1931.3, 14.76], [1931.66, 14.71], [1931.9, 14.68], [1932.08, 14.68], [1932.66, 14.79], [1932.89, 14.71], [1933.96, 14.32], [1934.06, 14.15], [1934.65, 14.25], [1934.92, 14.69], [1935.03, 14.69], [1935.66, 14.66], [1935.84, 14.74], [1936.94, 14.69], [1937.12, 14.65], [1937.66, 14.73], [1937.88, 14.65], [1938.66, 14.78], [1938.88, 14.72], [1939.69, 14.77], [1939.9, 14.71], [1940.65, 14.65], [1940.88, 14.72], [1941.16, 14.78], [1941.32, 14.8], [1941.63, 14.65], [1941.89, 14.69], [1942.03, 14.62], [1942.66, 14.68], [1942.82, 14.65], [1943.14, 14.62], [1943.92, 14.77], [1944.07, 14.61], [1944.64, 14.86], [1944.89, 14.61], [1945.03, 14.96], [1945.66, 14.16], [1945.91, 14.27], [1946.12, 14.47], [1946.63, 14.54], [1946.91, 14.6], [1947.1, 14.63], [1947.86, 14.57], [1948.08, 14.52], [1948.92, 14.57], [1949.06, 14.6], [1949.66, 14.66], [1950.7, 14.72], [1951.93, 14.53], [1952.84, 14.61]]
      - label: "57 plates measured again"
        color: "#C2410C"
        style: points
        points: [[1930.09, 14.57], [1930.89, 14.75], [1930.91, 14.77], [1930.98, 14.72], [1932.01, 14.7], [1932.02, 14.67], [1932.6, 14.77], [1932.61, 14.68], [1932.65, 14.73], [1932.65, 14.82], [1932.66, 14.95], [1932.96, 14.78], [1933.96, 14.39], [1933.97, 14.33], [1934.03, 14.18], [1934.03, 14.28], [1934.05, 14.2], [1934.11, 14.15], [1934.21, 14.81], [1936.95, 14.65], [1937.13, 14.52], [1937.21, 14.56], [1937.6, 14.52], [1937.66, 14.75], [1937.67, 14.7], [1937.86, 14.73], [1937.9, 14.67], [1937.9, 14.77], [1937.94, 14.79], [1942.02, 14.72], [1942.63, 14.76], [1942.71, 14.61], [1942.79, 14.33], [1942.84, 14.72], [1943.07, 14.74], [1943.1, 14.53], [1943.65, 14.59], [1943.9, 14.68], [1944.05, 14.65], [1944.05, 14.66], [1944.94, 14.73], [1945.61, 13.97], [1945.66, 14.21], [1945.68, 14.03], [1945.68, 14.23], [1945.69, 14.04], [1945.69, 14.08], [1945.76, 14.7], [1945.78, 14.7], [1945.87, 14.37], [1945.9, 14.3], [1945.95, 14.39], [1945.98, 14.13], [1946.84, 14.63], [1947.88, 14.58], [1948.74, 14.6], [1948.91, 14.53]]
reproduce:
  command: "python3 findings/code/magellanic-xray-binaries-1922-1953-plate-variability/recheck.py"
  files:
    - path: findings/code/magellanic-xray-binaries-1922-1953-plate-variability/recheck.py
      label: "Downloads the lead star and 20 neighbours from DASCH and measures both brightenings again (under a minute)"
    - path: findings/code/magellanic-xray-binaries-1922-1953-plate-variability/changes_by_star.csv
      label: "All 3,757 massive stars with enough years, and how much each changed"
    - path: findings/code/magellanic-xray-binaries-1922-1953-plate-variability/xray_pairs_yearly.csv
      label: "Yearly brightness of every X-ray pair with a usable history"
    - path: findings/code/magellanic-xray-binaries-1922-1953-plate-variability/flagged_events.csv
      label: "All 43 flagged brightenings and fades"
    - path: findings/code/magellanic-xray-binaries-1922-1953-plate-variability/lead_star_history.csv
      label: "Every plate reading of the lead star"
    - path: findings/code/magellanic-xray-binaries-1922-1953-plate-variability/plate_remeasurement.csv
      label: "87 plates of the lead star measured again; the 57 with scatter below 0.35 mag were used"
    - path: findings/code/magellanic-xray-binaries-1922-1953-plate-variability/neighbour_stars.csv
      label: "261 neighbours in the two windows"
    - path: findings/code/magellanic-xray-binaries-1922-1953-plate-variability/ordinary_star_control.csv
      label: "311 ordinary control stars"
    - path: findings/code/magellanic-xray-binaries-1922-1953-plate-variability/planted_brightenings.csv
      label: "Share of planted brightenings recovered"
    - path: findings/code/magellanic-xray-binaries-1922-1953-plate-variability/ejdet.py
      label: "Cleaning and event rule"
    - path: findings/code/magellanic-xray-binaries-1922-1953-plate-variability/ejload.py
      label: "Reads and filters one star"
    - path: findings/code/magellanic-xray-binaries-1922-1953-plate-variability/ejev.py
      label: "Event search for one star"
    - path: findings/code/magellanic-xray-binaries-1922-1953-plate-variability/ej3_all_cells.py
      label: "The whole analysis, cell by cell, in the order it ran"
  repo: null
  data_inputs: "DASCH DR7 light curves and plate cut-outs (StarGlass API); VizieR J/AJ/138/1003, J/AJ/140/416, J/ApJ/749/177, J/A+A/639/A116, J/A+A/586/A81, J/A+A/707/A225"
credit:
  observed_by: "Harvard College Observatory plate stacks, digitized by DASCH"
  measured_by: "DASCH DR7 photometry; Derek Gathright with Claude (plate corrections and remeasurement)"
  found_by: "The X-ray binaries were already known (Haberl & Sturm 2016; Kaltenbrunner et al. 2026). Derek Gathright (@derek), with Claude (Anthropic), measured their 1922-1953 behaviour in a Star Hunter hunt"
data:
  survey: "DASCH"
  release: "DASCH DR7"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: every finding, by the names of the lead and eight other strong changers; none found"
    - "Servillat et al. 2013 (arXiv 1303.1179): DASCH light curves of four Galactic high-mass X-ray binaries; Magellanic ones named as future work"
    - "Treiber et al. 2025 (arXiv 2501.13147) and Rajoelimanana et al. 2011 (arXiv 1012.4610): modern OGLE and MACHO variability of these binaries, no plate data found"
    - "arXiv 2505.04781 (2025): pulsar found in RX J0535.0-6700; cites a 241-day optical period from Reid et al. 1988"
    - "AAVSO VSX: lead star listed as LMC V3394, type M, 241 d"
    - "Gaia DR3 and DR4 orbits, TOI, CTOI and TESS eclipsing binaries: lead star not listed"
    - "Couldn't check: SIMBAD, IRSA (NEOWISE), and the full text of Reid et al. 1988"
  result: "Known variable stars and X-ray binaries. No published report of their 1922-1953 behaviour or of the 1934 and 1945 brightenings was found."
reported_to: "Star Hunter; no astronomical authority yet"
---

## Plain-language summary
Some massive stars have a dead companion, usually a neutron star, that pulls in their gas and shines in X-rays. Photographs taken between 1922 and 1953 show that these stars changed brightness over the years far more often than similar stars without a known dead companion.

## Introduction
Be stars throw off gas that forms a disc, and the disc makes the star look brighter or fainter as it grows and empties. Modern surveys have followed X-ray binaries of this kind for about 30 years. We asked what they did before that.

## Methods
We took massive stars in both Magellanic Clouds from six published lists and searched 4,125 with usable DASCH histories. Each reading was corrected by the median offset of up to 25 similar nearby stars on the same plate. A star "changed a lot" if its yearly medians scattered by more than 0.10 mag beyond the expected noise, with at least 12 years and 150 nights. Separately, we searched for single brightenings and fades seen by at least two plate series, and measured 87 plate images of the lead star again ourselves.

## Results
| Group | Changed a lot |
| --- | --- |
| Firm X-ray binaries (classes 1 to 3) | 30 of 88 |
| Doubtful X-ray binaries (classes 4 to 6) | 3 of 52 |
| Be stars not known in X-rays | 20 of 202 |
| Other O and B stars | 60 of 2,226 |

Be stars matched in brightness and galaxy gave 12% on average and never more than 24% in 500 draws. In the lead star, two telescope series show both brightenings. In the same months 261 massive neighbours changed by a median of 0.00 mag, and only two others brightened by more than 0.25 mag.

## Discussion
The 0.10 mag limit was chosen after seeing the data, but limits of 0.08, 0.12 and 0.15 keep the order. Some binaries were classed partly on modern brightness changes, which could favour variable stars; the 63 with a known pulsar give the same share. The plates give one colour and no spectra, so discs are an inference, and crowding blurs faint neighbours into each star. The search found 51% of planted 0.5 mag, one-year brightenings. Only Magellanic stars were tested. Hydrogen-line spectra during a future brightening would test the disc explanation.

Full hunt report: https://starhunter.fun/result/177
