---
id: gaia20dhm-sunlike-star-four-year-dust-fade
name: "Gaia20dhm"
short_description: "A Sun-like star in Ara that sank to a fifth of its light behind fine, clumpy dust and came back after about five years"
claim: "The Sun-like star Gaia20dhm (Gaia DR3 5923890272191591680, Gaia G 15.3, about 1.03 kpc) was steady from 2014 to 2016, faded from 2017 to 21% of its visible light in September 2020 and was back by late 2022. NEOWISE saw a drop of 0.39 +- 0.03 mag at 3.4 um at the deepest point. Seven Gaia DR4 spectra from 2017 to 2019 show blue light blocked far more than red (optical depth falls as wavelength to the power -2.1 +- 0.15, against about -1.3 for interstellar dust), so the dust was finer than usual. In July 2020 the light swung from 29% to 57% of normal within 36 hours. SPHEREx finds the star at its normal brightness in 2025 and 2026. Where the dust came from is open."
claim_type: "dust occultation of a Sun-like star (candidate)"
status: candidate
kind: variable-star-candidate
uat:
  - "Circumstellar dust"
  - "Variable stars"
  - "Debris disks"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/gaia20dhm-sunlike-star-four-year-dust-fade/cutout.webp"
      label: "Dark Energy Camera, 2016 to 2019"
  fov_arcsec: 120
  survey: auto
  blink_surveys: ["dss2"]
  scale_label: null
  figure: "findings/assets/gaia20dhm-sunlike-star-four-year-dust-fade/summary.webp"
  figure_caption: "Brightness from 2014 to 2026 in three telescopes, the clumps of July 2020, and the light blocked by colour in seven Gaia spectra."
coords:
  ra_deg: 256.204945
  dec_deg: -53.388524
  epoch_mjd: null
identifiers:
  - "Gaia20dhm"
  - "AT 2020ptr"
  - "Gaia DR3 5923890272191591680"
  - "TIC 212605346"
  - "2MASS 17044918-5323186"
