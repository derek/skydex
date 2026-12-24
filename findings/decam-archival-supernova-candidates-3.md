---
id: decam-archival-supernova-candidates-3
name: DGB03-001
batch_count: 13
short_description: "13 more supernova candidates in old telescope photos; the lead rose and faded like a type Ia in late 2013"
claim: >-
  13 short-lived points of light from 2013 to 2018 in public DECam images are archival supernova candidates with no spectrum and no
  match in the transient lists we could check. The lead, DGB03-001 (DECam J024652.16-405412.5), was absent on 20 November 2013, reached
  r = 20.40 on 10 December, faded by 22 January 2014 and was gone in later years. Among 16 supernova curves only a type Ia fits it.
claim_type: archival transient candidates
status: candidate
kind: supernova-candidate
uat:
  - Supernovae
  - Transient sources
  - Sky surveys
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: figure

images:
  figure: findings/assets/decam-archival-supernova-candidates-3/wall_of_13.webp
  figure_caption: "The 13 candidates, each in one DECam photo. Own brightness scale per tile, 8.3″ wide."
  cutouts:
    - src: findings/assets/decam-archival-supernova-candidates-3/lead_before_2013-10-28.webp
      label: "DGB03-001 · 28 Oct 2013 · DECam g · not there yet"
    - src: findings/assets/decam-archival-supernova-candidates-3/lead_2013-12-10.webp
      label: "DGB03-001 · 10 Dec 2013 · DECam r · brightest"
    - src: findings/assets/decam-archival-supernova-candidates-3/lead_2013-12-28.webp
      label: "DGB03-001 · 28 Dec 2013 · DECam g · fading"
    - src: findings/assets/decam-archival-supernova-candidates-3/lead_fading_2014-01-22.webp
      label: "DGB03-001 · 22 Jan 2014 · DECam g · nearly gone"
    - src: findings/assets/decam-archival-supernova-candidates-3/lead_gone_2016-09-22.webp
      label: "DGB03-001 · 22 Sep 2016 · DECam g · gone"
  cutout_label: "Lead candidate, real photos; the g photos share one brightness scale (N up, E left) · NOIRLab"
  fov_arcsec: 8.3

coords:
  ra_deg: 41.717349
  dec_deg: -40.903469
  epoch_mjd: 56636.24

identifiers:
  - "DGB03-001"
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

summary_rows:
  - label: batch
    value: "13 candidates, first seen 2013 to 2018"
    dim: "2 to 9 nights each, over 4 to 95 days; brightest magnitude 19.61 to 22.73, median 21.50"
  - label: not counted
    value: "5 more lights, in the catalogue with reasons"
    dim: "seen on too few nights or for three days or less"
  - label: false-alarm tests
    value: "0 of 475, and 0 of 43"
    dim: "empty spots beside six of the lights above 5 sigma, and light-seasons with two nights above 5 sigma at the same places in other years"
  - label: lead candidate
    value: "7 nights, 50 days, r = 20.40 ± 0.01 at its brightest"
    dim: "DECam grz; absent on 4 nights from 28 Oct to 20 Nov 2013 and on 12 nights from 2016 to 2018"
  - label: lead, neighbour galaxy
    value: "WISEA J024652.57-405411.1, redshift about 0.17"
    dim: "our SPHEREx estimate, 95% range 0.15 to 0.17; no published redshift found; the light is 4.5 arcsec (about 13 kpc) from its centre"
  - label: lead, true brightness
    value: "about -19.2 in absolute r magnitude"
    dim: "if that galaxy is home; normal for a type Ia"
  - label: lead, likely kind
    value: "type Ia, from its brightness curve only"
    dim: "chi-squared 7.0 for 12 measurements (7% model error included); the next best of 16 curves has 104"
  - label: search completeness
    value: "2,554 of 21,000 made-up supernovae found"
    dim: "1,916 of the 2,320 that had been photographed on two or more nights"

viewer_data: {}

reproduce:
  command: "python3 findings/code/decam-archival-supernova-candidates-3/analyze.py"
  files:
    - path: findings/code/decam-archival-supernova-candidates-3/analyze.py
      label: "Prints every measured number quoted here (standard library only)"
    - path: findings/code/decam-archival-supernova-candidates-3/catalog.csv
      label: "All 18 lights: position, dates, brightness, neighbour galaxy, and why each was counted or not"
    - path: findings/code/decam-archival-supernova-candidates-3/photometry.csv
      label: "Forced photometry of the 18 lights, other seasons included"
    - path: findings/code/decam-archival-supernova-candidates-3/lead_shapes.csv
      label: "How well each of 16 supernova curves fits the lead, near the galaxy's distance and with the distance free"
    - path: findings/code/decam-archival-supernova-candidates-3/galaxy_distances.csv
      label: "Redshifts of four neighbour galaxies"
    - path: findings/code/decam-archival-supernova-candidates-3/empty_spots.csv
      label: "The same measurement at eight empty spots around each of six lights"
    - path: findings/code/decam-archival-supernova-candidates-3/patches.csv
      label: "The 21 patches: photos, nights and lights left after each check"
    - path: findings/code/decam-archival-supernova-candidates-3/planted_fakes.csv
      label: "Made-up supernovae planted and found, by brightness"
    - path: findings/code/decam-archival-supernova-candidates-3/search.py
      label: "The catalogue search (reference; needs Data Lab access)"
    - path: findings/code/decam-archival-supernova-candidates-3/chip_check.py
      label: "The test for camera faults (reference)"
    - path: findings/code/decam-archival-supernova-candidates-3/smp.py
      label: "Forced-photometry method for DECam exposures (reference; needs the archive images)"
    - path: findings/code/decam-archival-supernova-candidates-3/supernova_shapes.py
      label: "Fits of supernova curves with sncosmo (reference)"
    - path: findings/code/decam-archival-supernova-candidates-3/spherex_redshift.py
      label: "Galaxy redshift from SPHEREx images (reference; needs the helper code of the DGB02 entry)"
  data_inputs: >-
    NOIRLab Source Catalog DR2; calibrated DECam exposures via Legacy Surveys DR10; SPHEREx quick-release images (IRSA);
    galaxy template spectra of Brown et al. 2014; NED; supernova curves from sncosmo (SALT3, Nugent, Vincenzi et al. 2019).

