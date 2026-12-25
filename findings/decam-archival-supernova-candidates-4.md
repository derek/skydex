---
id: decam-archival-supernova-candidates-4
name: DGB04-001
batch_count: 13
short_description: "13 more supernova candidates in old telescope photos; the lead rose beside a galaxy in 2018 and ZTF recorded it too"
claim: >-
  13 short-lived points of light from 2014 to 2018 in public DECam images are archival supernova candidates with no spectrum and no
  match in the transient lists we could check. The lead, DGB04-001 (DECam J040958.49-054059.0), was absent in 2015 and 2017, rose from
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
  figure: findings/assets/decam-archival-supernova-candidates-4/wall_of_13.webp
  figure_caption: "The 13 candidates in DECam photos before, during and after. Own brightness scale per tile, 9.2″ wide."
  cutouts:
    - src: findings/assets/decam-archival-supernova-candidates-4/lead_before_2017-08-06.webp
      label: "DGB04-001 · 6 Aug 2017 · DECam z · not there yet"
    - src: findings/assets/decam-archival-supernova-candidates-4/lead_rising_2018-10-06.webp
      label: "DGB04-001 · 6 Oct 2018 · DECam g · rising"
    - src: findings/assets/decam-archival-supernova-candidates-4/lead_2018-11-02.webp
      label: "DGB04-001 · 2 Nov 2018 · DECam z · bright"
    - src: findings/assets/decam-archival-supernova-candidates-4/lead_2018-11-13.webp
      label: "DGB04-001 · 13 Nov 2018 · DECam r · brightest"
    - src: findings/assets/decam-archival-supernova-candidates-4/lead_gone_2019-09-14.webp
      label: "DGB04-001 · 14 Sep 2019 · DECam i · gone"
  cutout_label: "Lead candidate at the centre, real photos, own brightness scale per tile (N up, E left) · NOIRLab, Legacy Surveys DR10"
  fov_arcsec: 9.2

coords:
  ra_deg: 62.493711
  dec_deg: -5.683054
  epoch_mjd: 58435.26

identifiers:
  - "DGB04-001"
  - "ZTF18acbvtuk"
  - "DECam J040958.49-054059.0"
  - "DECam J231516.07-435534.6"
  - "DECam J025908.49-274949.7"
  - "DECam J231312.06-433051.6"
  - "DECam J025932.59-272702.5"
  - "DECam J025909.39-272027.9"
  - "DECam J023600.03-352827.2"
  - "DECam J031102.99-160014.0"
  - "DECam J040458.60-083203.4"
  - "DECam J050501.83-441230.3"
  - "DECam J231354.03-433046.9"
  - "DECam J031442.21-152054.4"
  - "DECam J031238.38-152350.3"

summary_rows:
  - label: batch
    value: "13 candidates, first seen 2014 to 2018"
    dim: "2 to 6 nights each, over 4 to 46 days; brightest magnitude 20.11 to 22.28, median 21.63"
  - label: not counted
    value: "12 more lights, in the catalogue with reasons"
    dim: "3 weak, 2 already known (AT 2018hch and our own DGB02-120), 6 ruled out, 1 without usable photos"
  - label: false-alarm test
    value: "0 of 2,412 above 4 sigma"
    dim: "eight empty spots beside each of 14 lights, same photos, badly fitting photos left out"
  - label: lead candidate
    value: "6 nights, 41 days, r = 20.11 ± 0.02 at its brightest"
    dim: "DECam grz; absent on 2 nights in 2015 and 2017 and on 3 nights in 2019 and 2020"
  - label: lead, second telescope
    value: "ZTF18acbvtuk, 3 detections, g = 19.73 to 20.00"
    dim: "31 October to 6 November 2018, within 0.1 arcsec; not on the transient lists we could check"
  - label: lead, neighbour galaxy
    value: "redshift 0.120 (DESI DR1)"
    dim: "r = 17.95; the light is 2.84 arcsec (about 6 kpc) from its centre"
  - label: lead, likely kind
    value: "type Ia fits; one type IIn curve also fits"
    dim: "chi-squared 13.9 (SALT2), 14.4 (Hsiao) and 16.5 (IIn) for 10 measurements; the other 23 curves are above 76"
  - label: lead, true brightness
    value: "about -19.2 to -19.4 in absolute r magnitude"
    dim: "at the galaxy's distance, for the type Ia curves; normal for a type Ia"
  - label: search completeness
    value: "890 of 9,000 made-up supernovae found"

