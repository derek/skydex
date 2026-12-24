---
id: spicy-19837-young-star-jumped-before-2010
name: "WISEA J135838.62-621725.6 (SPICY 19837)"
short_description: "A hidden young-star candidate in Centaurus that jumped 7 times before 2010 and has stayed bright since"
claim: "Candidate long-lived accretion outburst (FU Orionis-like): the young-star candidate SPICY 19837 rose 7 times (2.2 mag) at 4.5 um between Spitzer (2004) and WISE (2010), reached 13 times in 2015, held within 0.5 mag from 2014 to 2024, and was still 8 times above 2004 in 2025-26 (SPHEREx). VISTA pictures show a curved nebula beside it that about doubled in brightness from 2010 to 2015. SPHEREx shows a dip at 3.0 um that is probably water ice (optical depth about 0.37). No resolved spectrum exists, so the FU Orionis class is not established."
claim_type: "new outburst of a catalogued source (candidate)"
status: candidate
kind: young-stellar-object-variable-event
uat:
  - "Protostars"
  - "Young stellar objects"
  - "Eruptive variable stars"
  - "FU Orionis stars"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/spicy-19837-young-star-jumped-before-2010/spitzer-2004.webp"
      label: "Spitzer 3.6 um, 2004"
    - src: "findings/assets/spicy-19837-young-star-jumped-before-2010/wise-2010.webp"
      label: "WISE 3.4 um, 2010"
    - src: "findings/assets/spicy-19837-young-star-jumped-before-2010/wise-2014.webp"
      label: "WISE 3.4 um, 2014"
    - src: "findings/assets/spicy-19837-young-star-jumped-before-2010/wise-2024.webp"
      label: "WISE 3.4 um, 2024"
  fov_arcsec: 80
  survey: auto
  blink_surveys: ["dss2", "2mass", "unwise"]
  scale_label: null
  figure: "findings/assets/spicy-19837-young-star-jumped-before-2010/nebula.webp"
  figure_caption: "VISTA pictures, 24 arcseconds wide, matched in sharpness and brightness. The arrow points at the curved nebula."
coords:
  ra_deg: 209.660921
  dec_deg: -62.290419
  epoch_mjd: null
identifiers:
  - "SPICY 19837"
  - "WISEA J135838.62-621725.6"
  - "SSTGLMC G310.6565-00.4307"
  - "2MASS J13583861-6217253"
  - "VIRAC2 16057413002891"
summary_rows:
  - label: jump at 4.5 um
    value: "6.3 mJy (Spitzer, 2004) to 45 mJy (WISE, 2010)"
    dim: "7.2 times, or 2.2 mag; 13 times in late 2015"
  - label: since then
    value: "W2 between 8.31 and 8.78 from 2014 to 2024"
    dim: "22 half-year medians, scatter 0.14 mag"
  - label: at 2.2 um
    value: "14.41 (2MASS, 2000) to 12.5 (VISTA, 2010) to 11.33 (2018)"
    dim: "dipped to 12.6 in 2013; about 12.6 in 2025-26"
  - label: now
    value: "8 times its 2004 brightness"
    dim: "SPHEREx, 2025-26, at both 3.6 and 4.5 um"
  - label: nebula
    value: "curved, about 4 arcsec long, to the north-west"
    dim: "2.3 (J) and 2.7 (H) times brighter in 2015 than in 2010; good to about 25 percent"
  - label: ice
    value: "optical depth about 0.37 at 3.0 um"
    dim: "one of 16 neighbour stars also shows a dip this deep"
  - label: control
    value: "1,392 neighbours, largest change 0.71 mag"
    dim: "Spitzer 4.5 um against WISE 4.6 um"
  - label: what it needs
    value: "a near-infrared spectrum"
    dim: "K about 12.6; CO and water bands would settle the class"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Brightness (mJy)"
    invert_y: false
    series:
      - label: "4.5 um (Spitzer, WISE, SPHEREx)"
        color: "#C2410C"
        style: points
        points: [[2004.5, 6.28], [2010.3, 45.35], [2014.123, 69.7], [2014.619, 74.5], [2015.122, 76.6], [2015.602, 81.6], [2016.119, 76.5], [2016.584, 75.7], [2017.116, 72.5], [2017.572, 78.2], [2018.121, 71.0], [2018.566, 72.3], [2019.119, 61.6], [2019.563, 62.7], [2020.116, 63.5], [2020.56, 59.9], [2021.12, 59.8], [2021.566, 52.7], [2022.118, 58.0], [2022.562, 53.0], [2023.121, 75.1], [2023.56, 65.1], [2024.12, 64.1], [2024.565, 56.0], [2025.95, 51.3]]
      - label: "2.2 um (2MASS, VISTA, SPHEREx)"
        color: "#6D3FA0"
        style: points
        points: [[2000.14, 1.15], [2010.173, 6.53], [2010.184, 6.96], [2010.209, 7.36], [2010.212, 7.28], [2010.23, 7.54], [2010.236, 7.8], [2011.591, 7.68], [2011.596, 7.79], [2011.599, 7.65], [2011.634, 7.88], [2011.637, 7.95], [2011.643, 7.78], [2012.199, 11.44], [2012.226, 10.81], [2012.243, 9.5], [2012.333, 10.91], [2012.39, 10.63], [2013.111, 11.46], [2013.215, 9.5], [2013.218, 9.46], [2013.22, 8.97], [2013.223, 9.1], [2013.226, 8.84], [2013.228, 9.04], [2013.327, 6.58], [2013.363, 6.16], [2013.398, 5.86], [2013.4, 5.76], [2013.439, 6.0], [2013.442, 5.91], [2013.453, 6.37], [2013.467, 6.25], [2013.472, 6.51], [2013.475, 6.23], [2013.477, 6.33], [2013.48, 6.21], [2014.403, 10.68], [2014.414, 11.3], [2014.416, 10.97], [2014.419, 11.08], [2014.427, 12.36], [2014.454, 13.98], [2014.457, 14.15], [2015.314, 13.49], [2015.347, 13.96], [2015.388, 14.83], [2015.405, 13.83], [2015.44, 12.59], [2016.497, 16.01], [2017.488, 19.17], [2018.234, 18.82], [2018.256, 19.17], [2018.367, 19.6], [2018.394, 18.74], [2019.457, 17.7], [2019.591, 16.25], [2019.602, 16.32], [2025.95, 5.9]]
