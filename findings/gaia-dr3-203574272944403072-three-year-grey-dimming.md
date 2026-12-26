---
id: gaia-dr3-203574272944403072-three-year-grey-dimming
name: "Gaia DR3 203574272944403072"
short_description: "A likely young star in Auriga lost most of its light from 0.5 to 5 microns for about three years and is now returning"
claim: "Long, deep and nearly colourless dimming of the H-alpha emission star IPHAS J044543.79+420425.8 (ZTF17aaannrp). ZTF r shows about 12% of the usual light from July 2023 to January 2026, after a fade that began in late 2022. NEOWISE W1 fell from 12.01 to 13.97 and W2 from 11.34 to 13.12 by February 2024. SPHEREx shows 10 to 28% left between 0.8 and 5 um from August 2025 to March 2026, and a recovery to 44 to 80% in August and September 2026. The light that came back is reddened like starlight behind thin dust (A_V about 1.6) and shows at most a weak dip at 3 um, while the light left during the fade dips by about half there, as water ice would. On six sky survey photos from 1953 to 1996 the star was 1.6 to 2.4 times brighter than in 2010 to 2014. What covers the star is not identified, and no spectrum is known to us."
claim_type: "new behaviour of a catalogued emission-line star (candidate)"
status: candidate
kind: variable-star-candidate
uat:
  - "Young stellar objects"
  - "Circumstellar disks"
  - "Variable stars"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/gaia-dr3-203574272944403072-three-year-grey-dimming/ztf-r-2018-2022.webp"
      label: "ZTF red light, 2018 to early 2022"
    - src: "findings/assets/gaia-dr3-203574272944403072-three-year-grey-dimming/ztf-r-2023-2026.webp"
      label: "ZTF red light, July 2023 to January 2026"
    - src: "findings/assets/gaia-dr3-203574272944403072-three-year-grey-dimming/ztf-r-aug-2026.webp"
      label: "ZTF red light, August 2026"
  fov_arcsec: 40
  survey: auto
  blink_surveys: ["dss2"]
  scale_label: null
  figure: "findings/assets/gaia-dr3-203574272944403072-three-year-grey-dimming/returned-light.webp"
  figure_caption: "Left: share of the usual light that came back by August and September 2026, against colour. Right: brightness near 3 um of the light left while hidden and of the light that came back."
coords:
  ra_deg: 71.4324633
  dec_deg: 42.0738255
  epoch_mjd: null
identifiers:
  - "Gaia DR3 203574272944403072"
  - "Gaia DR4 203574272944403072"
  - "ZTF17aaannrp"
  - "ZTF17aaatlea"
  - "2MASS J04454378+4204255"
  - "WISE J044543.78+420425.7"
  - "IPHAS J044543.79+420425.8"
  - "TIC 391530261"
