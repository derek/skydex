---
id: ed-2-stream-bh3-new-members-speed-gradient
name: "Faint stars of ED-2, the stream of the black hole Gaia BH3: 87 stars not in earlier lists and a smooth change of speed"
short_description: "About 80 more faint stars seem to share the path of the black hole Gaia BH3, with speeds that change smoothly."
claim: "ED-2 is a known, very metal-poor stellar stream that holds the 33-solar-mass black hole Gaia BH3. In DESI DR1, 59 stars 1 to 5 kpc from the Sun follow one speed model that changes linearly with place; 2.6 are expected by chance, and 46 are not in the published member lists we could check. That model, with only distance left free, then picks out 43 SDSS stars that are not in DESI; altered versions of it pick out 4 to 5. Of these, 41 are not in the lists. The stream's outward speed changes by -6.3 +- 0.5 km/s per kpc along the direction of the Galaxy's spin. All are candidates until others check them."
claim_type: "measurement: candidate members and speed gradient of a known stellar stream"
kind: stellar-stream
uat:
- Stellar streams
- Stellar kinematics
- Milky Way stellar halo
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: '2027-01-01'
status: candidate
coords:
  ra_deg: 178.8346
  dec_deg: 56.08548
viewer: data-plot
images:
  cutout: null
identifiers:
- ED-2 stream
- Gaia BH3
- Gaia DR3 841851458743736064
summary_rows:
- label: DESI, 1 to 5 kpc
  value: "59 stars on one speed model"
  dim: "2.6 expected by chance; 46 not in earlier lists"
- label: SDSS, no star in common
  value: "43 stars match the same model"
  dim: "4, 4 and 5 for altered models; 41 not in earlier lists"
- label: Change of outward speed
  value: "-6.3 +- 0.5 km/s per kpc"
  dim: "along the direction of the Galaxy's spin"
- label: Iron
  value: "median [Fe/H] -2.29"
  dim: "without choosing on iron; neighbours in speed -1.72"
- label: Gaia BH3
  value: "1.6 km/s from the stream's speed at its own place"
  dim: "and 6 +- 8 pc from the middle of the stream's thin sheet"
reproduce:
  command: python3 findings/code/ed-2-stream-bh3-new-members-speed-gradient/recount.py
  files:
  - path: findings/code/ed-2-stream-bh3-new-members-speed-gradient/speeds-chart.csv
    label: The numbers in the chart
  - path: findings/code/ed-2-stream-bh3-new-members-speed-gradient/recount.py
    label: Recounts the stars and refits the change of speed
  - path: findings/code/ed-2-stream-bh3-new-members-speed-gradient/desi.csv
    label: DESI stars on the stream, and the comparison stars
  - path: findings/code/ed-2-stream-bh3-new-members-speed-gradient/sdss.csv
    label: SDSS stars for the real and the altered models
  - path: findings/code/ed-2-stream-bh3-new-members-speed-gradient/near-sun.csv
    label: Stream stars within 2 kpc in Gaia DR4, with their height from the sheet
  - path: findings/code/ed-2-stream-bh3-new-members-speed-gradient/README.md
    label: Columns and the speed model
  repo: null
  data_inputs: "DESI DR1 Milky Way Survey; SPDist (VizieR I/370); SpecDis (VizieR J/AJ/170/171); SDSS stellar parameters; Gaia DR3 and DR4."
credit:
  observed_by: "DESI; SDSS; Gaia (ESA)"
  found_by: "The stream: Dodd and others 2023 (arXiv:2206.11248), Balbinot and others 2023 (arXiv:2306.02756). The link with Gaia BH3: Balbinot and others 2024 (arXiv:2404.11604). First DESI members: Kim and others 2025 (arXiv:2504.20327). The further stars and the speed gradient: @derek, with Claude."
data:
  survey: "DESI DR1; SDSS; Gaia DR3 and DR4"
  release: "DESI Data Release 1; SDSS SEGUE spectra; Gaia Data Releases 3 and 4"
  usage_rules: "Public data, with credit to each survey. DESI DR1 is CC BY 4.0. Gaia: ESA Gaia mission, processed by DPAC."
