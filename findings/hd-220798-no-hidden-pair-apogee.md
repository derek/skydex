---
id: hd-220798-no-hidden-pair-apogee
name: HD 220798
short_description: "Dark 1.3-solar-mass partner of a Sun-like star: infrared spectrum shows no hidden pair of small stars"
claim: "The unseen companion of HD 220798 (Gaia DR4 2436461352756899200, 972-day orbit, about 1.32 Msun if dark) has been reported before, with a hidden inner pair of faint dwarfs left open. A template search of its public APOGEE DR17 spectrum finds no such pair: at most 0.9% of the H-band light at any velocity within 160 km/s, where each of two 0.66 Msun dwarfs should give about 11% and planted pairs of 6.5% each always return at least 6.9%. Three 0.44 Msun dwarfs are also disfavoured. A single ultramassive white dwarf is the likeliest companion; it is a candidate, and a neutron star or two white dwarfs remain possible."
claim_type: new measurement
kind: white-dwarf-binary
uat:
- White dwarf stars
- Compact binary stars
- Astrometric binary stars
- High resolution spectroscopy
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: findings/assets/hd-220798-no-hidden-pair-apogee/cutout.webp
  cutout_label: "DSS2 color (N up, E left)"
  fov_arcsec: 60
  survey: dss2
  figure: findings/assets/hd-220798-no-hidden-pair-apogee/figure.webp
  figure_caption: "Share of the H-band light a K dwarf could give at each velocity: HD 220798, the 95% range of 85 look-alike stars, and a pair planted at +45 and -45 km/s in a look-alike."
coords:
  ra_deg: 351.70537
  dec_deg: -11.72559
  epoch_mjd: 57936.375
identifiers:
- HD 220798
- TIC 49687222
- Gaia DR4 2436461352756899200
- 2MASS J23264932-1143314
summary_rows:
- label: Orbit
  value: "P = 971.9 ± 1.4 d, e = 0.635 ± 0.008, i = 117.4 ± 0.3°"
  dim: "Gaia DR4 AstroSpectroSB1, K = 17.52 ± 0.19 km/s"
- label: Companion mass if dark
  value: "1.32 Msun from velocities, 1.34 from the wobble"
  dim: "star 1.214 Msun; 1.28 to 1.39 for a star of 1.15 to 1.32 Msun"
- label: Two 0.66 Msun dwarfs
  value: "not seen: at most 0.9% of H light"
  dim: "about 11% each expected; planted pairs of 6.5% each return at least 6.9%"
- label: Three 0.44 Msun dwarfs
  value: "disfavoured: at most 1.6% of H light"
  dim: "about 2.8% each expected; planted trios of 2% each return at least 2.6%"
- label: Independent velocity
  value: "APOGEE, 13 October 2019: 45.43 ± 0.03 km/s"
  dim: "predicted from Gaia alone: 45.26 ± 0.15 km/s"
