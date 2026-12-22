---
id: des-j030931-323024-supernova-candidate
name: DECam J030931.04-323024.5
short_description: "A star-like flash beside a galaxy in December 2016: a probable supernova nobody seems to have reported"
claim: "A point source at RA 47.379315, Dec -32.506800 appeared 3.8 arcsec from the galaxy DES J030930.75-323022.9 between 2016-11-28 (g > 23.6, 5 sigma) and 2016-12-24 (g = 21.33 ± 0.03), and was still weakly present 44 days later (z = 22.4 ± 0.2, 4.9 sigma). Its brightness and colours fit a normal Type Ia supernova at the galaxy's photometric redshift of 0.23. It is a supernova candidate; there is no spectrum, and a Type IIn is not excluded."
claim_type: new discovery
kind: supernova candidate
uat:
  - Supernovae
  - Type Ia supernovae
  - Transient sources
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-22"
viewer: data-plot
images:
  cutout: "findings/assets/des-j030931-323024-supernova-candidate/flare.webp"
  cutout_label: "DECam g-band · 2016-12-24 (N up, E left)"
  cutouts:
    - src: "findings/assets/des-j030931-323024-supernova-candidate/before.webp"
      label: "2016-11-28 · g · not seen"
    - src: "findings/assets/des-j030931-323024-supernova-candidate/flare.webp"
      label: "2016-12-24 · g · the transient"
    - src: "findings/assets/des-j030931-323024-supernova-candidate/after.webp"
      label: "2017-02-06 · z · glow shows only with the galaxy removed"
  fov_arcsec: 30
  scale_label: '3.8" from the galaxy (~14 kpc at z 0.23)'
coords:
  ra_deg: 47.379315
  dec_deg: -32.506800
  epoch_mjd: 57746.19
identifiers:
  - DECam J030931.04-323024.5
  - NSC DR2 150851_9166
  - "host: DES J030930.75-323022.9"
  - "host: WISEA J030930.75-323023.0"
  - "host: Gaia DR3 5051607256427129216"
summary_rows:
  - label: 24 Dec 2016
    value: "g 21.33, r 21.54, i 21.65 AB"
    dim: "± 0.03, 0.03, 0.05; galaxy removed"
  - label: 28 Nov 2016
    value: "g > 23.6 AB"
    dim: "5 sigma; not seen"
  - label: 6 Feb 2017
    value: "z 22.4 ± 0.2 AB"
    dim: "4.9 sigma"
  - label: Type Ia model
    value: "peak M_B -19.2, about 1 Jan 2017"
    dim: "at z 0.23; chi-square 8.7 for 8 points"
  - label: host galaxy
    value: "photometric redshift 0.229 ± 0.009"
    dim: "Legacy Surveys DR8; GLADE+ gives 0.184"
viewer_data:
  plot:
    mode: timeseries
    x_label: days from 2016-12-24
    y_label: 'flux with the galaxy removed (µJy)'
    y_suffix: ' µJy'
    y_ref: 0
    series:
    - label: DECam g
      color: '#16a34a'
      style: points
      points: [[-728.98, 0.0541, 0.2593], [-378.95, -0.0884, 0.281], [-89.82, 0.0591, 0.2663], [-25.91, 0.4195, 0.2518], [0, 10.6389, 0.3192]]
    - label: DECam r
      color: '#dc2626'
      style: points
      points: [[-700.06, -0.4205, 0.2426], [-378.95, 0.6608, 0.4075], [-0, 8.7578, 0.2627], [337.09, 0.4085, 0.2426]]
    - label: DECam i
      color: '#7c3aed'
      style: points
      points: [[-699.06, 0.15, 0.6017], [-321.15, -0.4014, 0.5856], [-81.81, 0.427, 0.4735], [0, 7.9724, 0.352], [311.16, -0.2018, 0.473]]
    - label: DECam z
      color: '#0ea5e9'
      style: points
      points: [[-748.94, -0.3343, 0.8088], [-339.07, -0.3784, 0.7717], [-81.8, -0.6186, 0.7815], [43.89, 4.0538, 0.8304], [340.05, 1.3305, 0.7759]]