summary_rows:
  - label: usual level
    value: "G 17.84, r 17.70, J 14.6, Ks 13.1, W1 12.0, W2 11.3"
    dim: "level in WISE from 2010 to 2022; shorter dips in 2016, 2019 and 2020"
  - label: fade
    value: "about 12% of the red light left, July 2023 to January 2026"
    dim: "38 ZTF photos; started in late 2022"
  - label: infrared
    value: "W1 down 1.96 mag and W2 down 1.78 mag by February 2024"
    dim: "17% and 19% of the light left, close neighbours not removed"
  - label: colour
    value: "10 to 28% left at 0.5 to 5 um, with no steady trend"
    dim: "ZTF and SPHEREx; ordinary thin dust would leave over 75% at 2.2 um"
  - label: dip at 3 um
    value: "51 to 56% below its sides while faint, about 14% while returning, -7 to 10% in the returned light alone; 0.45 to 0.46 mJy missing in each of three visits"
    dim: "water ice absorbs here; 13 neighbours in the same images: 0.23 mJy missing at most, spread 0.08"
  - label: returning light
    value: "17% at 0.64 um rising to 57% at 4.9 um; fits 54% of the light behind dust of A_V 1.6 +/- 0.2"
    dim: "hidden level taken off; grey cover alone and thin dust alone both fail"
  - label: before 2000
    value: "1.6 to 2.4 times brighter than in 2010 to 2014, in six photos from 1953 to 1996"
    dim: "Digitized Sky Survey, 416 to 564 comparison stars per photo"
  - label: return
    value: "27% in red light from 8 July to 13 August 2026 (28 photos, steady); 44 to 80% in the infrared by September 2026"
    dim: "ZTF and SPHEREx; the step up from 12% fell between late January and early July 2026, behind the Sun"
  - label: control
    value: "the neighbour 2 arcsec away stays within a few per cent in the same ZTF photos"
  - label: what it needs
    value: "a visible spectrum, and a sharper one at 3 um, during the return"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Light (% of the usual level)"
    invert_y: false
    series:
      - label: "Gaia G"
        color: "#222222"
        style: points
        points: [[2014.679, 103.0], [2014.679, 105.7], [2015.153, 103.7], [2015.242, 96.1], [2015.293, 112.8], [2015.293, 105.5], [2015.658, 110.6], [2015.752, 97.4], [2015.752, 97.2], [2015.797, 98.7], [2015.797, 97.8], [2016.052, 103.0], [2016.052, 103.0], [2016.053, 104.1], [2016.081, 100.5], [2016.082, 100.3], [2016.182, 89.8], [2016.182, 80.8], [2016.290, 78.8], [2016.290, 80.9], [2016.291, 82.4], [2016.310, 106.2], [2016.311, 113.9], [2016.312, 111.3], [2016.312, 108.0], [2016.549, 104.4], [2016.549, 108.7], [2016.550, 106.7], [2016.550, 106.5], [2016.583, 58.2], [2016.583, 57.0], [2016.687, 93.3], [2016.688, 93.8], [2016.794, 37.6], [2016.794, 36.3], [2016.795, 33.5], [2016.817, 106.4], [2016.818, 106.3], [2016.818, 103.3], [2017.074, 89.2], [2017.074, 106.6], [2017.122, 87.0], [2017.122, 90.0], [2017.211, 74.9], [2017.572, 90.4], [2017.572, 92.5], [2017.630, 102.2], [2017.630, 103.6], [2017.717, 95.5], [2018.239, 112.6], [2018.599, 105.6], [2018.600, 106.5], [2018.745, 83.9], [2019.126, 103.0], [2019.200, 101.2], [2019.267, 99.4], [2019.267, 99.7], [2019.713, 93.5], [2019.780, 64.8], [2019.780, 62.5]]
      - label: "ZTF r"
        color: "#009E73"
        style: points
        points: [[2018.266, 100.0], [2018.631, 110.7], [2018.642, 114.9], [2018.762, 106.7], [2018.850, 108.1], [2019.082, 107.7], [2019.104, 96.5], [2019.268, 110.4], [2019.331, 95.3], [2019.652, 91.1], [2019.680, 79.9], [2019.767, 73.3], [2019.767, 75.3], [2020.007, 71.9], [2020.119, 84.0], [2020.720, 41.0], [2020.720, 42.8], [2020.865, 94.8], [2020.930, 84.4], [2021.018, 106.2], [2021.100, 114.6], [2021.250, 109.7], [2021.256, 103.1], [2021.695, 93.5], [2021.711, 102.2], [2021.793, 70.5], [2021.828, 94.1], [2022.162, 101.9], [2022.165, 100.1], [2022.315, 100.8], [2022.315, 105.0], [2022.568, 78.2], [2022.568, 80.4], [2022.732, 59.0], [2022.743, 80.6], [2022.751, 81.4], [2022.759, 82.6], [2022.765, 74.2], [2022.880, 63.1], [2022.965, 67.9], [2023.074, 58.9], [2023.096, 67.1], [2023.134, 55.9], [2023.208, 48.2], [2023.306, 24.7], [2023.306, 28.9], [2023.576, 10.9], [2023.576, 12.4], [2023.696, 12.6], [2023.721, 14.5], [2023.794, 11.6], [2023.800, 13.1], [2023.942, 12.0], [2023.945, 11.9], [2024.117, 12.5], [2024.122, 11.5], [2024.185, 9.1], [2024.218, 9.5], [2024.254, 13.6], [2024.325, 14.3], [2024.539, 9.2], [2024.539, 15.0], [2024.671, 11.4], [2024.739, 12.1], [2024.783, 10.4], [2024.818, 10.0], [2024.928, 9.8], [2024.972, 9.7], [2025.048, 11.1], [2025.083, 10.1], [2025.149, 10.2], [2025.231, 11.5], [2025.272, 12.8], [2025.308, 12.2], [2025.580, 12.3], [2025.580, 12.5], [2025.676, 10.1], [2025.727, 12.2], [2025.801, 13.8], [2025.815, 12.9], [2025.951, 12.4], [2025.973, 11.2], [2026.050, 11.5], [2026.055, 10.3], [2026.516, 20.3], [2026.519, 26.0], [2026.522, 25.9], [2026.524, 28.2], [2026.530, 27.5], [2026.530, 33.1], [2026.532, 25.3], [2026.532, 26.7], [2026.532, 31.6], [2026.535, 27.1], [2026.535, 27.6], [2026.535, 28.7], [2026.538, 23.9], [2026.538, 24.8], [2026.538, 28.5], [2026.546, 24.6], [2026.546, 26.2], [2026.546, 29.1], [2026.585, 25.2], [2026.587, 25.4], [2026.590, 27.5], [2026.593, 26.1], [2026.598, 28.2], [2026.601, 27.0], [2026.606, 27.2], [2026.609, 29.4], [2026.612, 27.2], [2026.615, 29.6]]
      - label: "WISE 3.4 um"
        color: "#0072B2"
        style: points
        points: [[2010.164, 84.5], [2010.687, 96.7], [2014.167, 93.6], [2014.690, 95.9], [2015.154, 100.6], [2015.689, 102.0], [2016.141, 105.7], [2016.686, 105.2], [2017.138, 109.4], [2017.683, 97.6], [2018.116, 111.8], [2018.688, 99.4], [2019.113, 99.1], [2019.685, 103.7], [2020.118, 97.8], [2020.682, 98.7], [2021.115, 97.8], [2021.687, 106.2], [2022.120, 119.8], [2022.684, 106.2], [2023.117, 80.5], [2023.689, 19.1], [2024.114, 16.5]]
      - label: "WISE 4.6 um"
        color: "#D55E00"
        style: points
        points: [[2010.164, 92.1], [2010.687, 96.6], [2014.167, 92.3], [2014.690, 92.1], [2015.154, 98.0], [2015.689, 100.6], [2016.141, 102.7], [2016.686, 106.2], [2017.138, 109.7], [2017.683, 98.2], [2018.116, 111.7], [2018.688, 99.3], [2019.113, 97.1], [2019.685, 102.2], [2020.118, 99.5], [2020.682, 100.5], [2021.115, 98.6], [2021.687, 105.7], [2022.120, 114.9], [2022.684, 103.5], [2023.117, 83.2], [2023.689, 20.9], [2024.114, 19.4]]
      - label: "SPHEREx 4.2-5.0 um"
        color: "#E69F00"
        style: points
        points: [[2025.683, 20.2], [2026.139, 23.1], [2026.162, 19.6], [2026.690, 75.8]]
      - label: "Neighbour star 2 arcsec away, ZTF r"
        color: "#999999"
        style: points
        points: [[2018.266, 100.4], [2018.631, 97.1], [2018.642, 100.0], [2018.762, 98.3], [2018.850, 94.7], [2019.082, 100.5], [2019.104, 104.9], [2019.268, 95.4], [2019.331, 101.1], [2019.652, 91.9], [2019.680, 95.1], [2019.767, 93.2], [2019.767, 100.5], [2020.007, 93.4], [2020.119, 104.3], [2020.720, 100.4], [2020.720, 103.8], [2020.865, 94.6], [2020.930, 102.0], [2021.018, 101.4], [2021.100, 98.7], [2021.250, 94.3], [2021.256, 99.1], [2021.695, 96.7], [2021.711, 95.6], [2021.793, 95.3], [2021.828, 100.1], [2022.162, 100.7], [2022.165, 104.7], [2022.315, 106.4], [2022.315, 112.0], [2022.568, 95.4], [2022.568, 95.7], [2022.732, 99.0], [2022.743, 95.9], [2022.751, 95.1], [2022.759, 100.9], [2022.765, 97.5], [2022.880, 94.5], [2022.965, 96.2], [2023.074, 92.5], [2023.096, 103.6], [2023.134, 97.4], [2023.208, 92.5], [2023.306, 96.6], [2023.306, 104.3], [2023.576, 99.2], [2023.576, 106.6], [2023.696, 98.1], [2023.721, 99.7], [2023.794, 100.7], [2023.800, 96.1], [2023.942, 98.3], [2023.945, 99.7], [2024.117, 99.8], [2024.122, 98.1], [2024.185, 98.2], [2024.218, 97.0], [2024.254, 91.3], [2024.325, 106.9], [2024.539, 96.4], [2024.539, 99.3], [2024.671, 99.6], [2024.739, 95.0], [2024.783, 95.5], [2024.818, 97.8], [2024.928, 98.1], [2024.972, 104.6], [2025.048, 98.3], [2025.083, 99.2], [2025.149, 99.0], [2025.231, 98.9], [2025.272, 97.6], [2025.308, 105.5], [2025.580, 97.1], [2025.580, 107.6], [2025.676, 94.6], [2025.727, 98.2], [2025.801, 96.6], [2025.815, 100.0], [2025.951, 99.3], [2025.973, 95.6], [2026.050, 98.1], [2026.055, 90.3], [2026.516, 92.6], [2026.519, 107.6], [2026.522, 108.5], [2026.524, 108.7], [2026.530, 82.5], [2026.530, 102.3], [2026.532, 93.0], [2026.532, 96.7], [2026.532, 99.0], [2026.535, 93.8], [2026.535, 98.6], [2026.535, 99.1], [2026.538, 86.1], [2026.538, 88.6], [2026.538, 98.4], [2026.546, 90.6], [2026.546, 101.9], [2026.546, 107.4], [2026.585, 106.5], [2026.587, 104.5], [2026.590, 93.8], [2026.593, 99.7], [2026.598, 101.5], [2026.601, 101.8], [2026.606, 98.6], [2026.609, 100.1], [2026.612, 92.9], [2026.615, 104.8]]
