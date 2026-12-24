---
id: 2mass-j20500940-4426522-outburst-ended
name: "2MASS J20500940+4426522"
short_description: "A young star near the Pelican Nebula whose outburst of the 2000s and 2010s has faded back to about its level of 2000"
claim: "The outburst of the Class I young star 2MASS J20500940+4426522 (WISEA J205009.40+442652.5) appears to have ended. It was already a burst candidate (Scholz+ 2013) and had brightened from K 14.46 in 2000 to 10.8 in 2011 (Lucas+ 2017). NEOWISE shows a nearly steady decline of 4.15 mag in W1 and 3.39 mag in W2 from May 2014 to April 2024, halving about every 1.6 years in W1. SPHEREx finds it at K about 14.7, W1 about 13.0 and W2 about 11.0 from May 2025 to November 2026, near its K level of 2000 and fainter than Spitzer saw it in 2006. Cold icy dust in front of it does not fit, because the 3 um ice dip has an optical depth of only about 0.3 where 2.9 or more would be needed. The end of an accretion burst is the best explanation. No spectrum is known to us."
claim_type: "new behaviour of a known burst candidate (candidate)"
status: candidate
kind: variable-star-candidate
uat:
  - "Young stellar objects"
  - "Protostars"
  - "Eruptive variable stars"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/2mass-j20500940-4426522-outburst-ended/wise-w1-2010.webp"
      label: "WISE 3.4 um, 2010"
    - src: "findings/assets/2mass-j20500940-4426522-outburst-ended/wise-w1-2014.webp"
      label: "NEOWISE 3.4 um, 2014"
    - src: "findings/assets/2mass-j20500940-4426522-outburst-ended/wise-w1-2024.webp"
      label: "NEOWISE 3.4 um, 2024"
  fov_arcsec: 180
  survey: auto
  blink_surveys: ["dss2"]
  scale_label: null
  figure: "findings/assets/2mass-j20500940-4426522-outburst-ended/dust-and-ice-test.webp"
  figure_caption: "Left: fade since the peak in three bands, against two dust laws tied to 2.2 um. Right: SPHEREx light near 3 um, against no ice and against the ice expected if cold dust had caused the fade."
coords:
  ra_deg: 312.5392
  dec_deg: 44.44795
  epoch_mjd: null
identifiers:
  - "2MASS J20500940+4426522"
  - "WISEA J205009.40+442652.5"
  - "UGPS J205009.39+442652.5"
summary_rows:
  - label: rise
    value: "K 14.46 (2000), 12.86 (2006), about 10.8 (2011)"
    dim: "2MASS and UKIDSS, published by Lucas+ 2017"
  - label: peak
    value: "W1 9.0 to 9.2, W2 7.9 to 8.1 from 2010 to 2015"
  - label: decline
    value: "W1 down 4.15 mag and W2 down 3.39 mag from 2014.4 to 2024.4"
    dim: "2.2% and 4.4% of the light left; no rise above 0.15 mag between half-year visits"
  - label: rate
    value: "0.47 mag a year in W1, 0.39 in W2"
  - label: now
    value: "K about 14.7, W1 about 13.0, W2 about 11.0"
    dim: "533 SPHEREx images, May 2025 to November 2026"
  - label: dust test
    value: "K fade 3.9 mag would allow at most 3.1 in W1 and 2.7 in W2; seen 4.0 and 3.1"
    dim: "dense-cloud dust law; the usual law allows less"
  - label: ice test
    value: "optical depth near 3.05 um 0.33 (0.23 to 0.43)"
    dim: "cold icy dust deep enough for the W1 fade would give 2.9 or more"
  - label: control
    value: "145 stars within 7 arcmin changed by 0.11 mag at the median, scatter 0.05"
  - label: what it needs
    value: "a near-infrared spectrum, and brightness from 5 to 30 um"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Magnitude"
    invert_y: true
    series:
      - label: "K, 2MASS and UKIDSS"
        color: "#8A4F7D"
        style: points
        points: [[2000.450, 14.46], [2006.530, 12.86], [2011.790, 10.83]]
      - label: "WISE 3.4 um"
        color: "#0072B2"
        style: points
        points: [[2010.403, 9.17], [2010.898, 9.13], [2014.413, 9.01], [2014.901, 9.22], [2015.404, 9.24], [2015.891, 9.37], [2016.401, 9.61], [2016.875, 9.59], [2017.405, 9.80], [2017.862, 10.26], [2018.403, 10.56], [2018.850, 10.90], [2019.408, 11.08], [2019.854, 11.30], [2020.405, 11.56], [2020.852, 11.65], [2021.402, 12.03], [2021.849, 12.04], [2022.407, 12.17], [2022.854, 12.67], [2023.404, 13.22], [2023.851, 13.25], [2024.401, 13.16]]
      - label: "WISE 4.6 um"
        color: "#D55E00"
        style: points
        points: [[2010.403, 8.07], [2010.898, 7.91], [2014.413, 7.93], [2014.901, 8.03], [2015.404, 8.07], [2015.891, 8.19], [2016.401, 8.46], [2016.875, 8.45], [2017.405, 8.62], [2017.862, 8.89], [2018.403, 9.13], [2018.850, 9.45], [2019.408, 9.66], [2019.854, 9.83], [2020.405, 10.06], [2020.852, 10.14], [2021.402, 10.42], [2021.849, 10.46], [2022.407, 10.66], [2022.854, 10.88], [2023.404, 11.38], [2023.851, 11.46], [2024.401, 11.31]]
      - label: "SPHEREx, K range"
        color: "#CC79A7"
        style: points
        points: [[2025.381, 14.59], [2025.832, 14.60], [2026.386, 14.56], [2026.842, 14.86]]
      - label: "SPHEREx, 3.4 um range"
        color: "#56B4E9"
        style: points
        points: [[2025.381, 12.83], [2025.832, 12.75], [2026.386, 12.59], [2026.842, 12.99]]
      - label: "SPHEREx, 4.6 um range"
        color: "#E69F00"
        style: points
        points: [[2025.381, 11.03], [2025.832, 10.91], [2026.386, 11.00], [2026.842, 11.10]]
      - label: "Neighbour 16 arcsec away, WISE 3.4 um"
        color: "#999999"
        style: points
        points: [[2018.402, 13.65], [2019.408, 13.96], [2019.855, 13.66], [2020.405, 13.86], [2020.853, 14.01], [2021.402, 13.90], [2021.850, 13.98], [2022.407, 14.05], [2022.854, 14.19], [2023.404, 14.04], [2023.851, 14.01], [2024.401, 14.04]]