reproduce:
  command: "python3 findings/code/spicy-19837-young-star-jumped-before-2010/verify.py"
  files:
    - path: findings/code/spicy-19837-young-star-jumped-before-2010/verify.py
      label: "Recomputes the quoted numbers from the tables"
    - path: findings/code/spicy-19837-young-star-jumped-before-2010/pick_neowise_visits.csv
      label: "NEOWISE half-year medians, 2014 to 2024"
    - path: findings/code/spicy-19837-young-star-jumped-before-2010/pick_vista_nights.csv
      label: "VISTA brightness by night, 2010 to 2019 (from VIRAC2)"
    - path: findings/code/spicy-19837-young-star-jumped-before-2010/pick_spherex_readings.csv
      label: "SPHEREx readings, with neighbour stars and empty spots"
    - path: findings/code/spicy-19837-young-star-jumped-before-2010/pick_spectrum.csv
      label: "The SPHEREx spectrum, binned"
    - path: findings/code/spicy-19837-young-star-jumped-before-2010/neighbour_control.csv
      label: "1,392 neighbours, Spitzer against WISE 2010"
    - path: findings/code/spicy-19837-young-star-jumped-before-2010/spitzer_wise_181.csv
      label: "The 181 brightenings kept"
    - path: findings/code/spicy-19837-young-star-jumped-before-2010/spitzer_wise_patches.csv
      label: "The 318 patches searched"
    - path: findings/code/spicy-19837-young-star-jumped-before-2010/runners_up_histories.csv
      label: "Histories of six runners-up"
    - path: findings/code/spicy-19837-young-star-jumped-before-2010/dl16.py
      label: "Reads the Spitzer lists"
    - path: findings/code/spicy-19837-young-star-jumped-before-2010/aw16.py
      label: "Reads AllWISE"
    - path: findings/code/spicy-19837-young-star-jumped-before-2010/cmp16.py
      label: "Compares Spitzer with WISE"
    - path: findings/code/spicy-19837-young-star-jumped-before-2010/weed16.py
      label: "Removes false brightenings"
    - path: findings/code/spicy-19837-young-star-jumped-before-2010/s3hist.py
      label: "Reads NEOWISE histories"
    - path: findings/code/spicy-19837-young-star-jumped-before-2010/erupt.py
      label: "Reads the public NEOWISE copy"
    - path: findings/code/spicy-19837-young-star-jumped-before-2010/hunt3.py
      label: "WISE pictures and helpers"
    - path: findings/code/spicy-19837-young-star-jumped-before-2010/sphx_get.py
      label: "Finds SPHEREx pictures"
    - path: findings/code/spicy-19837-young-star-jumped-before-2010/s3cut.py
      label: "Reads part of one SPHEREx picture"
    - path: findings/code/spicy-19837-young-star-jumped-before-2010/spxs3.py
      label: "Runs the SPHEREx cut-outs"
    - path: findings/code/spicy-19837-young-star-jumped-before-2010/sp15.py
      label: "Fits the pick and its neighbours in SPHEREx pictures"
    - path: findings/code/spicy-19837-young-star-jumped-before-2010/erupt16_cells.py
      label: "The closer look, cell by cell"
  repo: null
  data_inputs: "Spitzer GLIMPSE lists (IRSA), AllWISE and NEOWISE-R single exposures (IRSA, AWS), 2MASS, VVV pictures and VIRAC2 light curves (ESO archive), SPHEREx level 2 pictures (IRSA, AWS)"