known_check:
  date: '2027-01-01'
  sources:
  - "Dodd and others 2023: full table (VizieR J/A+A/670/L2), 2 of our DESI stars"
  - "Balbinot and others 2023: star numbers printed in the paper"
  - "Kim and others 2025: Cluster E table (Zenodo 15068958), 13 of our DESI stars"
  - "Ceccarelli and others 2024 and 2025 (VizieR J/A+A/684/A37, J/A+A/704/A180): none"
  - "SIMBAD: 25 of the stars have entries, none in a paper on ED-2 by its title; one is in Lovdal and others 2022 on groups near the Sun"
  - "Skydex: search for all star numbers, none; web and arXiv searches"
  result: "The stream and its link with Gaia BH3 are known. 87 of the 102 stars are in none of the member lists checked. Marin Pina and others 2026 (arXiv:2604.24874) say the stream's fainter stars near the Sun are missing for lack of measured speeds."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/ed-2-stream-bh3-new-members-speed-gradient/speeds-chart.csv", "x": "y_kpc", "y": ["new", "listed"], "line": ["fit"]}
    mode: "scatter"
    x_label: "Place along the Galaxy's spin (kpc)"
    y_label: "Outward speed, corrected to one place (km/s)"
    series:
      - label: "Not in earlier lists"
        style: points
        points:
          [[-2.79, -99.4], [-1.82, -105], [-1.69, -113.8], [-1.42, -109.9], [-1.39, -112.7], [-1.33, -113.2], [-1.08, -114.9], [-1.01, -108.2],
           [-0.87, -117.5], [-0.8, -108.7], [-0.52, -129.6], [-0.15, -121], [-0.14, -121.9], [-0.12, -120.1], [-0.03, -119.2], [0.01, -132.7],
           [0.05, -126.4], [0.06, -112.1], [0.19, -119.4], [0.2, -122.1], [0.29, -122.5], [0.45, -131.3], [0.49, -126.3], [0.5, -135.4],
           [0.74, -128.4], [0.76, -126.3], [0.76, -126], [0.77, -126.4], [0.89, -131.9], [1.1, -133.1], [1.15, -134], [1.51, -131.1],
           [1.57, -131], [1.72, -134.1], [1.85, -130.1], [2.04, -130], [2.18, -137.2], [2.5, -130.1], [2.64, -140.3], [2.8, -141.2],
           [2.99, -134.7], [3, -142.9], [3.26, -144.1], [3.3, -137], [3.5, -146.6], [3.67, -134.7]]
      - label: "In earlier lists"
        style: points
        points:
          [[-0.82, -110.1], [-0.11, -122.7], [0.21, -126.8], [0.39, -109.9], [0.44, -128.7], [0.45, -130.5], [0.49, -121.4], [0.62, -126.1],
           [0.77, -128.8], [0.82, -122.8], [1.19, -133.2], [1.37, -133.4], [1.84, -129.4]]
      - label: "Straight-line fit"
        style: line
        points:
          [[-2.79, -104], [-1.82, -110.2], [-1.42, -112.6], [-1.08, -114.8], [-1.01, -115.2], [-0.87, -116.1], [-0.8, -116.5], [-0.52, -118.3],
           [-0.15, -120.6], [-0.14, -120.7], [-0.12, -120.8], [-0.11, -120.9], [-0.03, -121.4], [0.05, -121.8], [0.06, -121.9], [0.19, -122.7],
           [0.21, -122.9], [0.44, -124.3], [0.45, -124.4], [0.49, -124.6], [0.5, -124.7], [0.62, -125.4], [0.74, -126.2], [0.76, -126.3],
           [0.77, -126.3], [0.77, -126.4], [0.89, -127.1], [1.1, -128.4], [1.15, -128.8], [1.19, -129], [1.37, -130.1], [1.57, -131.4],
           [1.72, -132.3], [1.84, -133.1], [1.85, -133.1], [2.99, -140.3], [3, -140.4], [3.26, -142], [3.3, -142.2], [3.5, -143.5],
           [3.67, -144.5]]
---

## Plain-language summary

Gaia BH3 is a quiet black hole, 33 times as heavy as the Sun. It travels with a stream of very old stars called ED-2, probably the remains of a torn-apart star cluster. Earlier lists of the stream hold mostly bright stars close to us.