reproduce:
  command: "python3 findings/code/gaia-dr3-203574272944403072-three-year-grey-dimming/recheck.py"
  files:
    - path: findings/code/gaia-dr3-203574272944403072-three-year-grey-dimming/recheck.py
      label: "Recomputes the numbers from the tables and fetches the ZTF alerts again"
    - path: findings/code/gaia-dr3-203574272944403072-three-year-grey-dimming/brightness.csv
      label: "Every brightness used: Gaia, ZTF, WISE, SPHEREx, and the neighbour"
    - path: findings/code/gaia-dr3-203574272944403072-three-year-grey-dimming/ztf_photo_fits.csv
      label: "ZTF photo by photo: star and neighbour, fitted together"
    - path: findings/code/gaia-dr3-203574272944403072-three-year-grey-dimming/spherex_by_image.csv
      label: "SPHEREx image by image: star, neighbours, five empty spots, light before the fade"
    - path: findings/code/gaia-dr3-203574272944403072-three-year-grey-dimming/returned_light.py
      label: "Separates the light that came back from the light left, and fits both"
    - path: findings/code/gaia-dr3-203574272944403072-three-year-grey-dimming/old_plates.py
      label: "Measures the star on six sky survey photos from 1953 to 1996"
    - path: findings/code/gaia-dr3-203574272944403072-three-year-grey-dimming/old_plates.csv
      label: "The six old measurements"
    - path: findings/code/gaia-dr3-203574272944403072-three-year-grey-dimming/three_micron_stress_test.py
      label: "Refits the SPHEREx images nine ways to test the 3 um dip"
    - path: findings/code/gaia-dr3-203574272944403072-three-year-grey-dimming/three_micron_stress_test.csv
      label: "The star in every SPHEREx image, fitted nine ways"
    - path: findings/code/gaia-dr3-203574272944403072-three-year-grey-dimming/ztf_return_fit.py
      label: "Fits every ZTF photo of July and August 2026"
    - path: findings/code/gaia-dr3-203574272944403072-three-year-grey-dimming/ztf_return_july_august_2026.csv
      label: "The star and its neighbour in 28 ZTF red photos, 8 July to 13 August 2026"
    - path: findings/code/gaia-dr3-203574272944403072-three-year-grey-dimming/three_micron_dip_controls.py
      label: "Light missing at 3 um for the star, visit by visit, and for the neighbours"
    - path: findings/code/gaia-dr3-203574272944403072-three-year-grey-dimming/three_micron_dip_controls.csv
      label: "Its output"
    - path: findings/code/gaia-dr3-203574272944403072-three-year-grey-dimming/infrared_faders.csv
      label: "The 61 stars at least 1.2 mag fainter at 3.4 um in 2024 than in 2014"
    - path: findings/code/gaia-dr3-203574272944403072-three-year-grey-dimming/ztf_photo_fit.py
      label: "Downloads and fits the ZTF photos"
    - path: findings/code/gaia-dr3-203574272944403072-three-year-grey-dimming/spherex_fit.py
      label: "Fits the star and its neighbours in SPHEREx images"
    - path: findings/code/gaia-dr3-203574272944403072-three-year-grey-dimming/infrared_fade_search.py
      label: "The NEOWISE 2014 against 2024 search"
    - path: findings/code/gaia-dr3-203574272944403072-three-year-grey-dimming/erupt.py
      label: "File reader used by the search"
    - path: findings/code/gaia-dr3-203574272944403072-three-year-grey-dimming/hunt3.py
      label: "Catalogue readers used by the fits"
    - path: findings/code/gaia-dr3-203574272944403072-three-year-grey-dimming/s3cut.py
      label: "Reads parts of SPHEREx images"
    - path: findings/code/gaia-dr3-203574272944403072-three-year-grey-dimming/spherex_cutouts.py
      label: "Downloads the SPHEREx cut-outs"
    - path: findings/code/gaia-dr3-203574272944403072-three-year-grey-dimming/gn.csv
      label: "Gaia stars around the star, for the ZTF fits"
    - path: findings/code/gaia-dr3-203574272944403072-three-year-grey-dimming/nb21.csv
      label: "Neighbours fitted in the SPHEREx images"
  repo: null
  data_inputs: "ZTF single photos (IRSA); ZTF alerts (ALeRCE); NEOWISE yearly tables and SPHEREx images (public copies on Amazon); WISE and NEOWISE single exposures (IRSA); Gaia DR4 epoch photometry (ESA archive); Digitized Sky Survey scans (STScI); Pan-STARRS, 2MASS, UKIDSS and IPHAS catalogues (VizieR)"