summary_rows:
  - label: star
    value: "5,590 K, 1.0 solar radius (Gaia DR4, TIC); 1.03 kpc"
    dim: "Sun-like, by catalogue values"
  - label: depth
    value: "21% of normal light left on 1 September 2020 (Gaia G)"
  - label: infrared dip
    value: "0.39 +- 0.03 mag at 3.4 um (NEOWISE, August 2020)"
    dim: "two neighbours stayed within about 0.1 mag"
  - label: dust colour
    value: "optical depth goes as wavelength to the power -2.1 +- 0.15"
    dim: "interstellar dust: about -1.3; seven spectra, 2017 to 2019"
  - label: when deeper
    value: "r 0.89, i 0.66, z 0.60 mag fainter in April 2021"
    dim: "power -1.1 +- 0.25: greyer than in the shallow phase"
  - label: clumps
    value: "29% to 57% of normal light within 36 hours, July 2020"
    dim: "at least 8 km/s for a sharp opaque edge"
  - label: now
    value: "104 to 110% of the older catalogue light at 0.75 to 1.7 um"
    dim: "SPHEREx, 122 images, August 2025 to September 2026"
  - label: earlier warmth
    value: "W1 - W2 = 0.146 in 2010; 2 of 769 similar stars are as red"
    dim: "a hint of warm dust before the fade"
  - label: what it needs
    value: "a spectrum, to tell a young star from an old one"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Light, % of the 2014 to 2016 level"
    invert_y: false
    series:
      - label: "Gaia, visible light"
        color: "#0072B2"
        style: points
        points: [[2015.04, 102.3], [2015.041, 102.3], [2015.042, 102.3], [2015.306, 93.3], [2015.306, 95.9], [2015.306, 95.1], [2015.654, 97.7], [2015.654, 99.5], [2015.744, 96.8], [2016.056, 100.5], [2016.056, 100.5], [2016.087, 98.6], [2016.087, 99.5], [2016.189, 99.5], [2016.189, 99.5], [2016.332, 103.3], [2016.333, 102.3], [2016.543, 100.5], [2016.543, 101.4], [2016.544, 94.2], [2016.544, 102.3], [2016.545, 99.5], [2016.57, 102.3], [2016.571, 95.9], [2016.571, 101.4], [2016.571, 101.4], [2016.684, 95.9], [2016.685, 98.6], [2016.783, 99.5], [2016.783, 101.4], [2016.824, 101.4], [2016.824, 101.4], [2017.125, 95.1], [2017.126, 96.8], [2017.218, 94.2], [2017.566, 73.5], [2017.566, 74.1], [2017.621, 95.9], [2017.714, 82.8], [2017.823, 91.6], [2017.824, 94.2], [2017.846, 89.1], [2017.846, 93.3], [2018.105, 90.0], [2018.105, 90.8], [2018.164, 91.6], [2018.594, 87.5], [2018.594, 86.7], [2018.664, 86.7], [2018.664, 92.5], [2019.132, 65.8], [2019.277, 70.2], [2019.642, 61.1], [2019.716, 67.0], [2019.79, 64.0], [2020.119, 60.5], [2020.197, 56.8], [2020.263, 51.3], [2020.263, 60.5], [2020.542, 49.4], [2020.542, 47.2], [2020.543, 44.3], [2020.543, 41.1], [2020.543, 29.2], [2020.543, 29.2], [2020.544, 33.3], [2020.544, 34.5], [2020.545, 40.4], [2020.545, 43.0], [2020.545, 48.1], [2020.546, 49.9], [2020.546, 51.8], [2020.546, 53.2], [2020.547, 52.2], [2020.547, 53.7], [2020.547, 56.8], [2020.548, 56.2], [2020.548, 55.2], [2020.548, 55.7], [2020.549, 52.2], [2020.55, 44.7], [2020.55, 40.0], [2020.596, 45.1], [2020.597, 42.7], [2020.668, 21.2], [2021.135, 41.5], [2021.135, 41.5], [2021.206, 40.7], [2021.207, 39.6], [2021.28, 44.7], [2021.627, 78.3], [2021.627, 76.2], [2021.708, 70.8], [2021.708, 71.5], [2021.774, 87.5], [2022.04, 92.5], [2022.04, 93.3], [2022.041, 91.6], [2022.041, 90.8], [2022.041, 92.5], [2022.042, 91.6], [2022.042, 89.1], [2022.042, 81.3], [2022.043, 88.3], [2022.044, 91.6], [2022.045, 91.6], [2022.045, 87.5], [2022.046, 85.9], [2022.046, 84.3], [2022.047, 85.9], [2022.047, 86.7], [2022.047, 86.7], [2022.047, 87.5], [2022.048, 90.0], [2022.048, 90.8], [2022.049, 88.3], [2022.163, 95.1], [2022.163, 95.9], [2022.247, 95.1], [2022.247, 93.3], [2022.309, 96.8], [2022.657, 98.6], [2022.747, 99.5], [2022.748, 103.3], [2022.801, 99.5], [2023.058, 99.5], [2023.058, 101.4], [2023.09, 102.3], [2023.091, 102.3], [2023.192, 88.3], [2023.292, 95.1], [2023.334, 94.2], [2023.335, 95.1], [2023.335, 95.9], [2023.687, 82.8], [2023.787, 85.9], [2023.787, 88.3], [2023.826, 86.7], [2023.826, 87.5]]
      - label: "NEOWISE, 3.4 um"
        color: "#D55E00"
        style: points
        points: [[2014.196, 97.4], [2014.694, 98.4], [2015.187, 100.2], [2015.677, 104.0], [2016.192, 101.4], [2016.66, 98.8], [2017.19, 105.0], [2017.645, 96.5], [2018.194, 98.7], [2018.632, 93.3], [2019.19, 95.2], [2019.638, 93.1], [2020.187, 90.5], [2020.636, 69.8], [2021.192, 82.2], [2021.641, 96.8], [2022.189, 99.8], [2022.637, 95.4], [2023.187, 100.6], [2023.633, 98.4], [2024.193, 95.5]]
      - label: "SPHEREx, 0.75 to 1.7 um"
        color: "#009E73"
        style: points
        points: [[2025.64, 107.4], [2026.18, 110.3], [2026.64, 104.2]]
