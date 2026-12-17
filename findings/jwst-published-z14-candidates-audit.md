---
id: jwst-published-z14-candidates-audit
name: "Audit of 32 published z > 14.5 JWST galaxy candidates"
short_description: "Re-checking 32 claimed record-distance galaxies with newer JWST data: 3 ruled out, 5 weakened, 2 still standing"
claim: "A pre-registered re-test of all 32 published JWST dropout candidates with z_phot > 14.5 (McLeod+2026, Castellano+2025, MIDIS, GLIMPSE, VENUS, JADES DR5) against later public NIRSpec spectra and NIRCam/MIRI imaging rules out 3 (COSMOS_35731 at z ~ 3.6, COSMOS_76919 and COSMOS_31168 by light blueward of the break), weakens 5, leaves 2 passing two weak tests (CEERS_17384, JADES-184202) and 22 untestable with public data. No candidate is upgraded; a companion new-area search failed its benchmark gate and is reported as unmeasured, not as a null."
claim_type: null-result
kind: high-z-galaxy-candidate-audit
uat:
  - "High-redshift galaxies"
  - "Lyman-break galaxies"
  - "James Webb Space Telescope"
moving: false
hunt: redshift-frontier-z14

discoverer: "Derek Gathright (@derek)"
discovered_date: "2026-12-17"

viewer: data-plot

images:
  cutout: null
  fov_arcsec: 12
  survey: auto

coords:
  ra_deg: 150.133571
  dec_deg: 2.271020

identifiers:
  - "COSMOS_35731 (Castellano+2025)"
  - "CAPERS cos04 6368_39810"

summary_rows:
  - label: candidates audited
    value: "32"
    dim: "published z_phot > 14.5, de-duplicated at 0.3\""
  - label: ruled out
    value: "3"
    dim: "COSMOS_35731, COSMOS_76919, COSMOS_31168 (NIRSpec)"
  - label: weakened
    value: "5"
    dim: "faint blue light, offset spectrum, apparent motion"
  - label: still standing
    value: "2"
    dim: "CEERS_17384, JADES-184202 (weak tests only)"
  - label: not testable
    value: "22"
    dim: "no new public data; 2 spectra private to 2027"