viewer_data: {}

reproduce:
  command: "python3 findings/code/decam-archival-supernova-candidates-4/analyze.py"
  files:
    - path: findings/code/decam-archival-supernova-candidates-4/analyze.py
      label: "Prints every measured number quoted here (standard library only)"
    - path: findings/code/decam-archival-supernova-candidates-4/catalog.csv
      label: "All 25 lights: position, dates, brightness, neighbour galaxy, list checks, and why each was counted or not"
    - path: findings/code/decam-archival-supernova-candidates-4/photometry.csv
      label: "Forced photometry by night and filter, other years included"
    - path: findings/code/decam-archival-supernova-candidates-4/ztf_detections.csv
      label: "The three public ZTF alert detections of the lead (from ALeRCE)"
    - path: findings/code/decam-archival-supernova-candidates-4/lead_fit_data.csv
      label: "The ten measurements of the lead that the curves were fitted to"
    - path: findings/code/decam-archival-supernova-candidates-4/lead_shapes.csv
      label: "How well each of 26 supernova curves fits the lead at redshift 0.120"
    - path: findings/code/decam-archival-supernova-candidates-4/empty_spots.csv
      label: "The same measurement at eight empty spots around each of 14 lights"
    - path: findings/code/decam-archival-supernova-candidates-4/patches.csv
      label: "The nine patches: photos, nights, lights left after each check, made-up supernovae planted and found"
    - path: findings/code/decam-archival-supernova-candidates-4/search.py
      label: "The catalogue search for one patch (reference; needs Data Lab access)"
    - path: findings/code/decam-archival-supernova-candidates-4/search_helpers.py
      label: "Cuts and planted-supernova test used by the search (reference)"
    - path: findings/code/decam-archival-supernova-candidates-4/chip_check.py
      label: "The test for camera faults (reference)"
    - path: findings/code/decam-archival-supernova-candidates-4/smp.py
      label: "Forced-photometry method for DECam exposures (reference; needs the archive images)"
    - path: findings/code/decam-archival-supernova-candidates-4/empty_spots.py
      label: "The empty-spot control (reference)"
    - path: findings/code/decam-archival-supernova-candidates-4/supernova_shapes.py
      label: "Fits of supernova curves with sncosmo (reference)"
  data_inputs: >-
    NOIRLab Source Catalog DR2; calibrated DECam exposures and source catalogues via Legacy Surveys DR10; DESI DR1 redshift;
    ZTF public alerts via ALeRCE; supernova curves from sncosmo (SALT2, Hsiao, Nugent, SNANA, Vincenzi et al. 2019).

credit:
  observed_by: "DECam at the Blanco telescope (public programs, including the Dark Energy Survey); the Zwicky Transient Facility; DESI"
  measured_by: "Claude (Anthropic), for Derek Gathright"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic)"

data:
  survey: "NOIRLab Source Catalog DR2, Legacy Surveys DR10, ZTF public alert stream, DESI DR1"
  release: "Public releases"
  usage_rules: "Public archive data; cutouts made from public DECam images"

known_check:
  date: "2026-12-25"
  sources:
    - "Star Hunter light check, 10 arcsec around all 25: Rochester list, Fink copy of the Transient Name Server list (thin before 2016), Open Supernova Catalog additions, VSX, Gaia supernova class: the 13 are not listed. CatWISE: no moving source. AT 2018hch turned up and is left out"
    - "Known asteroids (SkyBoT, through the same check) on the first and last dates: none for 11 of the 13; no answer for DGB04-005 and DGB04-007"
    - "Lead: Lasair page of ZTF18acbvtuk says it has probably not been reported to the Transient Name Server; Fink's name lookup returns nothing for it; SIMBAD (IDIA mirror) has no object within 30 arcsec"
    - "Skydex: every text file up to commit ca96130f plus the DGB03 catalogue, 5 arcsec: DGB04-012 and DGB04-013 are listed in DGB02 as possible and not counted (rows 19-8 and 19-23); no other match. DGB02-120 turned up again and is left out"
    - "NOT CHECKED: the Transient Name Server website, NED, ATLAS, paper texts"
  result: "None of the 13 is on any list that could be checked"
