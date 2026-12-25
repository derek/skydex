---
id: cwise-j105018-683054-carina-fast-t-dwarf
name: "CWISE J105018.24-683054.9"
short_description: "A candidate cold brown dwarf in Carina that moves 0.9 arcsec a year, seen along one track by WISE, VISTA and DECam"
claim: "CWISE J105018.24-683054.9 (b = -8.2) is a fast T dwarf candidate inside the band |b| < 10 deg that a recent all-sky search (arXiv 2611.37777) skipped. A moving-light fit to unWISE pictures of 2010 to 2024 gives 42 sigma in W2 (23.7 at most with the dates shuffled 300 times), a motion of (-0.85, +0.24) arcsec/yr and W1-W2 = 1.75. VISTA VHS DR5 has a J-only source (J = 17.59) on the track in 2015, and DECaPS2 stacks show light in Y and z, but not in i, 2.6 to 3.1 arcsec further along it. Gaia DR3 has no source there. It looks like a T6 (T5 to T7) at an estimated 35 pc (29 to 40), with a sideways speed of 120 to 170 km/s. Type and distance come from colours and brightness. A near-infrared spectrum and a parallax are needed."
claim_type: "new discovery (candidate)"
status: candidate
kind: brown-dwarf
uat:
  - "T dwarfs"
  - "Brown dwarfs"
  - "Proper motions"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-25"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/cwise-j105018-683054-carina-fast-t-dwarf/decam-i.webp"
      label: "DECam i, 0.78 um (nothing)"
    - src: "findings/assets/cwise-j105018-683054-carina-fast-t-dwarf/decam-z.webp"
      label: "DECam z, 0.92 um"
    - src: "findings/assets/cwise-j105018-683054-carina-fast-t-dwarf/decam-y.webp"
      label: "DECam Y, 0.99 um"
  fov_arcsec: 36
  survey: auto
  blink_surveys: ["dss2", "unwise"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 162.575633
  dec_deg: -68.515228
  epoch_mjd: 57145.17
identifiers:
  - "CWISE J105018.24-683054.9"
summary_rows:
  - label: brightness
    value: "W2 15.21, W1-W2 1.75, J 17.59"
    dim: "our fit to the unWISE pictures; CatWISE2020 lists W2 15.36 and W1-W2 2.57, blended with a star 5 arcsec away"
  - label: motion, CatWISE2020
    value: "(-799, +305) +- 30 mas/yr"
    dim: "28.6 sigma"
  - label: motion, our fit to the unWISE pictures
    value: "(-854, +237) mas/yr"
    dim: "42.4 sigma in W2, 26.1 in W1; both halves of the years agree"
  - label: the same fit with the dates shuffled 300 times
    value: "at most 23.7 sigma"
    dim: "median 6.7"
  - label: VISTA VHS DR5, 2015
    value: "J 17.593 +- 0.043, no Ks"
    dim: "0.5 arcsec from the CatWISE2020 place of the same month"
  - label: DECaPS2 stacks
    value: "Y: 12.4 sigma, 2.64 arcsec along the track; z: 7.3 sigma, 3.09 arcsec; i: nothing"
    dim: "0.05 and 0.29 arcsec off the track; exposure dates not checked"
  - label: what it needs
    value: "a near-infrared spectrum and a parallax"
    dim: "J about 17.6"
viewer_data:
  plot:
    mode: scatter
    x_label: "East of the 2015 VISTA place (arcsec)"
    y_label: "North of the 2015 VISTA place (arcsec)"
    series:
      - label: "WISE motion, 2010 to 2026 (every two years)"
        color: "#64748B"
        style: line
        points: [[4.55, -1.26], [2.84, -0.79], [1.14, -0.32], [-0.57, 0.16], [-2.28, 0.63], [-3.99, 1.11], [-5.7, 1.58], [-7.4, 2.05], [-9.11, 2.53]]
      - label: "VISTA J, 2015"
        color: "#1D6FB8"
        style: points
        points: [[0.0, 0.0]]
      - label: "DECam Y stack"
        color: "#B8336A"
        style: points
        points: [[-2.56, 0.66]]
      - label: "DECam z stack"
        color: "#7A1F5C"
        style: points
        points: [[-3.06, 0.55]]
reproduce:
  command: "python3 findings/code/cwise-j105018-683054-carina-fast-t-dwarf/verify.py"
  files:
    - path: findings/code/cwise-j105018-683054-carina-fast-t-dwarf/verify.py
      label: "Recomputes the quoted numbers from the tables"
    - path: findings/code/cwise-j105018-683054-carina-fast-t-dwarf/pick.csv
      label: "Measurements of the object"
    - path: findings/code/cwise-j105018-683054-carina-fast-t-dwarf/shuffled_dates_J1050.csv
      label: "Moving-light fit with the dates shuffled, 300 times"
    - path: findings/code/cwise-j105018-683054-carina-fast-t-dwarf/vizier_check_J1050.csv
      label: "The 188 VizieR tables checked at the place"
    - path: findings/code/cwise-j105018-683054-carina-fast-t-dwarf/checked_objects.csv
      label: "Every source looked at in this run, with its result"
    - path: findings/code/cwise-j105018-683054-carina-fast-t-dwarf/patches.csv
      label: "The patches searched in this run"
    - path: findings/code/cwise-j105018-683054-carina-fast-t-dwarf/sweep3.py
      label: "The CatWISE2020 search"
    - path: findings/code/cwise-j105018-683054-carina-fast-t-dwarf/sel.py
      label: "Cuts and match to known lists"
    - path: findings/code/cwise-j105018-683054-carina-fast-t-dwarf/newsel.py
      label: "Cuts for the new circles"
    - path: findings/code/cwise-j105018-683054-carina-fast-t-dwarf/names.py
      label: "Builds the list of known names"
    - path: findings/code/cwise-j105018-683054-carina-fast-t-dwarf/mover.py
      label: "Motion test on the unWISE pictures"
    - path: findings/code/cwise-j105018-683054-carina-fast-t-dwarf/vetleft.py
      label: "Runs the motion test on a list"
    - path: findings/code/cwise-j105018-683054-carina-fast-t-dwarf/shuffle.py
      label: "Shuffled-date control"
    - path: findings/code/cwise-j105018-683054-carina-fast-t-dwarf/wv.py
      label: "Gets the unWISE pictures from WiseView"
    - path: findings/code/cwise-j105018-683054-carina-fast-t-dwarf/decam_stack.py
      label: "Finds the light in the DECaPS2 stacks"
    - path: findings/code/cwise-j105018-683054-carina-fast-t-dwarf/known2.py
      label: "Checks every VizieR table at the place"
  repo: null
  data_inputs: "CatWISE2020 (IRSA), unWISE pictures through WiseView, VISTA VHS DR5, DECaPS2 stacks (CDS hips2fits), Gaia DR3, 2MASS, AllWISE"
credit:
  observed_by: "WISE and NEOWISE, VISTA (VHS), DECam (DECaPS2)"
  measured_by: "Survey catalogues; Derek Gathright with Claude (unWISE and DECaPS2 measurements)"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter coldnbr hunt"
data:
  survey: "CatWISE2020, unWISE, VISTA VHS, DECaPS2"
  release: "CatWISE2020; VHS DR5; DECaPS2"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-25"
  sources:
    - "Skydex: every finding by name and position"
    - "VizieR (CfA mirror): all 188 tables whose sky coverage includes the object, each queried alone, 15 arcsec"
    - "SIMBAD (idia mirror): nothing within 72 arcsec"
    - "UltracoolSheet; 20 pc census (arXiv 2312.03639)"
    - "Source tables of arXiv 2611.37777, 2604.01323, 2604.22012, 2612.08216, 2411.01378, 2409.19191, 2408.14447, 2403.04592, 2301.09817, 2112.04678, 2108.05321, 2106.13408, 2011.11616, 2008.06396, 1911.12372 and 1908.08902"
    - "Observation logs on VizieR (Gemini, ESO, HST): no pointing at the place"
    - "Web search by name"
    - "Couldn't check: NED (did not answer)"
  result: "Not on any brown dwarf list we could check. VizieR has it only in general survey catalogues (WISE, CatWISE2020, unWISE, VHS). Gaia DR3 has no source within 5 arcsec."
reported_to: "Star Hunter report 234; no astronomical authority yet"
---

## Plain-language summary
Brown dwarfs are balls of gas too light to shine like stars. This one looks like a cold one, probably about 115 light-years away in Carina. It is invisible in red light, bright in infrared, and crosses the sky fast enough that three telescopes caught it at three places along one line.

## Introduction
Searches for cold brown dwarfs often skip the Galactic plane, because crowding fakes both colours and motions. The CatWISE2020 and SPHEREx search of arXiv 2611.37777 stops at 10 degrees from it. We looked inside. This object lies 8 degrees from the plane.

## Methods
We searched circles of 2 degree radius near the plane for CatWISE2020 sources with W2 < 16.5, W1-W2 > 1.4 and motion above 0.2 arcsec/yr. We tested 461 of them for a moving light in unWISE pictures from 2010 to 2024, after removing everything that stays still, and repeated the fit with the dates shuffled. For this mover we looked up VISTA VHS, Gaia DR3 and 2MASS, and searched DECaPS2 stacks in i, z and Y for a smoothed peak near the track. We counted peaks as high over the whole 60 arcsec picture to estimate chance.

## Results
| Test | Object | Control |
| --- | --- | --- |
| Moving light in unWISE W2 | 42.4 sigma | 23.7 at most in 300 shuffles |
| The same, 2010-2017 and 2018-2024 | 26.3 and 17.9 sigma | |
| DECam Y peak on the track | 12.4 sigma, 0.05 arcsec off | chance about 5 per cent |
| DECam z peak on the track | 7.3 sigma, 0.29 arcsec off | chance about 8 per cent |

The DECam places are where the WISE motion puts the object in 2018. J-W2 = 2.38 and W1-W2 = 1.75 match known dwarfs of type T5 to T7. Their brightness gives 35 pc (29 to 40).

## Discussion
A reddened star or a distant galaxy would not move. A star 5 arcsec away (Gaia G 17.2) blends with the object in WISE, which is why the CatWISE2020 colour is redder than ours. The DECaPS2 stacks carry no single date, so they show the direction of motion but not its rate. SPHEREx images were too crowded here to give a spectrum. The speed of 120 to 170 km/s is high for a nearby dwarf. It may be an old object from the thick disc or halo, or closer and fainter than its colours suggest.
