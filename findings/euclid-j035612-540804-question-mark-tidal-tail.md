---
id: euclid-j035612-540804-question-mark-tidal-tail
name: "WISEA J035612.61-540804.1"
short_description: "Three galaxies along a giant question mark of starlight, probably pulled out by a close pass"
claim: "Candidate interacting system in Euclid DR1: a 17 arcsec band of starlight appears to join two galaxies past a third, and a 22 arcsec curved tail continues beyond, about 280 kpc along the path as projected at z = 0.57. SPHEREx photometric redshifts agree (0.58, 0.58, 0.54), but 2 of 12 equally bright field galaxies also fall in 0.50-0.64, so association is not proven. No spectrum exists in the sources checked."
claim_type: "new structure around catalogued galaxies (candidate)"
status: candidate
kind: extragalactic-tidal-features
uat:
  - "Interacting galaxies"
  - "Tidal tails"
  - "Galaxy mergers"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-23"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/euclid-j035612-540804-question-mark-tidal-tail/colour.webp"
      label: "Euclid H, Y and VIS in colour"
    - src: "findings/assets/euclid-j035612-540804-question-mark-tidal-tail/vis.webp"
      label: "Euclid VIS, faint light lifted"
    - src: "findings/assets/euclid-j035612-540804-question-mark-tidal-tail/h.webp"
      label: "Euclid H, faint light lifted"
    - src: "findings/assets/euclid-j035612-540804-question-mark-tidal-tail/ground.webp"
      label: "Dark Energy Camera r+i+z, from the ground"
  crosshair: false
  fov_arcsec: 46
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 59.0525061
  dec_deg: -54.1345077
  epoch_mjd: null
identifiers:
  - "WISEA J035612.61-540804.1"
  - "Euclid DR1 -590525061541345076"
  - "Euclid DR1 -590516262541311261"
  - "Euclid DR1 -590508167541297482"
  - "WISEA J035612.26-540748.6"
summary_rows:
  - label: length along the path
    value: '42" (about 280 kpc)'
    dim: "as projected, if z = 0.57"
  - label: faint light, visible
    value: "3 to 17 times sky noise"
    dim: "14 spots on the bridge and tail, Euclid VIS"
  - label: redshifts, 95% range
    value: "0.56-0.61, 0.50-0.64, 0.49-0.60"
    dim: "south, middle, north; from colours, not a spectrum"
  - label: control
    value: "2 of 12 in the same range"
    dim: "equally bright galaxies elsewhere on the tile"
viewer_data:
  plot:
    mode: scatter
    x_label: "Distance along the bridge and tail (arcsec)"
    y_label: "Brightness / sky noise"
    invert_y: false
    series:
      - label: "Euclid visible (VIS)"
        color: "#0072B2"
        style: line
        points: [[4.0,8.3],[6.8,11.2],[9.3,9.0],[12.2,7.0],[14.8,12.1],[17.0,14.3],[24.4,7.7],[26.6,9.4],[29.5,12.7],[32.2,17.2],[34.8,9.7],[37.0,9.7],[39.6,11.0],[42.1,3.0]]
      - label: "Euclid infrared (H)"
        color: "#D55E00"
        style: line
        points: [[4.0,6.7],[6.8,9.3],[9.3,9.0],[12.2,6.3],[14.8,10.1],[17.0,12.2],[24.4,5.8],[26.6,6.0],[29.5,10.2],[32.2,10.5],[34.8,7.8],[37.0,6.8],[39.6,8.1],[42.1,2.6]]
      - label: "Ground, r (DECam)"
        color: "#009E73"
        style: line
        points: [[4.0,4.4],[6.8,5.3],[9.3,6.3],[12.2,2.5],[14.8,5.1],[17.0,7.1],[24.4,2.7],[26.6,3.8],[29.5,7.2],[32.2,9.2],[34.8,5.7],[37.0,5.1],[39.6,3.6],[42.1,0.8]]
      - label: "Ground, i (DECam)"
        color: "#6b7280"
        style: line
        points: [[4.0,5.8],[6.8,6.4],[9.3,5.1],[12.2,3.5],[14.8,6.8],[17.0,8.8],[24.4,2.9],[26.6,4.1],[29.5,6.8],[32.2,6.1],[34.8,6.8],[37.0,6.2],[39.6,2.9],[42.1,0.9]]
