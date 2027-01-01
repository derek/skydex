---
id: decam-archival-supernova-candidates-5
name: DGB05-001
batch_count: 14
short_description: "14 supernova candidates in old telescope photos; the lead was still getting brighter 85 days after its first hint"
claim: >-
  14 short-lived points of light from 2013 to 2018 in public DECam images are archival supernova candidates with no spectrum and no
  match in the transient lists we could check. The lead, DGB05-001 (DECam J013556.57-455907.1), was absent on 3 October 2013, rose
  slowly to r = 21.90 on 21 January 2014, the last photo of that season, and was gone by 10 September 2014. None of 117 published
  supernova curves fits it well. Its distance is unknown.
claim_type: archival transient candidates
status: candidate
kind: supernova-candidate
uat:
  - Supernovae
  - Transient sources
  - Sky surveys
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2027-01-01"

images:
  cutouts:
    - src: findings/assets/decam-archival-supernova-candidates-5/lead_before_2013-10-03.webp
      label: "DGB05-001 · 3 Oct 2013 · DECam g · not there yet"
    - src: findings/assets/decam-archival-supernova-candidates-5/lead_faint_2013-11-08.webp
      label: "DGB05-001 · 8 Nov 2013 · DECam r · faint"
    - src: findings/assets/decam-archival-supernova-candidates-5/lead_2013-12-24.webp
      label: "DGB05-001 · 24 Dec 2013 · DECam r · brighter"
    - src: findings/assets/decam-archival-supernova-candidates-5/lead_2014-01-21.webp
      label: "DGB05-001 · 21 Jan 2014 · DECam r · brightest"
    - src: findings/assets/decam-archival-supernova-candidates-5/lead_gone_2016-10-01.webp
      label: "DGB05-001 · 1 Oct 2016 · DECam r · gone"
  cutout_label: "Lead candidate at the centre, real photos, one brightness scale per filter (N up, E left) · NOIRLab, Legacy Surveys DR10"
  fov_arcsec: 8.2

coords:
  ra_deg: 23.985724
  dec_deg: -45.985317
  epoch_mjd: 56678.07

identifiers:
  - "DGB05-001"
  - "DECam J013556.57-455907.1"
  - "DECam J201507.92-623032.9"
  - "DECam J201351.27-623454.1"
  - "DECam J020429.45-322135.3"
  - "DECam J030354.39-591637.5"
  - "DECam J014558.06-151836.1"
  - "DECam J035159.00-142442.9"
  - "DECam J014612.59-152306.1"
  - "DECam J005515.26-330617.6"
  - "DECam J021208.35-640150.1"
  - "DECam J051921.95-332625.3"
  - "DECam J005303.25-322852.3"
  - "DECam J051832.72-330233.7"
  - "DECam J011256.96-452324.8"

summary_rows:
  - label: batch
    value: "14 candidates, seen between 2013 and 2018"
    dim: "2 to 8 clear nights each, over 9 to 104 days; brightest magnitude 19.91 to 22.59, median 21.68"
  - label: not counted
    value: "33 more lights, in the catalogue with reasons"
    dim: "9 possible, 2 already known (SN 2016ggp and our own DGB02-036), 19 ruled out, 3 not measurable"
  - label: false-alarm tests
    value: "0 of 2,653, and 0 of 42"
    dim: "empty spots beside the 14 lights above 4 sigma, and light-seasons with two nights above 5 sigma at the same places in other years"
  - label: lead, brightness
    value: "r = 23.96 ± 0.26 to 21.90 ± 0.04 in 74 days"
    dim: "5 clear nights over 46 days in g, r and z, after two fainter nights at 3.7 and 4.2 sigma; empty on 10 September 2014 and on 8 nights from 2015 to 2019"
  - label: lead, curve fits
    value: "best chi-squared 23 for 8 measurements"
    dim: "117 published curves at 13 redshifts; best a IIn at 0.8, then a IIP at 0.1 (25); every type Ia is above 110"
  - label: lead, distance
    value: "unknown"
    dim: "a slow hot-body model fits equally well from redshift 0.03 to 1.4, or absolute magnitude -14 to -22"
  - label: lead, home galaxy
    value: "perhaps one at g = 25.96 ± 0.23"
    dim: "4.6 sigma in g and 3.4 in z from photos of other times; nothing brighter within 6 arcsec"
  - label: search completeness
    value: "2,244 of 21,000 made-up supernovae found"

