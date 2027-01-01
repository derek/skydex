---
id: hd-197818-dim-double-partner
name: "HD 197818 and Gaia DR4 6861955140133629568"
short_description: "A Sun-like star 120 light-years away with a dim, wide partner that wobbles as if it were two objects"
claim: "Gaia DR4 6861955140133629568 (G = 18.29, absolute G = 15.5, about M9 to L0 from its brightness) shares the parallax and motion of the G1V star HD 197818 at 36.8 pc, 65.7 arcsec or at least 2,417 au away. Gaia DR4 also gives the dim object its own 1,169-day astrometric orbit, which our separate fit to the 65 Gaia visits reproduces. Together they look like a triple: a Sun-like star and a close ultracool pair whose unseen member weighs about 0.04 solar masses or more. No catalogue or paper we could check links the two. No spectrum or sharp image exists yet."
claim_type: "new association of catalogued sources (candidate)"
status: candidate
kind: ultracool-dwarf-companion-candidate
uat:
  - "Wide binary stars"
  - "Substellar companion stars"
  - "Brown dwarfs"
  - "Astrometric binary stars"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutout: "findings/assets/hd-197818-dim-double-partner/cutout.webp"
  cutout_label: "Pan-STARRS DR1 z, zg, g; 2 arcmin; partner circled, HD 197818 saturated below it"
  fov_arcsec: 120
  survey: auto
  blink_surveys: ["ps1", "2mass"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 311.643488
  dec_deg: -17.144973
  epoch_mjd: 57936.375
identifiers:
  - "Gaia DR4 6861955140133629568"
  - "Gaia DR3 6861955140133629568"
  - "HD 197818"
  - "HIP 102521"
  - "Gaia DR4 6861955037050486144"
summary_rows:
  - label: distance match
    value: "27.32 +/- 0.16 and 27.17 +/- 0.01 mas"
    dim: "partner and star, 0.9 sigma apart"
  - label: motion match
    value: "0.21 km/s apart"
    dim: "escape speed there about 0.93 km/s"
  - label: separation
    value: "65.7 arcsec, 2,417 au or more"
    dim: "one lap about 110,000 years"
  - label: partner's own orbit
    value: "1,169 +/- 7 d, e = 0.31, 9.6 mas"
    dim: "Gaia DR4; our fit: chi-square 120 with it, 7,018 without"
  - label: chance pairs
    value: "0.8 expected, 1,385 found"
    dim: "60 to 180 arcsec apart, whole sky, shifted-sky control"
  - label: what it needs
    value: "a spectrum and a sharp image"
    dim: "the two objects would be about 30 mas apart"
reproduce:
  command: "python3 findings/code/hd-197818-dim-double-partner/check_pair_and_orbit.py"
  files:
    - path: findings/code/hd-197818-dim-double-partner/predicted_and_measured.csv
      label: The numbers in the chart
    - path: findings/code/hd-197818-dim-double-partner/check_pair_and_orbit.py
      label: "pair test, orbit fit with and without the awkward visits, weight of the unseen object"
    - path: findings/code/hd-197818-dim-double-partner/gaia_visits.csv
      label: "65 Gaia DR4 visits, averaged per visit"
    - path: findings/code/hd-197818-dim-double-partner/orbit_fits.csv
      label: "Gaia's orbit beside our fits"
    - path: findings/code/hd-197818-dim-double-partner/dim_dwarfs_with_orbits_and_partners.csv
      label: "the seven nearby ultracool dwarfs with a DR4 orbit and a wide partner"
    - path: findings/code/hd-197818-dim-double-partner/chance_test.csv
      label: "real and chance pairs by separation"
    - path: findings/code/hd-197818-dim-double-partner/unlisted_pairs.csv
      label: "264 pairs from the same search not in the lists checked, for follow-up; not claimed here"
  data_inputs: "Gaia DR4 (gaia_source, nss_two_body_orbit, EPOCH_ASTROMETRY), Gaia DR3, CatWISE2020, Pan-STARRS DR1, 2MASS."
credit:
  observed_by: "ESA Gaia; NASA WISE; Pan-STARRS1; 2MASS"
  measured_by: "Gaia DR4 (DPAC) catalogue values; pair search and orbit refit by the discoverer"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic)"
data:
  survey: "Gaia DR4"
  release: "Gaia DR4, December 2026"
  usage_rules: "ESA Gaia archive, open with acknowledgement of ESA/Gaia/DPAC. Pan-STARRS image through CDS hips2fits."
known_check:
  date: "2027-01-01"
  sources:
    - "El-Badry+2021 (full file), SUPERWIDE, Tian+2020, Kervella+2022, GCNS resolved pairs, by Gaia id and position"
    - "WDS, the Multiple Star Catalogue (June 2026), the Ultracool Dwarf Companion Catalogue (Baig+2024)"
    - "SIMBAD copy of 28 October 2026 and the South African mirror"
    - "Skydex, all files searched for both Gaia ids"
    - "Text of eight December 2026 arXiv papers on Gaia DR4 binaries, wide pairs and ultracool dwarfs; web search on the star's name"
  result: "No source pairs the two. SIMBAD lists the partner only as a single star with a parallax and motion. The partner's orbit is itself in Gaia DR4. Gaia DR3 gave the partner 25.25 +/- 0.56 mas, 3.4 sigma off, which is probably why DR3 pair lists left it out. ADS full-text search was not run."