viewer_data:
  plot:
    mode: spectrum
    x_label: "Observed wavelength (micron)"
    y_label: "Flux density (uJy)"
    highlight_x: [2.262, 2.330, 3.054]
    series:
      - label: "COSMOS_35731, CAPERS NIRSpec PRISM (DJA v4.4); lines = H-beta, [OIII], H-alpha at z = 3.65"
        points: [[0.6067, 0.00151, 0.00659], [0.6195, 0.00766, 0.00603], [0.6331, 0.0107, 0.00577], [0.6476, 0.00942, 0.00561], [0.663, 0.00345, 0.00496], [0.6794, 0.00727, 0.00454], [0.697, 0.0125, 0.00424], [0.7158, 0.01414, 0.0038], [0.736, 0.0037, 0.00383], [0.7576, 0.00587, 0.00369], [0.781, 0.00201, 0.00346], [0.8061, -0.00356, 0.00364], [0.8332, 0.0062, 0.00363], [0.8624, 0.01054, 0.00337], [0.8939, 0.00842, 0.00357], [0.9279, 0.00896, 0.00382], [0.9644, 0.00592, 0.00371], [1.0036, 0.00062, 0.00334], [1.0456, 0.00889, 0.00339], [1.0903, 0.00073, 0.00325], [1.1376, 0.00258, 0.003], [1.1873, 0.01017, 0.00295], [1.2393, 0.00064, 0.00304], [1.2931, 0.00999, 0.00323], [1.3485, 0.00576, 0.00321], [1.405, 0.01357, 0.00324], [1.4624, 0.00421, 0.00353], [1.5202, 0.00787, 0.00348], [1.5782, 0.00825, 0.00375], [1.6361, 0.0008, 0.00381], [1.6937, 0.00566, 0.00404], [1.7509, 0.01332, 0.00391], [1.8075, 0.01132, 0.0037], [1.8634, 0.01475, 0.00382], [1.9185, 0.00277, 0.004], [1.9728, 0.00698, 0.00378], [2.0264, 0.00687, 0.00381], [2.079, 0.00601, 0.00393], [2.1309, 0.0056, 0.00404], [2.1818, 0.00604, 0.00386], [2.232, 0.01586, 0.004], [2.2813, 0.03271, 0.00432], [2.3299, 0.04775, 0.00438], [2.3776, 0.01481, 0.004], [2.4246, 0.01967, 0.004], [2.4709, 0.01939, 0.00408], [2.5165, 0.01119, 0.00449], [2.5614, 0.01079, 0.00389], [2.6056, 0.01184, 0.00398], [2.6491, 0.01602, 0.00426], [2.6921, 0.01563, 0.00411], [2.7344, 0.02676, 0.00428], [2.7761, 0.01101, 0.00426], [2.8173, 0.01383, 0.0046], [2.858, 0.0214, 0.00428], [2.8981, 0.01825, 0.00438], [2.9377, 0.02842, 0.00465], [2.9768, 0.01957, 0.00456], [3.0154, 0.03143, 0.00457], [3.0535, 0.27033, 0.00585], [3.0912, 0.05237, 0.00509], [3.1285, 0.02754, 0.00489], [3.1653, 0.02666, 0.00513], [3.2018, 0.01793, 0.00493], [3.2378, 0.01826, 0.0053], [3.2734, 0.0291, 0.00512], [3.3087, 0.01808, 0.00546], [3.3436, 0.02568, 0.00497], [3.3781, 0.02748, 0.00527], [3.4123, 0.01775, 0.00566], [3.4461, 0.02472, 0.00577], [3.4796, 0.03098, 0.00567], [3.5128, 0.02969, 0.0059], [3.5457, 0.0205, 0.00599], [3.5783, 0.02209, 0.00612], [3.6105, 0.02687, 0.00622], [3.6425, 0.02702, 0.00645], [3.6742, 0.02745, 0.0065], [3.7056, 0.03025, 0.00663], [3.7368, 0.02296, 0.00713], [3.7677, 0.03312, 0.00701], [3.7983, 0.02158, 0.00686], [3.8287, 0.03324, 0.00706], [3.8588, 0.02471, 0.00799], [3.8887, 0.02737, 0.00809], [3.9183, 0.03712, 0.00864], [3.9478, 0.01985, 0.00806], [3.977, 0.02558, 0.00824], [4.0059, 0.03295, 0.00866], [4.0347, 0.03092, 0.00843], [4.0632, 0.03198, 0.00883], [4.0915, 0.0343, 0.00929], [4.1197, 0.04209, 0.00944], [4.1476, 0.02822, 0.00901], [4.1753, 0.01536, 0.00923], [4.2029, 0.04304, 0.01009], [4.2302, 0.03632, 0.00995], [4.2574, 0.039, 0.00982], [4.2843, 0.04256, 0.0109], [4.3111, 0.0268, 0.01088], [4.3377, 0.03775, 0.01129], [4.3642, 0.01364, 0.01109], [4.3905, 0.02515, 0.01129], [4.4166, 0.02276, 0.0119], [4.4425, 0.04327, 0.01219], [4.4683, 0.03763, 0.01169], [4.4939, 0.02327, 0.01224], [4.5194, 0.0412, 0.01291], [4.5447, 0.03495, 0.01283], [4.5699, 0.0512, 0.01312], [4.5949, 0.02425, 0.01419], [4.6198, 0.02341, 0.01467], [4.6445, 0.02639, 0.01427], [4.6691, 0.05496, 0.01463], [4.6935, -2e-05, 0.01541], [4.7178, 0.03986, 0.01467], [4.742, 0.04614, 0.01547], [4.766, 0.02807, 0.01586], [4.7899, 0.04689, 0.01653], [4.8137, 0.02447, 0.01638], [4.8373, 7e-05, 0.01647], [4.8609, 0.05062, 0.0174], [4.8843, 0.04114, 0.0182], [4.9075, 0.04136, 0.01891], [4.9307, 0.0343, 0.01874], [4.9537, 0.01466, 0.01877], [4.9766, 0.05365, 0.01966], [4.9994, 0.04493, 0.01965], [5.0221, 0.06771, 0.02048], [5.0447, 0.20914, 0.02177], [5.0671, 0.01281, 0.02169], [5.0895, 0.09343, 0.02254], [5.1117, 0.01997, 0.02193], [5.1339, 0.03578, 0.02316], [5.1559, 0.01714, 0.02387], [5.1778, 0.01925, 0.02445], [5.1997, 0.05035, 0.02584], [5.2214, 0.12466, 0.02662], [5.243, -0.00899, 0.02641], [5.2645, 0.02539, 0.02707], [5.2859, 0.0168, 0.02894]]