viewer_data:
  plot:
    mode: timeseries
    title: "Hidden K dwarf search in the APOGEE spectrum of HD 220798"
    x_label: Velocity of the hidden star relative to HD 220798 (km/s)
    y_label: Share of the H-band light (%)
    series:
    - label: HD 220798
      color: '#1f5fa8'
      style: line
      points:
      - [-160, 0.12]
      - [-152, 0.24]
      - [-144, 0.29]
      - [-136, 0.21]
      - [-128, 0.06]
      - [-120, 0.01]
      - [-112, -0.08]
      - [-104, -0.22]
      - [-96, -0.09]
      - [-88, 0.13]
      - [-80, 0.10]
      - [-72, 0.01]
      - [-64, -0.10]
      - [-56, -0.08]
      - [-48, -0.05]
      - [-40, -0.26]
      - [-32, -0.45]
      - [-24, -0.52]
      - [-16, -0.54]
      - [-8, -0.60]
      - [0, -0.53]
      - [8, -0.85]
      - [16, -0.30]
      - [24, 0.28]
      - [32, 0.67]
      - [40, 0.65]
      - [48, 0.70]
      - [56, 0.82]
      - [64, 0.68]
      - [72, 0.57]
      - [80, 0.70]
      - [88, 0.74]
      - [96, 0.53]
      - [104, 0.39]
      - [112, 0.47]
      - [120, 0.57]
      - [128, 0.60]
      - [136, 0.70]
      - [144, 0.85]
      - [152, 0.89]
      - [160, 0.88]
    - label: Fake pair planted in a look-alike (6.5% each)
      color: '#c8501e'
      style: line
      points:
      - [-160, 1.55]
      - [-152, 1.54]
      - [-144, 1.68]
      - [-136, 1.83]
      - [-128, 1.93]
      - [-120, 2.11]
      - [-112, 2.40]
      - [-104, 2.64]
      - [-96, 3.13]
      - [-88, 3.80]
      - [-80, 4.31]
      - [-72, 4.79]
      - [-64, 5.57]
      - [-56, 6.66]
      - [-48, 7.64]
      - [-40, 7.43]
      - [-32, 6.17]
      - [-24, 5.13]
      - [-16, 4.98]
      - [-8, 5.27]
      - [0, 8.04]
      - [8, 5.53]
      - [16, 5.13]
      - [24, 5.47]
      - [32, 6.52]
      - [40, 7.75]
      - [48, 7.80]
      - [56, 6.59]
      - [64, 5.38]
      - [72, 4.57]
      - [80, 3.99]
      - [88, 3.41]
      - [96, 2.90]
      - [104, 2.54]
      - [112, 2.25]
      - [120, 1.97]
      - [128, 1.85]
      - [136, 1.82]
      - [144, 1.77]
      - [152, 1.73]
      - [160, 1.74]
    - label: Look-alikes, upper 97.5%
      color: '#8a8a8a'
      style: line
      points:
      - [-160, 0.65]
      - [-152, 0.63]
      - [-144, 0.74]
      - [-136, 0.73]
      - [-128, 0.67]
      - [-120, 0.67]
      - [-112, 0.57]
      - [-104, 0.67]
      - [-96, 0.64]
      - [-88, 0.56]
      - [-80, 0.73]
      - [-72, 0.79]
      - [-64, 0.79]
      - [-56, 0.75]
      - [-48, 0.71]
      - [-40, 0.70]
      - [-32, 0.72]
      - [-24, 0.83]
      - [-16, 1.36]
      - [-8, 1.99]
      - [0, 3.53]
      - [8, 1.89]
      - [16, 1.46]
      - [24, 0.97]
      - [32, 0.75]
      - [40, 0.61]
      - [48, 0.59]
      - [56, 0.65]
      - [64, 0.69]
      - [72, 0.67]
      - [80, 0.66]
      - [88, 0.66]
      - [96, 0.57]
      - [104, 0.69]
      - [112, 0.74]
      - [120, 0.70]
      - [128, 0.62]
      - [136, 0.63]
      - [144, 0.70]
      - [152, 0.74]
      - [160, 0.78]
    - label: Look-alikes, lower 2.5%
      color: '#8a8a8a'
      style: line
      points:
      - [-160, -0.59]
      - [-152, -0.66]
      - [-144, -0.75]
      - [-136, -0.73]
      - [-128, -0.68]
      - [-120, -0.66]
      - [-112, -0.77]
      - [-104, -0.76]
      - [-96, -0.68]
      - [-88, -0.70]
      - [-80, -0.68]
      - [-72, -0.67]
      - [-64, -0.63]
      - [-56, -0.66]
      - [-48, -0.69]
      - [-40, -0.71]
      - [-32, -0.65]
      - [-24, -0.81]
      - [-16, -1.24]
      - [-8, -1.23]
      - [0, -2.36]
      - [8, -1.17]
      - [16, -0.89]
      - [24, -0.63]
      - [32, -0.65]
      - [40, -0.63]
      - [48, -0.65]
      - [56, -0.80]
      - [64, -0.75]
      - [72, -0.81]
      - [80, -0.83]
      - [88, -0.76]
      - [96, -0.81]
      - [104, -0.79]
      - [112, -0.67]
      - [120, -0.58]
      - [128, -0.68]
      - [136, -0.78]
      - [144, -0.78]
      - [152, -0.72]
      - [160, -0.74]
