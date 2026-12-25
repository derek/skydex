---
id: gaia-dr4-lens-list-three-infrared-excess
name: "GaiaDR4-ULENS-0143, 0045 and 0669"
short_description: "Three stars on Gaia's lensing list rose five times more in infrared than visible light, unlike a simple lens"
claim: "Candidate correction: three events in the Gaia DR4 microlensing table (GaiaDR4-ULENS-0143, 0045 and 0669; Gaia DR4 2199354109779637120, 5862435303133387264, 2175723435928457984) rose 5.1, 5.5 and about 5 times more at 3.4 micron (NEOWISE) than in Gaia G on the same dates, and more still at 4.6 micron. Gaia fits all three with no blended light, which predicts equal rises. ULENS-0669 brightened again in 2021 and 2025 (ZTF, NEOWISE) and is a variable star. ULENS-0045 lost blue light first (BP/G rise ratio 0.84 to 0.46, 9 sigma), which blending cannot do. ULENS-0143, whose lens arXiv 2612.04044 weighs at 0.46 Suns, could remain a lens only if over 85 percent of its visible light is unmagnified. The cause of the flares is unknown."
claim_type: "candidate, reanalysis of archival photometry"
status: candidate
kind: variable-star-candidate
uat:
  - "Gravitational microlensing"
  - "Eruptive variable stars"
  - "Infrared photometry"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-25"
viewer: data-plot
images:
  cutout: "findings/assets/gaia-dr4-lens-list-three-infrared-excess/cutout.webp"
  cutout_label: "GaiaDR4-ULENS-0143, Pan-STARRS i, r, g (N up, E left)"
  fov_arcsec: 60
  survey: auto
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 330.402621
  dec_deg: 58.187402
  epoch_mjd: null
identifiers:
  - "Gaia DR4 2199354109779637120"
  - "GaiaDR4-ULENS-0143"
  - "Gaia DR4 5862435303133387264"
  - "GaiaDR4-ULENS-0045"
  - "Gaia DR4 2175723435928457984"
  - "GaiaDR4-ULENS-0669"
  - "TIC 353856985"
  - "TIC 442392122"
  - "TIC 62699101"
summary_rows:
  - label: "ULENS-0143, Dec 2016"
    value: "+18 percent visible, +91 infrared"
    dim: "Gaia G and NEOWISE 3.4 micron, 3 days apart; +124 at 4.6 micron"
  - label: "ULENS-0045, Feb 2018"
    value: "+31 percent visible, +172 infrared"
    dim: "1 day apart; +247 at 4.6 micron; blue +14"
  - label: "ULENS-0669, mid 2017"
    value: "+42 percent visible, +163 infrared"
    dim: "6 days apart; brighter again in 2021 and 2025"
  - label: "82 events tested alike"
    value: "median ratio 0.79"
    dim: "53 between 0.3 and 1.3; these three near 5"
  - label: "published lens weight"
    value: "0.46 Suns for ULENS-0143"
    dim: "arXiv 2612.04044, fit with no blended light"
