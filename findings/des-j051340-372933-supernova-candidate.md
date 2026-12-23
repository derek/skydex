---
id: des-j051340-372933-supernova-candidate
name: DECam J051339.61-372932.9
short_description: "A star-like light that shone beside a faint galaxy for at least 65 days, then vanished: a supernova candidate"
claim: "A point source at RA 78.41506, Dec -37.49248 was detected in four DECam images from 2017-12-08 to 2018-02-11 (i = 21.11 ± 0.03 at its brightest measurement) and in none of 24 images from 2014 to 2016 or 6 from December 2018 (r > 23.8 and r > 24.0, 5 sigma). It lies 4.7 arcsec from the galaxy WISEA J051340.01-372931.2 (photometric redshift 0.47). It is a supernova candidate of unknown type and distance; there is no spectrum."
claim_type: new discovery
kind: supernova candidate
uat:
  - Supernovae
  - Transient sources
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-22"
viewer: data-plot
images:
  cutout: "findings/assets/des-j051340-372933-supernova-candidate/light.webp"
  cutout_label: "DECam i-band · 2017-12-11 (N up, E left)"
  cutouts:
    - src: "findings/assets/des-j051340-372933-supernova-candidate/before.webp"
      label: "2016-11-28 · i · not seen"
    - src: "findings/assets/des-j051340-372933-supernova-candidate/light.webp"
      label: "2017-12-11 · i · the transient"
    - src: "findings/assets/des-j051340-372933-supernova-candidate/after.webp"
      label: "2018-12-09 · i · gone"
  fov_arcsec: 30
  scale_label: '4.7" from the galaxy (~28 kpc at z 0.47)'
coords:
  ra_deg: 78.41506
  dec_deg: -37.49248
  epoch_mjd: 58098.33
identifiers:
  - DECam J051339.61-372932.9
  - NSC DR2 157551_9151
  - "neighbour galaxy: WISEA J051340.01-372931.2"
  - "neighbour galaxy: Legacy Surveys DR10 10995252140710572"
summary_rows:
  - label: 8 Dec 2017
    value: "z 21.30 AB"
    dim: "± 0.07"
  - label: 11 Dec 2017
    value: "i 21.11 AB"
    dim: "± 0.03"
  - label: 11 Feb 2018
    value: "r 21.65, g 22.48 AB"
    dim: "± 0.03, 0.05"
  - label: Nov-Dec 2016
    value: "r > 23.8, g > 24.0 AB"
    dim: "5 sigma; not seen"
  - label: Dec 2018
    value: "r > 24.0, g > 24.2 AB"
    dim: "5 sigma; not seen"
  - label: nearest galaxy
    value: "photometric redshift 0.47 (0.45 to 0.49)"
    dim: "Legacy Surveys DR10; link not proven"
viewer_data:
  plot:
    mode: timeseries
    x_label: days from 2017-12-11
    y_label: 'flux with the galaxy removed (µJy)'
    y_suffix: ' µJy'
    y_ref: 0
    series:
    - label: DECam g
      color: '#16a34a'
      style: points
      points: [[-1087.01, -0.201, 0.242], [-1084.09, -0.348, 0.176], [-1082.04, -0.075, 0.225], [-1029.18, -0.173, 0.192], [-673.15, -0.232, 0.25], [-672.16, 0.045, 0.272], [-440.04, 0.252, 0.169], [-374.05, 0.075, 0.177], [61.83, 3.697, 0.174], [361.73, 0.142, 0.245], [362.73, 0.029, 0.156]]
    - label: DECam r
      color: '#dc2626'
      style: points
      points: [[-1087.03, -0.272, 0.206], [-1081.03, 0.0, 0.219], [-1030.21, 0.012, 0.221], [-1029.21, -0.137, 0.233], [-673.15, 0.063, 0.273], [-377.99, 0.052, 0.22], [61.83, 7.962, 0.239], [361.01, 0.044, 0.186]]
    - label: DECam i
      color: '#7c3aed'
      style: points
      points: [[-1094.0, -0.696, 0.443], [-1092.0, -0.125, 0.453], [-1087.01, 0.352, 0.43], [-1084.09, 0.152, 0.363], [-737.0, 0.083, 0.433], [-378.0, -0.199, 0.408], [0.0, 13.092, 0.393], [361.8, -0.12, 0.791], [362.73, 0.178, 0.319]]
    - label: DECam z
      color: '#0ea5e9'
      style: points
      points: [[-1092.0, 0.448, 0.662], [-1046.17, 0.622, 0.587], [-439.99, -0.007, 0.568], [-359.02, -1.021, 0.823], [-3.0, 10.992, 0.676], [363.76, -0.108, 0.54]]
