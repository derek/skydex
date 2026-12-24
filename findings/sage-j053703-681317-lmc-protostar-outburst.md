---
id: sage-j053703-681317-lmc-protostar-outburst
name: "SSTISAGEMA J053703.58-681317.4"
short_description: "A dust-wrapped young star in the Large Magellanic Cloud that rose 17 times by 2017 and is still fading"
claim: "Candidate accretion outburst of an embedded young stellar object in the LMC: SSTISAGEMA J053703.58-681317.4 rose 17 times (3.1 mag) at 4.6 um and 2.75 mag at Ks between 2003-05 and early 2017, peaked in Gaia G in September 2017, and was still 3.2 times above its 2005 level at 4.6 um in 2026. SPHEREx shows water ice (3.0 um, optical depth about 0.35) and CO2 ice (4.27 um, about 0.3) at LMC rest wavelengths. No resolved spectrum of the outburst exists; a stellar merger is not fully excluded."
claim_type: "new outburst of a catalogued source (candidate)"
status: candidate
kind: young-stellar-object-variable-event
uat:
  - "Protostars"
  - "Young stellar objects"
  - "Eruptive variable stars"
  - "Large Magellanic Cloud"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/sage-j053703-681317-lmc-protostar-outburst/wise-2010.webp"
      label: "WISE 4.6 um, 2010"
    - src: "findings/assets/sage-j053703-681317-lmc-protostar-outburst/wise-2014.webp"
      label: "WISE 4.6 um, 2014"
    - src: "findings/assets/sage-j053703-681317-lmc-protostar-outburst/wise-2017.webp"
      label: "WISE 4.6 um, 2017"
    - src: "findings/assets/sage-j053703-681317-lmc-protostar-outburst/wise-2024.webp"
      label: "WISE 4.6 um, 2024"
  fov_arcsec: 80
  survey: auto
  blink_surveys: ["dss2", "2mass", "unwise"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 84.264954
  dec_deg: -68.221521
  epoch_mjd: null
identifiers:
  - "SSTISAGEMA J053703.58-681317.4"
  - "Gaia DR3 4657837611015522944"
  - "VMC J053703.59-681317.62"
  - "HERITAGE J84.264929-68.222073"
summary_rows:
  - label: rise at 4.6 um
    value: "0.58 mJy (Spitzer, 2005) to 9.9 mJy (May 2017)"
    dim: "slow from 2014, then a jump from 2016.4 to 2017.4"
  - label: rise at 2.2 um
    value: "Ks 16.60 (2003) and 17.1 (early 2014) to 13.85 (January 2017)"
    dim: "a neighbour 2.3 arcsec away stayed at 16.4"
  - label: visible light
    value: "Gaia G 20.7 (late 2016) to 19.3 (September 2017) to 21.0 (January 2019)"
    dim: "Gaia DR4 epoch photometry"
  - label: now
    value: "still 3.2 times its 2005 brightness at 4.6 um in 2026"
    dim: "SPHEREx, 4.4 to 4.75 um"
  - label: ices
    value: "optical depth 0.35 (0.30 to 0.49) at 3.0 um and 0.31 (0.26 to 0.40) at 4.27 um"
    dim: "95% ranges; three neighbour stars show no dip"
  - label: power
    value: "about 500 Suns at 4.6 um alone at the peak"
    dim: "nu L_nu at 49.6 kpc; about 590 Suns from 3.6 to 250 um before the outburst"
  - label: control
    value: "197 neighbours within 0.2 mag in 2014, 2017 and 2024"
    dim: "the pick is the 198th row of neighbour_control.csv"
  - label: what it needs
    value: "a near-infrared spectrum"
    dim: "at Ks near 15.5 and fading"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Brightness (mJy)"
    invert_y: false
    series:
      - label: "4.6 um (Spitzer, WISE, SPHEREx)"
        color: "#C2410C"
        style: points
        points: [[2005.8, 0.583], [2010.4, 0.317], [2014.361, 0.793], [2014.864, 1.027], [2015.349, 1.152], [2015.853, 1.184], [2015.883, 1.266], [2016.356, 1.843], [2016.376, 1.97], [2016.836, 5.272], [2016.876, 5.673], [2017.347, 9.638], [2017.37, 9.913], [2017.834, 7.099], [2017.871, 6.727], [2018.338, 4.085], [2018.363, 3.908], [2018.879, 3.476], [2019.355, 3.394], [2019.864, 3.408], [2020.358, 3.139], [2020.849, 2.891], [2021.358, 2.689], [2021.87, 2.343], [2021.881, 2.34], [2022.353, 2.159], [2022.374, 2.172], [2022.851, 2.123], [2022.869, 2.159], [2023.344, 2.159], [2023.367, 2.16], [2024.361, 2.123], [2025.367, 2.122], [2026.355, 1.881]]
      - label: "2.2 um (IRSF, VISTA)"
        color: "#6D3FA0"
        style: points
        points: [[2003.0, 0.153], [2014.165, 0.098], [2014.208, 0.096], [2014.214, 0.104], [2014.222, 0.09], [2014.276, 0.111], [2014.68, 0.219], [2014.849, 0.237], [2014.885, 0.248], [2014.921, 0.283], [2014.929, 0.277], [2014.986, 0.237], [2016.048, 0.362], [2016.103, 0.369], [2016.16, 0.377], [2016.215, 0.427], [2017.031, 1.93], [2017.083, 1.928], [2023.041, 0.436]]
      - label: "0.62 um (Gaia G)"
        color: "#0B6FA4"
        style: points
        points: [[2016.825, 0.017], [2016.992, 0.025], [2017.085, 0.034], [2017.329, 0.043], [2017.33, 0.047], [2017.509, 0.053], [2017.605, 0.058], [2017.687, 0.072], [2017.687, 0.06], [2017.782, 0.046], [2017.859, 0.043], [2017.952, 0.044], [2018.024, 0.034], [2018.025, 0.034], [2018.119, 0.028], [2018.287, 0.026], [2018.365, 0.024], [2018.544, 0.021], [2018.545, 0.02], [2018.641, 0.02], [2018.722, 0.02], [2018.723, 0.023], [2018.817, 0.02], [2018.986, 0.015], [2018.986, 0.015], [2019.058, 0.013]]
reproduce:
  command: "python3 findings/code/sage-j053703-681317-lmc-protostar-outburst/verify.py"
  files:
    - path: findings/code/sage-j053703-681317-lmc-protostar-outburst/verify.py
      label: "Recomputes the quoted numbers from the tables"
    - path: findings/code/sage-j053703-681317-lmc-protostar-outburst/pick_history.csv
      label: "Brightness history in three colours, 2003 to 2026"
    - path: findings/code/sage-j053703-681317-lmc-protostar-outburst/pick_spherex_readings.csv
      label: "All 1,201 SPHEREx readings, with neighbour stars and empty spots"
    - path: findings/code/sage-j053703-681317-lmc-protostar-outburst/pick_spectrum.csv
      label: "The SPHEREx spectrum, binned"
    - path: findings/code/sage-j053703-681317-lmc-protostar-outburst/neighbour_control.csv
      label: "198 neighbours in 2014, 2017 and 2024"
    - path: findings/code/sage-j053703-681317-lmc-protostar-outburst/magellanic_patches.csv
      label: "The 37 patches searched"
    - path: findings/code/sage-j053703-681317-lmc-protostar-outburst/magellanic_85_followed.csv
      label: "The 85 brightenings followed"
    - path: findings/code/sage-j053703-681317-lmc-protostar-outburst/mc.py
      label: "The search of the Magellanic Clouds"
    - path: findings/code/sage-j053703-681317-lmc-protostar-outburst/conelib.py
      label: "Reads WISE lists at one place"
    - path: findings/code/sage-j053703-681317-lmc-protostar-outburst/sphx_get.py
      label: "Finds and reads the SPHEREx pictures"
    - path: findings/code/sage-j053703-681317-lmc-protostar-outburst/s3cut.py
      label: "Reads a part of one SPHEREx picture"
    - path: findings/code/sage-j053703-681317-lmc-protostar-outburst/hunt3.py
      label: "WISE pictures and helpers"
    - path: findings/code/sage-j053703-681317-lmc-protostar-outburst/sp15.py
      label: "Fits the pick and its neighbours in SPHEREx pictures"
    - path: findings/code/sage-j053703-681317-lmc-protostar-outburst/erupt15_cells.py
      label: "The closer look, cell by cell"
  repo: null
  data_inputs: "NEOWISE-R single exposures and AllWISE (IRSA, AWS), Spitzer SAGE, SPHEREx level 2 pictures (IRSA, AWS), VMC DR7 (ESO), IRSF Magellanic Clouds catalogue and Herschel HERITAGE (VizieR), Gaia DR4 epoch photometry (ESA)"
credit:
  observed_by: "NEOWISE and WISE (NASA), Spitzer SAGE, VISTA (VMC), IRSF, Gaia (ESA), Herschel (HERITAGE), SPHEREx (NASA)"
  measured_by: "Derek Gathright with Claude (SPHEREx photometry and the comparison); all other brightnesses are from the surveys' lists"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter eruptingstar hunt"
data:
  survey: "NEOWISE-R, VMC, Gaia, SPHEREx"
  release: "NEOWISE 2014 to 2024; VMC DR7; Gaia DR4; SPHEREx pictures of April 2025 to November 2026"
  usage_rules: "Public archival data. VMC: based on data products created from observations collected at the European Organisation for Astronomical Research in the Southern Hemisphere under ESO programme 179.B-2003. This work uses data from the ESA mission Gaia, processed by the Gaia DPAC."
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: every finding, by name and position"
    - "VSX, Gaia DR3 variables, supernova lists (Rochester, TNS copy at Fink), Gaia supernova classes"
    - "Every VizieR table that covers the position (Harvard copy)"
    - "Papers and web search for young-star outbursts in the Magellanic Clouds, among them Zivkov et al. 2020 (arXiv 2002.12291), which covers another part of the LMC"
    - "Couldn't check: SIMBAD, and the source table of arXiv 2604.05332 (NEOWISE variables near the ecliptic poles), which may list this source as an ordinary variable"
  result: "The source is listed as a young stellar object (Seale et al. 2014; Kokusho et al. 2023) and was once a post-AGB candidate (van Aarle et al. 2011; Kamath et al. 2015). No report of the outburst was found."
reported_to: "Star Hunter report 206; no astronomical authority yet"
---

## Plain-language summary
A very young star, still wrapped in its birth cloud, seems to have flared up in a neighbour galaxy, the Large Magellanic Cloud. By 2017 it shone 17 times brighter in infrared light than in 2005, probably because gas fell onto it much faster than usual. It has faded slowly since and is still about 3 times brighter than before. Such large outbursts are hardly known outside the Milky Way, and we found no report of this one.

## Introduction
Baby stars grow in bursts, when gas from the disc around them falls in quickly. Almost all bursts we know are in the Milky Way. The Magellanic Clouds hold fewer heavy elements, and their distance is known, so a burst there tells its true power. The WISE telescope passed over them often, which makes faint sources easy to follow.

## Methods
We compared the NEOWISE lists of 2024 with those of 2014 and with AllWISE from 2010, in 37 sky patches that cover both Clouds: 1.13 million stars. We followed 85 of the brightenings through ten years of readings. For the best one we added Spitzer, IRSF, VISTA, Gaia and Herschel lists. We also fitted the source and its neighbours together in 1,201 SPHEREx pictures. Two close neighbours, 2.3 and 3.6 arcseconds away, are steady; their light was subtracted from the WISE and SPHEREx values.

## Results
| When | 4.6 um (mJy) | Ks (mag) |
| --- | --- | --- |
| 2003 to 2005 | 0.58 | 16.60 |
| early 2014 | 0.79 | 17.1 |
| early 2016 | 1.8 | 15.6 |
| January to May 2017 | 9.9 | 13.85 |
| January 2023 | 2.2 | 15.46 |
| 2026 | 1.9 | |

**It is one source.** At the peak the WISE position lies within 0.01 arcseconds of the Spitzer source. VISTA separates it from the neighbour at 2.3 arcseconds, which did not change.

**Ices.** The 2025-26 spectrum dips at 3.0 um (water ice) and at 4.27 um (carbon dioxide ice). Three neighbour stars in the same pictures show no dips. A step near 3.25 um may be the glow of carbon-rich molecules (PAHs), from the source or the gas around it.

**Before the outburst** it already shone from 24 to 250 um, with about 590 Suns from 3.6 to 250 um. The far-infrared pictures are blurred, so some of that may belong to neighbours.

## Discussion
- **A young star's burst fits best**: a source listed as a young stellar object, cold dust before, two ices, a climb of three years and a fade that has lasted over nine.
- **Clearing dust** does not fit. It would make the 2.2 um light rise about twice as much, in magnitudes, as the 4.6 um light. The rises were 2.75 (from 2003) or 3.3 (from 2014) and 3.1.
- **A distant galaxy** does not fit, because the ices sit at their rest wavelengths.
- **A nova** does not fit: the source was there before, and it changed over years.
- **A merger of two stars** can stay bright in dust for years. The ices and the cold dust from before speak against it, but it is not excluded.

This is not the first variable young star known in the Clouds. Zivkov et al. (2020) found 12 eruptive ones in another part of the LMC, with Ks swings up to about 2 magnitudes. This one reaches 3.3.

## Left out
The WISE 2010 value (0.32 mJy) lies below the Spitzer value. At that time the source was blended with its neighbour in WISE, so we do not claim a dip. A few broken Gaia BP and RP readings are not used.