viewer_data:
  plot:
    mode: timeseries
    x_label: "MJD"
    y_label: "ULENS-0143: brighter than usual (%)"
    invert_y: false
    series:
      - label: "Gaia, visible light"
        color: "#3a3a3a"
        style: points
        points: [[56889.1, -0.9, 0.3], [56889.9, -0.3, 0.3], [56969.7, 0.2, 0.2], [56989.4, 0.4, 0.2], [57024.6, -0.1, 0.3], [57055.0, -0.6, 0.3], [57083.4, -0.0, 0.3], [57125.6, -0.4, 0.2], [57153.1, 36.1, 6.8], [57224.8, 0.2, 0.2], [57248.6, 0.1, 0.3], [57305.9, 0.5, 0.3], [57346.0, 0.3, 0.2], [57367.2, 0.2, 0.2], [57401.2, -0.2, 0.3], [57434.2, -0.3, 0.3], [57461.4, 0.2, 0.3], [57504.3, 0.2, 0.2], [57533.1, 1.7, 0.2], [57566.9, 4.1, 0.3], [57683.0, 15.0, 0.2], [57745.5, 17.8, 0.3], [57777.9, 17.9, 0.4], [57813.8, 14.4, 0.3], [57840.0, 10.1, 0.3], [57882.5, 5.8, 0.2], [57882.5, 3.6, 2.6], [57944.2, 3.1, 0.3], [57982.2, 2.6, 0.3], [58001.9, 1.8, 0.3], [58043.4, 1.1, 0.2], [58060.4, 0.7, 0.2], [58098.3, 1.5, 0.4], [58123.8, 1.4, 0.4], [58154.8, 0.6, 0.4], [58193.3, 0.9, 0.2], [58219.3, 4.5, 4.9], [58260.5, 0.8, 0.4], [58292.6, 0.8, 0.2], [58321.2, 1.3, 0.3], [58360.4, 0.2, 0.5], [58360.5, -0.4, 0.3], [58378.5, -0.1, 0.9], [58437.9, 0.7, 0.4], [58474.6, -0.3, 0.2], [58502.4, 0.2, 0.3], [58532.1, -0.8, 0.3], [58572.9, -0.3, 0.3], [58599.2, -0.5, 0.3], [58638.3, -0.5, 0.3], [58672.0, -1.9, 1.6], [58687.1, 0.5, 0.2], [58718.2, -0.3, 0.3], [58760.2, -0.1, 0.3], [58786.3, 0.0, 0.4], [58786.5, 0.0, 0.3], [58823.6, -0.3, 0.3], [58855.4, -0.5, 0.2]]
      - label: "NEOWISE 3.4 micron"
        color: "#c0392b"
        style: points
        points: [[56656.8, 4.5, 2.7], [56845.0, 1.8, 2.7], [57023.5, -1.6, 2.7], [57207.1, 3.8, 2.7], [57383.0, 2.6, 2.7], [57573.2, 31.9, 2.7], [57742.2, 90.5, 2.7], [57937.9, 36.4, 2.7], [58103.0, 5.0, 2.7], [58303.0, 1.8, 2.7], [58464.0, -2.4, 2.7], [58669.2, 0.4, 2.7], [58830.7, -2.4, 2.7], [59033.3, -0.0, 2.7], [59194.8, -1.9, 2.7], [59400.3, 0.0, 2.7], [59560.3, 0.4, 2.7], [59764.8, 1.0, 2.7], [59926.1, -1.0, 2.7], [60128.8, -0.6, 2.7], [60290.8, -2.5, 2.7], [60495.9, -9.0, 2.7]]
      - label: "NEOWISE 4.6 micron"
        color: "#8e4a9e"
        style: points
        points: [[56656.8, 7.7, 2.7], [56845.0, 1.5, 2.7], [57023.5, 0.4, 2.7], [57207.1, 3.8, 2.7], [57383.0, 1.8, 2.7], [57573.2, 44.5, 2.7], [57742.2, 124.4, 2.7], [57937.9, 63.3, 2.7], [58103.0, 11.4, 2.7], [58303.0, 5.0, 2.7], [58464.0, -1.9, 2.7], [58669.2, -0.8, 2.7], [58830.7, 0.4, 2.7], [59033.3, 0.0, 2.7], [59194.8, -0.8, 2.7], [59400.3, -3.4, 2.7], [59560.3, -3.7, 2.7], [59764.8, -0.6, 2.7], [59926.1, 4.9, 2.7], [60128.8, -2.0, 2.7], [60290.8, -3.1, 2.7], [60495.9, -13.3, 2.7]]
reproduce:
  command: "cd findings/code/gaia-dr4-lens-list-three-infrared-excess && python3 infrared_excess.py"
  files:
    - path: findings/code/gaia-dr4-lens-list-three-infrared-excess/infrared_excess.py
      label: "Prints the main numbers from the tables (a second; numpy and pandas)"
    - path: findings/code/gaia-dr4-lens-list-three-infrared-excess/gaia_visits.csv
      label: "Gaia DR4 G, BP and RP rise per visit day, three stars"
    - path: findings/code/gaia-dr4-lens-list-three-infrared-excess/neowise_visits.csv
      label: "NEOWISE 3.4 and 4.6 micron rise per half-yearly visit, three stars"
    - path: findings/code/gaia-dr4-lens-list-three-infrared-excess/infrared_ratio_82_events.csv
      label: "Infrared over visible rise for all 82 events with same-date pairs"
    - path: findings/code/gaia-dr4-lens-list-three-infrared-excess/ztf_seasons.csv
      label: "ZTF yearly medians for the two northern stars"
  repo: null
  data_inputs: "Gaia DR4 vari_microlensing and epoch photometry; NEOWISE-R single exposures (IRSA); ZTF public data releases via the SNAD viewer"
links:
  - label: "Star Hunter report 235, with pictures and tables"
    url: "https://starhunter.fun/result/235"
  - label: "Gaia DR4 lensing catalogue paper"
    url: "https://arxiv.org/abs/2612.04044"