credit:
  observed_by: "ZTF, ESA Gaia, WISE/NEOWISE, SPHEREx"
  measured_by: "Survey catalogues; ZTF and SPHEREx fits by the finders. We acknowledge ESA Gaia and DPAC. The Digitized Sky Surveys were produced at the Space Telescope Science Institute under U.S. Government grant NAG W-2166"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter vanishedstar hunt"
data:
  survey: "ZTF, Gaia, NEOWISE, SPHEREx"
  release: "ZTF 2018 to August 2026; Gaia DR4 (December 2026); WISE and NEOWISE 2010 to 2024; SPHEREx quick release, August 2025 to September 2026"
  usage_rules: "Public archival data; cite ZTF, the Gaia Collaboration, WISE, NEOWISE, SPHEREx, Pan-STARRS, 2MASS, UKIDSS and IPHAS"
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: every finding, by name and identifier"
    - "VizieR: 223 catalogue tables whose sky coverage includes the star, 222 answered, 40 list it"
    - "VSX, TOI, CTOI and TESS eclipsing binaries; Gaia Science Alerts list (27,076 alerts, none within 60 arcsec); web and arXiv searches; arXiv 2606.18971 and 2601.16828 do not include it"
    - "SIMBAD (mirror at simbad.idia.ac.za, 25 December 2026): no object within 14 arcsec"
    - "Rochester supernova list, a copy of the Transient Name Server and the Open Supernova Catalog (through Star Hunter, 25 December 2026): nothing within 10 arcsec"
    - "Transient Name Server, live position search (26 December 2026): nothing within 10 or 60 arcsec; a known supernova used as a control was returned"
    - "Couldn't check: ZTF light-curve service at IRSA, ATLAS forced photometry (needs a login), DESI (service did not answer)"
  result: "Listed as an H-alpha emission star (Witham+ 2008), a large-amplitude Gaia DR2 variable (Mowlavi+ 2021), and a non-core member of the star cluster FSR 0717 (He+ 2023). ZTF alerts record the fade automatically. No report of the long fade was found."