reproduce:
  command: python3 findings/code/des-j030931-323024-supernova-candidate/measure_dot.py
  files:
    - path: findings/code/des-j030931-323024-supernova-candidate/measure_dot.py
      label: Downloads the public chips, removes the galaxy, measures every date and fits the models
    - path: findings/code/des-j030931-323024-supernova-candidate/exposures.csv
      label: DECam exposures and chips used
    - path: findings/code/des-j030931-323024-supernova-candidate/ref_stars.csv
      label: Comparison sources from the NOIRLab Source Catalog DR2
    - path: findings/code/des-j030931-323024-supernova-candidate/light_curve.csv
      label: Flux, error and limit on every date
    - path: findings/code/des-j030931-323024-supernova-candidate/model_fits.csv
      label: Fits of eight supernova models at four redshifts
  repo: null
  data_inputs: "DECam calibrated single exposures from the NOIRLab Astro Data Archive, fetched by file checksum"
credit:
  observed_by: "Dark Energy Survey (NOIRLab program 2012B-0001, PI J. Frieman), DECam on the 4 m Blanco telescope"
  measured_by: "Derek Gathright with Claude (Anthropic)"
  found_by: "Derek Gathright with Claude (Anthropic), during a Star Hunter search for slow-moving objects"
data:
  survey: "DECam / Dark Energy Survey wide field"
  release: "NOIRLab Astro Data Archive; NOIRLab Source Catalog DR2"
  usage_rules: "Public archive data"
known_check:
  date: "2026-12-22"
  sources:
    - Transient Name Server (web search by hand, 10 arcsec)
    - NED
    - Gaia Alerts
    - Asiago Supernova Catalogue (VizieR B/sn, 2017-10-01)
    - AAVSO VSX
    - IMCCE SkyBoT
    - DES DR2
    - arXiv, OpenAlex and Zenodo (host name)
    - Skydex
  result: "No earlier report of a transient found. NED lists only the galaxy, SkyBoT shows no known asteroid there that night, and DES DR2 has no steady source at the spot. SIMBAD did not respond, so it could not be checked."
reported_to: "not yet"
---

## Plain-language summary

In December 2016 a new point of light appeared beside a galaxy roughly 3 billion light-years away, and it had almost faded six weeks later. It behaves like an exploding white dwarf, but it was only found ten years later in archive images, so nobody could take the spectrum that would prove it.

## Introduction

The Dark Energy Survey took its wide-field images for other purposes, and many of its fields were visited only a few times a year. Sources that sit still but appear on a single night in the NOIRLab Source Catalog can be missed supernovae.

## Methods

The spot was measured on every usable public DECam image from 2014 to 2017. The galaxy was removed with images from other years, matched in blur, position and scale, and the source was fitted together with any light left from the galaxy's core. Errors come from blank sky and from the same fit at 14 other places at the same distance from the galaxy.

## Results

The source is well detected in all three images of 2016-12-24 and has the width of a star in r and g. In i it looks slightly narrower than the stars, which may be noise. It held its place on the sky while the telescope moved by up to 17 pixels between exposures, so it is not a detector flaw. It is absent in 2014, 2015, and November 2016, weakly present on 2017-02-06, and absent again from October 2017. The Hsiao Type Ia model fits at redshift 0.18 to 0.23. At 0.23 it gives a peak near 1 January 2017 with M_B of -19.2, normal for that type, although the height was left free.

## Discussion

The type is not proven: a Type IIn model fits about as well (chi-square 9.1), and dust in the host was not modelled. The February detection rests on one z-band image, and without it a stellar flare or a dwarf nova in our own Galaxy would be harder to exclude. A g-band image from 2016-11-23 was left out because it was too blurred for the calibration. A later observation is unlikely to recover the type, so the most useful tests are a spectroscopic redshift of the host galaxy and any other telescope's images from December 2016 to February 2017.
