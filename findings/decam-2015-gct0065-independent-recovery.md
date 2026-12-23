---
id: decam-2015-gct0065-independent-recovery
name: "GCT0065: independent recovery (May 2015)"
short_description: "A distant icy world on a list of 509, found again independently in five nights of 2015 photos"
claim: "A VR = 22.6 mag slow mover found blind in 20 DECam exposures of 20-24 May 2015 is almost certainly GCT0065, listed earlier by Gioele Cerati: his published orbit passes 4.6 arcsec from our track and matches its motion to 0.06 arcsec over four days. This is a candidate recovery, not a new object."
claim_type: recovery
status: candidate
kind: trans-neptunian-object-recovery
uat:
  - "Trans-Neptunian objects"
  - "Classical Kuiper belt objects"
moving: true
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-23"
viewer: data-plot
coords:
  ra_deg: 223.17366
  dec_deg: -15.84073
  epoch_mjd: 57166.00793
identifiers:
  - "GCT0065 (probable identity; part of gct-archive-407-tnos)"
  - "NSC DR2 124989_13502"
images:
  cutouts:
  - src: findings/assets/decam-2015-gct0065-independent-recovery/2015-05-20.webp
    label: "DECam VR · 2015-05-20 · 5 exposures averaged along the motion"
  - src: findings/assets/decam-2015-gct0065-independent-recovery/2015-05-21.webp
    label: "DECam VR · 2015-05-21 · 5 exposures averaged along the motion"
  - src: findings/assets/decam-2015-gct0065-independent-recovery/2015-05-22.webp
    label: "DECam VR · 2015-05-22 · 3 exposures averaged along the motion"
  - src: findings/assets/decam-2015-gct0065-independent-recovery/2015-05-23.webp
    label: "DECam VR · 2015-05-23 · 2 exposures averaged along the motion"
  - src: findings/assets/decam-2015-gct0065-independent-recovery/2015-05-24.webp
    label: "DECam VR · 2015-05-24 · 5 exposures averaged along the motion"
  crosshair: false
  fov_arcsec: 20
summary_rows:
  - label: identity
    value: "almost certainly GCT0065"
    dim: "listed first by G. Cerati · next-best listed orbit misses by 32″"
  - label: track
    value: "20 positions, 5 nights"
    dim: "20-24 May 2015 · scatter 0.17″ E, 0.09″ N"
  - label: distance
    value: "31-47 au from our data alone"
    dim: "2σ · GCT0065's orbit gives 38.4 au"
viewer_data:
  plot:
    mode: scatter
    x_label: "Arcsec east of its place on 24 May 2015"
    y_label: "Arcsec north"
    series:
      - label: "Measured, 20 exposures"
        points: [[281.50, -78.47], [281.56, -78.36], [281.16, -78.09], [280.86, -78.24], [280.58, -78.29], [210.05, -58.68], [210.41, -58.43], [209.60, -58.32], [209.37, -58.20], [209.17, -58.17], [139.11, -38.65], [139.45, -38.60], [138.58, -38.40], [69.50, -19.23], [69.35, -19.24], [0.42, 0.05], [0.25, 0.10], [0.05, 0.20], [-0.41, 0.27], [-0.54, 0.39]]
reproduce:
  command: python3 findings/code/decam-2015-gct0065-independent-recovery/match_listed_orbits.py findings/code/decam-2015-gct0065-independent-recovery/positions.csv findings/code/gct-archive-407-tnos/catalog.csv orbit_match.csv
  files:
    - path: findings/code/decam-2015-gct0065-independent-recovery/positions.csv
      label: "The 20 measured positions, with times and signal-to-noise"
    - path: findings/code/decam-2015-gct0065-independent-recovery/match_listed_orbits.py
      label: "Test of the track against orbits listed without a position along the orbit"
    - path: findings/code/decam-2015-gct0065-independent-recovery/orbit_match.csv
      label: "Result for all 509 listed orbits"
    - path: findings/code/decam-2015-gct0065-independent-recovery/distance_fits.csv
      label: "Fit quality against assumed distance, zero radial speed"
  repo: null
  data_inputs: "NOIRLab Source Catalog DR2 (nsc_dr2.object, nsc_dr2.meas, nsc_dr2.exposure) and public DECam VR exposures of 20-24 May 2015 through NOIRLab Astro Data Lab"
credit:
  observed_by: "Dark Energy Camera, Blanco 4 m telescope, Cerro Tololo (public archive exposures)"
  measured_by: "Derek Gathright, with Claude (Anthropic)"
  found_by: "Listed first by Gioele Cerati as GCT0065; found again independently by Derek Gathright, with Claude (Anthropic)"
data:
  survey: "DECam / NOIRLab Source Catalog"
  release: "NSC DR2"
  usage_rules: "Public archive data"
known_check:
  date: "2026-12-23"
  sources:
    - "Skydex gct-archive-407-tnos catalog.csv, all 509 orbits"
    - "Minor Planet Center checker, 1 arcmin, V < 24, four nights"
    - "IMCCE SkyBoT"
  result: "Matches GCT0065 by orbit and motion. No designated object in the Minor Planet Center checker; SkyBoT's nearest slow object was 33 arcmin away. JPL's small-body search timed out, so it was not checked."
reported_to: "not yet; GCT0065 is marked as already submitted to the MPC by its first finder"
---

## Plain-language summary
While looking for exploding stars in old telescope photos, we came across a faint dot creeping across the sky over five nights in May 2015. It is almost certainly GCT0065, an icy world beyond Neptune that Gioele Cerati had already found and listed, so this is a second, independent sighting and not a new object.

## Introduction
[GCT0065](https://skydex.org/gct-archive-407-tnos) is one of 509 distant objects in Cerati's archive survey, seen from 2014 to 2023. Finding it again without knowing it was there is an independent check on one entry of that list.

## Methods
A supernova search of the NOIRLab Source Catalog flagged the dot as a short-lived light on 24 May 2015. We measured it in 20 DECam VR exposures over five nights and fitted one path, allowing for Earth's motion. Only after that did we compare the track with the 509 listed orbits. The list gives each orbit's shape but not the object's place along it, so we left that place free for every orbit.

## Results
All 20 positions follow one path, with a scatter of 0.17″ east and 0.09″ north. An unrelated dot would land on the predicted spot in about 0.2% of exposures. GCT0065's orbit passes 4.6″ from the track and matches its motion to 0.06″ over four days.

| Listed orbit | Offset from track | Motion mismatch over 4 days |
|---|---|---|
| GCT0065 | 4.6″ | 0.06″ |
| GCT0500 (next closest) | 32.0″ | 14.65″ |
| GCT0595 | 144.8″ | 17.05″ |

## Discussion
The match is not proven by position, because GCT0065's individual sightings and its place along the orbit are not published. Its first finder may have used these same exposures, so our positions may add no new data to its orbit. Five nights alone fix the distance only to 31-47 au (assuming no motion toward or away from us), so we quote no orbit of our own. Comparing these 20 positions with Cerati's full orbit solution would settle the identity.