reported_to: "Star Hunter report 200; no astronomical authority yet"
---

## Plain-language summary
This star in our own galaxy, in the direction of Auriga, is probably young and circled by a dusty disc. It used to dim briefly now and then. In late 2022 it began to fade much more deeply, and from mid 2023 to early 2026 only about an eighth of its red light was left. Infrared light, which passes through thin dust, was mostly lost too. Since mid 2026 it has been coming back. The best guess is that something thick, perhaps the raised edge of its disc, moved in front of it. Old sky photos show it was about twice as bright from 1953 to 1996 as it was in the 2010s, so it may have been getting dustier for decades.

## Introduction
Many young stars dim when clumps of dust pass in front of them. Most of those dips last days or weeks, and red and infrared light fade less than blue light. Long fades of the same depth at every colour are much rarer.

## Methods
We compared NEOWISE readings of 2014 and 2024 across the sky, and this star stood out as level for ten years and then about six times fainter. We fitted the star, its neighbour 2 arcsec away and all other Gaia stars together in over 100 ZTF photos, and in 330 SPHEREx images after subtracting three close neighbours. Five empty spots and 20 neighbours were fitted in the same way. The 3 um dip was measured again after changing the assumed light of the close neighbours by 40%, leaving them in, changing the background and moving the star's place by 1.5 arcsec. We also measured the star on six Digitized Sky Survey scans, against 416 to 564 Pan-STARRS stars per photo, with the light of close neighbours taken off.