reproduce:
  command: "python3 findings/code/2mass-j20500940-4426522-outburst-ended/recheck.py"
  files:
    - path: findings/code/2mass-j20500940-4426522-outburst-ended/recheck.py
      label: "Recomputes the numbers from the tables beside it"
    - path: findings/code/2mass-j20500940-4426522-outburst-ended/brightness.csv
      label: "Every brightness used: 2MASS, UKIDSS, Spitzer, WISE, NEOWISE, SPHEREx"
    - path: findings/code/2mass-j20500940-4426522-outburst-ended/star_spherex_by_image.csv
      label: "The star in 533 SPHEREx images"
    - path: findings/code/2mass-j20500940-4426522-outburst-ended/spherex_empty_spots.csv
      label: "Three empty spots measured the same way"
    - path: findings/code/2mass-j20500940-4426522-outburst-ended/neighbour_stars.csv
      label: "145 neighbour stars, 2014 against 2024"
    - path: findings/code/2mass-j20500940-4426522-outburst-ended/neighbour_wise_neowise_history.csv
      label: "NEOWISE history of the red neighbour 16 arcsec away"
    - path: findings/code/2mass-j20500940-4426522-outburst-ended/infrared_faders.csv
      label: "22 other stars at least 1.2 mag fainter at 3.4 um in 2024 than in 2014, from the same search"
    - path: findings/code/2mass-j20500940-4426522-outburst-ended/spherex_fit.py
      label: "Fits the star and its neighbours in SPHEREx images"
    - path: findings/code/2mass-j20500940-4426522-outburst-ended/nb22.csv
      label: "Neighbours fitted in the SPHEREx images"
    - path: findings/code/2mass-j20500940-4426522-outburst-ended/infrared_fade_search.py
      label: "The NEOWISE 2014 against 2024 search"
    - path: findings/code/2mass-j20500940-4426522-outburst-ended/erupt.py
      label: "File reader used by the search"
    - path: findings/code/2mass-j20500940-4426522-outburst-ended/hunt3.py
      label: "Catalogue readers and WISE pictures"
    - path: findings/code/2mass-j20500940-4426522-outburst-ended/s3cut.py
      label: "Reads parts of SPHEREx images"
    - path: findings/code/2mass-j20500940-4426522-outburst-ended/spherex_cutouts.py
      label: "Downloads the SPHEREx cut-outs"
  repo: null
  data_inputs: "WISE and NEOWISE single exposures (IRSA); NEOWISE yearly tables and SPHEREx images (public copies on Amazon); 2MASS, UKIDSS, Spitzer, Pan-STARRS catalogues (VizieR, MAST); ZTF light curves"
