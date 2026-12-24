---
id: wise-j174651-280343-hidden-nova
name: "WISE J174651.97-280343.6"
short_description: "A light that burst out behind thick dust near the Milky Way's centre by March 2023, and looks like a missed nova"
claim: "Classical nova candidate: an infrared source at 17:46:51.97 -28:03:43.6 (l = 0.89, b = +0.22), absent from 18 NEOWISE visits between March 2014 and August 2022, stood at 990 mJy at 4.6 um in March 2023 and faded to 140 mJy by March 2024 and about 13 mJy by September 2026 (SPHEREx). SPHEREx shows an emission feature near 4.5 um in all three visits, as in known novae, and Roman (October 2026) shows a point source with excess light in F184, as strong Paschen-alpha would give. We found no earlier report. A near-infrared spectrum is needed to confirm the type."
claim_type: "new discovery (candidate)"
status: candidate
kind: classical-nova-candidate
uat:
  - "Classical novae"
  - "Transient sources"
  - "Galactic center"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/wise-j174651-280343-hidden-nova/wise-2022-08.webp"
      label: "NEOWISE 3.4 um, August 2022"
    - src: "findings/assets/wise-j174651-280343-hidden-nova/wise-2023-03.webp"
      label: "NEOWISE 3.4 um, March 2023"
    - src: "findings/assets/wise-j174651-280343-hidden-nova/wise-2024-03.webp"
      label: "NEOWISE 3.4 um, March 2024"
  fov_arcsec: 73
  survey: auto
  blink_surveys: ["dss2", "unwise"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 266.716548
  dec_deg: -28.062124
  epoch_mjd: null
identifiers:
  - "WISE J174651.97-280343.6"
summary_rows:
  - label: appeared
    value: "between 28 August 2022 and 18 March 2023"
    dim: "nothing listed within 3 arcsec in 18 earlier NEOWISE visits"
  - label: fading at 4.6 um
    value: "990, 300, 140 mJy"
    dim: "March 2023, September 2023, March 2024"
  - label: later
    value: "35, 20, 13 mJy"
    dim: "SPHEREx, 4.1 to 5 um: August 2025, March 2026, August to September 2026"
  - label: emission near 4.5 um
    value: "+37.2 ± 4.3, +24.5 ± 1.6, +14.8 ± 3.6 mJy"
    dim: "three SPHEREx visits, above the light on either side"
  - label: Roman, October 2026
    value: "0.053, 0.272, 0.291 mJy"
    dim: "F158, F184, F213"
  - label: what it needs
    value: "a near-infrared spectrum"
    dim: "Ks about 15.9 and fading"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Magnitude"
    invert_y: true
    series:
      - label: "4.6 um (NEOWISE)"
        color: "#C2410C"
        style: points
        points: [[2023.21, 5.59, 0.17], [2023.66, 6.89, 0.01], [2024.21, 7.71, 0.01]]
      - label: "3.4 um (NEOWISE)"
        color: "#0B6FA4"
        style: points
        points: [[2023.21, 7.14, 0.08], [2023.66, 8.19, 0.03], [2024.21, 8.96, 0.04]]
      - label: "4.1 to 5 um (SPHEREx)"
        color: "#7A1F5C"
        style: points
        points: [[2025.65, 9.21, 0.09], [2026.23, 9.84, 0.15], [2026.66, 10.30, 0.15]]
reproduce:
  command: "python3 findings/code/wise-j174651-280343-hidden-nova/analyze.py"
  files:
    - path: findings/code/wise-j174651-280343-hidden-nova/analyze.py
      label: "Measures NEOWISE, SPHEREx and Roman again from fresh downloads"
    - path: findings/code/wise-j174651-280343-hidden-nova/hunt3.py
      label: "Download and picture functions"
    - path: findings/code/wise-j174651-280343-hidden-nova/erupt.py
      label: "The search of the 12 patches"
    - path: findings/code/wise-j174651-280343-hidden-nova/pick_history.csv
      label: "Brightness history"
    - path: findings/code/wise-j174651-280343-hidden-nova/pick_neowise_readings.csv
      label: "Every NEOWISE reading of the source"
    - path: findings/code/wise-j174651-280343-hidden-nova/pick_spectrum.csv
      label: "Every SPHEREx measurement"
    - path: findings/code/wise-j174651-280343-hidden-nova/neighbours_used.csv
      label: "Neighbours fitted with the source"
    - path: findings/code/wise-j174651-280343-hidden-nova/controls.csv
      label: "Neighbour stars and empty places, measured the same way"
    - path: findings/code/wise-j174651-280343-hidden-nova/brightened_41_stars.csv
      label: "All 41 stars that brightened, with verdicts"
    - path: findings/code/wise-j174651-280343-hidden-nova/patches.csv
      label: "The 12 patches"
  repo: null
  data_inputs: "NEOWISE-R single exposures (IRSA, AWS), SPHEREx public images (IRSA), Roman programme 1054 public images and catalogues (MAST), VISTA VVV images (ESO), Spitzer GLIMPSE"
credit:
  observed_by: "WISE and NEOWISE, SPHEREx, Roman (programme 1054), VISTA (VVV and VVVX)"
  measured_by: "Survey catalogues; Derek Gathright with Claude (SPHEREx fits)"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter eruptingstar hunt"
data:
  survey: "NEOWISE-R, SPHEREx, Roman WFI, VVV/VVVX"
  release: "NEOWISE 2014 to 2024; SPHEREx public images to September 2026; Roman public images of October 2026"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: every finding, by name and position"
    - "VizieR: the 177 catalogue tables whose sky coverage includes the spot, each queried alone (176 answered; B/assocdata did not)"
    - "VSX; CBAT and K. Mukai's lists of Galactic novae; Transient Name Server (Fink copy); Rochester; Gaia DR3 and DR4 supernova classes"
    - "arXiv 2602.07129 and 2303.08795 (novae found in NEOWISE); web search for telegrams"
    - "Couldn't check: SIMBAD (not answering); the WISE Transients Project source list (arXiv 2611.38160), not found at IRSA yet, which may hold this source as an unclassified entry"
  result: "No report of this source was found."
reported_to: "Star Hunter; no astronomical authority yet"
---

## Plain-language summary
A bright new light appeared near the centre of the Milky Way in late 2022 or early 2023, hidden from ordinary telescopes by thick dust, and it has been fading ever since. It looks like a nova, an explosion on a small dead star that has pulled gas from a neighbour, and we found no sign that anyone reported it.

## Introduction
Many novae in our Galaxy are thought to go unseen behind dust. NEOWISE and SPHEREx can catch them in infrared light, and recent work showed that SPHEREx spectra of known novae peak near 4.5 um (arXiv 2602.07129).

## Methods
We compared 496,204 stars in 12 random Milky Way patches between 2014 and 2024 NEOWISE exposures; 41 brightened. We then measured this one in SPHEREx, fitting its listed neighbours in every image, with 12 neighbours and 12 empty places as controls. Roman's public catalogues and VISTA images from 2010 to 2019 gave independent checks.

## Results
The source rose from nothing to 990 mJy at 4.6 um and faded about sevenfold in the next year. The 4.5 um feature appears in all three SPHEREx visits and in none of the neighbours tested. A second feature near 4.69 um is clear in 2026. [Mg IV], [Ar VI] and [Na VII] lines fall there. Roman's point source lies within 0.7 arcsec of the mean NEOWISE position, where single readings scatter by about 0.5 arcsec. Its F184 minus F213 colour is 0.6 mag bluer than 134 stars of the same redness. It faded about 11% between 7 and 19 October 2026. VISTA shows nothing there in 2010 to 2019 brighter than about Ks 17.6.

## Discussion
The fast fade, the emission lines and the missing star beforehand argue against a young-star outburst. An outburst of a dust-hidden X-ray binary or symbiotic star is less likely but not excluded. The field is very crowded: empty places within 13 arcsec pick up as much as 13 mJy, so the last SPHEREx point is uncertain by several mJy. A brighter star in visible light (Gaia G 15.9) sits 2.5 arcsec away; it was fitted separately, and Roman separates the two. A near-infrared spectrum, taken soon, would settle the type.
