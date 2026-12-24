---
id: gaia-dr4-contact-binary-sb1-diluted-speeds
name: "Gaia DR4 single-lined orbits of contact binaries run too slow"
short_description: "Touching star pairs that Gaia DR4 read as one star have speeds, and partner masses, listed too low"
claim: "For 10 contact binaries with a Gaia DR4 EclipsingSpectroSB1 solution and a double-lined ground orbit (none on ESA's swap or reject lists), the DR4 primary velocity semi-amplitude is a median 0.59 (95% 0.48-0.83) of the ground value, against 1.05 (0.97-1.14) for 12 contact binaries in the DR4 double-lined channel. Refits of the public DR4 epoch RVS spectra of four contact binaries (three from this sample, plus XZ Leo, which is on the swap list) recover the ground scale when two stars are fitted, and the DR4 scale when one is. DR4 lists 739 contact binaries in the single-lined channel, 553 of them on neither list; how large the bias is in each one is not known."
claim_type: catalogue audit
kind: catalogue-systematic-check
uat:
  - "Eclipsing binary stars"
  - "Contact binary stars"
  - "Spectroscopic binary stars"
  - "Radial velocity"
  - "Catalogs"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: figure
identifiers:
  - "Gaia DR4 nss EclipsingSpectroSB1"
  - "Gaia DR4 622859597535110016"
  - "XZ Leo"
  - "HIP 49204"
  - "TIC 337710543"
images:
  figure: findings/assets/gaia-dr4-contact-binary-sb1-diluted-speeds/figure.webp
  figure_caption: "Gaia DR4 primary velocity semi-amplitude divided by the ground-based value (SB9), by binary shape and DR4 channel. Systems on ESA's component-swap or reject lists are left out."
summary_rows:
  - label: contact, single-lined in DR4
    value: "median 0.59"
    dim: "95% 0.48-0.83; n = 10, 8 below 0.85"
  - label: contact, double-lined in DR4
    value: "median 1.05"
    dim: "95% 0.97-1.14; n = 12"
  - label: detached, one line from the ground
    value: "median 0.97"
    dim: "95% 0.90-1.00; n = 18"
  - label: XZ Leo companion mass
    value: "0.09 listed, 0.76 refit"
    dim: "refit 0.66-0.91 Msun; ground 0.61 +/- 0.02; part of the gap is ESA's known swap"
  - label: DR4 rows concerned
    value: "739"
    dim: "91 on the swap list, 95 on the reject list, 553 on neither"
reproduce:
  command: "python3 findings/code/gaia-dr4-contact-binary-sb1-diluted-speeds/hunt_code.py"
  files:
    - path: findings/code/gaia-dr4-contact-binary-sb1-diluted-speeds/hunt_code.py
      label: "Every analysis cell in order (a notebook export: queries, catalogue comparison, refits, figures; it needs the public inputs below)"
    - path: findings/code/gaia-dr4-contact-binary-sb1-diluted-speeds/twostar.py
      label: "Two-star fit to DR4 epoch RVS spectra on a circular orbit"
    - path: findings/code/gaia-dr4-contact-binary-sb1-diluted-speeds/gaia_vs_ground_103_pairs.csv
      label: "103 DR4 eclipsing-spectroscopic orbits matched to SB9, with swap and reject flags"
    - path: findings/code/gaia-dr4-contact-binary-sb1-diluted-speeds/touching_pairs_seen_as_one_star.csv
      label: "The 739 contact binaries in the DR4 single-lined channel, with flags"
    - path: findings/code/gaia-dr4-contact-binary-sb1-diluted-speeds/two_star_fits.csv
      label: "One-star and two-star fits of four systems"
    - path: findings/code/gaia-dr4-contact-binary-sb1-diluted-speeds/xz_leo_visits.csv
      label: "XZ Leo visit times, phases and fitted velocities"
    - path: findings/code/gaia-dr4-contact-binary-sb1-diluted-speeds/xz_leo_speed_draws.csv
      label: "Resampled velocity amplitudes for XZ Leo"
  repo: null
  data_inputs: "ESA Gaia archive (DR4 eclipsing-spectroscopic orbits, nss_masses, EPOCH_SPECTRUM_RVS); ESA DR4 known-issue lists (component swaps, rejects); SB9 via VizieR; TESS light curves of TIC 337710543 (MAST)"
