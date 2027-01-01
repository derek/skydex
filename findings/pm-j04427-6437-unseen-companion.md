---
id: pm-j04427-6437-unseen-companion
name: "PM J04427+6437 (Gaia DR4 482014593263080320)"
short_description: "A nearby red dwarf swung round every day by an unseen 0.58-Sun companion, beside a quiet twin"
claim: "PM J04427+6437, an early M dwarf 46.2 pc away in the known wide pair WDS 04430+6438, is a single-lined close binary with a period of 0.95087 d. Sixty Gaia DR4 radial velocities give a circular orbit with K = 109.5 +/- 2.0 km/s. Gaia's epoch astrometry independently shows a wobble at the same period, with the size and phase the velocities predict. Together they give a tilt of 67 +/- 3 degrees and a companion of about 0.58 +/- 0.03 solar masses that adds less than 6% of the G-band light. The companion is probably a cool white dwarf. Its near-twin PM J04429+6438 shows neither signal. No spectrum beyond Gaia's has been checked."
claim_type: "new close binary with an unseen companion (candidate)"
status: candidate
kind: white-dwarf-binary-candidate
uat:
  - "Close binary stars"
  - "White dwarf stars"
  - "M dwarf stars"
  - "Wide binary stars"
  - "Astrometric binary stars"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutout: "findings/assets/pm-j04427-6437-unseen-companion/cutout.webp"
  cutout_label: "Pan-STARRS DR1 z, zg, g; 2 arcmin; the fast star circled, its twin upper left"
  fov_arcsec: 120
  survey: auto
  blink_surveys: ["ps1", "2mass"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 70.685251
  dec_deg: 64.627549
  epoch_mjd: 57936.375
identifiers:
  - "Gaia DR4 482014593263080320"
  - "Gaia DR3 482014593263080320"
  - "PM J04427+6437"
  - "TIC 66083058"
  - "2MASS J04424459+6437412"
  - "1RXS J044245.6+643728"
summary_rows:
  - label: orbit
    value: "0.95087 d, K = 109.5 +/- 2.0 km/s"
    dim: "60 Gaia DR4 visits; circular within errors"
  - label: wobble on the sky
    value: "1.01 +/- 0.06 times the size predicted"
    dim: "chi-square 601 without the orbit, 102 with it, 111 visits"
  - label: twin, same tests
    value: "1.1 km/s scatter, no wobble"
    dim: "PM J04429+6438, 95 arcsec or at least 4,410 au away"
  - label: companion mass
    value: "about 0.58 +/- 0.03 solar masses"
    dim: "for a dark companion and a 0.515 solar-mass red dwarf"
  - label: companion light
    value: "under 6% in G"
    dim: "95% limit from the size of the wobble"
  - label: what it needs
    value: "a few blue or ultraviolet spectra"
    dim: "to look for the white dwarf itself"
reproduce:
  command: "python3 findings/code/pm-j04427-6437-unseen-companion/check_orbit.py"
  files:
    - path: findings/code/pm-j04427-6437-unseen-companion/speeds_folded.csv
      label: The numbers in the chart
    - path: findings/code/pm-j04427-6437-unseen-companion/check_orbit.py
      label: "period search with shuffled control, position fit for both stars, joint fit, companion mass"
    - path: findings/code/pm-j04427-6437-unseen-companion/gaia_speeds.csv
      label: "Gaia DR4 visit-by-visit speeds of both stars"
    - path: findings/code/pm-j04427-6437-unseen-companion/gaia_positions.csv
      label: "Gaia DR4 along-scan positions of both stars, averaged per visit"
    - path: findings/code/pm-j04427-6437-unseen-companion/tess_folded.csv
      label: "TESS brightness of both stars folded on the orbit, three sectors"
    - path: findings/code/pm-j04427-6437-unseen-companion/fast_stars_with_orbits.csv
      label: "nine fast stars with a near twin and a velocity orbit, for follow-up; only this one is claimed here"
  data_inputs: "Gaia DR4 (gaia_source, vari_rotation_modulation, EPOCH_PARAMETERS_RVS_SINGLE, EPOCH_ASTROMETRY, EPOCH_SPECTRUM_RVS), TESS sectors 59, 73 and 86, GALEX, 2MASS, Pan-STARRS DR1."
credit:
  observed_by: "ESA Gaia; NASA TESS; NASA GALEX; 2MASS; Pan-STARRS1; ROSAT"
  measured_by: "Gaia DR4 (DPAC) epoch data; orbit fits by the discoverer"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic)"