credit:
  observed_by: "DECam at the Blanco telescope (public programs, including the Dark Energy Survey); NASA SPHEREx"
  measured_by: "Claude (Anthropic), for Derek Gathright"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic)"

data:
  survey: "NOIRLab Source Catalog DR2, Legacy Surveys DR10, SPHEREx quick release"
  release: "Public releases"
  usage_rules: "Public archive data; cutouts made from public DECam images"

known_check:
  date: "2026-12-24"
  sources:
    - "Star Hunter light check, 10 arcsec around all 18: Rochester list, Fink copy of the Transient Name Server list (thin before 2016), Open Supernova Catalog additions, VSX, Gaia supernova class (DR3 and DR4): not listed. CatWISE: no moving source"
    - "Known asteroids (SkyBoT): none within 3 arcmin of the lead on any of its 7 nights (a wider field with known objects was found as a test); the other lights were tested on their first and last dates only"
    - "NED, 10 arcsec around the 13: galaxies only"
    - "Skydex: every text file up to commit 54c0efc9, 5 arcsec: no match (DGB02-222 was found as a test). Four lights of the DGB02 batch, one more that is listed there without being counted, and the known supernovae PS15ces and AT 2014gn turned up again in this search and are left out"
    - "NOT CHECKED: the Transient Name Server website, SIMBAD, paper texts"
  result: "None of the 13 is on any list that could be checked"
reported_to: "not yet"
---

## Plain-language summary
Between 2013 and 2018, 13 points of light appeared in telescope photos, changed the way exploding stars do, and are missing in photos from other years. We found none of them on the supernova lists we could check. The best one appeared beside a galaxy about two billion light-years away in December 2013. It brightened for at least a week and faded over six more, just as an exploding white dwarf does. Nobody took a spectrum, so all 13 remain possible supernovae.

## Introduction
This is a third batch, after [DGB01](https://skydex.org/decam-archival-supernova-candidates) and [DGB02](https://skydex.org/decam-archival-supernova-candidates-2). It comes from one Star Hunter supernova hunt over 21 patches of southern sky, drawn at random from a list. No light is counted twice. Names of the form DGB03-001 are our own labels.

## Methods
We searched the NOIRLab Source Catalog DR2 for star-like objects that stayed in one place, were seen for under 120 days, and were missing from deeper photos on other nights. Of 141,164 short-lived dots, 1,409 passed every check, the last of which removes camera faults. We compared these with steady sources, looked at the best ones by eye, and measured 18 at a fixed position in the DECam exposures, with the galaxy light taken from other years.

A light was counted by the DGB01 rules: at least two filters, three nights over ten days (or two nights with a clear change in brightness), more than three days in all, and absent in other years. Thirteen passed.

As a control we measured eight empty spots around each of six lights in the same photos. One photo of the lead, in g on 7 December 2013, fitted badly and gave false signals, so it is left out. None of the other 475 measurements reached 5 sigma.

## Results
![Brightness of DGB03-001 by filter, with the best type Ia curve](assets/decam-archival-supernova-candidates-3/brightness.webp)

The lead was absent on four nights up to 20 November 2013 (z fainter than 22.8 on the last). It stood at r = 20.99 on 3 December and at 20.40 on 10 December. By 22 January 2014 it had dropped to r = 21.90, and further in green light, to g = 23.22, so it reddened as it faded. It is absent on 12 nights from 2016 to 2018.

We compared 12 measurements with 16 standard supernova curves. A type Ia (SALT3) gives a chi-squared of 7.0, with a peak near 12 December 2013. The next best, a type IIn, gives 104. With the distance left free the type Ia still wins, at redshift 0.12 instead of 0.16. The edge-on galaxy 4.5 arcsec away has a redshift of about 0.17 in our SPHEREx spectrum, which makes the light about as bright as a normal type Ia.

![Brightness of the other 12 candidates over time](assets/decam-archival-supernova-candidates-3/other_lights.webp)

Two others have a distance. DGB03-004 lies 1.9 arcsec from the centre of LCRS B213642.3-422351, with a published redshift of 0.064. It was very red by its last night (g = 23.18), and would have been near absolute magnitude -17 in i. DGB03-002 lies in the light of a bright galaxy at a redshift of about 0.08 (SPHEREx) and would have been near -18.2 in r.

![Photos of six candidates before, during and after](assets/decam-archival-supernova-candidates-3/before_during_after.webp)

## Discussion
A brightness curve is not a spectrum, so the lead's kind is a best match, not a proof. Its redshift is our own estimate, and it belongs to the galaxy, not to the light. Only one telescope recorded these lights.

DGB03-005, 008 and 012 have no bright galaxy close by, and DGB03-012 was seen on only two nights, four days apart. Flares of faint stars or of distant galaxy cores could hide among such cases. The list is far from complete: most made-up supernovae were missed because these patches were rarely photographed twice within a few weeks.