reported_to: not yet
viewer_data:
  plot:
    made_from: {"file": "findings/code/hd-197818-dim-double-partner/predicted_and_measured.csv", "x": "predicted_shift_mas", "y": ["measured_shift_mas"], "err": "err_mas", "by": "visits"}
    mode: "scatter"
    x_label: "Shift the fitted orbit predicts (mas)"
    y_label: "Shift Gaia measured (mas)"
    series:
      - label: "Background star close along the scan"
        style: points
        points:
          [[-6.435, -7.564, 0.503], [-6.409, -6.315, 0.97], [5.079, 5.731, 0.32], [5.039, 4.824, 0.557], [4.945, 5.611, 0.636], [4.905, 4.631, 0.342], [4.809, 4.87, 0.231], [4.769, 4.727, 0.369],
           [0.658, 0.246, 0.393], [0.543, -5.529, 1.049], [-0.859, 0.453, 0.454], [-0.808, -0.655, 0.464], [-0.688, 0.403, 0.881], [-0.638, -0.708, 0.411], [-0.517, 0.412, 0.863], [2.427, 2.969, 0.484],
           [2.476, 1.542, 0.73], [2.593, 2.692, 0.396], [2.642, 1.695, 0.524], [2.759, 3.239, 0.729], [2.807, 1.851, 0.699], [2.272, 2.144, 0.299], [2.233, 1.795, 0.701]]
      - label: "Clean visits"
        style: points
        points:
          [[2.996, 2.751, 0.259], [2.948, 2.81, 0.638], [-3.353, -2.934, 0.37], [-3.372, -2.927, 0.741], [-2.469, -2.465, 0.349], [-5.823, -6.948, 0.646], [-5.828, -5.179, 0.408], [0.494, 0.237, 0.567],
           [0.38, 0.66, 0.485], [8.943, 9.077, 0.505], [8.943, 9.173, 0.399], [-5.114, -6.404, 0.588], [-5.182, -5.135, 0.374], [-5.21, -4.496, 0.404], [-2.151, -2.039, 0.173], [-2.18, -2.328, 0.342],
           [-6.494, -6.562, 0.462], [-6.493, -6.637, 0.613], [-1.784, -2.003, 0.176], [5.376, 4.987, 0.53], [5.394, 5.967, 0.667], [6.92, 6.748, 0.264], [3.22, 3.373, 0.588], [3.187, 2.852, 0.517],
           [-8.747, -8.744, 0.303], [1.379, 1.48, 0.412], [-3.61, -4.028, 0.823], [0.643, 0.344, 0.596], [-3.464, -4.603, 0.542], [7.954, 7.903, 0.297], [7.953, 7.595, 0.367], [-1.534, -1.396, 0.594],
           [8.333, 7.98, 0.579], [5.243, 5.529, 0.168], [-6.825, -5.442, 0.661], [4.291, 3.401, 0.589], [4.362, 3.7, 0.608], [-6.746, -7.148, 0.393], [0.542, 1.688, 0.392], [0.523, -0.63, 0.547],
           [-6.307, -5.8, 0.526], [-6.315, -5.894, 0.779]]
---

## Evidence
- **Same distance, same motion.** The parallaxes agree to 0.9 sigma. The sky motions differ by 0.21 km/s, below the escape speed of about 0.93 km/s.
- **Independent motion.** CatWISE2020, from a different telescope, gives the partner (-64 +/- 5, -61 +/- 5) mas/yr; HD 197818 moves (-65.6, -59.2).
- **Chance is unlikely.** The same whole-sky search with one copy of the sky shifted gives 0.8 pairs at 60 to 180 arcsec, against 1,385 real ones.
- **The orbit is not only in the catalogue.** We refitted Gaia's 65 visits. Chi-square falls from 7,018 to 120, with a period of 1,167 d and eccentricity 0.29. Held-out visits are predicted to 1.0 mas, against 5.0 mas without the orbit. With the visit order shuffled 40 times, no fit came close.
- **The fit finds the star's distance by itself.** It gives 27.14 +/- 0.17 mas; the star has 27.17.
- **The background star is not the cause.** A G = 20.4 star sits 2.4 arcsec away. Leaving out the 23 visits where it lies within 1 arcsec along the scan gives the same orbit (1,169 d, 9.57 mas).

## Measured
- HD 197818: G = 7.53, 27.167 +/- 0.013 mas, radial velocity 43.28 km/s (Gaia DR4).
- Partner: G = 18.29, G - RP = 1.58, J = 13.65, absolute J = 10.8.

## Inferred
- **Type** is a guess from brightness and colour: about M9 to L0.
- **The unseen object.** If the visible one weighs 0.078 to 0.087 solar masses and the other gives no light, the other weighs 0.039 to 0.042 (41 to 44 Jupiters). If it does give light it must be heavier; Gaia's own range is 0.040 to 0.100.
- **Age** comes from the bright star. Published activity ages are 1.9 to 12.4 billion years (95% range), so a 0.04 solar-mass object would be a cool brown dwarf.

## Why it could matter
Gaia DR4 has orbits for 82 nearby ultracool dwarfs in our sample. Seven have a wide partner, and this is the only one beside a star like the Sun and the only one missing from the lists. The bright star gives the age and make-up of the pair, and the orbit gives its weight.

## Confidence
A candidate. The link rests on Gaia DR4 and CatWISE. A radial velocity near 43 km/s and an ultracool spectrum for the partner would support it; a different velocity would rule it out.
