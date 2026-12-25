---
id: gaia-dr4-4050790021483486592-visible-red-dwarf-lens
name: "KMT-2018-BLG-1807 (OGLE-2018-BLG-0413)"
short_description: "A visible red dwarf 213 pc away that appears to be the lens of a 2018 microlensing event"
claim: "Candidate identification of the lens of the microlensing event KMT-2018-BLG-1807 (OGLE-2018-BLG-0413, peak 12 March 2018) with the visible red dwarf Gaia DR4 4050790021483486592, at 212.6 +/- 3.9 pc. The parallax signal in the public KMTNet light curve, (piE x tE) = 57.3 +/- 2.1 days east and 8.7 +/- 2.0 days north, matches the 61.2 +/- 6.5 and 9.6 +/- 5.9 days predicted from the star's Gaia parallax and proper motion. Slow camera drift weakens the evidence, and high-resolution images could test it now."
claim_type: "candidate: lens identification for a catalogued event"
kind: microlensing-lens
uat:
  - "Gravitational microlensing"
  - "M dwarf stars"
  - "Galactic bulge"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: "findings/assets/gaia-dr4-4050790021483486592-visible-red-dwarf-lens/cutout.webp"
  cutout_label: "VISTA VVV Z, Y, J (N up, E left)"
  fov_arcsec: 43
  survey: auto
  blink_surveys: ["dss2"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 271.8375558
  dec_deg: -28.6947758
  epoch_mjd: null
identifiers:
  - "Gaia DR4 4050790021483486592"
  - "KMT-2018-BLG-1807"
  - "OGLE-2018-BLG-0413"
  - "TIC 444016583"
  - "2MASS 18072100-2841409"
summary_rows:
  - label: distance of the red dwarf
    value: "212.6 +/- 3.9 pc"
    dim: "Gaia DR4 parallax 4.70 +/- 0.09 mas"
  - label: predicted signal (east, north)
    value: "61.2, 9.6 days"
    dim: "+/- 6.5 and 5.9; piE x tE from Gaia alone"
  - label: measured signal (east, north)
    value: "57.3, 8.7 days"
    dim: "+/- 2.1 and 2.0; free fit to the light curve"
  - label: red dwarf vs no Earth motion
    value: "delta chi2 90"
    dim: "31 (KMTNet alone) once conditions and curved drifts are removed"
  - label: fakes in real noise that copy it
    value: "9 of 704"
    dim: "clean fakes with no Earth motion injected (1.3%); 42 stars were tested"
  - label: ordinary events that copy it
    value: "0 of 129"
    dim: "same lead and a fit as good as the free one, for this star"
  - label: mass from brightness
    value: "0.31 solar masses"
    dim: "Ks 13.46 and the parallax; the event itself allows 0.2 to 1.0"
  - label: separation now
    value: "about 200 mas"
    dim: "far star west-southwest of the red dwarf, December 2026"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Days from peak (12 March 2018)"
    y_label: "Times brighter (far star)"
    invert_y: false
    series:
      - label: "KMTNet I, Australia"
        color: "#0072B2"
        style: points
        points: [[-17.61, 5.02], [-1.61, 21.83], [3.41, 12.5], [5.32, 8.17], [6.33, 6.93], [7.35, 6.89], [11.35, 4.55], [12.37, 6.14], [16.39, 3.39], [17.35, 3.86], [18.35, 3.38], [19.31, 4.0], [21.37, 4.23], [22.34, 3.09], [23.41, 2.6], [24.34, 2.66], [25.33, 2.2], [26.39, 2.9], [27.38, 2.25], [28.39, 3.05], [29.38, 3.09], [30.36, 2.55], [31.33, 3.09], [33.38, 1.53], [34.38, 2.37], [35.36, 2.81], [36.27, 2.12], [38.33, 2.1], [39.31, 2.65], [40.36, 2.01], [41.33, 2.3], [42.37, 2.82], [43.33, 1.82], [45.29, 3.08], [47.34, 2.04], [48.3, 1.55], [49.38, 2.4], [51.37, 1.97], [54.37, 2.52], [55.34, 1.95], [56.31, 2.08], [57.48, 2.2], [59.25, 3.82]]
      - label: "KMTNet I, Chile"
        color: "#009E73"
        style: points
        points: [[-18.99, 1.7], [-16.96, 3.04], [-14.99, 3.72], [-13.96, 2.84], [-12.95, 3.28], [-11.95, 3.73], [-10.95, 3.98], [-10.02, 4.2], [-9.02, 4.1], [-8.0, 5.82], [-7.02, 6.98], [-5.99, 6.48], [-5.02, 8.24], [-4.02, 11.15], [-0.05, 33.59], [1.0, 27.23], [2.49, 17.08], [3.04, 14.19], [4.02, 11.29], [5.4, 9.08], [6.03, 7.16], [6.99, 7.43], [8.05, 5.63], [9.36, 5.33], [10.02, 5.24], [10.99, 4.11], [12.05, 4.09], [13.69, 4.06], [15.0, 3.85], [16.34, 4.19], [17.45, 3.72], [18.42, 2.59], [19.52, 3.6], [20.77, 3.15], [21.63, 2.37], [21.97, 3.13], [23.7, 3.15], [23.98, 2.23], [24.97, 2.94], [26.89, 2.6], [26.98, 2.63], [28.15, 3.03], [30.9, 2.23], [31.27, 2.27], [32.79, 2.27], [33.63, 2.19], [34.4, 1.94], [35.03, 1.13], [36.45, 1.56], [37.4, 2.54], [38.56, 1.9], [39.14, 1.52], [40.8, 2.92], [41.11, 2.96], [42.01, 1.63], [43.88, 1.34], [43.97, 2.65], [45.83, 2.6], [46.4, 2.22], [46.98, 2.9], [48.35, 1.8], [49.02, 1.96], [51.29, 2.41], [52.34, 2.25], [53.53, 1.94], [54.7, 2.03], [55.02, 1.78], [56.31, 1.95], [57.43, 1.41], [59.87, 1.62]]
      - label: "KMTNet I, South Africa"
        color: "#D55E00"
        style: points
        points: [[-17.22, 1.81], [-13.2, 3.04], [-12.27, 3.43], [-11.22, 5.4], [5.72, 9.37], [6.74, 7.19], [7.74, 5.88], [10.75, 5.21], [11.76, 4.51], [13.75, 4.14], [14.75, 3.14], [15.73, 3.38], [23.65, 4.72], [25.78, 2.84], [28.64, 4.28], [30.71, 2.1], [33.61, 1.56], [34.64, 1.59], [35.71, 2.31], [36.61, 1.75], [38.75, 2.01], [39.73, 2.96], [40.72, 2.41], [41.82, 2.02], [43.71, 2.16], [44.79, 2.2], [46.58, 2.12], [47.66, 2.49], [48.69, 2.49], [49.73, 1.96], [52.65, 2.79], [53.66, 1.75], [54.64, 2.02], [55.67, 2.29], [58.64, 2.1]]
      - label: "Curve if the red dwarf is the lens"
        color: "#333333"
        style: line
        points: [[-18.99, 2.28], [-17.61, 2.46], [-17.22, 2.51], [-16.96, 2.55], [-14.99, 2.88], [-13.96, 3.1], [-13.2, 3.28], [-12.95, 3.34], [-12.27, 3.53], [-11.95, 3.63], [-11.22, 3.87], [-10.95, 3.97], [-10.02, 4.34], [-9.02, 4.83], [-8.0, 5.46], [-7.02, 6.23], [-5.99, 7.29], [-5.02, 8.67], [-4.02, 10.7], [-1.61, 21.9], [-0.05, 33.72], [0.03, 33.73], [0.36, 32.67], [0.69, 30.24], [1.0, 27.44], [2.49, 16.71], [3.04, 14.33], [3.41, 13.08], [4.02, 11.4], [5.32, 8.95], [5.4, 8.82], [5.72, 8.4], [6.03, 8.02], [6.33, 7.67], [6.74, 7.27], [6.99, 7.03], [7.35, 6.73], [7.74, 6.43], [8.05, 6.22], [9.36, 5.45], [10.02, 5.14], [10.75, 4.85], [10.99, 4.75], [11.35, 4.63], [11.76, 4.49], [12.05, 4.4], [12.37, 4.31], [13.69, 3.96], [13.75, 3.95], [14.03, 3.89], [14.75, 3.73], [15.0, 3.69], [15.73, 3.55], [16.34, 3.45], [16.39, 3.44], [17.35, 3.29], [17.45, 3.28], [18.35, 3.16], [18.42, 3.15], [19.31, 3.04], [19.52, 3.02], [20.77, 2.89], [21.37, 2.83], [21.63, 2.81], [21.64, 2.81], [21.97, 2.78], [22.34, 2.75], [23.41, 2.66], [23.65, 2.65], [23.7, 2.64], [23.98, 2.62], [24.34, 2.6], [24.97, 2.56], [25.33, 2.53], [25.78, 2.51], [26.39, 2.47], [26.89, 2.44], [26.98, 2.44], [27.38, 2.42], [28.15, 2.38], [28.39, 2.37], [28.64, 2.35], [29.38, 2.32], [30.36, 2.28], [30.71, 2.26], [30.9, 2.26], [31.27, 2.24], [31.33, 2.24], [32.79, 2.19], [33.38, 2.17], [33.61, 2.16], [33.63, 2.16], [34.38, 2.14], [34.4, 2.14], [34.64, 2.13], [35.03, 2.12], [35.36, 2.11], [35.71, 2.1], [36.27, 2.09], [36.45, 2.08], [36.61, 2.08], [37.4, 2.06], [38.33, 2.04], [38.56, 2.03], [38.75, 2.03], [39.14, 2.02], [39.31, 2.01], [39.73, 2.01], [40.36, 1.99], [40.72, 1.99], [40.8, 1.99], [41.11, 1.98], [41.33, 1.98], [41.82, 1.97], [42.01, 1.96], [42.37, 1.96], [43.33, 1.94], [43.71, 1.94], [43.88, 1.93], [43.97, 1.93], [44.79, 1.92], [45.29, 1.91], [45.83, 1.91], [46.4, 1.9], [46.58, 1.9], [46.98, 1.89], [47.34, 1.89], [47.66, 1.89], [48.3, 1.88], [48.35, 1.88], [48.69, 1.87], [49.02, 1.87], [49.38, 1.87], [49.73, 1.86], [50.76, 1.85], [51.29, 1.85], [51.37, 1.85], [52.34, 1.84], [52.65, 1.84], [53.53, 1.83], [53.66, 1.83], [54.37, 1.83], [54.64, 1.83], [54.7, 1.83], [55.02, 1.82], [55.34, 1.82], [55.67, 1.82], [56.31, 1.82], [57.43, 1.81], [57.48, 1.81], [58.25, 1.81], [58.64, 1.81], [59.25, 1.8], [59.87, 1.8]]
reproduce:
  command: "cd findings/code/gaia-dr4-4050790021483486592-visible-red-dwarf-lens && python3 red_dwarf_lens.py"
  files:
    - path: findings/code/gaia-dr4-4050790021483486592-visible-red-dwarf-lens/red_dwarf_lens.py
      label: "Downloads the data and prints every number (about 90 seconds)"
    - path: findings/code/gaia-dr4-4050790021483486592-visible-red-dwarf-lens/lumlens.py
      label: "Fits a visible star as the lens"
    - path: findings/code/gaia-dr4-4050790021483486592-visible-red-dwarf-lens/weigh.py
      label: "Lens curves with Earth's motion, and data readers"
    - path: findings/code/gaia-dr4-4050790021483486592-visible-red-dwarf-lens/harder_tests.py
      label: "Refits with seeing, sky, airmass and drifts removed"
    - path: findings/code/gaia-dr4-4050790021483486592-visible-red-dwarf-lens/noise_test.py
      label: "Injects the event into 358 other stars' noise (about 4 minutes)"
    - path: findings/code/gaia-dr4-4050790021483486592-visible-red-dwarf-lens/quiet_stars.csv
      label: "The 358 stars used"
    - path: findings/code/gaia-dr4-4050790021483486592-visible-red-dwarf-lens/noise_test.csv
      label: "The fits to every injected event"
    - path: findings/code/gaia-dr4-4050790021483486592-visible-red-dwarf-lens/light_curve_points.csv
      label: "The KMTNet points as times brighter"
    - path: findings/code/gaia-dr4-4050790021483486592-visible-red-dwarf-lens/tested_stars.csv
      label: "29 of the 42 visible stars tested as lenses"
    - path: findings/code/gaia-dr4-4050790021483486592-visible-red-dwarf-lens/control_events.csv
      label: "130 ordinary events fitted the same way"
    - path: findings/code/gaia-dr4-4050790021483486592-visible-red-dwarf-lens/luck_test_per_star.csv
      label: "Second look: how often each of 29 tested stars gets the same lead by luck"
    - path: findings/code/gaia-dr4-4050790021483486592-visible-red-dwarf-lens/luck_test_fakes_red_dwarf.csv
      label: "Second look: 1,145 fakes with no Earth motion, fitted with the red dwarf"
    - path: findings/code/gaia-dr4-4050790021483486592-visible-red-dwarf-lens/nearby_stars_on_flares.csv
      label: "Second look: the same test on other nearby stars that sit on an event"
  repo: null
  data_inputs: "KMTNet pySIS light curves; Gaia DR4 epoch photometry and epoch astrometry"
links:
  - label: "Star Hunter report 190, with pictures and tables"
    url: "https://starhunter.fun/result/190"
credit:
  observed_by: "KMTNet (KASI: CTIO, SAAO and SSO); Gaia (ESA, DPAC); VISTA (ESO, VVV survey)"
  measured_by: "KMTNet pySIS photometry; Gaia DR4; Derek Gathright with Claude (fits)"
  found_by: "The event was found by OGLE and KMTNet. Derek Gathright (@derek), with Claude (Anthropic), matched it to the red dwarf in a Star Hunter darklens hunt"
data:
  survey: "KMTNet, Gaia, VVV"
  release: "KMTNet event pages as of 24 December 2026, events of 2016 to 2025 only; Gaia DR4"
  usage_rules: "KMTNet events are public from 1 July of the year after discovery; 2026 events are left out. This research has made use of publicly available data (https://kmtnet.kasi.re.kr/ulens/) from the KMTNet system operated by the Korea Astronomy and Space Science Institute (KASI) at three host sites of CTIO in Chile, SAAO in South Africa, and SSO in Australia. Data transfer from the host site to KASI was supported by the Korea Research Environment Open NETwork (KREONET). Reference: Kim et al. 2016, JKAS 49, 37. The OGLE event name comes from the Early Warning System (Udalski et al. 2015, Acta Astron. 65, 1; https://ogle.astrouw.edu.pl/ogle4/ews/ews.html); no OGLE photometry is used."
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: every finding searched for the star and both event names; none appears"
    - "Gaia DR4 microlensing list: this star is not on it"
    - "VSX, TESS candidate and eclipsing-binary lists, Gaia variable and orbit tables: not listed"
    - "Web, arXiv and Zenodo searches for both event names: no paper found"
    - "MAST, ESA Hubble and Webb, Keck NIRC2, Gemini and ESO archives: no high-resolution image of this position"
    - "Gaia DR4 microlensing paper (arXiv 2612.04044): the star is not among its 1,360 candidates"
    - "CADC (CFHT, DECam to April 2017, Rubin DP2), Las Cumbres and UKIRT archives: no image that separates the two stars, none useful during the event"
    - "Couldn't check: SIMBAD (mirror unreachable), NOIRLab archive for 2018 DECam frames, unpublished work by the survey teams"
  result: "The event and the star are both catalogued. No published link between them was found."
reported_to: "Star Hunter; no astronomical authority yet"
---

## Plain-language summary
In March 2018 a far star looked about 35 times brighter for a few weeks, because something passed in front of it and bent its light. Usually nobody learns what that something was. Here a small red star sits on the spot. Its distance and motion, measured by Gaia, predict how lopsided the brightening should look from the moving Earth, and the real one matches.

## Introduction
Most microlenses are never seen, so their masses and distances stay uncertain. When the lens is a visible star with a Gaia parallax, the light curve can be predicted instead of only fitted. We looked for such cases among 28,447 public KMTNet events by matching them with nearby stars in Gaia DR4.

## Methods
We tested 42 events with a nearby star at the event position. For each we compared three curves: no Earth motion, free Earth motion, and Earth motion fixed by the star's own parallax and proper motion, with the unknown motion of the source held to that of bulge stars around it. We then removed each telescope's seeing, sky and airmass trends and slow drifts, and injected copies of the event into the real KMTNet noise of 358 other stars. The compared quantity is the microlens parallax times the Einstein crossing time, which the curve fixes better than either alone.

## Results
| Data | East (days) | North (days) |
| --- | --- | --- |
| Predicted from Gaia | 61.2 +/- 6.5 | 9.6 +/- 5.9 |
| All telescopes | 57.3 +/- 2.1 | 8.7 +/- 2.0 |
| Chile only | 57.2 +/- 2.1 | 5.4 +/- 2.7 |
| Australia and South Africa only | 59.0 +/- 4.6 | 16.8 +/- 3.4 |
| All, conditions and curved drift removed | 61.3 +/- 1.9 | 5.2 +/- 1.5 |

With the red dwarf as the lens, chi2 is 558.7 for 560 points, against 648.4 with no Earth motion and 550.6 for the free fit. The crossing time is about 47 days and the Einstein radius about 3.5 mas. Without the Gaia parallax, the light curve and the star's motion give 4.11 +/- 0.55 mas. Reversing the star's motion raises chi2 by 147.

## Discussion
The evidence is not final. On KMTNet data alone the red dwarf leads a lens with no Earth motion by delta chi2 100. Removing seeing, sky and airmass leaves 106, a straight drift 67 and a curved drift 31, and the signal stays in place. Most of it comes from Chile.

Ordinary noise can copy it, and a second look on 25 December 2026 made this doubt larger, not smaller. The lead is not specific to this star: on a strongly lopsided curve any of the 29 stars we refitted gets a similar lead, because the source motion is free. Fitted to 129 ordinary events, the red dwarf reaches the lead on 4 but never with a fit as good as the free one. With no Earth motion injected into the noise of other stars whose own event was short (under 12 days) or more than 150 days from the injected peak, 9 of 704 fakes reach the lead (1.3%, 95% range 0.6 to 2.4%). We tested 42 stars, so the chance of one lucky match somewhere in the search is about 1 in 3 (range 1 in 4 to 1 in 2). Fakes built on stars whose own event lies 40 to 150 days from the injected peak reach the lead far more often (69 of 563), probably because the wings of their own event are left in; we set them aside but list them.

Other explanations stay open. Replacing Earth's year by a period of 40 to 180 days fits clearly worse (chi2 580 to 587 against 494.8 on KMTNet), so a fast orbit of the source is out, and Earth's true phase fits best among shifted phases. But any slow steady drift with a period above a year fits as well, and so does a second faint source star peaking 121 days later (504.2). An unseen lens would need a parallax near 1.26, a brown dwarf or very small star. Position alone is no evidence: well-measured nearby stars lie within 1.2 arcsec of an event 11 times and within 1.2 arcsec of shifted positions 8 times. One other nearby star (KMT-2024-BLG-1556, 198 day event) also reaches a lead of 100 in a rough fit, which may be a second case or a sign that long events pass too easily. We have not used OGLE photometry, which needs its team's permission to publish; it is an obvious independent check.

One sharp image would settle it. The far star should now be 197 +/- 9 mas from the red dwarf, at position angle 256 +/- 2 degrees (west-southwest), moving away at about 22 mas per year and 4 to 5 magnitudes fainter in I. We found no such image in the Hubble, Webb, Keck, Gemini, ESO, CFHT or Las Cumbres archives. The field is best placed from April to September.