reproduce:
  command: "python3 findings/code/gaia20dhm-sunlike-star-four-year-dust-fade/recheck.py"
  files:
    - path: findings/code/gaia20dhm-sunlike-star-four-year-dust-fade/recheck.py
      label: "Recomputes the numbers from the tables beside it"
    - path: findings/code/gaia20dhm-sunlike-star-four-year-dust-fade/gaia_alerts_light_curve.csv
      label: "Gaia Science Alerts light curve"
    - path: findings/code/gaia20dhm-sunlike-star-four-year-dust-fade/gaia_dr4_photometry.csv
      label: "Gaia DR4 brightness and colour by visit"
    - path: findings/code/gaia20dhm-sunlike-star-four-year-dust-fade/gaia_dr4_spectra_in_11_bins.csv
      label: "62 Gaia DR4 visit spectra summed into 11 colour bins"
    - path: findings/code/gaia20dhm-sunlike-star-four-year-dust-fade/light_blocked_by_colour.csv
      label: "Light blocked by colour, average of seven spectra"
    - path: findings/code/gaia20dhm-sunlike-star-four-year-dust-fade/dust_fits.csv
      label: "Dust fit for each of the seven spectra"
    - path: findings/code/gaia20dhm-sunlike-star-four-year-dust-fade/neowise_visits.csv
      label: "The star in NEOWISE"
    - path: findings/code/gaia20dhm-sunlike-star-four-year-dust-fade/neowise_two_neighbours.csv
      label: "Two neighbours in NEOWISE"
    - path: findings/code/gaia20dhm-sunlike-star-four-year-dust-fade/spherex_by_image.csv
      label: "The star in 330 SPHEREx images"
    - path: findings/code/gaia20dhm-sunlike-star-four-year-dust-fade/skymapper_dr4.csv
      label: "The star in SkyMapper DR4"
    - path: findings/code/gaia20dhm-sunlike-star-four-year-dust-fade/allwise_similar_stars.csv
      label: "769 similar stars in AllWISE"
    - path: findings/code/gaia20dhm-sunlike-star-four-year-dust-fade/checked_stars.csv
      label: "The 320 Gaia dimming alerts compared"
    - path: findings/code/gaia20dhm-sunlike-star-four-year-dust-fade/spf_dhm.py
      label: "Fits the star in SPHEREx images"
    - path: findings/code/gaia20dhm-sunlike-star-four-year-dust-fade/neos9.py
      label: "Reads NEOWISE from its Amazon copy"
    - path: findings/code/gaia20dhm-sunlike-star-four-year-dust-fade/erupt.py
      label: "File reader used by neos9.py"
    - path: findings/code/gaia20dhm-sunlike-star-four-year-dust-fade/s3cut.py
      label: "Reads parts of SPHEREx images"
  repo: null
  data_inputs: "Gaia Science Alerts, Gaia DR3 and DR4, NEOWISE and SPHEREx (public copies on Amazon), AllWISE and 2MASS (VizieR), SkyMapper DR4"
credit:
  observed_by: "ESA Gaia, NEOWISE, SPHEREx, SkyMapper, WISE"
  measured_by: "Survey catalogues; dust, NEOWISE and SPHEREx measurements by the finders"
  found_by: "Dimming: Gaia Science Alerts, July 2020. Dust, speed, infrared dip and recovery: Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter faders hunt"
