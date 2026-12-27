---
id: decam-archival-supernova-candidates-3
name: DGB03-014
batch_count: 22
short_description: "22 more supernova candidates in old telescope photos; two telescopes saw the lead light up beside a galaxy in 2018"
claim: >-
  22 short-lived points of light from 2013 to 2018 in public DECam images are archival supernova candidates with no spectrum and no
  match in the transient lists we could check. The lead, DGB03-014 (DECam J040958.49-054059.0), was absent in 2015 and 2017, rose from
  z = 22.63 on 3 October 2018 to r = 20.11 on 13 November, and was gone by September 2019. It lies 2.84 arcsec from a galaxy at DESI
  redshift 0.120, and ZTF recorded the same light as ZTF18acbvtuk.
claim_type: archival transient candidates
status: candidate
kind: supernova-candidate
uat:
  - Supernovae
  - Transient sources
  - Sky surveys
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-25"
viewer: figure

images:
  figure: findings/assets/decam-archival-supernova-candidates-3/wall_of_22.webp
  figure_caption: "The 22 candidates, each in one DECam photo. Own brightness scale per tile, 8.3″ wide."
  cutouts:
    - src: findings/assets/decam-archival-supernova-candidates-3/lead_before_2017-08-06.webp
      label: "DGB03-014 · 6 Aug 2017 · DECam z · not there yet"
    - src: findings/assets/decam-archival-supernova-candidates-3/lead_rising_2018-10-06.webp
      label: "DGB03-014 · 6 Oct 2018 · DECam g · rising"
    - src: findings/assets/decam-archival-supernova-candidates-3/lead_2018-11-02.webp
      label: "DGB03-014 · 2 Nov 2018 · DECam z · bright"
    - src: findings/assets/decam-archival-supernova-candidates-3/lead_2018-11-13.webp
      label: "DGB03-014 · 13 Nov 2018 · DECam r · brightest"
    - src: findings/assets/decam-archival-supernova-candidates-3/lead_gone_2019-09-14.webp
      label: "DGB03-014 · 14 Sep 2019 · DECam i · gone"
  cutout_label: "Lead candidate at the centre, real photos, own brightness scale per tile (N up, E left) · NOIRLab, Legacy Surveys DR10"
  fov_arcsec: 9.2

coords:
  ra_deg: 62.493711
  dec_deg: -5.683054
  epoch_mjd: 58435.26

identifiers:
  - "DGB03-014"
  - "ZTF18acbvtuk"
  - "DECam J040958.49-054059.0"
  - "DECam J024652.16-405412.5"
  - "DECam J030745.20-550126.3"
  - "DECam J233846.29-542450.0"
  - "DECam J213951.20-421012.0"
  - "DECam J014012.98-235640.0"
  - "DECam J233329.08-542737.4"
  - "DECam J011834.65-371602.6"
  - "DECam J004046.64-502949.1"
  - "DECam J024615.57-404615.2"
  - "DECam J012257.41-213857.0"
  - "DECam J032918.76-170111.3"
  - "DECam J012417.17-215502.1"
  - "DECam J033115.51-165153.7"
  - "DECam J231516.07-435534.6"
  - "DECam J025908.49-274949.7"
  - "DECam J231312.06-433051.6"
  - "DECam J025932.59-272702.5"
  - "DECam J025909.39-272027.9"
  - "DECam J023600.03-352827.2"
  - "DECam J031102.99-160014.0"
  - "DECam J040458.60-083203.4"

summary_rows:
  - label: batch
    value: "22 candidates, first seen 2013 to 2018"
    dim: "2 to 9 clear nights each, over 4 to 95 days; brightest magnitude 19.61 to 22.73, median 21.70"
  - label: not counted
    value: "21 more lights, in the catalogue with reasons"
    dim: "12 possible, 2 already known (AT 2018hch and our own DGB02-120), 6 ruled out, 1 without usable photos"
  - label: false-alarm tests
    value: "0 of 3,575, and 0 of 71"
    dim: "empty spots beside 20 of the lights above 4 sigma, and light-seasons with two nights above 5 sigma at the same places in other years"
  - label: lead candidate
    value: "6 nights, 41 days, r = 20.11 ± 0.02 at its brightest"
    dim: "DECam grz, first night 4.2 sigma; absent on 2 nights in 2015 and 2017 and on 3 nights in 2019 and 2020"
  - label: lead, second telescope
    value: "ZTF18acbvtuk, 3 detections, g = 19.73 to 20.00"
    dim: "31 October to 6 November 2018, within 0.1 arcsec; not on the transient lists we could check"
  - label: lead, neighbour galaxy
    value: "redshift 0.120 (DESI DR1)"
    dim: "r = 17.95; the light is 2.84 arcsec (about 6 kpc) from its centre"
  - label: lead, likely kind
    value: "type Ia fits best; one type IIn curve also fits"
    dim: "chi-squared 8.0 (SALT3) and 10.8 (IIn) for 10 measurements, 7% model error included"
  - label: lead, true brightness
    value: "about -19.2 to -19.5 in absolute r magnitude"
    dim: "at the galaxy's distance, for the type Ia curves; normal for a type Ia"
  - label: other galaxies with a distance
    value: "6 more, redshift 0.064 to 0.48"
    dim: "one published, five from SPHEREx images"
  - label: search completeness
    value: "3,444 of 30,000 made-up supernovae found"

