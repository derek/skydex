---
id: wise-j180442-181820-vanished-giant
name: "WISE J180442.80-181820.8"
short_description: "A likely red giant that lost over 99% of its light for years, equally in every infrared colour, then came back"
claim: "Long, deep, colour-free dimming of a likely red giant: WISE J180442.80-181820.8 was at its normal brightness in 1998 to April 2012, 1.1 mag fainter in April 2013 and 5.0 mag fainter at 0.96 um in April 2014. In 2017 VISTA pictures put it 5.78, 5.78 and 5.76 mag below its 2MASS brightness in J, H and Ks, a factor of about 200 in each. It recovered from September 2019 to September 2020 and has stayed at its old brightness since."
claim_type: "new behaviour of a catalogued source (candidate)"
status: candidate
kind: long-deep-dimming-giant-candidate
uat:
  - "Giant stars"
  - "Eclipses"
  - "Circumstellar disks"
moving: false
discoverer: "Derek Gathright (@derek), with Claude (Anthropic)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/wise-j180442-181820-vanished-giant/wise-2010.webp"
      label: "WISE 3.4 um, 2010"
    - src: "findings/assets/wise-j180442-181820-vanished-giant/wise-2014.webp"
      label: "NEOWISE 3.4 um, 2014"
    - src: "findings/assets/wise-j180442-181820-vanished-giant/wise-2024.webp"
      label: "NEOWISE 3.4 um, 2024"
  fov_arcsec: 182
  survey: auto
  blink_surveys: ["dss2", "ps1", "unwise"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 271.178317
  dec_deg: -18.305774
  epoch_mjd: null
identifiers:
  - "WISE J180442.80-181820.8"
  - "UGPS J180442.80-181820.4"
  - "ZTF20abemyzw"
summary_rows:
  - label: depth in 2017
    value: "J 5.78, H 5.78, Ks 5.76 mag"
    dim: "205, 206 and 201 times fainter than 2MASS in 1999"
  - label: fade
    value: "normal April 2012, 1.1 mag down April 2013, 5.0 mag down April 2014"
    dim: "Pan-STARRS z and y"
  - label: return
    value: "3.3 mag down September 2019, 0.8 in March 2020, 0.06 in September 2020"
    dim: "NEOWISE 3.4 um, light of close neighbours taken off; ZTF i follows the last part"
  - label: length
    value: "at least 1 mag down from April 2013 or earlier to at least September 2019"
    dim: "more than six years"
  - label: before and after
    value: "3.4 um: 7.98 in 2010, 7.86 to 7.98 since late 2020"
    dim: "W1-W2 near 0 both times"
  - label: glow in the dark years
    value: "about 3.5% of normal light left at 4.6 um, 1.1% at 3.4 um, 0.5% at 1.25 to 2.15 um"
    dim: "NEOWISE 2015 to 2018, neighbours fitted; fits a grey 0.5% leak plus dust near 540 K"
  - label: now
    value: "4.4 to 4.8 um: 8.08, 7.99, 7.97"
    dim: "SPHEREx medians on the WISE W2 scale, three visits from 2025 to September 2026; W2 was 7.98 in 2010"
  - label: control
    value: "8 neighbours scatter by at most 0.034 mag"
    dim: "same 28 VISTA Ks pictures, 2016 to 2019"
  - label: what it needs
    value: "a spectrum, old plates, and a watch for the next one"
    dim: "Ks about 8.3 now"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Magnitudes fainter than normal"
    invert_y: true
    series:
      - label: "i, 0.75 um (Pan-STARRS, ZTF)"
        color: "#6D28D9"
        style: points
        points: [[2009.72, 0.00], [2010.42, -0.12], [2010.55, 0.08], [2013.54, 2.29], [2020.31, 1.08], [2020.32, 1.05], [2020.38, 1.17], [2020.41, 1.08], [2020.46, 0.75], [2020.49, 0.60], [2020.55, 0.66], [2020.57, 0.65], [2020.62, 0.49], [2020.65, 0.21], [2025.54, -0.02], [2025.58, 0.01], [2025.61, 0.03]]
      - label: "z and y, 0.87 and 0.96 um (Pan-STARRS)"
        color: "#B45309"
        style: points
        points: [[2010.24, -0.01], [2010.28, -0.11], [2010.67, 0.03], [2010.68, 0.00], [2012.30, 0.01], [2013.26, 1.11], [2013.26, 1.27], [2014.27, 5.01]]
      - label: "J and H, 1.25 and 1.65 um (VISTA)"
        color: "#15803D"
        style: points
        points: [[2017.53, 5.76], [2017.58, 5.77], [2017.62, 5.78], [2017.63, 5.84], [2017.63, 5.79], [2017.64, 5.78], [2017.64, 5.78]]
      - label: "Ks, 2.15 um (VISTA)"
        color: "#0B6FA4"
        style: points
        points: [[2016.55, 4.91], [2016.55, 4.90], [2016.58, 4.89], [2016.59, 4.90], [2016.61, 4.88], [2016.63, 4.89], [2016.64, 4.93], [2016.65, 4.96], [2016.66, 5.06], [2016.67, 5.09], [2017.45, 5.73], [2017.49, 5.78], [2017.50, 5.80], [2017.53, 5.70], [2017.55, 5.76], [2017.55, 5.68], [2017.57, 5.79], [2017.57, 5.72], [2017.57, 5.75], [2017.58, 5.79], [2017.64, 5.76], [2017.65, 5.73], [2017.65, 5.71], [2018.25, 5.66], [2018.30, 5.66], [2018.59, 5.67], [2018.59, 5.66], [2019.30, 5.44]]
      - label: "3.4 um (WISE, NEOWISE)"
        color: "#C2410C"
        style: points
        points: [[2010.25, 0.06], [2019.67, 3.27], [2020.22, 0.77], [2020.67, 0.06], [2021.22, 0.04], [2021.67, -0.02], [2022.22, -0.06], [2022.67, 0.01], [2023.22, 0.00], [2023.67, 0.05], [2024.22, -0.01]]
      - label: "3.4 um in the dark years, neighbours fitted (NEOWISE)"
        color: "#D97706"
        style: points
        points: [[2014.23, 4.13], [2014.72, 4.79], [2015.22, 4.99], [2015.70, 4.86], [2016.22, 4.78], [2016.69, 4.42], [2017.22, 5.12], [2017.68, 4.96], [2018.22, 4.98], [2018.67, 4.95], [2019.22, 4.81]]
      - label: "4.6 um in the dark years, neighbours fitted (NEOWISE)"
        color: "#BE123C"
        style: points
        points: [[2014.23, 2.80], [2014.72, 3.54], [2015.22, 3.63], [2015.70, 3.67], [2016.22, 3.52], [2016.69, 3.43], [2017.22, 3.78], [2017.68, 3.73], [2018.22, 3.67], [2018.67, 3.61], [2019.22, 3.51]]
reproduce:
  command: "python3 findings/code/wise-j180442-181820-vanished-giant/verify.py"
  files:
    - path: findings/code/wise-j180442-181820-vanished-giant/verify.py
      label: "Recomputes the quoted numbers from the tables"
    - path: findings/code/wise-j180442-181820-vanished-giant/photometry.py
      label: "Downloads the VISTA pictures from ESO and measures the star again"
    - path: findings/code/wise-j180442-181820-vanished-giant/erupt.py
      label: "The search of the patches (Star Hunter code)"
    - path: findings/code/wise-j180442-181820-vanished-giant/pick_all_brightness.csv
      label: "Every brightness used, with its source"
    - path: findings/code/wise-j180442-181820-vanished-giant/pick_vista.csv
      label: "VISTA brightness, 35 pictures"
    - path: findings/code/wise-j180442-181820-vanished-giant/neighbours_vista.csv
      label: "Eight steady neighbours in the same pictures"
    - path: findings/code/wise-j180442-181820-vanished-giant/pick_ztf_i.csv
      label: "ZTF i-band readings"
    - path: findings/code/wise-j180442-181820-vanished-giant/neowise_exposures.csv
      label: "NEOWISE single exposures at the star, 2014 to 2024"
    - path: findings/code/wise-j180442-181820-vanished-giant/leftover_infrared.py
      label: "Downloads the NEOWISE exposures and measures the light left while the star was dark"
    - path: findings/code/wise-j180442-181820-vanished-giant/leftover_infrared.csv
      label: "Light left at 3.4 and 4.6 um, half year by half year"
    - path: findings/code/wise-j180442-181820-vanished-giant/leftover_empty_places.csv
      label: "The same measurement at 29 empty places nearby"
    - path: findings/code/wise-j180442-181820-vanished-giant/wise_images.csv
      label: "The NEOWISE exposures used"
    - path: findings/code/wise-j180442-181820-vanished-giant/decam_red_light.py
      label: "Downloads five Dark Energy Camera pictures of 2013 and 2014 and measures the star and two neighbours"
    - path: findings/code/wise-j180442-181820-vanished-giant/decam_red_light_2013_2014.csv
      label: "Red-light brightness in those five pictures"
    - path: findings/code/wise-j180442-181820-vanished-giant/wise_neighbours.csv
      label: "Neighbours fitted, from VISTA pictures of the dark years"
    - path: findings/code/wise-j180442-181820-vanished-giant/pick_spherex.csv
      label: "SPHEREx measurements, 86 images"
    - path: findings/code/wise-j180442-181820-vanished-giant/vista_images.csv
      label: "ESO file names of the VISTA pictures"
    - path: findings/code/wise-j180442-181820-vanished-giant/brightened_301_stars.csv
      label: "All 301 stars that brightened, with verdicts"
    - path: findings/code/wise-j180442-181820-vanished-giant/patches.csv
      label: "The 191 patches searched"
  repo: null
  data_inputs: "NEOWISE-R single exposures (AWS), AllWISE, VISTA VVVX pictures (ESO), Pan-STARRS DR2 detections (MAST), Dark Energy Camera pictures (NOIRLab Data Lab), ZTF (SNAD), SPHEREx public images (IRSA), 2MASS, DENIS, UKIDSS GPS, VPHAS+"
credit:
  observed_by: "WISE and NEOWISE, VISTA (VVVX), Pan-STARRS, ZTF, SPHEREx, 2MASS, DENIS"
  measured_by: "Survey catalogues; Derek Gathright with Claude (VISTA and SPHEREx photometry)"
  found_by: "Derek Gathright (@derek), with Claude (Anthropic), in a Star Hunter eruptingstar hunt"
data:
  survey: "NEOWISE-R, AllWISE, VVVX, Pan-STARRS, ZTF"
  release: "NEOWISE 2014 to 2024; VVVX 2016 to 2019; Pan-STARRS DR2; ZTF to 2025; SPHEREx public images to September 2026"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-26"
  sources:
    - "Skydex: every finding, by name and position"
    - "VizieR: 160 catalogue tables whose sky coverage includes the star"
    - "VSX; TNS copy; Rochester supernova list; Gaia DR3 and DR4 supernova classes"
    - "Papers citing Gaia17bpp (arXiv 2306.12409) by title; text of the Gattini-IR large-amplitude list (arXiv 2510.18959); web search"
    - "SIMBAD, through its South African mirror on 24 December: nothing within 20 arcsec (11 other stars within 3 arcmin, so the search works). The mirror did not answer on 26 December"
    - "Gaia Science Alerts, full list of 27,076 alerts: the nearest is 987 arcsec away"
    - "Fink and ALeRCE cone searches: only ZTF20abemyzw. Star Hunter brief-light check (Rochester list, TNS copy, Open Supernova Catalog, VSX, SkyBoT): not listed"
    - "Not checked: the live TNS search, which asks for a login"
  result: "Listed only in ordinary catalogues, in a machine-made young star candidate list (J/MNRAS/458/3479), and as the unclassified alert ZTF20abemyzw from its return. No published report of the dimming was found."
reported_to: "Star Hunter report 180; no astronomical authority yet"
---

## Plain-language summary
A star that looks like a red giant shone steadily for years. Then, between 2012 and 2014, more than 99 percent of its light went away. In 2017 only half a percent was left. By late 2020 all of it was back. Something huge and dark, perhaps a disc of dust around an unseen partner, may have passed in front.

## Introduction
A few giants are known to fade for months or years when something opaque crosses them. Gaia17bpp lost 4.5 magnitudes for over 6.5 years (arXiv 2306.12409), and VVV-WIT-08 blinked for a few hundred days (arXiv 2106.05300). This star looks like a member of that group, and in Ks it faded more than 5.7 magnitudes.

## Methods
The star turned up in a search for young stars that brightened between the 2014 and 2024 NEOWISE exposures: 6,601,375 stars in 191 Milky Way patches, 301 of them brighter. Its 2010 brightness matched its 2024 brightness, so it had returned and not erupted. We then measured it in 35 VISTA pictures that were not used to find it, against 34 to 52 nearby 2MASS stars each, and in 86 usable SPHEREx images from 2025 and 2026, fitted together with its neighbours.

## Results
| When | Fainter than normal by | Where |
| --- | --- | --- |
| 1998 to April 2012 | 0 | DENIS, 2MASS, WISE, Pan-STARRS |
| April 2013 | 1.1 (y), 1.3 (z) | Pan-STARRS |
| 6 May 2013 | about 2 (r) | Dark Energy Camera |
| July 2013 | 2.3 (i) | Pan-STARRS |
| April 2014 | 5.0 (y) | Pan-STARRS |
| 28 and 29 June 2014 | more than 2.7 (r), not seen | Dark Energy Camera |
| Mid 2016 | 4.9 (Ks) | VISTA |
| Mid 2017 | 5.78 (J), 5.78 (H), 5.76 (Ks) | VISTA |
| April 2019 | 5.4 (Ks) | VISTA |
| September 2019 | 3.3 (3.4 um), 2.7 (4.6 um) | NEOWISE |
| March 2020 | 0.8 (3.4 um), 0.7 (4.6 um) | NEOWISE |
| April to August 2020 | 1.1 to 0.2 (i), with dips near 23 May and 23 July | ZTF |
| Since September 2020 | 0 | NEOWISE, ZTF, SPHEREx |

The faint VISTA source lies within about 0.2 arcsec of the star's position and has the star's own colours. The September 2019 and March 2020 NEOWISE values have the steady light of the dark years taken off. In two Dark Energy Camera pictures of 6 May 2013 the star is at about r 23.4 (23.2 to 23.5 from sky noise, and the choice of background level moves it by up to 0.4 in this crowded field), against 21.25 when normal. In the sharpest picture of June 2014 nothing is there to r 23.9. Two neighbours of r 21.6 and 22.0 keep their brightness in all five pictures.

**A glow in the dark years.** We fitted the star's place and its neighbours together in about 430 NEOWISE exposures. In 2015 to 2018, 3.4 to 3.5% of the normal 4.6 um light was still there, and 1.0 to 1.2% at 3.4 um, against 0.5% at 1.25 to 2.15 um. The same fit at 29 empty places nearby never gave more than 0.12%. The light sits within 0.6 arcsec of the star, and an unrelated source that red falls so close about once in a million tries. The separate unTimely catalogue gives the same 4.6 um brightness. From late 2014 to early 2019 it stayed between 3.1 and 4.3% at 4.6 um. A grey 0.5% leak plus dust near 540 K (460 to 620 K) fits all five wavelengths, and that dust would send out about 0.3% of the giant's light. In 2010, before the fade, the star was about 0.5 magnitudes brighter at 12 um than similar stars nearby, roughly what such dust would add. That is only a hint, because 13% of those stars show as much. The 4.6 um glow is measured two ways. The 3.4 um glow rests on our fit alone, because the unTimely catalogue lists no source there in those years. Our fit does recover a neighbour 4 arcsec away that unTimely also misses, at a sensible colour (Ks minus 3.4 um of 0.35). The dust temperature depends on that 3.4 um value.

A straight line through the 2013 and 2014 readings, in magnitudes, starts near December 2012. The last normal reading is from 20 April 2012, and no picture we found fills the gap. So the event lasted about 7.8 years, with a slow fall and a faster return.

## Discussion
The dimming needs a screen in front of the star. A pulsating giant would have to shrink about 14 times in radius with no change of temperature to lose the same share of light at 1.25, 1.65 and 2.15 um.

The middle of the event was opaque, so the equal loss there says little about the size of the dust grains: the last 0.5% may be starlight leaking or scattered around the edge. The edges are a little red (1.3 mag in z against 1.1 in y in April 2013), as ordinary dust would be.

The steady glow argues for dust that is warmed by a star, and not for a cold interstellar cloud drifting by. It fits a disc of dust around an unseen partner. Epsilon Aurigae, a star eclipsed by such a disc every 27 years, has a disc at 550 K (arXiv 1003.3694). Two other readings stay open. The 4.6 um light could be starlight coming through a very deep and very even screen. Or the giant could have made the dust itself, as R Coronae Borealis stars do. Against that, the glow is weak, the star fell for over a year and came back faster than it fell, and no other fade is known. The star is also in a machine-made list of young star candidates, and young stars with tilted discs can dip for years. Its colours look like a reddened giant with little extra infrared light, so we rate that reading low, but only a spectrum can rule it out. The dark years were not flat: Ks was 13.2 in mid 2016, 14.1 in 2017 and 13.75 in April 2019.

The giant label rests on colours alone (J-Ks 2.50, bright at 2 um), and Gaia has no entry at its place, so its distance is unknown. No repeat is seen: readings from 1980 to 2026 leave no room for one every 22 years or less. The two dips in 2020 could be structure in the screen or the star's own small changes. A spectrum now would show whether it is an ordinary giant or a carbon-rich dust maker.