data:
  survey: "Gaia, NEOWISE, SPHEREx, SkyMapper, WISE"
  release: "Gaia Alerts to 2024, Gaia DR4, NEOWISE 2014 to 2024, SPHEREx quick releases to September 2026, SkyMapper DR4"
  usage_rules: "Public data. We acknowledge ESA Gaia, DPAC and the Photometric Science Alerts Team (http://gsaweb.ast.cam.ac.uk/alerts)"
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: every finding, by name and number"
    - "AAVSO VSX: listed as Gaia20dhm, type VAR, no period"
    - "Gaia Science Alerts: class unknown, comment long term decline followed by sudden dip"
    - "Frostbyrne/gaia-dr4-fading-stars: in its automatic list, marked flagged or shallow, no note"
    - "Gaia DR3 and DR4 orbits, TOI, CTOI, TESS eclipsing binaries: not listed"
    - "Text of arXiv 2508.03964, 2507.19594, 2603.10952, 2612.21476, 2612.10405, 2309.16969, 2507.03080; Zenodo, including 25562509; GitHub code; web searches by name"
    - "Could not check: SIMBAD (offline), ASAS-SN light curves"
  result: "The dimming is a public Gaia alert without an explanation. No study of it was found."
reported_to: "Star Hunter report 219; no astronomical authority yet"
---

## Plain-language summary
This star is much like the Sun and lies about 3,400 light-years away. It shone steadily until 2017. Then something slowly covered it, until only a fifth of its light got through in September 2020. By late 2022 it was bright again, and it still is. The missing light was mostly blue, which is what very fine dust does. The dust was clumpy: over a few days in July 2020 the light fell and rose by large amounts. We don't know where the dust came from.

## Introduction
A few Sun-like stars have been hidden for months or years by dust, such as ASASSN-21qj. Suggested causes are crashes between small planets, the edge of a dusty disc, or a companion with a disc of its own. Gaia raised an alert for this star in July 2020 and gave it no class.

## Methods
We compared the 322 Gaia alerts of dimming stars between magnitude 12.5 and 16.8 with Gaia DR3 colours and looked at 73 light curves. For this star we divided seven Gaia DR4 visit spectra taken when it was faint by the median of 31 taken when it was bright, in 11 colour bins. Errors come from resampling the spectra 2,000 times. NEOWISE points are visit medians within 2 arcsec. In 330 SPHEREx images we fitted the star together with its Gaia neighbours.

## Results
- **Slow fade, faster return.** First dips came in 2017, the lowest point was 21% of normal in September 2020, and the light was back by late 2022. Dips of about 15% followed in 2023.
- **Seen by a second telescope.** NEOWISE dropped by 0.39 +- 0.03 mag at 3.4 um in August 2020.
- **Fine dust.** Blue light was blocked about five times as much as light near 960 nm. All seven spectra lean to a steeper law than interstellar dust.
- **Greyer when deeper.** In April 2021 SkyMapper found r, i and z fainter by 0.89, 0.66 and 0.60 mag, a flatter law. Thicker clumps or bigger grains would do that.
- **Clumps.** The July 2020 swings need at least 8 km/s for a sharp opaque edge. On a circular orbit that means no farther than about 13 AU from the star.
- **Normal again.** SPHEREx gives 104 to 110% of the older catalogue light at 0.75 to 1.7 um in 2025 and 2026. The few percent above 100 are within the match between catalogues.
- **Earlier warmth.** In 2010 the star was redder in W1 - W2 than all but 2 of 769 similar stars, a hint that warm dust was already there.

## Discussion
**Ordinary causes tested.** A faulty measurement does not fit three telescopes and steady neighbours. An eclipse by a star does not last five years, change colour this way or flicker within hours. A pulsating or carbon-rich giant is ruled out by the distance: the star is as faint as the Sun would be. Spots can't remove 79% of the light.

**Still possible.** Dust from a crash between small bodies, the edge of a disc around a young star, or a passing companion with its own disc.

**Weak points.** There is no spectrum, so the star could be young. The infrared drop is larger than fine dust alone would give, so bigger grains or a blocked warm glow must play a part. The warm glow of 2010 may partly be neighbours, since WISE sees 6 arcsec wide. TESS watched the star six times, but bright neighbours make its data useless here. The speed assumes a sharp, opaque edge.

## Open questions
- Is the star young? A spectrum showing lithium or hydrogen emission would say so.
- Will the dust return? Dips of about 15% in 2023 suggest some is still there.
