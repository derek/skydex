---
id: wise-j140952-612859-climb-and-jump
name: WISE J140952.47-612859.4
short_description: Likely baby star that brightened slowly for six years, then jumped to 75 times its old infrared light
claim: The young-star candidate SPICY 21017 (Centaurus) is a candidate accretion outburst. It climbed 1.9 mag
  at 4.6 um from 2018 to July 2024, was 4.7 mag above its 2014-2016 level in SPHEREx data of July 2025, and was
  still 3.8 mag above it in summer 2026. We found no earlier report of the brightening.
claim_type: new discovery (new behaviour of a catalogued young-star candidate)
kind: eruptive-young-star-candidate
uat: ["Young stellar objects", "FU Orionis stars", "Infrared astronomy"]
moving: false
known_host: true
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: '2026-12-23'
credit:
  observed_by: NASA WISE, NEOWISE and SPHEREx missions; ESO VVV and VVVX surveys; Spitzer GLIMPSE and MIPSGAL
  measured_by: IRSA NEOWISE catalogue photometry; own forced photometry on SPHEREx images; VIRAC2 photometry of VVV and VVVX
  found_by: Derek Gathright (@derek), with Claude (Anthropic)
viewer: data-plot
coords:
  ra_deg: 212.468782
  dec_deg: -61.483052
  epoch_mjd: null
identifiers:
- SPICY 21017
- SSTGLMC G312.1518-00.0233
- VVV J140952.50-612859.28
images:
  cutouts:
  - src: findings/assets/wise-j140952-612859-climb-and-jump/wise2014.webp
    label: "NEOWISE 3.4 um, 2014"
  - src: findings/assets/wise-j140952-612859-climb-and-jump/wise2024.webp
    label: "NEOWISE 3.4 um, 2024"
  fov_arcsec: 111
  scale_label: 111" across, N up, E left, same stretch
summary_rows:
- label: Climb
  value: W2 11.38 to 9.43 mag
  dim: 2014-2016 median to July 2024, NEOWISE, speeding up since 2018
- label: Jump
  value: W2 6.68 mag, July 2025
  dim: 76 times the 2014-2016 light; SPHEREx forced photometry
- label: Now
  value: W2 7.62 mag, summer 2026
  dim: Still 32 times the 2014-2016 light
- label: Near infrared
  value: J 16.98 to 10.95 mag
  dim: VVV 2010-2015, neighbour removed, to SPHEREx July 2025
- label: Dust test
  value: Not thinning dust
  dim: Rise of 5.7, 5.4, 4.8, 4.2, 3.8 mag at J, H, K, W1, W2
- label: Before the climb
  value: Cool dust and flicker
  dim: 16.3 +/- 2.3 mJy at 24 um (Spitzer); more 2010-2019 flicker than 95% of 186 similar field stars
- label: Position
  value: Within 0.5" of the young star
  dim: Nearest Gaia star is 2.7" away and is not the source
viewer_data:
  export_pill: 4.7 mag brighter at 4.6 um in 2025 than in 2014-2016
  plot:
    mode: timeseries
    title: 'WISE J140952.47-612859.4: a six-year climb, then a jump'
    x_label: Year
    y_label: Magnitude (brighter is up)
    invert_y: true
    series:
    - label: NEOWISE W2 (4.6 um)
      color: '#D1495B'
      style: line
      points:
      - [2014.127, 11.378, 0.029]
      - [2014.623, 11.449, 0.063]
      - [2015.126, 11.417, 0.036]
      - [2015.606, 11.320, 0.036]
      - [2016.123, 11.373, 0.029]
      - [2016.588, 11.357, 0.030]
      - [2017.120, 11.200, 0.026]
      - [2017.576, 11.178, 0.020]
      - [2018.126, 11.211, 0.027]
      - [2018.570, 11.160, 0.009]
      - [2019.123, 11.014, 0.027]
      - [2019.567, 10.912, 0.026]
      - [2020.121, 10.811, 0.018]
      - [2020.565, 10.763, 0.017]
      - [2021.125, 10.646, 0.044]
      - [2021.569, 10.472, 0.053]
      - [2022.122, 10.318, 0.016]
      - [2022.566, 10.227, 0.020]
      - [2023.125, 10.030, 0.010]
      - [2023.565, 9.809, 0.009]
      - [2024.123, 9.591, 0.013]
      - [2024.569, 9.431, 0.024]
    - label: NEOWISE W1 (3.4 um)
      color: '#1F6FB4'
      style: line
      points:
      - [2014.127, 12.558, 0.035]
      - [2014.623, 12.749, 0.069]
      - [2015.126, 12.775, 0.085]
      - [2015.606, 12.649, 0.060]
      - [2016.123, 12.691, 0.058]
      - [2016.588, 12.662, 0.064]
      - [2017.120, 12.559, 0.071]
      - [2017.576, 12.553, 0.035]
      - [2018.126, 12.618, 0.057]
      - [2018.570, 12.452, 0.086]
      - [2019.123, 12.328, 0.059]
      - [2019.567, 12.188, 0.041]
      - [2020.121, 12.101, 0.022]
      - [2020.565, 11.990, 0.023]
      - [2021.125, 11.987, 0.056]
      - [2021.569, 11.642, 0.022]
      - [2022.122, 11.477, 0.022]
      - [2022.566, 11.295, 0.021]
      - [2023.125, 11.082, 0.013]
      - [2023.565, 10.787, 0.011]
      - [2024.123, 10.521, 0.030]
      - [2024.569, 10.227, 0.015]
    - label: SPHEREx in the W2 band
      color: '#8A2BE2'
      style: points
      points:
      - [2025.56, 6.679, 0.05]
      - [2026.12, 7.464, 0.05]
      - [2026.56, 7.618, 0.05]
