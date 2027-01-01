---
id: lspm-j1614-0906-calcium-sodium
name: "Calcium and sodium at the nearby white dwarf LSPM J1614+0906"
short_description: "A very cool dead star 91 light-years away, listed as featureless, seems to hold metals"
claim: "Candidate metal pollution at LSPM J1614+0906 (28 pc, about 4,500 to 5,000 K, listed as type DC): the DESI DR1 spectrum shows Ca II K 2.69 ± 0.34 Å, Ca II H 1.71 ± 0.34 Å, Ca I 4227 0.82 ± 0.21 Å and Na D 0.99 ± 0.15 Å, and the same pattern appears at 4.2 sigma in public 2011 and 2012 spectra. A second star listed as DC, WDJ135901.77+010620.06, shows Ca II H and K in both DESI and SDSS-V."
claim_type: candidate
kind: polluted-white-dwarf-candidate
uat:
  - White dwarf stars
  - DC stars
  - Chemical abundances
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutout: "findings/assets/lspm-j1614-0906-calcium-sodium/cutout.webp"
  cutout_label: "LSPM J1614+0906 at centre, Legacy Surveys DR10 (N up, E left); its two-coloured look probably comes from its motion between exposures"
  fov_arcsec: 134.1
  scale_label: null
coords:
  ra_deg: 243.602539
  dec_deg: 9.099384
  epoch_mjd: 57388.0
identifiers:
  - "LSPM J1614+0906"
  - "WD 1612+092"
  - "Gaia DR3 4452997701376633728"
  - "WDJ161424.60+090603.91"
  - "Gaia DR3 3661233567121405696"
  - "WDJ135901.77+010620.06"
  - "2QZ J135901.8+010619"
summary_rows:
  - label: "Ca II K"
    value: "2.69 ± 0.34 Å"
    dim: "DESI, June 2021; 7.9 sigma"
  - label: "Na D"
    value: "0.99 ± 0.15 Å"
    dim: "DESI; 6.6 sigma"
  - label: "Same pattern in 2011 and 2012"
    value: "0.55 ± 0.13"
    dim: "1 = as strong as in DESI; 30 wrong places reach 0.21"
  - label: "Stray Sun-like light"
    value: "3 ± 2 %"
    dim: "too little to make the lines"
  - label: "Distance"
    value: "27.9 pc"
    dim: "Gaia DR3"