credit:
  observed_by: "ESA Gaia / DPAC; NASA TESS; the observers of the SB9 orbits, including Rucinski & Lu 1999 for XZ Leo"
  measured_by: "Derek Gathright with Claude (comparison and refits); Gaia DPAC (DR4 orbits)"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic)"
data:
  survey: "Gaia DR4 + SB9 + TESS"
  release: "Gaia DR4 (Dec 2026)"
  usage_rules: "Public data"
known_check:
  date: "2026-12-24"
  sources:
    - "Damerdji et al. 2026, arXiv:2612.07386 (stars with fewer than 10 double-lined readings go to the single-line channel)"
    - "ESA Gaia DR4 known-issues page (560 rejects, 686 component swaps; does not mention diluted velocities)"
    - "Skydex grep, including gaia-dr4-eb-mass-ratio-calibration and gaia-dr4-sb1-impossible-orbits"
    - "Zenodo, arXiv titles, web search, SIMBAD (IDIA mirror)"
  result: "The single-line fallback is documented, and the swap that affects XZ Leo is on ESA's list. No report was found that measures how low the resulting speeds are for contact binaries. XZ Leo itself is a well-studied binary."
reported_to: "Star Hunter (starhunter.fun/result/222), 2026-12-24"
---

## Evidence
- Sample: 103 DR4 eclipsing-spectroscopic orbits matched to SB9 with periods within 1%. Contact means both fill factors at least 0.99. Systems on ESA's swap or reject lists were removed before the medians.
- Contact systems in the single-lined channel differ from contact systems in the double-lined channel (Mann-Whitney p = 0.0004) and from detached single-lined ones (p = 0.0007).
- Detached single-lined systems with one line from the ground agree (median 0.97, n = 18). Seven detached systems with two lines from the ground also run low (0.59, 95% 0.54-0.97), as line blending would predict.
- XZ Leo, 19 DR4 visit spectra on a TESS clock: chi2 10,037 with no motion, 9,699 for one moving star, 9,084 for two (33,364 pixels). With visit order shuffled, the best of 60 two-star fits gives 9,894.

| System | DR4 K1 | One-star fit | Two-star fit K1, K2 | Ground K1, K2 (km/s) |
| --- | --- | --- | --- | --- |
| XZ Leo | 20.5 (47.7 unswapped) | 50 | 105, 261 | 91, 263 |
| HIP 117317 | 27.7 | 28 | 65, 231 | 48, 245 |
| HIP 90972 | 19.5 | 19 | 52, 207 | 53, 211 |
| HIP 23433 | 25.2 | 28 | 47, 200 | 42, 209 |

## Measured
- The one-star fits land near the DR4 values, and the two-star fits land near the ground values, without using the ground speeds.
- DR4 companion masses for nine of these contact systems are a median 0.59 of the expected value (range 0.31-1.17).
- XZ Leo refit: K1 105 (102-108) and K2 261 (250-269) km/s, masses 1.91 (1.56-2.34) and 0.76 (0.66-0.91) Msun.

## Inferred
Broad lines of the two stars overlap in the RVS band. Read as one star, the blend moves less than the primary does, so the amplitude and the companion mass come out low.

## Confidence
The bias in this sample is well measured, but the sample is small and bright. Compared with photometric mass ratios, the whole clean sample shows only a weak shift (median 0.93, wide scatter), so 0.59 must not be used as a correction. The split between the two stars is imperfect in the refits (HIP 117317 K1 is 35% high). AI agreement is not independent confirmation.

## Left out
Systems on ESA's lists, except XZ Leo, which is used as a worked example with its swap undone.

## Open questions
- Refitting more of the 553 unlisted systems with two stars would show how the bias depends on mass ratio and line width.

## Reproduce
The notebook export lists every step; twostar.py holds the spectrum fit.

## Corrections
