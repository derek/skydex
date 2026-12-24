---
id: m31sys-j003857-17-403132-2-symbiotic-plateau-fade
name: "M31SyS J003857.17+403132.2"
short_description: "A star pair in Andromeda that shone steadily for 43 years, then lost over 90% of its blue light"
claim: "Candidate symbiotic nova in M31: the known symbiotic star M31SyS J003857.17+403132.2 stayed at B = 19.70 with a scatter of 0.13 mag on 23 photographic plates from October 1953 to December 1996, then faded to B = 21.1 by October 2000 and 22.5 to 22.8 by October 2016 (6 to 7% of the earlier blue light). A published CCD catalogue (Magnier 1992) also has it bright. A bright phase of at least 43 years that then ends fits a very slow outburst on a white dwarf; no spectrum from the bright years was found."
claim_type: "new behaviour of a catalogued source (candidate)"
status: candidate
kind: variable-star-candidate
uat:
  - "Symbiotic novae"
  - "Symbiotic binary stars"
  - "Andromeda Galaxy"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/m31sys-j003857-17-403132-2-symbiotic-plateau-fade/1953.webp"
      label: "Palomar blue plate, Oct 1953"
    - src: "findings/assets/m31sys-j003857-17-403132-2-symbiotic-plateau-fade/1992.webp"
      label: "Tautenburg blue plate, Sep 1992"
    - src: "findings/assets/m31sys-j003857-17-403132-2-symbiotic-plateau-fade/2000.webp"
      label: "Kitt Peak 4 m (LGGS) B, Oct 2000"
    - src: "findings/assets/m31sys-j003857-17-403132-2-symbiotic-plateau-fade/2016.webp"
      label: "CFHT MegaCam g, Oct 2016"
  fov_arcsec: 40
  survey: auto
  blink_surveys: ["dss2", "ps1"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 9.73825
  dec_deg: 40.525583
  epoch_mjd: null
identifiers:
  - "M31SyS J003857.17+403132.2"
  - "LGGS J003857.19+403132.2"
  - "PS1 156630097382211369"
  - "[AMB2011] 106"
summary_rows:
  - label: bright phase
    value: "B 19.70, scatter 0.13 mag"
    dim: "23 plates, Oct 1953 to Dec 1996"
  - label: October 2000
    value: "B 21.05 to 21.13"
    dim: "27 to 29% of the plate level"
  - label: October 2016
    value: "B 22.53 to 22.77"
    dim: "6 to 7% of the plate level"
  - label: independent catalogue
    value: "B 19.67, V 19.59, then V 20.85"
    dim: "Magnier 1992, then Massey 2006"
  - label: main doubt
    value: "cause is inferred"
    dim: "no spectrum from the bright phase; its start is unknown"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Blue light (% of the 1953-96 middle value)"
    invert_y: false
    series:
      - label: "Photographic plates (Palomar, Tautenburg)"
        color: "#0072B2"
        style: points
        points: [[1953.78, 103.9, 27.4], [1963.81, 86.8, 18.4], [1964.75, 100.9, 13.9], [1967.66, 123.9, 39.8], [1967.66, 93.5, 30.9], [1967.76, 90.9, 15.7], [1967.78, 107.5, 20.6], [1969.56, 97.3, 39.6], [1969.78, 85.6, 13.7], [1976.58, 114.2, 18.2], [1976.73, 100.0, 18.4], [1976.81, 115.8, 24.2], [1984.66, 95.1, 10.3], [1984.66, 80.8, 11.8], [1987.66, 101.6, 14.9], [1987.67, 86.6, 12.6], [1989.69, 78.2, 10.9], [1992.6, 103.8, 12.1], [1992.66, 82.5, 14.8], [1992.74, 107.0, 10.7], [1992.74, 102.8, 11.8], [1995.9, 100.3, 13.6], [1996.95, 91.9, 31.6]]
      - label: "Digital photos (Kitt Peak, CFHT); error is the colour assumption"
        color: "#D55E00"
        style: points
        points: [[2000.76, 27.8, 1.0], [2003.97, 12.4, 1.7], [2008.75, 10.7, 1.3], [2010.77, 7.2, 0.9], [2016.78, 6.6, 0.8]]
reproduce:
  command: "python3 findings/code/m31sys-j003857-17-403132-2-symbiotic-plateau-fade/analyze.py"
  files:
    - path: findings/code/m31sys-j003857-17-403132-2-symbiotic-plateau-fade/analyze.py
      label: "Prints every brightness number quoted here"
    - path: findings/code/m31sys-j003857-17-403132-2-symbiotic-plateau-fade/plate_brightness.csv
      label: "The star and nine comparison stars on 23 plates"
    - path: findings/code/m31sys-j003857-17-403132-2-symbiotic-plateau-fade/digital_brightness.csv
      label: "The same stars on digital photos, 2000 to 2025"
    - path: findings/code/m31sys-j003857-17-403132-2-symbiotic-plateau-fade/published_brightness.csv
      label: "Brightness from published catalogues"
    - path: findings/code/m31sys-j003857-17-403132-2-symbiotic-plateau-fade/plates13.py
      label: "Reads the Tautenburg plate scans"
    - path: findings/code/m31sys-j003857-17-403132-2-symbiotic-plateau-fade/tau13.py
      label: "Measures stars on a plate"
    - path: findings/code/m31sys-j003857-17-403132-2-symbiotic-plateau-fade/cfht13.py
      label: "Measures stars on digital photos"
    - path: findings/code/m31sys-j003857-17-403132-2-symbiotic-plateau-fade/lcall13.py
      label: "Runs both on the star and the comparison stars"
  repo: null
  data_inputs: "Tautenburg Schmidt plates (APPLAUSE DR4), Palomar plates (STScI DSS), LGGS field M31F9 (NOIRLab), CFHT MegaCam photos 730086 to 730097, 1031296, 1031298, 1235618, 1235768, 2007403, 2007405, 3254085 (CADC). The large image files are not included."
credit:
  observed_by: "Tautenburg Observatory, Palomar Observatory, Local Group Galaxies Survey (Kitt Peak), CFHT, Pan-STARRS, ZTF, GALEX"
  measured_by: "Derek Gathright with Claude (plates and digital photos); published catalogues"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter vanished-star hunt"
data:
  survey: "APPLAUSE, DSS, LGGS, CFHT"
  release: "APPLAUSE DR4; public CADC and NOIRLab archives"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex: every finding, by name and position"
    - "VizieR: all 239 tables whose sky coverage includes the star, each queried alone; only B/assocdata/obscore failed"
    - "VSX and supernova lists: not listed. New Online Database of Symbiotic Variables: listed, no outburst noted"
    - "Mikolajewska et al. 2014 (arXiv 1406.3080) and Neugent et al. 2012 (arXiv 1209.1177), full text"
    - "Two web searches"
    - "Not checked: SIMBAD (both mirrors failed)"
  result: "The star is known: a possible Wolf-Rayet star swamped by nebular light in Neugent et al. 2012, and a symbiotic star in Mikolajewska et al. 2014. Neither paper, nor any table, reports its bright decades or its fade."
reported_to: "Star Hunter; no astronomical authority yet"
---

## Plain-language summary
A pair of stars in the Andromeda galaxy shone at the same brightness on photographs from 1953 to 1996. By 2016 more than 90% of its blue light was gone, which looks like the end of a very slow stellar outburst.

## Introduction
In a symbiotic star, a hot white dwarf feeds on a red giant. Rare ones, called symbiotic novae, brighten once and stay bright for years or decades. This star was classed as symbiotic in 2014 from its spectrum (Mikolajewska et al.).

## Methods
We compared 79,095 stars in Kitt Peak photos from 2000 to 2002 with Pan-STARRS photos from 2010 to 2014, and followed the strongest fader back in time. The star and nine comparison stars were measured the same way on 23 blue plates and on digital blue photos, against catalogued neighbours. The search found 97.8% of 5,259 planted vanishings.

## Results
| When | Blue magnitude | Light left |
| --- | --- | --- |
| 1953 to 1996, 23 plates | 19.70, scatter 0.13 | 100% |
| Oct 2000 | 21.05 to 21.13 | 27 to 29% |
| Dec 2003 | 21.83 to 22.11 | 11 to 14% |
| Oct 2008 | 22.01 to 22.26 | 10 to 12% |
| Oct 2010 | 22.42 to 22.69 | 6 to 8% |
| Oct 2016 | 22.53 to 22.77 | 6 to 7% |

Ranges cover assumed colours B-V of 0.3 and 0.8. The comparison stars changed by 0.03 mag or less on average between 2000 and 2016. Near-ultraviolet (U) light also fell, from 20.3 in 2000 to 22.1 in 2012. GALEX still detected far-ultraviolet light in 2003 to 2011, so the hot star is still there.

## Discussion
Our best guess is a symbiotic nova whose bright phase lasted at least 43 years and ended between December 1996 and October 2000. The start is unknown, because the earliest usable plate already shows it bright. Without a spectrum from the bright phase, another kind of long active state is possible. A new spectrum, compared with those from around 2011, would show whether the white dwarf is still cooling or heating.