credit:
  observed_by: "Gaia (ESA, DPAC); NEOWISE and WISE (NASA/JPL-Caltech); ZTF; Pan-STARRS"
  measured_by: "Gaia DR4, NEOWISE and ZTF catalogues; Derek Gathright with Claude (comparison and fits)"
  found_by: "The brightenings were catalogued by Gaia DR4. Derek Gathright (@derek), with Claude (Anthropic), found the infrared mismatch in a Star Hunter darklens hunt"
data:
  survey: "Gaia, NEOWISE, ZTF"
  release: "Gaia DR4; NEOWISE-R 2014 to 2024; ZTF public data release (to 2025)"
  usage_rules: "Public archives; acknowledgements below"
known_check:
  date: "2026-12-25"
  sources:
    - "Skydex: every finding and code file searched for the three Gaia numbers and event names; none found"
    - "Gaia DR4 lensing paper (arXiv 2612.04044): lists all three as lensing events and weighs ULENS-0143; its text does not use infrared data"
    - "AAVSO VSX and Gaia DR3 variability: ULENS-0669 is listed as a slow variable (L, LPV); the other two are not listed"
    - "Published OGLE disc-event catalogue (Mroz et al. 2020): lists ULENS-0045 as a lensing event, GD1279.14.87"
    - "Web searches for the names and Gaia numbers: only the catalogue papers"
    - "SIMBAD: could not be checked (no copy answered on 25 Dec 2026)"
  result: "The three flares are catalogued as lensing events. No report of the infrared mismatch was found. SIMBAD is unchecked."
reported_to: "Star Hunter report 235 (https://starhunter.fun/result/235); no astronomical authority yet"
---

## Plain-language summary
A gravity lens is an unseen object whose gravity magnifies a star behind it. It brightens every colour by the same amount. These three stars are on Gaia's list of lensing events, but each rose about five times more in infrared light than in visible light, and more in red than in blue. That is what a star does when it flares or throws off glowing gas. One of the three has a published lens weight that may not apply.

## Introduction
Lens hunt 16 found one bright Gaia lens event (GaiaDR4-ULENS-0002) whose infrared light did not follow its visible light. Here the same test is run on every event of the Gaia DR4 lensing table that NEOWISE can see.

## Methods
Gaia DR4 visits in G, BP and RP were read for all 1,359 sources of the lensing table. NEOWISE single exposures within 3 arcseconds were grouped into half-yearly visits for 974 events. Brightness was divided by each star's quiet level. For the 82 events with an infrared visit during the flare and a Gaia visit near the same date, the infrared rise was divided by the visible rise. A single lens gives the same rise in every colour. Unmagnified extra light changes the ratio but keeps it fixed through the event.

## Results
| Test | Result |
| --- | --- |
| 82 events, infrared over visible rise | median 0.79; 53 between 0.3 and 1.3 |
| ULENS-0045, 0143, 0669 | 5.5 +/- 0.1, 5.1 +/- 0.3, 5.1 +/- 0.2 |
| Infrared position, flare against quiet | on the Gaia star in all three (0045: moved 0.58 arcsec toward it) |
| ULENS-0669, ZTF red light | up 6 percent in 2021, 15 percent in 2025, two fields |
| ULENS-0045, blue over visible rise | 0.84 falling to 0.46; fixed share rejected, chi-square 92 for 7 |
| ULENS-0045, joint lens fit with free blending | misfit 1,490 for 10 visits at 3.4 micron |
| ULENS-0143, joint lens fit with free blending | fits only with 87 percent unmagnified visible light |
| ULENS-0143, ZTF 2018 to 2025 | flat within 0.6 percent |

Two more events exceed 3: ULENS-0245 (3.4 +/- 0.8, a small flare) and ULENS-0748, where Gaia itself finds mostly unmagnified light.

## Discussion
ULENS-0669 repeats, so it is a variable star. ULENS-0045 changes colour as it fades, so a single lens does not fit with or without extra light; two source stars of different colours are not strictly excluded. ULENS-0143 is the open case: a lens is still possible if the visible star is mostly not the magnified one, but then the published fit and weight need redoing. What flared is unknown. Gaia's temperature estimates for two of the stars are near 13,000 K, and hot stars that shed a disc of gas brighten more in red and infrared light; that is only a guess. A spectrum of each star would help most. 386 events of the table still lack NEOWISE data.

## Acknowledgements
This work has made use of data from ESA's Gaia mission, processed by DPAC. This publication makes use of data products from WISE and NEOWISE, projects of JPL/Caltech, funded by NASA. ZTF data come from its public releases, read through the SNAD viewer. Pan-STARRS1 images come from MAST. OGLE event names follow Udalski et al. 2015 (Acta Astron. 65, 1) and Mroz et al. 2020 (ApJS 249, 16); no OGLE, KMTNet or MOA photometry was used.