**We found about 80 more stars that seem to belong, most of them faint.** Two surveys with different stars show them. Their speeds shift smoothly from one side of the stream to the other. That shift can help to trace the path of the cluster, and of the black hole.

No astronomer has checked this result.

## Results

| Distance from the Sun | DESI stars on the model | Expected by chance |
|---|--:|--:|
| 1 to 2 kpc | **20** | 0.3 |
| 2 to 3 kpc | **18** | 0.4 |
| 3 to 4 kpc | **14** | 0.7 |
| 4 to 5 kpc | 7 | 1.1 |
| 5 to 6 kpc | 4 | 1.7 |
| 6 to 8 kpc | 4 | 2.8 |

| Change per kpc (km/s) | Outward speed | Around | Up |
|---|--:|--:|--:|
| Along the Galaxy's spin | **-6.3 +- 0.5** | +5.1 +- 1.2 | +3.8 +- 0.8 |
| Away from the disc | +6.2 +- 1.5 | +11.2 +- 2.3 | +1.3 +- 1.3 |
| Toward the Galaxy's centre | +2.1 +- 2.8 | -15.1 +- 2.6 | -2.8 +- 1.4 |

## Near the Sun and the black hole (Gaia DR4)

Balbinot and others (2023) showed that the stream looks like a pancake here. Gaia DR4 shows that the black hole lies on it.

| Test | Result |
|---|---|
| Stars with measured speeds within 2 kpc | 64 besides Gaia BH3; 0 in three mirrored models |
| Gaia BH3 against the stream's speed at its place | 1.6 km/s apart, about the size of the error |
| Sheet fitted to 43 of these stars, without BH3 | half lie within 51 pc; BH3 is 6 +- 8 pc from its middle |
| Stars picked without any measured speed | 51 of 82 within 100 pc of the sheet; ordinary fast stars, 17% |

About a quarter of the stars picked without a speed are chance matches.

Sixteen more of these stars have orbits in Gaia DR4. Gaia's upper limits for their partners stay at or below 1.6 Suns, so none looks like a second black hole.

## Methods

- **Stars.** DESI DR1 stars with good spectra, Gaia DR3 motions and SPDist distances, [Fe/H] -2.65 to -1.85.
- **Model.** A clump seen in speed, fitted with a straight-line change in three directions. Members lie within 2.5 widths.
- **Chance.** Stars 5 to 9 widths away, scaled to the same volume.
- **SDSS.** For 9,545 iron-poor stars not in DESI, the DESI model predicts speed and sky motion. Distance is left free, and must then suit the star's brightness and colour.

## Tests

| Test | Outcome |
|---|---|
| SDSS with the out or up speed of the model reversed | 4 and 4 stars, against 43 |
| SDSS with motions swapped between neighbours, ten times | 5.2 stars on average |
| Iron, without choosing on it | 55 of 56 stars within 4 kpc below -1.8 |
| Outward slope from a plain box in speed, no slope assumed | -5.1 km/s per kpc |
| Gaia DR4 motions | 59 of 59 still match |
| Gaia DR4 parallaxes | 0.461 +- 0.006 mas, 0.469 expected |
| Second DESI distance list | slopes -7.3, +7.2, +8.1: same signs, the last twice as large |

## What speaks against it

- **The stream is known.** New here are the further stars and the speed gradient.
- **Beyond 5 kpc the signal fades** into the ordinary halo.
- **Some are chance stars:** about 3 in DESI and 5 in SDSS. We can't say which.
- The model was fitted to the DESI stars it selects, so the widths are slightly too small. The SDSS count doesn't have this problem.
- SDSS parallaxes put its stars about 6 percent closer than the model does.
- A simple simulated stream from Gaia BH3's orbit gives an outward slope of -6.9 km/s per kpc. Its speeds differ from the stars by 8 to 11 km/s.

## What would settle it

Detailed chemistry of the brighter new stars, such as Gaia DR3 841851458743736064 (G 16.7, [Fe/H] -2.46). Stars from one cluster should share one iron value.

Made with AI help. No journal has reviewed it.