reproduce:
  command: "python3 findings/code/jwst-published-z14-candidates-audit/reproduce.py"
  files:
    - path: findings/code/jwst-published-z14-candidates-audit/candidate_status.csv
      label: Status of every candidate and benchmark, with each test's numbers
    - path: findings/code/jwst-published-z14-candidates-audit/frozen_candidate_list.csv
      label: Frozen input list (positions, published z, papers)
    - path: findings/code/jwst-published-z14-candidates-audit/nirspec_tests.csv
      label: NIRSpec PRISM break and line tests
    - path: findings/code/jwst-published-z14-candidates-audit/measure_cutouts.py
      label: Forced photometry and astrometry on public i2d cutouts
    - path: findings/code/jwst-published-z14-candidates-audit/PREREG.md
      label: Pre-registered plan with dated amendments (changes after seeing data are listed)
    - path: findings/code/jwst-published-z14-candidates-audit/reproduce.py
      label: Recounts the headline numbers from the status table
  repo: null
  data_inputs: "MAST JWST stage-3 i2d images read from the STScI public S3 bucket (stpubdata); DJA NIRSpec merged table v4.4 and spectra (s3://msaexp-nirspec/extractions); NIRSpec MSA plan files from MAST"

credit:
  observed_by: "JWST programmes incl. PRIMER (1837), COSMOS-3D, CAPERS (6368), CEERS, JADES (1180/1210/1286/1287), MIDIS, GLIMPSE, VENUS; candidates from McLeod+2026, Castellano+2025, Perez-Gonzalez+2025, Kokorev+2026, GLIMPSE (arXiv:2411.13640), JADES DR5"
  measured_by: "Derek Gathright with Claude (AI-assisted analysis; not human peer-reviewed)"
  found_by: "Candidates found by the cited teams; this entry only re-tests them"

data:
  survey: "JWST NIRCam, MIRI, NIRSpec (public MAST data, DJA)"
  release: "Public MAST data as of 17 Dec 2026; DJA NIRSpec v4.4"
  usage_rules: "Public archival data; cite the programmes and DJA."

known_check:
  date: "2026-12-17"
  sources:
    - "Skydex jwst-38-fields-z14-frontier-null and jwst-dja-roman-p1084-z14-frontier-null"
    - "arXiv literature: 2505.11263, 2405.18485, 2604.16666, 2504.05893, 2503.15594, 2612.02562, 2411.13640, 2601.15959, 2604.23668, 2608.07461, 2609.28257"
    - "NED (answered); SIMBAD CDS and Harvard mirror did not answer on 17 Dec (unmeasured)"
    - "DJA NIRSpec v4.4 table; MAST NIRSpec MSA plans"
  result: "All 32 objects are published candidates; this entry adds no new object. Earlier Skydex entries searched new area and did not re-test this list."

reported_to: "not yet"
---

## Plain-language summary
Thirty-two faint smudges in JWST images have been put forward as galaxies even farther away than the current record holder, MoM-z14. We re-checked every one with JWST data taken or released since: three turn out to be ordinary, much closer galaxies, five look shakier, two survive the few checks possible, and most cannot be tested yet.

## Introduction
Beyond z ~ 14.44, galaxies are found only as "dropouts" that vanish in blue filters, and every z > 15 dropout checked with a spectrum so far has turned out to be a closer dusty or line-bright galaxy or a cold brown dwarf. No one had re-tested the full published list against later public data.

## Methods
We froze the list (32 candidates, 5 benchmarks) before opening new data, then applied pre-registered tests: NIRSpec PRISM spectra from DJA v4.4 (light blueward of the break at S/N >= 5 or two emission lines at one z < 8 rule out), forced 0.15" photometry in every bluer NIRCam filter, MIRI brightness, and sky motion against bright neighbours. Benchmarks behaved as follows: the JADES-GS-z14-0 spectrum is supported (break at z 14.67) and CEERS-93316 is rejected (z 4.87). The photometric blue test wrongly flags GS-z14-0 because of its close neighbour, so photometry alone only weakens. Variability proved unusable (image-alignment offsets), and the motion test could not recover the known moving brown dwarf Capotauro (too faint). Those limits are listed in the plan's dated amendments.

## Results
COSMOS_35731 shows H-alpha, [OIII] and H-beta at z = 3.65 (plot). COSMOS_76919 has strong light blueward of its supposed break (S/N 16.6). COSMOS_31168 has blue light at S/N 5.2, just over the limit. Weakened: CEERS_15937 (blue S/N 4.2 in its spectrum), COSMOS_107923 (the only spectrum, 0.49" away, is a z ~ 5.2 neighbour), COSMOS_84213 and JADES-GN_9538 (3-4 sigma light in one blue filter), and JADES-107441 (apparent motion 31 +/- 18 mas/yr). CEERS_17384 and JADES-184202 pass the blue-light and motion tests.

## Discussion
"Still standing" here means only that two weak tests found nothing; it is not support for z > 14.5. Most MIDIS, PAN, GLIMPSE and JADES DR5 objects have no new public data, and the NIRSpec spectra of JADES-1171483 and JADES-184202 (GO-7729, GO-9016) stay private until 2027: those are the decisive next tests. Our companion search of new area failed its benchmark gate (it rejected MoM-z14 with a too-flexible low-redshift model), so no new-area limit is claimed.
