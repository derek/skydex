---
id: spicy-98667-protostar-candidate-faded-2021-2023
name: "SPICY 98667"
short_description: "A likely protostar in Aquila that shone in the infrared for at least 17 years, then lost most of its light within two"
claim: "The protostar candidate SPICY 98667 (WISEA J190836.03+084601.0) stayed bright in the infrared from 2004 to early 2021 and then faded steeply. In WISE pictures its 4.6 um magnitude went from 9.78 (median of 2014 to 2020) to 11.94 in 2023 to 2024, which leaves 13.7% of the light. At 3.4 um it went from 11.75 to 15.0 by September 2022 and then showed no clear light. SPHEREx finds it still faint, at about 12.0 near 4.6 um, from September 2025 to October 2026, behind a deep band of frozen carbon dioxide. The colour of the fade fits new dust of about 45 to 80 visual magnitudes. The end of an accretion burst is also possible. No spectrum is known to us."
claim_type: "new behaviour of a known protostar candidate (candidate)"
status: candidate
kind: variable-star-candidate
uat:
  - "Young stellar objects"
  - "Protostars"
  - "Infrared sources"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/spicy-98667-protostar-candidate-faded-2021-2023/wise-w2-2010.webp"
      label: "WISE 4.6 um, 2010"
    - src: "findings/assets/spicy-98667-protostar-candidate-faded-2021-2023/wise-w2-2020.webp"
      label: "NEOWISE 4.6 um, 2020"
    - src: "findings/assets/spicy-98667-protostar-candidate-faded-2021-2023/wise-w2-2024.webp"
      label: "NEOWISE 4.6 um, 2024"
  fov_arcsec: 121
  survey: auto
  blink_surveys: ["dss2"]
  scale_label: null
  figure: "findings/assets/spicy-98667-protostar-candidate-faded-2021-2023/summary.webp"
  figure_caption: "Brightness from 2004 to 2026; the source against 460 neighbours; the light by colour, with the band of frozen carbon dioxide; and the fade at 3.4 against 4.6 um, compared with two dust laws."
coords:
  ra_deg: 287.1502
  dec_deg: 8.7670
  epoch_mjd: null
identifiers:
  - "SPICY 98667"
  - "WISEA J190836.03+084601.0"
  - "SSTGLMC G042.6829+00.2114"
  - "2MASS J19083603+0846013"
summary_rows:
  - label: before
    value: "4.6 um magnitude 10.35 (Spitzer, 2004), 9.93 (WISE, 2010), 9.78 (median 2014 to 2020)"
    dim: "bright for at least 17 years"
  - label: drop
    value: "4.6 um 10.12 (2021.3), 10.33 (2021.7), 10.98 (2022.3), 11.45 (2022.7), 11.94 (2023 to 2024)"
    dim: "13.7% of the light left"
  - label: at 3.4 um
    value: "11.75 (median 2014 to 2020) to 15.0 (2022.7), then no clear light"
    dim: "fainter than about 15.9 in 2023 to 2024"
  - label: now
    value: "12.0, 12.0 and 12.1 near 4.6 um"
    dim: "432 SPHEREx images, September 2025 to October 2026"
  - label: ice
    value: "frozen carbon dioxide at 4.27 um: about 0.03 mJy left against 2.2 mJy beside it"
    dim: "optical depth at least about 1; five images"
  - label: dust test
    value: "fade at 3.4 um divided by fade at 4.6 um: 1.17 +- 0.17, 1.43 +- 0.10, 1.34 +- 0.34"
    dim: "dust laws give about 1.3 to 1.5"
  - label: dust needed
    value: "about 45 to 80 magnitudes in visible light, within about two years"
  - label: control
    value: "460 stars within 8 arcmin changed by at most 0.20 mag at 4.6 um from 2014 to 2024"
  - label: what it needs
    value: "an infrared spectrum, and brightness from 5 to 30 um"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Magnitude"
    invert_y: true
    series:
      - label: "Spitzer 4.5 um"
        color: "#009E73"
        style: points
        points: [[2004.5, 10.35]]
      - label: "WISE 3.4 um"
        color: "#0072B2"
        style: points
        points: [[2010.274, 11.78], [2014.776, 11.98], [2015.267, 12.02], [2015.759, 11.83], [2016.273, 11.88], [2016.741, 11.77], [2017.269, 11.68], [2017.729, 11.49], [2018.273, 11.66], [2018.724, 11.60], [2019.272, 11.62], [2019.721, 11.84], [2020.269, 11.74], [2020.722, 12.07], [2021.274, 12.04], [2021.722, 12.52], [2022.271, 13.97], [2022.720, 15.01]]
      - label: "WISE 4.6 um"
        color: "#D55E00"
        style: points
        points: [[2010.274, 9.93], [2014.776, 10.07], [2015.267, 10.08], [2015.759, 9.78], [2016.273, 9.82], [2016.741, 9.79], [2017.269, 9.66], [2017.729, 9.64], [2018.273, 9.89], [2018.724, 9.55], [2019.272, 9.61], [2019.721, 9.87], [2020.269, 9.73], [2020.722, 10.13], [2021.274, 10.12], [2021.722, 10.33], [2022.271, 10.98], [2022.720, 11.45], [2023.268, 11.97], [2023.720, 11.96], [2024.273, 11.90]]
      - label: "SPHEREx, 4.1 to 5.0 um"
        color: "#E69F00"
        style: points
        points: [[2025.71, 12.04], [2026.27, 11.96], [2026.71, 12.14]]