reproduce:
  command: "python3 findings/code/decam-archival-supernova-candidates-5/analyze.py"
  files:
    - path: findings/code/decam-archival-supernova-candidates-5/lead_chart.csv
      label: The numbers in the chart
    - path: findings/code/decam-archival-supernova-candidates-5/analyze.py
      label: "Prints every measured number quoted here and re-applies the counting rule (standard library only)"
    - path: findings/code/decam-archival-supernova-candidates-5/catalog.csv
      label: "All 47 lights: position, dates, brightness, and why each was counted or not"
    - path: findings/code/decam-archival-supernova-candidates-5/photometry.csv
      label: "Forced photometry of the lights, other years included"
    - path: findings/code/decam-archival-supernova-candidates-5/lead_other_years.csv
      label: "The lead's position in 76 photos from other times, for the faint-galaxy limit"
    - path: findings/code/decam-archival-supernova-candidates-5/lead_hot_body.csv
      label: "A simple hot-body model of the lead at 15 distances, with and without an ultraviolet drop"
    - path: findings/code/decam-archival-supernova-candidates-5/supernova_shapes.csv
      label: "How well published supernova curves fit 12 of the lights"
    - path: findings/code/decam-archival-supernova-candidates-5/galaxy_distances.csv
      label: "Rough SPHEREx redshifts of five neighbour galaxies, clear or not"
    - path: findings/code/decam-archival-supernova-candidates-5/empty_spots.csv
      label: "The same measurement at eight empty spots around each of the 14 lights"
    - path: findings/code/decam-archival-supernova-candidates-5/patches.csv
      label: "The 21 patches: photos, nights, dots left after each check, made-up supernovae found"
    - path: findings/code/decam-archival-supernova-candidates-5/fit_all_curves.py
      label: "Fits of all the curves with sncosmo (reference)"
    - path: findings/code/decam-archival-supernova-candidates-5/supernova_shapes.py
      label: "The fitting routine used by it (reference)"
    - path: findings/code/decam-archival-supernova-candidates-5/hot_body.py
      label: "The hot-body model (reference)"
    - path: findings/code/decam-archival-supernova-candidates-5/smp.py
      label: "Forced-photometry method for DECam exposures (reference; needs the archive images)"
    - path: findings/code/decam-archival-supernova-candidates-5/empty_spots.py
      label: "The empty-spot control (reference)"
    - path: findings/code/decam-archival-supernova-candidates-5/spherex_redshift.py
      label: "Galaxy redshift from SPHEREx images (reference; needs the helper code of the DGB02 entry)"
    - path: findings/code/decam-archival-supernova-candidates-5/chip_check.py
      label: "The test for camera faults (reference)"
    - path: findings/code/decam-archival-supernova-candidates-5/search.py
      label: "The catalogue search (reference; needs Data Lab access)"
    - path: findings/code/decam-archival-supernova-candidates-5/search_run.py
      label: "Runs the search, the camera test and the made-up supernovae for one patch (reference)"
    - path: findings/code/decam-archival-supernova-candidates-5/search_helpers.py
      label: "Cuts and planted-supernova test used by the search (reference)"
  data_inputs: >-
    NOIRLab Source Catalog DR2; calibrated DECam exposures and source catalogues via Legacy Surveys DR10; SPHEREx quick-release
    images (IRSA); galaxy template spectra of Brown et al. 2014; NED; supernova curves from sncosmo (SALT3, Hsiao, Nugent, SNANA,
    Vincenzi et al. 2019).

credit:
  observed_by: "DECam at the Blanco telescope (public programs, including the Dark Energy Survey); NASA SPHEREx"
  measured_by: "Claude (Anthropic), for Derek Gathright"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic)"

data:
  survey: "NOIRLab Source Catalog DR2, Legacy Surveys DR10, SPHEREx quick release"
  release: "Public releases"
  usage_rules: "Public archive data; cutouts made from public DECam images"