viewer_data: {}

reproduce:
  command: "python3 findings/code/decam-archival-supernova-candidates-3/analyze.py"
  files:
    - path: findings/code/decam-archival-supernova-candidates-3/analyze.py
      label: "Prints every measured number quoted here and re-applies the counting rule (standard library only)"
    - path: findings/code/decam-archival-supernova-candidates-3/catalog.csv
      label: "All 43 lights: position, dates, brightness, neighbour galaxy, and why each was counted or not"
    - path: findings/code/decam-archival-supernova-candidates-3/photometry.csv
      label: "Forced photometry of the lights, other years included"
    - path: findings/code/decam-archival-supernova-candidates-3/ztf_detections.csv
      label: "The three public ZTF alert detections of the lead (from ALeRCE)"
    - path: findings/code/decam-archival-supernova-candidates-3/galaxy_distances.csv
      label: "Redshifts of 14 neighbour galaxies, clear or not"
    - path: findings/code/decam-archival-supernova-candidates-3/supernova_shapes.csv
      label: "How well each of 29 supernova curves fits the nine lights that were compared"
    - path: findings/code/decam-archival-supernova-candidates-3/empty_spots.csv
      label: "The same measurement at eight empty spots around each of 20 lights"
    - path: findings/code/decam-archival-supernova-candidates-3/patches.csv
      label: "The 30 patches: photos, nights, dots left after each check, made-up supernovae found"
    - path: findings/code/decam-archival-supernova-candidates-3/supernova_shapes.py
      label: "Fits of supernova curves with sncosmo (reference)"
    - path: findings/code/decam-archival-supernova-candidates-3/spherex_redshift.py
      label: "Galaxy redshift from SPHEREx images (reference; needs the helper code of the DGB02 entry)"
    - path: findings/code/decam-archival-supernova-candidates-3/smp.py
      label: "Forced-photometry method for DECam exposures (reference; needs the archive images)"
    - path: findings/code/decam-archival-supernova-candidates-3/empty_spots.py
      label: "The empty-spot control (reference)"
    - path: findings/code/decam-archival-supernova-candidates-3/chip_check.py
      label: "The test for camera faults (reference)"
    - path: findings/code/decam-archival-supernova-candidates-3/search_hunt1.py
      label: "The catalogue search of the first hunt (reference; needs Data Lab access)"
    - path: findings/code/decam-archival-supernova-candidates-3/search_hunt2.py
      label: "The catalogue search of the second hunt (reference; needs Data Lab access)"
    - path: findings/code/decam-archival-supernova-candidates-3/search_hunt2_helpers.py
      label: "Cuts and planted-supernova test used by the second search (reference)"
  data_inputs: >-
    NOIRLab Source Catalog DR2; calibrated DECam exposures and source catalogues via Legacy Surveys DR10; DESI DR1; SPHEREx
    quick-release images (IRSA); galaxy template spectra of Brown et al. 2014; NED; ZTF public alerts via ALeRCE; supernova curves
    from sncosmo (SALT3, Hsiao, Nugent, SNANA, Vincenzi et al. 2019).

credit:
  observed_by: "DECam at the Blanco telescope (public programs, including the Dark Energy Survey); the Zwicky Transient Facility; DESI; NASA SPHEREx"
  measured_by: "Claude (Anthropic), for Derek Gathright"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic)"

data:
  survey: "NOIRLab Source Catalog DR2, Legacy Surveys DR10, ZTF public alert stream, DESI DR1, SPHEREx quick release"
  release: "Public releases"
  usage_rules: "Public archive data; cutouts made from public DECam images"

