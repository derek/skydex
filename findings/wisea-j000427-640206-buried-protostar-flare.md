---
id: wisea-j000427-640206-buried-protostar-flare
name: "WISEA J000427.05+640206.5"
short_description: "A buried baby star in Cassiopeia that became 60 times brighter within six months, then faded for seven years"
claim: "Candidate accretion burst of a deeply embedded protostar: WISEA J000427.05+640206.5 was steady near 0.8 mJy at 4.6 um from 2010 to August 2016, reached 48 mJy in January 2017, and faded back to its old level by 2023. It lies on a cold Hi-GAL clump and shows deep CO2 ice at 4.27 um in SPHEREx data of 2025 and 2026. Only WISE saw the flare. No spectrum was taken during it, so the cause is not proven, and the distance (about 1.5 to 2.8 kpc) is uncertain."
claim_type: "new behaviour of a catalogued infrared source (candidate)"
status: candidate
kind: young-stellar-object-variable-event
uat:
  - "Protostars"
  - "Young stellar objects"
  - "Eruptive variable stars"
  - "Stellar accretion"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-25"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/wisea-j000427-640206-buried-protostar-flare/wise-2016.webp"
      label: "WISE 4.6 um, August 2016 (quiet)"
    - src: "findings/assets/wisea-j000427-640206-buried-protostar-flare/wise-2017.webp"
      label: "WISE 4.6 um, January 2017 (flare)"
    - src: "findings/assets/wisea-j000427-640206-buried-protostar-flare/wise-2020.webp"
      label: "WISE 4.6 um, January 2020 (fading)"
    - src: "findings/assets/wisea-j000427-640206-buried-protostar-flare/wise-2024.webp"
      label: "WISE 4.6 um, January 2024 (quiet)"
  fov_arcsec: 90
  survey: auto
  blink_surveys: ["unwise", "2mass", "dss2"]
  scale_label: null
  figure: "findings/assets/wisea-j000427-640206-buried-protostar-flare/spectrum.webp"
  figure_caption: "SPHEREx spectrum in 2025 and 2026, after the flare. Frozen carbon dioxide takes out nearly all the light near 4.27 um."
coords:
  ra_deg: 1.11273
  dec_deg: 64.03517
  epoch_mjd: null
identifiers:
  - "WISEA J000427.05+640206.5"
  - "HIGALBM117.8158+1.6312"
  - "HPPSC070A_J000426.8+640206"
summary_rows:
  - label: rise
    value: "0.8 to 48 mJy at 4.6 um"
    dim: "60 times, between August 2016 and January 2017"
  - label: fade
    value: "17 mJy in July 2017, 5 in January 2019, 2 in 2020, 0.6 in January 2024"
    dim: "with small bumps in January 2018 and January 2022"
  - label: before
    value: "steady in 2010 and from 2014 to August 2016"
    dim: "0.74 to 0.92 mJy; Spitzer gives 0.75 mJy at 4.5 um"
  - label: ice
    value: "no light left at 4.27 um (-3% of the light beside it)"
    dim: "eight neighbour stars show no dip there"
  - label: cold dust
    value: "295 mJy at 70 um, 692 at 160 um"
    dim: "Herschel, before the flare"
  - label: quiet power
    value: "about 3 to 9 times the Sun"
    dim: "3.6 to 350 um, at 1.5 to 2.8 kpc"
  - label: control
    value: "56 neighbour stars changed by 0.05 mag or less in January 2017"
    dim: "same WISE exposures"
  - label: what it needs
    value: "a deep near-infrared picture and spectrum, and a watch for the next flare"
    dim: "quiet again in 2025 and 2026"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Brightness at 4.6 um (mJy)"
    invert_y: false
    series:
      - label: "WISE and NEOWISE"
        color: "#C2410C"
        style: points
        points: [[2010.07, 0.74], [2010.58, 0.79], [2014.07, 0.78], [2014.59, 0.79], [2015.06, 0.84], [2015.58, 0.87], [2016.06, 0.83], [2016.59, 0.92], [2017.04, 48.28], [2017.58, 17.45], [2018.03, 22.81], [2018.58, 11.13], [2019.02, 5.23], [2019.59, 4.6], [2020.02, 2.44], [2020.58, 1.94], [2021.02, 1.97], [2021.59, 1.11], [2022.02, 1.72], [2022.59, 1.16], [2023.02, 0.89], [2023.58, 0.67], [2024.02, 0.56]]
      - label: "SPHEREx, scaled to 4.6 um"
        color: "#0B6E99"
        style: points
        points: [[2025.83, 0.63], [2026.0, 0.55], [2026.58, 0.7]]