data:
  survey: "Gaia DR4"
  release: "Gaia DR4, December 2026"
  usage_rules: "ESA Gaia archive, open with acknowledgement of ESA/Gaia/DPAC. TESS and GALEX from MAST, public. Pan-STARRS image through CDS hips2fits."
known_check:
  date: "2027-01-01"
  sources:
    - "Gaia DR3 orbits; Gaia DR4 nss_two_body_orbit, rvs_two_body_orbit and vari_eclipsing_binary, by source id"
    - "AAVSO VSX, TOI and CTOI lists, TESS eclipsing binaries (Prsa+2022), WDS, SIMBAD copy of 28 October 2026"
    - "Ansdell+2015 near-ultraviolet M dwarfs, ROSAT and GALEX catalogues"
    - "Skydex, all files searched for both stars' Gaia, TIC, 2MASS and PM names"
    - "Text and sources of 15 arXiv papers on Gaia DR3 and DR4 compact companions and epoch data; Zenodo and web search on the star's names"
  result: "No source gives the 0.951-day orbit or a close companion. VSX lists the star as a rotating variable and Gaia DR4 gives a 0.949-day rotation. WDS lists the wide pair (UC 68). Several December 2026 Zenodo records on hidden white dwarfs withhold their star names and could not be checked; El-Badry+2021 and ADS full text were not searched."
reported_to: not yet
viewer_data:
  plot:
    made_from: {"file": "findings/code/pm-j04427-6437-unseen-companion/speeds_folded.csv", "x": "lap_phase", "y": ["speed_km_s"], "err": "err_km_s", "by": "star"}
    mode: "scatter"
    x_label: "Part of the 0.95087-day orbit"
    y_label: "Speed toward or away (km/s)"
    series:
      - label: "fast star"
        style: points
        points:
          [[0.9238, 50.8, 3.6], [0.669, 104.1, 4.8], [0.7469, 126.9, 5.8], [0.9321, 66.6, 2.6], [0.0099, -7.6, 3.6], [0.1952, -88.7, 3.4], [0.273, -96.9, 3.8], [0.5361, 37.3, 2.8],
           [0.7992, 114.4, 2.3], [0.0623, -29, 10.7], [0.2476, -98.5, 1.9], [0.3254, -84.7, 2.9], [0.5107, 58.7, 3.4], [0.5885, 63.5, 4.1], [0.7738, 122.3, 1.6], [0.0369, -3.1, 1.6],
           [0.6167, 94.9, 1.7], [0.3824, -58.5, 4.9], [0.2404, -102.5, 3.5], [0.4257, -28.1, 3.5], [0.5035, 6.1, 7.7], [0.6888, 120.6, 3.8], [0.9519, 49.2, 6], [0.3706, -55.8, 1.8],
           [0.6337, 92.1, 2.8], [0.7115, 108.3, 1.2], [0.8968, 89.6, 2.6], [0.3121, -119.7, 1.1], [0.3386, -84.6, 4], [0.4164, -56.6, 2.1], [0.9316, 52.7, 3], [0.1168, -53, 3.8],
           [0.7546, 123.7, 4.6], [0.9987, 6.7, 1.8], [0.9369, 71.8, 2], [0.0147, 15.4, 2.8], [0.3525, -61.3, 3.7], [0.6156, 94.2, 5.2], [0.6934, 128, 3.8], [0.9987, 10.5, 4.6],
           [0.1839, -79.3, 8.5], [0.1989, -86.9, 2.5], [0.5737, 69.5, 3], [0.6516, 96.1, 3], [0.2506, -69, 3.8], [0.3284, -77.9, 2.5], [0.3152, -86.1, 3], [0.4538, -14.8, 4.6],
           [0.8629, 97.6, 3.8], [0.9359, 41.9, 7.1], [0.0137, 4.6, 4.4], [0.9577, 48, 3.5], [0.7566, 117, 5.3], [0.8344, 100.8, 2.7], [0.937, 51.4, 2.6], [0.1222, -72.2, 4.8],
           [0.2649, -96.2, 3.1], [0.4378, -47.6, 1.8], [0.5157, 16, 3.5], [0.9313, 53.6, 5.9]]
      - label: "twin"
        style: points
        points:
          [[0.9237, 15.7, 2.2], [0.4059, 16.2, 1.1], [0.669, 14.6, 1], [0.7469, 16.2, 1.3], [0.9321, 16.1, 1.2], [0.01, 15.2, 1.2], [0.1952, 17.8, 2.3], [0.2731, 15, 1.3],
           [0.5362, 16.7, 1.1], [0.7993, 14.9, 1.1], [0.0624, 14.9, 1.7], [0.2476, 17.1, 1.4], [0.3255, 16.1, 2.2], [0.5107, 16.1, 1], [0.5886, 15, 1.6], [0.7738, 17, 1.2],
           [0.8516, 15.9, 1.3], [0.0369, 14.4, 1.4], [0.6167, 16.5, 1.1], [0.3824, 16.2, 1.6], [0.2404, 18.7, 1.8], [0.4257, 15.3, 2], [0.5035, 15.9, 1.5], [0.6888, 16.7, 2],
           [0.9519, 14.5, 1.7], [0.3706, 14.9, 1.1], [0.6337, 14.5, 1.3], [0.7115, 15.2, 1.3], [0.9746, 13.4, 1.5], [0.3121, 16, 2], [0.3386, 17.5, 0.9], [0.4164, 14.2, 1.6],
           [0.9315, 15.8, 3.3], [0.1168, 14.8, 1.3], [0.8441, 14.3, 1.5], [0.922, 13.5, 1.6], [0.1104, 15.7, 1.2], [0.9987, 16.9, 2], [0.0765, 15.2, 1.1], [0.9369, 16.2, 1.2],
           [0.2, 15.9, 1.8], [0.3525, 14.4, 1.4], [0.6155, 14.9, 1.4], [0.6934, 15.9, 1.5], [0.9986, 15.3, 1.7], [0.1839, 14.9, 1.5], [0.1989, 15.5, 0.9], [0.5737, 14.7, 0.9],
           [0.6516, 16.1, 1.1], [0.3284, 16.8, 1.9], [0.4538, 15.8, 1], [0.8628, 14.6, 1.6], [0.9359, 15.1, 1.5], [0.0137, 16.7, 1.3], [0.9578, 15.2, 0.9], [0.7566, 15.2, 1.1],
           [0.8344, 16, 1], [0.937, 14, 1], [0.1222, 18.4, 1.2], [0.2814, 15.1, 1.4], [0.4378, 15.7, 1.7], [0.5156, 14.1, 1.6], [0.9314, 14.8, 1.2]]