known_check:
  date: "2026-12-27"
  sources:
    - "Star Hunter light check, 10 arcsec around every light: Rochester list, Fink copy of the Transient Name Server list (thin before 2016), Open Supernova Catalog additions, VSX, Gaia supernova class: the 22 are not listed. CatWISE: no moving source"
    - "Known asteroids (SkyBoT): none near any of the 22 on the first and last dates; the lead was tested on five dates"
    - "NED, 12 arcsec around the 22: galaxies only, no supernova"
    - "Lead: the Lasair page of ZTF18acbvtuk says it has probably not been reported to the Transient Name Server; SIMBAD (IDIA mirror) has no object within 30 arcsec"
    - "Skydex: every text file up to commit 296ba68e, 5 arcsec: none of the 22 (DGB02-222 was found as a test). Lights already counted in DGB02 and the known supernovae PS15ces, AT 2014gn and AT 2018hch turned up again in this search and are left out"
    - "NOT CHECKED: the Transient Name Server website, ATLAS, paper texts"
  result: "None of the 22 is on any list that could be checked"
reported_to: "not yet"
---

## Plain-language summary
Between 2013 and 2018, 22 points of light appeared in telescope photos for days or weeks and are missing in photos from other years, the way exploding stars behave. We found none of them on the supernova lists we could check. The best one appeared beside a galaxy about 1.5 billion light-years away in October 2018 and grew about ten times brighter in six weeks. A second telescope, ZTF, recorded it in the same weeks. Nobody took a spectrum, so all 22 remain possible supernovae.

## Introduction
This is a third batch, after [DGB01](https://skydex.org/decam-archival-supernova-candidates) and [DGB02](https://skydex.org/decam-archival-supernova-candidates-2). It joins two Star Hunter supernova hunts over 30 patches of southern sky, drawn at random from a list. Names of the form DGB03-014 are our own labels.

## Methods
We searched the NOIRLab Source Catalog DR2 for star-like objects that stayed in one place, were seen for under 120 days, and were missing from deeper photos on other nights. Of 206,817 short-lived dots, 1,806 passed every check, the last of which removes camera faults. We looked at the best ones and measured them at a fixed position in the DECam exposures, with the galaxy light taken from other years.

A light was counted by the DGB01 rules: at least two filters, three nights over ten days (or two nights with a clear change in brightness), more than three days in all, and absent in other years. As a control we measured empty spots around 20 lights in the same photos, leaving out badly fitting photos. None of 3,575 measurements reached 4 sigma.

## Results
![Brightness of DGB03-014 over time, with a type Ia curve at the galaxy's distance](assets/decam-archival-supernova-candidates-3/brightness.webp)

The lead was absent on 27 December 2015 and 6 August 2017 (z fainter than 22.8). It stood at z = 22.63 on 3 October 2018, r = 21.51 three days later, z = 20.33 on 1 November and r = 20.11 on 13 November. ZTF made an alert object within 0.1 arcsec, with three detections. At the galaxy's DESI redshift, a type Ia curve fits best, with a peak near 23 October. One type IIn curve fits almost as well.

![Every DECam photo of the lead's position, 2015 to 2020](assets/decam-archival-supernova-candidates-3/every_photo.webp)

Others stand out too. DGB03-001 is the clearest type Ia by its curve (chi-squared 5.6 for 12 measurements; every other kind is above 87), but only DECam saw it. DGB03-021 lies beside a galaxy at redshift 0.48 (SPHEREx), and a type Ia curve prefers that same distance; its light would have travelled almost five billion years. DGB03-004 looks like a type II in a galaxy with a published redshift of 0.064.

![Brightness of the other 21 candidates](assets/decam-archival-supernova-candidates-3/other_lights.webp)

## Discussion
A brightness curve is not a spectrum, so no kind is proven. The redshifts belong to the galaxies, not to the lights. DGB03-022 looked blue and constant for 19 days, but a type Ia photographed on both sides of its peak explains that. DGB03-003 lasted over 90 days and may be unusual, but its distance is too uncertain to tell. DGB03-012 and 016 rest on two nights four days apart, and 016 only just passes the rules. Several, such as DGB03-005, 008, 018, 020 and 022, have no bright galaxy close by, so flares of faint stars could hide among them. The list is far from complete: almost nine in ten made-up supernovae were missed, mostly for lack of photos.