reproduce:
  command: "python3 findings/code/euclid-j035612-540804-question-mark-tidal-tail/analyze.py"
  files:
    - path: findings/code/euclid-j035612-540804-question-mark-tidal-tail/analyze.py
      label: "Prints the quoted numbers; --images measures the path again on the public Euclid mosaic"
    - path: findings/code/euclid-j035612-540804-question-mark-tidal-tail/path_light.csv
      label: "Brightness over sky noise at 14 spots in eight filters"
    - path: findings/code/euclid-j035612-540804-question-mark-tidal-tail/distances.csv
      label: "Photometric redshifts of the system and of both control groups"
    - path: findings/code/euclid-j035612-540804-question-mark-tidal-tail/colours.csv
      label: "Eight-filter brightness of bridge, tail and galaxies (microjansky)"
    - path: findings/code/euclid-j035612-540804-question-mark-tidal-tail/spherex_spectra.csv
      label: "SPHEREx brightness of the three galaxies in wavelength bins"
  repo: null
  data_inputs: "Euclid DR1 MER mosaics and catalogue, tile 102016013 (ESA, IRSA); SPHEREx level 2 images (IRSA); Legacy Surveys DR10; Brown et al. 2014 galaxy templates (MAST)"
credit:
  observed_by: "ESA Euclid; Dark Energy Camera; NASA SPHEREx"
  measured_by: "Survey catalogues; Derek Gathright with Claude (path, colour and SPHEREx measurements)"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter strange-shapes hunt"
data:
  survey: "Euclid; DECam; SPHEREx"
  release: "Euclid DR1; Legacy Surveys DR10; SPHEREx DR1 level 2"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-23"
  sources:
    - "Skydex: all entries and their attached text tables, by identifiers and by position"
    - "NED within 43 arcsec: plain infrared sources only, no redshifts"
    - "VizieR: 171 tables whose sky area covers the spot, 35 with a source there"
    - "ECLIPSE Euclid lens list and JHMW ring list, by position"
    - "OpenAlex and Zenodo by WISEA name and Euclid ID; arXiv for Euclid tidal features; web search"
    - "SIMBAD: could not be checked, both mirrors failed on 2026-12-23 (a control query at M31 failed too)"
  result: "The galaxies are catalogued as plain sources. No earlier note of the bridge, the tail or an interaction was found in the sources that answered. Merger lists for Euclid DR1 may exist in papers we did not find."
reported_to: "Star Hunter report 152 (starhunter.fun/result/152); no astronomical authority yet"
---

## Plain-language summary
Three galaxies in the southern constellation Reticulum sit along a faint ribbon of starlight shaped like a question mark. Two of them probably passed close to each other, and gravity drew out a bridge between them and a long tail beyond.

## Introduction
Close passes between galaxies pull stars into bridges and tails, and the longest ones record how the galaxies moved. Tails this faint are hard to see from the ground at this distance, so Euclid's sharp, wide images are a good place to look.

## Methods
We ranked 1,731 large galaxies on one Euclid DR1 tile and looked at 40 pictures without seeing their scores. The system was in the random comparison group, not among the top-ranked picks. We measured its faint light in apertures of 0.6 arcsec radius at 14 spots against 400 blank-sky apertures, in eight filters from two telescopes. Redshifts come from fitting galaxy templates to SPHEREx and DECam brightnesses. As a control we fitted 12 randomly drawn galaxies of similar brightness the same way.

## Results
The bridge and tail stand 3 to 17 times above the sky noise in VIS and 3 to 12 times in H, and the same shape appears in DECam images. The tail's end is only marginal.

| Part | Redshift | 95% range |
| --- | --- | --- |
| South galaxy | 0.58 | 0.56-0.61 |
| Middle galaxy | 0.58 | 0.50-0.64 |
| North galaxy | 0.54 | 0.49-0.60 |

In the control, 2 of 12 galaxies fall between 0.50 and 0.64. The agreement therefore supports a link only modestly, and the continuous bridge is the stronger evidence. The bridge and tail have similar colours.

## Discussion
A close pass explains the shape best. The main alternative is that one galaxy lies in front of or behind the others by chance. The tail has no trustworthy distance: its SPHEREx signal is near the noise and gives 0.39 (0.22-0.50), while its colours in eight filters also fit 0.57. It is about 2.5 arcsec wide with no galaxy at the centre of its curve, which argues against a lensed arc. Spectra of the south and north galaxies would settle whether they are together.