reproduce:
  command: python3 findings/code/hd-220798-no-hidden-pair-apogee/analysis.py
  files:
  - path: findings/code/hd-220798-no-hidden-pair-apogee/analysis.py
    label: "Downloads the spectra, runs the search and the planted tests, solves the masses (numpy, astropy, requests; under a minute)"
  - path: findings/code/hd-220798-no-hidden-pair-apogee/spectra.csv
    label: "The 221 APOGEE DR17 spectra used: target, 170 look-alikes, 24 K and 26 M dwarfs"
  - path: findings/code/hd-220798-no-hidden-pair-apogee/results.json
    label: "Output of analysis.py"
  - path: findings/code/hd-220798-no-hidden-pair-apogee/spectrum_scan.csv
    label: "The curves in the plot"
  - path: findings/code/hd-220798-no-hidden-pair-apogee/README.md
    label: "How the stars were chosen"
  repo: null
  data_inputs: "SDSS DR17 APOGEE aspcapStar spectra; Gaia DR4 nss_two_body_orbit and nss_masses; 2MASS"
credit:
  observed_by: "SDSS-IV APOGEE-2, ESA Gaia"
  measured_by: "Derek Gathright (@derek), with Claude (Anthropic)"
  found_by: "Orbit: Gaia Collaboration, DR3 and DR4. Dark companion reported by the GAMS triage catalogue (Shahaf et al. 2026), Badul (2026) and Mathur (2026). Spectrum search: Derek Gathright (@derek), with Claude (Anthropic)"
data:
  survey: "APOGEE and Gaia"
  release: "SDSS DR17; Gaia DR4"
  usage_rules: "Public archive data"
known_check:
  date: "2026-12-24"
  sources:
  - "SIMBAD (13 references)"
  - "Gaia DR4 GAMS triage catalogue (arXiv:2612.15890)"
  - "Badul 2026 (Zenodo 24905796)"
  - "Mathur 2026 (Zenodo 25361151 and earlier versions)"
  - "eRASS1, GALEX, TOI lists"
  - "arXiv, OpenAlex, web search"
  - "Skydex"
  result: "The companion is known. Mathur (2026) gives about 1.3 Msun and says that a hidden inner pair has not been tested directly. Badul (2026) disfavours an equal pair from the orbit and archival velocities but not three or more faint stars. On Skydex the star is only one row of the ouranos-gaia-dr4-dark-companions code table. We found no published search of a spectrum for the pair. NASA ADS was not checked."
reported_to: "not yet"
---

## Plain-language summary
A Sun-like star 669 light-years away is swung around by something heavier than the Sun that gives no light we can find. It could have been two or three small stars hiding in the glare. We looked for their fingerprints in a public infrared spectrum and found none, which leaves a very heavy white dwarf, the burnt-out core of a star, as the likeliest answer.

## Introduction
Gaia DR4 gives HD 220798 a dark companion of about 1.3 Msun. Earlier notes named the remaining ordinary explanation, a close pair of faint dwarfs, and the test for it: a spectrum searched with cool-star templates. APOGEE took such a spectrum in 2019. In the H band small stars stand out far better than in visible light.

## Methods
We modelled the star's spectrum from 170 APOGEE stars of similar temperature, gravity, metallicity and spin (14 principal components), then fitted K-dwarf and M-dwarf templates to what was left at velocities within 160 km/s. The same search ran on look-alikes left out of the model, and on look-alikes with planted pairs or trios, including pairs broadened to 30 km/s as in a tight, tidally locked orbit.

## Results
| Test | Largest share, HD 220798 | Look-alikes, 95% | Planted fakes, lowest |
|---|---|---|---|
| Two K dwarfs, 6.5% each | 0.9% | 2.2% | 6.9% |
| Same, spinning at 30 km/s | 1.2% | 2.3% | 6.7% |
| Three M dwarfs, 2% each | 1.6% | 1.8% | 2.7% |

Gaia's own limit on the companion's visible light is 1.5%; two 0.66 Msun dwarfs would give about 7.8%.

## Discussion
- **Still open:** one ultramassive white dwarf, a neutron star, two white dwarfs, or four or more very faint stars, which would be hard to fit inside an orbit that closes to 0.96 au.
- **White dwarf or neutron star:** the mass follows the star's mass. With 1.28 ± 0.06 Msun for the star, about half of the range lies above 1.37 Msun.
- **Limits:** one APOGEE visit; expected light shares use typical magnitudes for small stars; the M-dwarf templates are slightly less metal-rich than the star.
- **Decisive check:** a far-ultraviolet spectrum would show a hot white dwarf; GALEX did not cover the star.