---

## Evidence
- **The velocities fold cleanly.** A circular orbit removes almost all of the 78 km/s scatter. The leftover is about 10 km/s, above the formal errors, as expected for a spotted star with broad lines. Forty shuffles of the speeds gave at most 43% of the real chi-square gain.
- **The positions agree without being asked.** With the period and start time fixed by the velocities, the sky wobble matches the predicted size (1.01 +/- 0.06). A blind scan of other periods in the positions also peaks at 0.9508 d.
- **The twin is the control.** It has almost the same colour and brightness, was seen by Gaia in the same passes, and shows neither signal.
- **The system speed fits the pair.** The orbit's mean speed is 13.5 +/- 1.4 km/s; the twin moves at 15.5.

## Ordinary explanations tested
- **Two equal red dwarfs:** the wobble would nearly vanish. It is full size.
- **One 0.58 solar-mass red dwarf** would give roughly 60% of the light, and **two small ones** roughly 28%. The limit is 6%.
- **A second set of lines** in the 60 Gaia spectra: -0.1 +/- 0.7% of the light. Planted signals of 5% came back.
- **Starspots** cannot move the star on the sky by 0.2 mas or its lines by 109 km/s.

## Inferred
- **Red dwarf mass**, 0.515, is from its K-band brightness (Mann+2019).
- **Temperature.** GALEX NUV = 19.58. If all of that came from a 0.6 solar-mass white dwarf, it would be near 7,000 K and have cooled for about 1.5 billion years (Bergeron tables). The red dwarf is active and an X-ray source, so the white dwarf is probably cooler and older.
- **Open puzzle.** Gaia gives the twin an 8.8-day spin, which is fast for a star that old.

## Not seen
TESS shows a spotted light curve that changes between sectors, and no eclipse. None is expected below a tilt of about 83 degrees.

## Why it could matter
A white dwarf this close to a red dwarf has probably been through a shared envelope. Here a twin born with it gives the original star's make-up, and the orbit has a tilt and mass from Gaia alone.

## Confidence
A candidate. A blue or ultraviolet spectrum would show a white dwarf or set a tighter limit; a second set of moving lines would rule it out.