reproduce:
  command: "python3 findings/code/wisea-j000427-640206-buried-protostar-flare/verify.py"
  files:
    - path: findings/code/wisea-j000427-640206-buried-protostar-flare/verify.py
      label: "Recomputes the quoted numbers from the tables"
    - path: findings/code/wisea-j000427-640206-buried-protostar-flare/pick_history.csv
      label: "Brightness history, WISE and SPHEREx"
    - path: findings/code/wisea-j000427-640206-buried-protostar-flare/pick_spectrum.csv
      label: "The SPHEREx spectrum"
    - path: findings/code/wisea-j000427-640206-buried-protostar-flare/pick_spherex_readings.csv
      label: "SPHEREx readings, with neighbour stars and empty spots"
    - path: findings/code/wisea-j000427-640206-buried-protostar-flare/pick_quiet_spectrum.csv
      label: "Brightness before the flare, 3.6 to 350 um"
    - path: findings/code/wisea-j000427-640206-buried-protostar-flare/neighbour_control.csv
      label: "56 neighbour stars in the same WISE exposures"
    - path: findings/code/wisea-j000427-640206-buried-protostar-flare/patches.csv
      label: "The 750 patches searched"
    - path: findings/code/wisea-j000427-640206-buried-protostar-flare/checked.csv
      label: "Every spot followed or flagged, with the result"
    - path: findings/code/wisea-j000427-640206-buried-protostar-flare/w2s.py
      label: "The 4.6 um search"
    - path: findings/code/wisea-j000427-640206-buried-protostar-flare/sel18.py
      label: "Picks the spots that brightened"
    - path: findings/code/wisea-j000427-640206-buried-protostar-flare/vet18.py
      label: "Removes blends and known ones"
    - path: findings/code/wisea-j000427-640206-buried-protostar-flare/hist18b.py
      label: "Ten-year histories"
    - path: findings/code/wisea-j000427-640206-buried-protostar-flare/show18.py
      label: "Labels the histories"
    - path: findings/code/wisea-j000427-640206-buried-protostar-flare/gat.py
      label: "Reads NEOWISE lists of positions"
    - path: findings/code/wisea-j000427-640206-buried-protostar-flare/erupt.py
      label: "Reads the public NEOWISE copy"
    - path: findings/code/wisea-j000427-640206-buried-protostar-flare/fetch18.py
      label: "SPHEREx cut-outs of the spot"
    - path: findings/code/wisea-j000427-640206-buried-protostar-flare/cut17.py
      label: "SPHEREx cut-out helper"
    - path: findings/code/wisea-j000427-640206-buried-protostar-flare/s3cut.py
      label: "Reads part of one SPHEREx picture"
    - path: findings/code/wisea-j000427-640206-buried-protostar-flare/sp15.py
      label: "Fits the star with its neighbours"
    - path: findings/code/wisea-j000427-640206-buried-protostar-flare/hunt3.py
      label: "Helpers"
    - path: findings/code/wisea-j000427-640206-buried-protostar-flare/pics18.py
      label: "WISE pictures"
  repo: null
  data_inputs: "WISE, AllWISE and NEOWISE-R single exposures, SPHEREx level 2 pictures, Spitzer GLIMPSE360 (NASA/IPAC IRSA, partly from public AWS copies); Herschel PACS and SPIRE point sources and J/A+A/646/A74 (VizieR)"