## Results
- **Fade.** ZTF r fell to about 60% by early 2023 and 12% by July 2023. It stayed there in 38 photos up to January 2026.
- **All colours.** ZTF g, r and i keep 10 to 12%. SPHEREx keeps 16 to 28% from 0.8 to 5 um, except near 3 um.
- **3 um dip.** It is 51% deep while faint and 14% while returning. A steady neighbour in the same images shows none. The missing light is the same in both states, 0.47 and 0.42 mJy (errors 0.06 and 0.09), and stays between 0.39 and 0.60 mJy in all nine refits. The light that came back has a dip of -1% (95% range -7 to 10%). The two faint-state visits, six months apart, agree: 0.46 +/- 0.08 mJy missing in August to October 2025 and 0.45 +/- 0.06 mJy in February and March 2026. Thirteen neighbours of 0.3 to 3 mJy in the same images miss 0.03 mJy in the median, with a spread of 0.08 and a largest value of 0.23 mJy. In per cent, three of them dip by 14% or more, so the 14% dip of the returning star would not stand out by itself; redder neighbours tend to dip more.
- **Return.** Red light was already at 20 to 33% (median 27%) in 28 ZTF photos from 8 July to 13 August 2026, with no clear trend (0.05 +/- 0.03% of the usual light per day). The step up from 12% therefore happened between late January and early July 2026, when the star was behind the Sun. In the SPHEREx images of 29 August to 26 September the infrared still rose slowly (about 0.5% of the usual light per day). SPHEREx saw 44% at 0.8 um and 80% at 4.9 um in late August and September. With the hidden level taken off, 17% came back at 0.64 um, 48% at 2.2 um and 57% at 4.9 um. This fits 54% of the light seen behind ordinary thin dust with A_V 1.6 +/- 0.2 (chi2 9 for 13 degrees of freedom). The same share at every colour (144 for 14) and thin dust alone (164 for 14) do not fit.
- **Older light.** In 1953, 1983, 1989, 1994 and 1996 the star was 0.5 to 0.9 mag brighter than expected from its 2010 to 2014 light, or 1.6 to 2.4 times once neighbours are taken off. Fewer than 1 in 100 comparison stars are off by as much.