reproduce:
  command: python3 findings/code/des-j051340-372933-supernova-candidate/measure_light.py
  files:
    - path: findings/code/des-j051340-372933-supernova-candidate/measure_light.py
      label: Downloads the public chips, removes the galaxy, measures every date and fits the models
    - path: findings/code/des-j051340-372933-supernova-candidate/exposures.csv
      label: DECam exposures and chips used
    - path: findings/code/des-j051340-372933-supernova-candidate/ref_stars.csv
      label: Comparison stars from the NOIRLab Source Catalog DR2
    - path: findings/code/des-j051340-372933-supernova-candidate/light_curve.csv
      label: Flux, error and limit on every date
    - path: findings/code/des-j051340-372933-supernova-candidate/positions.csv
      label: Position and width of the source in the four images
    - path: findings/code/des-j051340-372933-supernova-candidate/model_fits.csv
      label: Fits of six supernova templates at eight redshifts
  repo: null
  data_inputs: "DECam calibrated single exposures from the NOIRLab Astro Data Archive, fetched by file checksum"
credit:
  observed_by: "Dark Energy Survey (NOIRLab program 2012B-0001, PI J. Frieman), DECam on the 4 m Blanco telescope"
  measured_by: "Derek Gathright with Claude (Anthropic)"
  found_by: "Derek Gathright with Claude (Anthropic), during a Star Hunter search for slow-moving objects"
data:
  survey: "DECam / Dark Energy Survey wide field"
  release: "NOIRLab Astro Data Archive; NOIRLab Source Catalog DR2; Legacy Surveys DR10"
  usage_rules: "Public archive data"
known_check:
  date: "2026-12-22"
  sources:
    - Transient Name Server (web search by hand, 10 arcsec)
    - NED
    - Gaia Alerts
    - AAVSO VSX
    - arXiv, OpenAlex and Zenodo (galaxy name)
    - Skydex
  result: "No earlier report of a transient found. NED lists only the neighbouring galaxy. SIMBAD did not respond, so it could not be checked."
reported_to: "not yet"
---

## Plain-language summary

A new point of light appeared beside a faint galaxy in December 2017, was still there two months later, and was gone by the next December. That is how an exploding star behaves, but it was only noticed nine years later in archive images, so nobody could take the spectrum that would prove it.

## Introduction

The Dark Energy Survey took its wide-field images for other purposes and visited many fields only a few times a year. Sources that sit still but appear only within a few weeks in the NOIRLab Source Catalog can be missed supernovae.

## Methods

The spot was measured on 34 public DECam images from December 2014 to December 2018. The galaxy was removed with images from other seasons, matched in blur, position and scale, and errors come from blank sky and from the same fit at 14 other places at the same distance from the galaxy. A separate image subtraction with circular apertures agrees within 0.1 magnitude in g, i and z; in r its result depends on how the images are matched (21.6 to 21.9).

## Results

The source is detected at 16 to 33 sigma on three nights. It has the width of a star, and it stays within 0.1 arcsec of one position over 65 days, which rules out a Solar System object, while the telescope pointing moved by up to 47 pixels, which argues against a detector flaw. It is absent on every other date.

## Discussion

The type and distance are open. At the galaxy's redshift the source would have an absolute magnitude near -21, in the range of superluminous supernovae, so the galaxy may be a chance neighbour. With four points, no standard template fits well at a normal brightness: a Type Ia shape at redshift 0.2 comes closest (chi-square 6.8) but needs M_B of -21.6, and a Type II-P at redshift 0.05 gives a normal M_B of -15.8 but fits worse (20.9). A flaring active galaxy too faint to see, or an outbursting star in our own Galaxy, is not excluded. Three of 37 exposures were left out: one Y-band image had nothing to compare it with, and in two the spot lay at the edge of a chip. The decisive tests are images from other telescopes between January 2017 and November 2018, and deep imaging to look for a faint host at the spot.