reproduce:
  command: "python3 findings/code/spicy-98667-protostar-candidate-faded-2021-2023/recheck.py"
  files:
    - path: findings/code/spicy-98667-protostar-candidate-faded-2021-2023/recheck.py
      label: "Recomputes the numbers from the tables beside it"
    - path: findings/code/spicy-98667-protostar-candidate-faded-2021-2023/star_wise_pictures.csv
      label: "Brightness in WISE pictures, 21 visits, 2010 to 2024"
    - path: findings/code/spicy-98667-protostar-candidate-faded-2021-2023/star_wise_catalogue_history.csv
      label: "The star in the WISE and NEOWISE catalogues"
    - path: findings/code/spicy-98667-protostar-candidate-faded-2021-2023/star_spherex_by_image.csv
      label: "The star in 432 SPHEREx images"
    - path: findings/code/spicy-98667-protostar-candidate-faded-2021-2023/spherex_empty_spots.csv
      label: "Empty spots measured the same way"
    - path: findings/code/spicy-98667-protostar-candidate-faded-2021-2023/spherex_neighbours.csv
      label: "Neighbours held fixed in the SPHEREx fits"
    - path: findings/code/spicy-98667-protostar-candidate-faded-2021-2023/neighbour_stars.csv
      label: "460 neighbour stars, change at 3.4 and 4.6 um by year"
    - path: findings/code/spicy-98667-protostar-candidate-faded-2021-2023/other_brightness.csv
      label: "2MASS, UKIDSS, Spitzer and WISE magnitudes"
    - path: findings/code/spicy-98667-protostar-candidate-faded-2021-2023/infrared_faders.csv
      label: "363 stars much fainter in 2024 than Spitzer saw them, from the same search"
    - path: findings/code/spicy-98667-protostar-candidate-faded-2021-2023/spitzer_patches_searched.csv
      label: "The 433 sky patches searched"
    - path: findings/code/spicy-98667-protostar-candidate-faded-2021-2023/wise_difference.py
      label: "Measures the star in WISE pictures"
    - path: findings/code/spicy-98667-protostar-candidate-faded-2021-2023/nw23.py
      label: "Downloads the WISE pictures"
    - path: findings/code/spicy-98667-protostar-candidate-faded-2021-2023/spf23b.py
      label: "Fits the star in SPHEREx images"
    - path: findings/code/spicy-98667-protostar-candidate-faded-2021-2023/sphx_get.py
      label: "Downloads the SPHEREx cut-outs"
    - path: findings/code/spicy-98667-protostar-candidate-faded-2021-2023/s3cut.py
      label: "Reads parts of SPHEREx images"
    - path: findings/code/spicy-98667-protostar-candidate-faded-2021-2023/sp23.py
      label: "The Spitzer against NEOWISE search"
    - path: findings/code/spicy-98667-protostar-candidate-faded-2021-2023/dl23.py
      label: "Downloads the Spitzer lists"
    - path: findings/code/spicy-98667-protostar-candidate-faded-2021-2023/gone.py
      label: "NEOWISE yearly comparison used by the search"
    - path: findings/code/spicy-98667-protostar-candidate-faded-2021-2023/erupt.py
      label: "File reader used by the search"
    - path: findings/code/spicy-98667-protostar-candidate-faded-2021-2023/hunt3.py
      label: "Catalogue readers"
  repo: null
  data_inputs: "Spitzer GLIMPSE lists, WISE and NEOWISE pictures and yearly tables, SPHEREx images (IRSA and its public copies on Amazon); 2MASS and UKIDSS catalogues (VizieR)"