viewer_data:
  plot:
    made_from: {"file": "findings/code/lspm-j1614-0906-calcium-sodium/calcium-spectra-plotted.csv", "x": "wavelength", "y": ["flux"], "err": "error", "by": "spectrum"}
    mode: "scatter"
    x_label: "Wavelength in vacuum (Å)"
    y_label: "Flux divided by the smooth curve"
    highlight_x: [3931.0, 3937.0]
    series:
      - label: "DESI, June 2021"
        style: points
        points:
          [[3896.6, 0.869, 0.0687], [3899.8, 0.9932, 0.0674], [3903.1, 1.0358, 0.0673], [3906.2, 1.002, 0.0673], [3909.4, 1.0463, 0.0681], [3912.6, 0.8885, 0.0678], [3915, 1.1018, 0.0992], [3917.4, 0.9223, 0.0637],
           [3920.6, 1.0386, 0.0632], [3923.8, 0.8707, 0.0595], [3927, 1.0328, 0.0584], [3930.2, 0.9657, 0.0557], [3933.5, 0.5134, 0.0496], [3936.6, 0.8246, 0.0533], [3939, 0.9916, 0.0815], [3941.4, 1.0371, 0.0599],
           [3944.6, 0.8808, 0.0557], [3947.8, 1.1347, 0.061], [3951, 1.0651, 0.0626], [3954.2, 1.0764, 0.0611], [3957.4, 1.0564, 0.0602], [3960.7, 0.8038, 0.0562], [3963, 0.8792, 0.0793], [3965.4, 1.0067, 0.0568],
           [3968.6, 0.6619, 0.0511], [3971.8, 0.9128, 0.0522], [3975, 1.0802, 0.0561], [3978.2, 0.8941, 0.0556], [3981.4, 1.0298, 0.0593], [3984.6, 1.0244, 0.0574], [3987, 1.0946, 0.0865], [3989.4, 0.9489, 0.0577],
           [3992.6, 1.1033, 0.0596], [3995.8, 1.0066, 0.0606], [3999, 1.0645, 0.0573], [4002.2, 0.9588, 0.0591], [4005.5, 0.945, 0.058], [4008.6, 1.0465, 0.0556]]
      - label: "March 2011 and April 2012, averaged (raised by 0.6)"
        style: points
        points:
          [[3896.5, 1.6832, 0.0753], [3899.5, 1.5888, 0.0751], [3902.5, 1.5191, 0.0761], [3905.5, 1.5839, 0.0745], [3908.5, 1.6007, 0.0755], [3911.5, 1.5811, 0.0756], [3914.5, 1.5916, 0.0591], [3917.5, 1.5368, 0.0753],
           [3920.5, 1.5841, 0.0758], [3923.5, 1.6708, 0.0762], [3926.5, 1.5973, 0.0751], [3929.5, 1.4513, 0.0647], [3932.5, 1.318, 0.0744], [3935.5, 1.4034, 0.0741], [3938.5, 1.4679, 0.0737], [3941.5, 1.5468, 0.0727],
           [3944.5, 1.5266, 0.073], [3947.5, 1.6667, 0.0684], [3950.5, 1.6644, 0.0542], [3953.5, 1.7135, 0.0682], [3956.5, 1.5438, 0.0678], [3959.5, 1.475, 0.0643], [3962.5, 1.5125, 0.0659], [3965.5, 1.4257, 0.0584],
           [3968.5, 1.4686, 0.0665], [3971.5, 1.5059, 0.0662], [3974.5, 1.5211, 0.0653], [3977.5, 1.5876, 0.0638], [3980.5, 1.5043, 0.0637], [3983.5, 1.6231, 0.0495], [3986.5, 1.65, 0.0647], [3989.5, 1.5461, 0.0636],
           [3992.5, 1.6074, 0.0633], [3995.5, 1.4967, 0.0638], [3998.5, 1.5074, 0.0639], [4001.5, 1.6575, 0.0584], [4004.5, 1.59, 0.0648], [4007.5, 1.5814, 0.0645]]
reproduce:
  command: "python3 findings/code/lspm-j1614-0906-calcium-sodium/recheck_j1614.py"
  files:
    - path: findings/code/lspm-j1614-0906-calcium-sodium/calcium-spectra-plotted.csv
      label: The numbers in the chart
    - path: findings/code/lspm-j1614-0906-calcium-sodium/recheck_j1614.py
      label: "Downloads the public spectra of LSPM J1614+0906 and repeats the three tests"
    - path: findings/code/lspm-j1614-0906-calcium-sodium/candidate-line-strengths.csv
      label: "Line strengths of every star that passed the cuts (output)"
    - path: findings/code/lspm-j1614-0906-calcium-sodium/all-1838-desi-featureless-stars.csv
      label: "Line strengths of the 1,838 DESI stars listed as featureless (output)"
    - path: findings/code/lspm-j1614-0906-calcium-sodium/j1614-spectra-windows.csv
      label: "The plotted spectra of LSPM J1614+0906 (output)"
    - path: findings/code/lspm-j1614-0906-calcium-sodium/j1614-old-spectra-wrong-places.csv
      label: "Older spectra: pattern strength at the right and 30 wrong places (output)"
    - path: findings/code/lspm-j1614-0906-calcium-sodium/practice-and-twenty-stars.csv
      label: "Practice star with known calcium and 20 random stars (output)"
    - path: findings/code/lspm-j1614-0906-calcium-sodium/fit_metals_and_sunlight.py
      label: "Search step 2: joint fit of metal lines and Sun-like light"
    - path: findings/code/lspm-j1614-0906-calcium-sodium/fetch_desi.py
      label: "Search step 1: downloads the DESI spectra"
    - path: findings/code/lspm-j1614-0906-calcium-sodium/fetch_sdssv.py
      label: "Search step 1: downloads the SDSS-V spectra"
    - path: findings/code/lspm-j1614-0906-calcium-sodium/scan_lines.py
      label: "First scan for lithium and other metals"
    - path: findings/code/lspm-j1614-0906-calcium-sodium/scanlib.py
      label: "Functions shared by the scan"
  repo: null
  data_inputs: "DESI DR1 spectrum from the Warwick white dwarf repository (Swan et al. 2026); 2011 and 2012 spectra of Limoges et al. (2015) from the Montreal White Dwarf Database; CALSPEC model of 18 Sco"