credit:
  observed_by: "Spitzer (GLIMPSE), WISE and NEOWISE (NASA), 2MASS, VISTA (VVV), SPHEREx (NASA)"
  measured_by: "Derek Gathright with Claude (SPHEREx photometry, nebula and the comparison); all other brightnesses are from the surveys' lists"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter eruptingstar hunt"
data:
  survey: "GLIMPSE, AllWISE, NEOWISE-R, VVV, SPHEREx"
  release: "GLIMPSE v2.0; NEOWISE 2014 to 2024; VIRAC2; SPHEREx pictures of July 2025 to November 2026"
  usage_rules: "Public archival data. VVV: based on data products created from observations collected at the European Organisation for Astronomical Research in the Southern Hemisphere under ESO programme 179.B-2002."
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: every finding, by name and position"
    - "AAVSO VSX and the TESS lists of planet candidates: not listed"
    - "All 245 VizieR tables that cover the position (Harvard copy)"
    - "Papers on Spitzer-to-WISE and VISTA eruptive young stars, searched for its names: arXiv 1301.3152, 1602.06267, 2007.12056, 2311.18187, 2401.14464, 2401.14471, 2504.21237, 2509.15334"
    - "Couldn't check: SIMBAD, and the full source table of arXiv 2504.21237"
  result: "Listed as a Class II young-star candidate (SPICY, Kuhn et al. 2021), an irregular infrared variable (Neha et al. 2025) and, by an automatic classifier, a long-period variable (VIVACE, Molnar et al. 2022). No report of the jump between 2004 and 2010 or of the nebula was found."
reported_to: "Star Hunter report 211; no astronomical authority yet"
---

## Plain-language summary
A star hidden behind dust in Centaurus became 7 times brighter in infrared light at some time between 2004 and 2010, and it has stayed bright ever since. It is probably a young star that is swallowing gas from the disc around it much faster than usual. Bursts that last this long are rare. A curved cloud beside the star, probably lit by it, grew brighter too. Nobody seems to have reported the jump, but only a spectrum can show what it is.

## Introduction
Young stars grow partly in bursts. In the rarest kind, named after FU Orionis, a star jumps in brightness and stays bright for decades. Searches that start with the WISE telescope miss a star that jumped before 2010, because to them it always looks bright and steady. Spitzer mapped most of the inner Milky Way a few years earlier, so it can show those jumps.

## Methods
We compared the Spitzer lists of 2004 to 2009 with WISE of 2010 for 4,830,080 stars in 318 sky patches. We kept 181 red stars that Spitzer itself saw at the same place and that rose by at least 0.9 mag at 4.5 um. We followed 164 of them through NEOWISE. For the best one we added 2MASS, VISTA light curves and pictures, and fitted the star with its neighbours in 336 SPHEREx pictures.

As a test, the same search picked up three eruptions that others had already published: SPICY 99341 (a confirmed FU Orionis star), VVVv452 and VVVv631. It missed three others from the paper on SPICY 99341.

## Results
| When | 4.5 um (mJy) | Ks (mag) |
| --- | --- | --- |
| 2000 | | 14.41 |
| 2004 | 6.3 | |
| 2010 | 45 | 12.5 |
| 2015 | 82 | 11.6 |
| 2018 | 71 | 11.35 |
| 2024 | 56 to 64 | |
| 2025-26 | 51 | about 12.6 |

**It is one source.** The Spitzer, 2MASS, VISTA and WISE positions agree within 0.5 arcseconds.

**The nebula.** VISTA shows a curved glow that starts at the star and reaches about 4 arcseconds to the north-west. After matching the pictures, it was 2.3 (J) and 2.7 (H) times brighter in 2015 than in 2010, while the star itself rose 1.9 times.

**The surroundings.** Two cold, dense clumps found by ATLASGAL lie about 40 arcseconds to the west and east. If the star belongs to the western one, whose published distance is 6.8 kpc, it shines with about 50 Suns between 1.6 and 12 um. The distance of the star itself is not known.

## Discussion
- **A long-lived burst of a young star fits best**: a listed young-star candidate next to dense clumps, a jump of 2.2 mag, a plateau of at least 14 years, a nebula that brightened with it, and probable ice.
- **Clearing dust** fits badly. A rise of 2.2 mag at 4.5 um would need about 4.4 mag at 2.2 um, and about 1.9 was seen. The two old measurements are four years apart, so this test is not perfect. Dust may explain the smaller changes, such as the dip of 2013 and the fainter 2.2 um light of 2025-26.
- **A pulsating giant** fits badly. The 4.6 um light stayed within half a magnitude for ten years and showed no repeating swing, and giants do not usually have such a nebula.
- **A nova or a merger of two stars** would have faded over 14 years. The source was also there, red and dusty, before the jump.

## Left out
The WISE 12 and 22 um values are blended with bright gas, so we make no claim from them. A dip at 4.27 um, where carbon dioxide ice absorbs, rests on one reading. We don't use it.