- **Before ZTF.** 121 good red PTF photos from 2010 to 2012 (star plus its close neighbour, which PTF cannot split) are steady: median 17.04 mag, 90% within 16.92 to 17.18, faintest 73% of the median. No long fade then.

## Discussion
Thin interstellar-type dust would leave over 75% of the light at 2.2 um, not 22%. A drop in infall onto the star would not cut every colour by the same share. A screen that is opaque, or made of large grains, fits better. It must also cover the hot inner dust that makes the 3 to 5 um light. The returning light is reddened, which points to dust moving away and not to a star switching its infall back on. The ice, if it is ice, belongs mostly to the light that stays when the star is hidden. That light may be scattered by icy dust farther out in the disc, so the dip is not good evidence that the screen itself is icy. A cool star behind the first would explain neither the 2 to 5 um excess nor so deep a dip, but it is not excluded.

**Weak points.** There is no spectrum, so "young" rests on the H-alpha glow and infrared excess. SPHEREx reads about twice ZTF's share near 0.8 um, probably because of haze and faint stars in its large pixels. The faint-state 3 um dip rests on six to nine readings, and the returning one on four taken on one day; no SPHEREx image after 26 September 2026 was public on 25 December 2026. Some of the dip may come from ice in dust between us and this whole field, since a few neighbours show a weaker one. A weak dip at 4.27 um, where carbon dioxide ice absorbs, is only about 2 sigma. The old photos used films whose colours differ from modern filters, and the date of the drop after 1996 is unknown. "Before" infrared levels come from other telescopes, so an older 3 um dip could have been missed. Cluster membership is uncertain.

**Fresh check (26 December 2026).** A reviewer who was not shown our reading re-fetched the ZTF alerts and NEOWISE exposures and tried to knock the result down. The fade held: same timing and depth, the changing light within 0.05 arcsec of the star, the reference image sound. Three cautions came out of it. Long, deep fades of young stars (UX Ori-type and related) are a known kind of event, so this is probably an unusually deep and grey member of a known class, not a new kind of object. The 3 um dip is the same size in mJy while hidden and while returning; we then checked that it is present before any neighbour light is subtracted (0.33 to 0.50 mJy) and that the subtracted light is smooth there (under 0.05 mJy), so the subtraction does not make it, but a steady source in the same pixel or foreground ice could. Treat it as a hint. The brighter state on the 1953 to 1996 plates is likely but not certain: colour terms and H-alpha emission on old plates were not measured. An eclipse by a companion's disc and an R CrB-type star are not ruled out without a spectrum.

## Open questions
- Is the 3 um dip water ice, and where is it?
- When between 1996 and the 2000s did the star lose its first half?
- Has this happened before, and will it repeat?
- Is there a companion?