credit:
  observed_by: "DESI collaboration; Limoges et al. (2015); SDSS-V collaboration"
  measured_by: "Derek Gathright, with Claude (Anthropic)"
  found_by: "Derek Gathright, with Claude (Anthropic)"
data:
  survey: "DESI, SDSS-V, Montreal White Dwarf Database, Gaia, Legacy Surveys"
  release: "DESI DR1; SDSS-V DR20; Gaia DR3; Legacy Surveys DR10"
  usage_rules: "Public data. The Warwick repository asks users to cite Swan et al. (2026)."
known_check:
  date: "2027-01-01"
  sources:
    - "Swan et al. (2026), DESI DR1 white dwarfs, arXiv 2609.04314"
    - "Kilic et al. (2026), cool metal-polluted white dwarfs, arXiv 2606.25377 and its Zenodo files"
    - "Montreal White Dwarf Database"
    - "SIMBAD (South African mirror)"
    - "Magnetic surveys of cool white dwarfs: arXiv 2611.06548 and 2301.03959"
    - "OpenAlex and Zenodo searches by name; Skydex findings"
  result: "Every source that gives a type for LSPM J1614+0906 calls it DC (featureless). In Swan et al. (2026) two of six weighted votes leaned towards metals, but the final type is DC. WDJ135901.77+010620.06 is DC in Swan et al. (21 % weight for metals) and the Montreal database. No report of metals was found for either star."
reported_to: "not yet"
---

## Plain-language summary
LSPM J1614+0906 is a cold dead star 91 light-years away. Catalogues call it featureless. Its DESI spectrum seems to show calcium and sodium, and two older spectra hint at the same. Metals sink out of sight in such stars, so they usually mean that rocky material fell in recently.

## Introduction
Cool white dwarfs often show no lines at all (type DC). Weak metal lines can be missed, and moonlight or a neighbour's light can fake them. We searched stars listed as DC for metals, and fitted a free share of Sun-like light at the same time.

## Methods
For each star we fitted smooth curves, Ca II H and K, Ca I 4227, Mg b and Na D, plus a share of the spectrum of the Sun-like star 18 Sco. We repeated each fit with the lines moved to wrong places. This covered 1,838 cool DESI stars listed as DC and 2,664 white dwarfs from SDSS-V DR20. About 9,900 of the SDSS-V stars we selected were not downloaded.

## Results
| Star | Survey | Ca II K (Å) | Ca II H (Å) |
| --- | --- | ---: | ---: |
| LSPM J1614+0906 | DESI | 2.69 ± 0.34 | 1.71 ± 0.34 |
| WDJ135901.77+010620.06 | DESI | 6.9 ± 1.3 | 5.7 ± 1.3 |
| WDJ135901.77+010620.06 | SDSS-V | 8.4 ± 1.0 | 4.0 ± 1.1 |

LSPM J1614+0906 was the only DESI star listed as DC with both calcium lines, Ca I and sodium together. The fit improves by 122 in chi-squared. Two wrong places tried for this star gave 18 and 7, and wrong places across all the stars reached 47 at most.

In the spectra of March 2011 and April 2012 the pattern has 0.55 ± 0.13 of its DESI strength. A spectrum from 2010 is too noisy to tell.

## Discussion
Sun-like light makes up 3 ± 2 % and its magnesium lines are missing. Gaia lists no other star within 28 arcseconds. Gas between the stars is unlikely to be this strong at 28 pc.

Two doubts remain. DESI took only one exposure. In it, Ca II sits near -55 km/s but Ca I and sodium near 0 to +20 km/s. Pressure in the dense atmosphere might shift them, but we did not model that or estimate abundances. One deeper, sharper blue spectrum would settle it.