credit:
  observed_by: "Spitzer, WISE/NEOWISE, SPHEREx, 2MASS, UKIDSS"
  measured_by: "Survey catalogues; WISE picture and SPHEREx fits by the finders"
  found_by: "Protostar candidate: Robitaille et al. 2008, Saral et al. 2015 and the SPICY catalogue. Its fade: Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter vanishedstar hunt"
data:
  survey: "Spitzer, WISE, NEOWISE, SPHEREx, 2MASS, UKIDSS"
  release: "Spitzer GLIMPSE; WISE and NEOWISE 2010 to 2024; SPHEREx quick release, September 2025 to October 2026"
  usage_rules: "Public archival data; cite Spitzer GLIMPSE, WISE, NEOWISE, SPHEREx, 2MASS and UKIDSS"
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: every finding, by name and position"
    - "VizieR: 189 catalogue tables, and VSX"
    - "NED (lists the source itself, by its WISE name)"
    - "Text of arXiv 2601.21013, 2504.21237, 2503.13971, 2604.15089; OpenAlex, Zenodo and web searches by name"
    - "Couldn't check: SIMBAD (down), the UKIDSS archive (WSA), the full online table of arXiv 2504.21237, arXiv 2501.03929"
  result: "The source is known as a protostar candidate. No report of its fade was found."
reported_to: "Star Hunter report 208; no astronomical authority yet"
---

## Plain-language summary
This is probably a newborn star, still wrapped in the cold cloud it is forming from. Infrared telescopes saw it shine from 2004 to early 2021. Then, within about two years, it lost some 86% of its light at 4.6 um and all clear light at 3.4 um. It was still faint in October 2026. Either a very thick curtain of dust moved in front of it, or the star stopped swallowing the gas that made it bright. We can't yet tell which.

## Introduction
Protostars grow by swallowing gas, often in bursts. When one fades, the burst may be over, or dust may have moved in the way. This source lies in Aquila, in the field of the star-forming region W49, on a cold clump of about 88 Suns in the Hi-GAL survey. The clump's distance is given as either 7.7 or 4.8 kpc.

## Methods
We compared Spitzer stars of 2004 to 2009 with NEOWISE in 2024, in 433 patches of the Milky Way. 5.8 million uncrowded stars were measured in both, and 363 had faded strongly at both 3.4 and 4.6 um. This one stood out as a protostar candidate with a sudden late drop.

We then measured WISE pictures ourselves: up to five per half-year visit were stacked, the mean of 2023 to 2024 was subtracted, and the rest was fitted with the source's own shape. Errors come from the same fit at 24 places 30 arcsec away. In SPHEREx we fitted the source with 508 catalogued neighbours held fixed, and did the same at empty spots.

## Results
- **Long bright spell.** The 4.6 um magnitude stayed between 9.55 and 10.13 from 2010 to early 2021. Spitzer had 10.35 at 4.5 um in 2004.
- **Drop.** It fell to 11.45 by September 2022 and 11.94 in 2023 to 2024.
- **Still faint.** SPHEREx gives 12.04, 11.96 and 12.14 over 4.1 to 5.0 um at three times from 2025 to 2026.
- **Ice.** Almost no light is left at 4.27 um, where frozen carbon dioxide absorbs.
- **Controls.** 460 neighbours changed by at most 0.20 mag at 4.6 um from 2014 to 2024, and empty SPHEREx spots measured close to zero.

## Discussion
**New dust in front: fits the colours.** The light above the final level faded 1.17 to 1.43 times as much at 3.4 um as at 4.6 um. Dust laws give 1.30 (Indebetouw+ 2005) to 1.50 (Wang and Chen 2019). Measured against the last year before the drop instead, the ratio is 1.45 to 1.85.

**End of an accretion burst: also possible.** The dust would have to be very thick, at least about 45 to 80 visual magnitudes, and arrive within about two years. That is a lot, and speaks for a star that stopped feeding. A cooling source can redden as well.

**Less likely.** A measuring fault does not fit the level neighbours and the second telescope. A nova does not stay bright for 17 years, and a pulsating giant should have come back.

**Weak points.** There is no spectrum, so an old, dusty star is not fully excluded. The field is crowded and SPHEREx pixels are 6 arcsec wide. The light left over may belong to a separate, steady source, which would make the real fade deeper. The ice was only seen after the fade, so we can't say if it is new. The dust ratios depend on which years are taken as the bright level.

## Open questions
- Did the light from 5 to 30 um fall too? If it did, the star itself faded.
- Does a spectrum show falling gas, or an old star?
- Will it come back?