credit:
  observed_by: "WISE and NEOWISE (NASA), SPHEREx (NASA), Spitzer (NASA), Herschel (ESA)"
  measured_by: "Derek Gathright with Claude (SPHEREx photometry and the comparisons); the other brightnesses are from the surveys' lists"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter eruptingstar hunt"
data:
  survey: "AllWISE, NEOWISE-R, SPHEREx, GLIMPSE360, Hi-GAL"
  release: "NEOWISE 2014 to 2024; SPHEREx pictures of July 2025 to August 2026"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-25"
  sources:
    - "Skydex: every finding, by name and position"
    - "SIMBAD (South African mirror): listed only as an infrared source, IRAS 00018+6344, which lies 34 arcsec away and may be something else"
    - "AAVSO VSX (VizieR copy), Gaia Alerts, supernova lists and the published list of outbursting young stars (OYCAT): not listed"
    - "The 176 VizieR tables that cover the spot; NED lists only the WISE source; one ZTF alert of 2023 lies 11 arcsec away and seems unrelated"
    - "Seven papers on eruptive young stars, searched by position and name: arXiv 2007.12056, 2303.08390, 2406.18303, 2501.03929, 2509.04560, 2601.21013, and MNRAS 537, 2763"
  result: "The object is catalogued by WISE, Spitzer and Herschel, and listed as a cold clump by Mege et al. 2021. No report of the flare was found."
reported_to: "Star Hunter report 228; no astronomical authority yet"
---

## Plain-language summary
Deep in a dark cloud in Cassiopeia, a baby star too buried to show in visible light suddenly became 60 times brighter in infrared light, some time between August 2016 and January 2017. It then faded for about seven years. The likely reason is a large helping of gas falling onto the star. We found no report of the flare, perhaps because the star is so faint and hidden.

## Introduction
Young stars seem to gain part of their weight in bursts. The most deeply buried ones should burst too, but they are the hardest to watch. Most searches start from stars that are bright at 3.4 um or already listed as young, so the coldest and reddest ones are easily missed.

## Methods
We searched 750 sky patches within about 3.5 degrees of the Milky Way's midline. We picked very red stars by their 4.6 um light and compared 2014, 2019 and 2024 in NEOWISE. Of 50.8 million stars, 3,151 were flagged as brighter, 689 were left after cuts, and 508 of those were followed over ten years. For this one we read every WISE visit since 2010, checked 56 neighbour stars, and fitted 342 SPHEREx readings together with neighbours and empty spots.

## Results
| When | 4.6 um (mJy) |
| --- | --- |
| 2010 | 0.74 to 0.79 |
| 2014 to August 2016 | 0.78 to 0.92 |
| January 2017 | 48.3 |
| July 2017 | 17.5 |
| January 2018 | 22.8 |
| January 2019 | 5.2 |
| January 2020 | 2.4 |
| January 2022 | 1.7 |
| January 2024 | 0.56 |
| 2025 to 2026 | 0.5 to 0.7 |

The first bright visit has 16 separate exposures over a day and a half, and they agree to about 0.03 mag.

## Discussion
- **A burst of infalling gas fits best.** The object is a compact cold clump with rising light out to 70 um and deep ice, as protostars have. A quick rise with a fade over years is known from other young stars.
- **Clearing dust alone fits badly.** Going by its colour, the peak gave off about 2.3 times all the light the object sends out when quiet, and at least 1.1 times whatever the colour. A steady star behind dust should not do that. The two WISE colours also changed almost together (slope 1.07, against about 1.2 or more for dust). Neither test is airtight, since light may escape unevenly.
- **A nova or merging stars fit badly.** The same very red source with cold dust was there years before and returned to the same brightness.
- **A pulsating old giant fits badly.** There was one flare in 14 years, and the ice points to a cold cloud.

## Left out
The true peak may have been brighter, because WISE looked only every six months. The distance is rough: one catalogue gives both 1.5 and 2.8 kpc for this clump.