credit:
  observed_by: "2MASS, UKIDSS, Spitzer, WISE/NEOWISE, SPHEREx, Pan-STARRS, ZTF"
  measured_by: "Survey catalogues and published papers; SPHEREx fits by the finders"
  found_by: "Burst candidate: Scholz et al. 2013 and Lucas et al. 2017. Its fade: Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter vanishedstar hunt"
data:
  survey: "WISE, NEOWISE, SPHEREx, 2MASS, UKIDSS, Spitzer"
  release: "WISE and NEOWISE 2010 to 2024; SPHEREx quick release, May 2025 to November 2026"
  usage_rules: "Public archival data; cite 2MASS, UKIDSS, Spitzer, WISE, NEOWISE, SPHEREx, Pan-STARRS and ZTF"
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: every finding, by name and position"
    - "VizieR: 191 catalogue tables whose sky coverage includes the star"
    - "VSX (listed as YSO:), OYCAT list of outbursting young stars (not listed), web and arXiv searches"
    - "Scholz+ 2013 (MNRAS 430, 2910), Lucas+ 2017 (MNRAS 472, 2990, source 551), Rebull+ 2011, Makin and Froebrich 2018"
    - "Couldn't check: SIMBAD (down), extra Spitzer dates, the full table of arXiv 2511.22071"
  result: "The star and its brightening are known. No report of the decline or of the return to its old level was found."
reported_to: "Star Hunter report 203; no astronomical authority yet"
---

## Plain-language summary
This very young star sits in the cloud beside the Pelican Nebula, still wrapped in the material it is forming from. Between 2000 and about 2011 it became some 28 times brighter in infrared light, so astronomers listed it as a suspected outburst. We followed it since. From 2014 it faded almost steadily, and by 2024 only about 2% of its 3.4 um light was left. In 2025 and 2026 it is about as faint as it was in 2000. The best guess is that a burst of gas falling onto the star has ended.

## Introduction
Young stars sometimes swallow gas in bursts that last from months to centuries. Few bursts of deeply buried stars have been followed from the rise back to the start. Dust drifting in front of a star can look similar, so both need testing.

## Methods
We compared NEOWISE readings of 2014 and 2024 across the sky and this star stood out. We took medians of all WISE and NEOWISE readings per half-year visit. We fitted the star and its neighbours together in SPHEREx images, and did the same at three empty spots. Fades were compared with two dust laws, Indebetouw+ 2005 and a flat law for dense clouds. The ice depth comes from the SPHEREx light near 3.05 um against a line through 2.5 to 2.7 and 3.7 to 4.0 um.

## Results
- **Decline.** W1 went from 9.01 to 13.16 and W2 from 7.93 to 11.31 in ten years. The light at 3.4 um halved about every 1.6 years.
- **Now.** SPHEREx gives K about 14.7, near the 14.46 of 2000. At 3.6 and 4.5 um the star is about 1.5 and 1.0 mag fainter than Spitzer found it in 2006.
- **Visible light.** Pan-STARRS saw it brighten up to 2013 (i about 19.1), and ZTF had it at i about 21 in 2020.
- **Neighbours.** 145 stars stayed level. A red star 16 arcsec away, which may belong with this one, stayed within 0.6 mag from 2018 to 2024.

## Discussion
**End of a burst: stronger.** The star rose and fell in visible, near-infrared and mid-infrared light, its 24 um light was higher in 2010 than in 2006, and it ended near where it began.

**Dust in front: weaker.** Dust that explains the K fade would leave more light at 3.4 and 4.6 um than is seen. Cold dust would also carry deep water ice near 3 um, and the dip is about nine times too shallow.

**Weak points.** Warm dust without ice, close to the star, is not excluded. Light scattered by the nebula could mute the K fade, which would weaken the dust-law test. The ratio of the W1 and W2 fades alone does fit dust. K in 2011 is uncertain by about 0.1 mag, and the peak falls between WISE visits. SPHEREx pixels are 6 arcsec wide, and its band averages can differ from WISE magnitudes by 0.1 to 0.2 mag. The recheck script uses simple medians and agrees within 0.15 mag. The status as a burst has never been tested with a spectrum.

## Open questions
- Does a spectrum show the marks of falling gas, or has it stopped?
- Did the light from 5 to 30 um fall too?
- Has this star flared before, and is the neighbour its partner?