known_check:
  date: "2027-01-01"
  sources:
    - "Star Hunter light check, 10 arcsec around every light: Rochester list, Fink copy of the Transient Name Server list (thin before 2016), Open Supernova Catalog additions, VSX, Gaia supernova class: the 14 are not listed. CatWISE: no moving source"
    - "Known asteroids (SkyBoT): none near any of the 14"
    - "NED, 12 arcsec around the 14: galaxies only, no supernova"
    - "Lead: SIMBAD (IDIA mirror) has no object within 30 arcsec. The nearest infrared source (CatWISE) is 7.3 arcsec away, at a separate galaxy"
    - "Skydex: every text file, 5 arcsec: none of the 14. DGB02-036 and SN 2016ggp turned up again in this search and are left out"
    - "NOT CHECKED: the Transient Name Server website, ATLAS, paper texts; three more photos of the lead (i, Y and z, October to December 2013) that the archive could not deliver"
  result: "None of the 14 is on any list that could be checked"
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/decam-archival-supernova-candidates-5/lead_chart.csv", "x": "day", "y": ["flux"], "err": "error", "by": "colour"}
    mode: "scatter"
    x_label: "Days after 3 October 2013"
    y_label: "Brightness (nanomaggies)"
    series:
      - label: "green (g)"
        style: points
        points:
          [[0, -0.008, 0.0488], [24.75, 0.2297, 0.0622], [63.83, 0.6809, 0.0465], [88.77, 0.8429, 0.0447]]
      - label: "red (r)"
        style: points
        points:
          [[35.91, 0.2599, 0.0622], [81.79, 1.2285, 0.0631], [109.71, 1.7401, 0.0708]]
      - label: "near-infrared (z)"
        style: points
        points:
          [[40.89, 0.2116, 0.154], [101.74, 1.4655, 0.1643]]
---

## Plain-language summary
Between 2013 and 2018, 14 points of light appeared in telescope photos for days or weeks and are missing in photos from other years, the way exploding stars behave. We found none of them on the supernova lists we could check. The best one, in the constellation Phoenix, was still getting brighter 85 days after its first hint. Most exploding stars peak within about three weeks. It may have been a rare, very powerful explosion far away, or a faint one nearby. Nobody took a spectrum, so all 14 remain possible supernovae.

## Introduction
This batch follows [DGB01](https://skydex.org/decam-archival-supernova-candidates) and [DGB02](https://skydex.org/decam-archival-supernova-candidates-2). It comes from one Star Hunter supernova hunt over 21 patches of southern sky, drawn at random from a list. Names of the form DGB05-001 are our own labels.

## Methods
We searched the NOIRLab Source Catalog DR2 for star-like objects that stayed in one place, were seen for under 120 days, and were missing from deeper photos on other nights. Of 98,988 short-lived dots, 2,065 passed every check, the last of which removes camera faults. We looked at the best ones and measured them at a fixed position in the DECam exposures, with the galaxy light taken from other years.

A light was counted by the DGB01 rules: at least two filters, three nights over ten days (or two nights with a clear change in brightness), more than three days in all, and absent in other years. As a control we measured eight empty spots around each counted light in the same photos, leaving out badly fitting photos. None of 2,653 measurements reached 4 sigma.

## Results
The lead was absent on 3 October 2013 (g fainter than 24.6). A hint appears on 28 October (g = 24.10 ± 0.29). Red light then grew 6.7 times between 8 November and 21 January 2014. In September 2014 eleven photos show nothing. Its position never changed by more than about 0.1 arcsec, so it was not an asteroid.

![The lead in ten photos, 2013 to 2017](assets/decam-archival-supernova-candidates-5/every_photo.webp)

No published curve follows such a slow rise well. The closest is a type IIn at redshift 0.8, which would make it about as bright as a superluminous supernova (absolute magnitude -21.6). A type IIP at redshift 0.1 fits almost as well and would be ordinary, or even faint. The curve alone cannot choose between them.

![The 14 candidates, each in one DECam photo, 8.2 arcsec wide](assets/decam-archival-supernova-candidates-5/wall_of_14.webp)

Others stand out too. DGB05-002 (z = 19.91) was seen on eight nights in 2017 and looks like a type II at redshift 0.05 to 0.1. DGB05-006 and 008 match type Ia curves at redshift 0.2 to 0.3. DGB05-010 is a second slow one, seen for 104 days, that no curve fits well.

## Discussion
A brightness curve is not a spectrum, so no kind is proven. If the lead is far away, its light came from one of the most powerful kinds of explosion. If it is near, it went off in an unusually tiny galaxy. A star torn apart by a black hole, or a flare of a faint quasar, could also brighten slowly. We saw no light there in other years beyond a possible faint galaxy, but that does not rule them out. Deep images could show the home galaxy, and a spectrum of it would give the distance.

Among the rest, DGB05-003, 005, 013 and 014 rest on two nights each. Several, such as DGB05-004, 005, 007, 009, 010 and 013, have no bright galaxy close by, so flares of faint stars could hide among them. The galaxy beside DGB05-011 seems to be very near (redshift 0.01 to 0.06), which would make that light unusually faint if it belongs there; it may simply lie behind it. Almost nine in ten made-up supernovae were missed, mostly for lack of photos.