reported_to: "not yet"
---

## Plain-language summary
Between 2014 and 2018, 13 points of light appeared in telescope photos for a few days or weeks and are missing in photos from other years, the way exploding stars behave. We found none of them on the supernova lists we could check. The best one appeared beside a galaxy about 1.5 billion light-years away in October 2018 and grew about ten times brighter in six weeks. A second telescope, ZTF, recorded it in the same weeks. Nobody took a spectrum, so all 13 remain possible supernovae.

## Introduction
This is a fourth batch, after [DGB01](https://skydex.org/decam-archival-supernova-candidates) and [DGB02](https://skydex.org/decam-archival-supernova-candidates-2); a third, DGB03, has been prepared. It comes from one Star Hunter supernova hunt over nine patches of southern sky, drawn at random from a list. Names of the form DGB04-001 are our own labels.

## Methods
We searched the NOIRLab Source Catalog DR2 for star-like objects that stayed in one place, were seen for under 120 days, and were missing from deeper photos on other nights. Of 65,653 short-lived dots, 397 passed every check, the last of which removes camera faults. We looked at the best ones and measured 25 at a fixed position in the DECam exposures, by night and filter.

A light was counted if it was clear on at least two nights, absent in other years and on no list. Thirteen passed. As a control we measured eight empty spots around each of 14 lights in the same photos, leaving out badly fitting photos: none of 2,412 measurements reached 4 sigma.

## Results
![Brightness of DGB04-001 over time, with a type Ia curve at the galaxy's distance](assets/decam-archival-supernova-candidates-4/brightness.webp)

The lead was absent on 27 December 2015 and 6 August 2017 (z fainter than 22.8). It stood at z = 22.63 on 3 October 2018, r = 21.51 three days later, z = 20.33 on 1 November and r = 20.11 on 13 November. It is absent in September 2019 and February 2020.

ZTF made an alert object within 0.1 arcsec, ZTF18acbvtuk, with three detections at g = 19.73 to 20.00 from 31 October to 6 November 2018. We found no report of it to the Transient Name Server.

The galaxy 2.84 arcsec away has a DESI redshift of 0.120. With that distance fixed, we compared the ten measurements with 26 standard supernova curves. Type Ia curves fit best (chi-squared 13.9 and 14.4), with a peak near 23 October 2018 at an absolute r magnitude near -19.3. One type IIn curve fits nearly as well (16.5). All others are above 76.

![Every DECam photo of the lead's position, 2015 to 2020](assets/decam-archival-supernova-candidates-4/every_photo.webp)

DGB04-012 and DGB04-013 were photographed by DECam on 22 September and 7 November 2018 only. ZTF holds hundreds of negative detections at both places from 2018 to 2026 (ZTF18acebmdd and ZTF18abwsffm), so the light was in ZTF's reference picture and has been missing since.

## Discussion
A brightness curve is not a spectrum, so the lead's kind is not proven: a type Ia and a type IIn both fit. A repeat of the type Ia fit gave a chi-squared of 18 to 21 instead of 13.9, with the same ranking. The redshift belongs to the galaxy, not to the light, and dust in our Galaxy was assumed (E(B-V) = 0.05).

DGB04-003 and DGB04-010 were seen for only four and five days. DGB04-005, 007, 009 and 011 have no bright galaxy close by, and two of them have no asteroid check. DGB04-009 stayed blue and flat for 19 days, which is unusual for a supernova. The list is far from complete: nine in ten made-up supernovae were missed, mostly for lack of photos.