data:
  survey: NEOWISE single exposures 2014-2024, SPHEREx level 2 images July 2025 to September 2026, VVV 2010
  release: NEOWISE-R final release, SPHEREx DR1, VVV
  usage_rules: Public archive data
reproduce:
  command: python3 findings/code/wise-j140952-612859-climb-and-jump/verify.py
  files:
  - path: findings/code/wise-j140952-612859-climb-and-jump/verify.py
    label: Recomputes every brightness quoted here from the tables
  - path: findings/code/wise-j140952-612859-climb-and-jump/neowise_visits.csv
    label: NEOWISE half-yearly medians, 22 visits
  - path: findings/code/wise-j140952-612859-climb-and-jump/spherex_fluxes.csv
    label: 333 SPHEREx fluxes, 0.74 to 5.0 um
  - path: findings/code/wise-j140952-612859-climb-and-jump/spherex_bands.csv
    label: SPHEREx medians by band and date
  - path: findings/code/wise-j140952-612859-climb-and-jump/ks_single_2010_2019.csv
    label: 121 VIRAC2 points at 2.15 um, 2010 to 2019
  - path: findings/code/wise-j140952-612859-climb-and-jump/light_before_outburst.csv
    label: Light from 1.25 to 24 um before the climb
  data_inputs: IRSA NEOWISE-R single exposure table (neowiser_p1bs_psd) and SPHEREx level 2 images at the position above
known_check:
  date: '2026-12-26'
  sources:
  - VSX
  - SIMBAD (checked 24 December 2026)
  - Live Transient Name Server, 60 arcsec (26 December 2026)
  - Full 717-star table of linear risers and faders, arXiv 2504.21237 (ApJ 987, 23)
  - VarWISE
  - 99 VizieR tables that cover the position
  - Published list of eruptive young stars (553 positions)
  - Gaia Science Alerts, TNS copy, Fink and ALeRCE (Rubin), ASAS-SN
  - Skydex, arXiv and Zenodo
  result: The star is catalogued as a young-star candidate (SPICY 21017). No report of its brightening was found.
    SIMBAD lists it only as a young-star candidate from the SPICY catalogue. It is not among the 717 SPICY stars
    with linear trends in arXiv 2504.21237. The WISE-style name is built from its NEOWISE position.
reported_to: not yet
---

## Plain-language summary

This star is probably still forming, wrapped in dust in the plane of the Milky Way. It brightened slowly for six years, then became about 75 times brighter than before in infrared light, most likely because gas from its disc is pouring onto it.

## Introduction

Young stars gain part of their mass in rare bursts of accretion, from month-long EX Lupi events to FU Orionis outbursts that last decades. Bursts with a well-measured slow start are few, and this one is still in progress.

## Methods

We compared 350,015 stars in 12 random Galactic-plane patches between the 2014 and 2024 NEOWISE catalogues; 20 brightened by at least one magnitude at 3.4 um or were new. For this star we added all NEOWISE exposures and forced photometry on SPHEREx images, fitting its neighbours together with it. In the same field, steady control stars match their catalogue brightness to 0.05-0.1 mag, and nine neighbours in the WISE pictures show no common change.

## Results

W2 stayed near 11.4 until 2017, reached 9.43 in July 2024 and 6.68 in July 2025, then fell to 7.46 by February 2026 and 7.62 by summer 2026. The rise is 5.7, 5.4, 4.8, 4.2 and 3.8 mag at J, H, K, W1 and W2 (2010-2016 to 2026), far flatter with wavelength than clearing dust would give. The 2026 spectrum dips between 2.5 and 3.1 um, where water vapour absorbs. The star has 122 red neighbours within 0.15 degrees, where 43 are expected. Before the climb it already shone at 24 um (16.3 +/- 2.3 mJy), so cool dust surrounded it, and it flickered by 0.10 mag at 2.15 um between 2010 and 2019 (typical similar star: 0.03). From July 2025 to summer 2026 it faded 0.94 +/- 0.02 mag at 4.6 um but only 0.33 +/- 0.19 at J.

## Discussion

The dust, flicker, crowd of red neighbours and slow start favour an accretion outburst. Some FU Orionis stars also climbed slowly for years before a sharp rise (arXiv 2602.07129, 2612.28744). We tested a stellar merger, the main rival. A giant star like the one behind OGLE-2002-BLG-360 would have to lie beyond 20 kpc to look this faint. Known mergers redden as they fade; this star became bluer, though that is not typical of accretion bursts either. The 2.15 um data show no close pair with a period of 0.4-3 days, but would miss changes below 0.15 mag. A merger of small stars is therefore unlikely, not excluded. The distance is unknown because the star is not in Gaia. It saturated SPHEREx between 2.4 and 3.8 um in 2025, so no 3.4 um value is given for that date. One near-infrared spectrum at K near 9 would settle the type through its CO bands and hydrogen lines.
