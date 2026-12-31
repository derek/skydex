---
id: macho-forgotten-supernova-candidates
name: DGM01-01
batch_count: 36
short_description: 36 possible supernovae from 1993 to 1999, found behind the Magellanic Clouds in data from a hunt for lenses
claim: '36 one-time flares from 1993 to 1999 in public MACHO photometry of the Magellanic Clouds are archival supernova candidates in
  background galaxies: 20 strong, 16 possible, no spectra. The lead, DGM01-01, peaked near V = 18.6 in September 1999 beside the galaxy
  WISEA J054222.60-664417.2 (NED redshift 0.0302), about absolute magnitude -17.0 before dust. Three of the 36 were MACHO microlensing
  alerts: 97-LMC-7 (strong), 98-LMC-2 and 99-LMC-3 (both possible).'
claim_type: archival transient candidates
status: candidate
kind: supernova-candidate
uat:
- Supernovae
- Transient sources
- Magellanic Clouds
- Sky surveys
moving: false
discoverer: Derek Gathright (@derek), with Claude (Anthropic)
discovered_date: '2026-12-31'
viewer: data-plot
images:
  figure: findings/assets/macho-forgotten-supernova-candidates/galaxies.webp
  figure_caption: The 20 strong candidates on VISTA survey pictures (Y band), 18″ wide, north up, east left. The circle, 1″ in radius,
    marks each flare. Based on data obtained from the ESO Science Archive Facility (VMC, programme 179.B-2003), CC BY 4.0.
  cutouts:
  - src: findings/assets/macho-forgotten-supernova-candidates/1997-09-26.webp
    label: DGM01-01 · 26 Sep 1997 · MACHO blue band · not there
  - src: findings/assets/macho-forgotten-supernova-candidates/1999-09-02.webp
    label: DGM01-01 · 2 Sep 1999 · MACHO blue band · bright
  - src: findings/assets/macho-forgotten-supernova-candidates/difference.webp
    label: DGM01-01 · 1999 minus 1997
  - src: findings/assets/macho-forgotten-supernova-candidates/vista.webp
    label: DGM01-01 · the galaxy in VISTA Y band, years later
  cutout_label: Lead candidate (N up, E left) · MACHO Project (public domain); ESO/VISTA VMC (CC BY 4.0)
  fov_arcsec: 25
coords:
  ra_deg: 85.59039
  dec_deg: -66.73881
  epoch_mjd: 51431.7
identifiers:
- DGM01-01
- MACHO 67.10136.329
- MACHO 97-LMC-7
- MACHO 98-LMC-2
- MACHO 99-LMC-3
- MACHO 206.16888.1496
- MACHO 16.5885.934
- MACHO 67.10135.151
- MACHO 213.15170.602
- MACHO 206.16947.1542
- MACHO 33.9866.898
- MACHO 48.2750.479
- MACHO 70.10749.837
- MACHO 48.2142.1064
- MACHO 16.6009.648
- MACHO 26.9329.398
- MACHO 40.2674.234
- MACHO 64.7968.591
- MACHO 37.5583.378
- MACHO 45.1398.376
- MACHO 58.6142.622
- MACHO 28.11759.376
- MACHO 56.4450.614
- MACHO 70.11469.510
- MACHO 28.11888.345
- MACHO 32.11081.744
- MACHO 74.13634.668
- MACHO 64.8333.280
- MACHO 207.16433.1848
- MACHO 211.16530.1606
- MACHO 64.8206.677
- MACHO 36.7274.808
- MACHO 60.7708.861
- MACHO 37.6429.747
- MACHO 40.3162.194
- MACHO 16.5640.2096
- MACHO 68.10842.717
- MACHO 16.6122.880
- MACHO 37.5708.498
- MACHO 33.9867.1595
summary_rows:
- label: batch
  value: 36 candidates, 1993 to 1999
  dim: 20 strong, 16 possible; peak V 18.6 to 21.5
- label: galaxies
  value: 28 of 36 on or beside a clear galaxy
  dim: 3 more on a faint smudge; 1 of 48 random spots showed a clear galaxy
- label: colour test
  value: 22 of 22 turned redder
  dim: 14 by 2 sigma or more, 11.7 sigma together; a single lens keeps its colour
- label: second telescope
  value: 11 of 36 seen by EROS-2
  dim: each at 6 sigma or better, on the same dates
- label: old lens alerts
  value: 97-LMC-7, 98-LMC-2, 99-LMC-3
  dim: DGM01-14 (strong), DGM01-29 and DGM01-33 (possible)
- label: same galaxy, twice
  value: DGM01-06 (1995) and Gaia22cwa (2022)
  dim: 4.2 arcsec apart in one galaxy behind the Small Cloud; Gaia22cwa has no published type that we found
- label: lead candidate
  value: z = 0.0302, peak M_V about -17.0
  dim: redshift of the galaxy from NED; dust not removed
- label: search
  value: 12.8 million star records
  dim: 6 fields of the Small Cloud, 52 outer fields of the Large Cloud; SN 1998er and three known lenses found again
viewer_data:
  plot:
    mode: timeseries
    x_label: Date (MJD)
    y_label: Extra light (flux, zero point 25 mag)
    series:
    - label: MACHO blue (V)
      color: '#1d4ed8'
      style: points
      points:
      - - 51381.75
        - 45.2
        - 45.5
      - - 51394.75
        - 25.0
        - 30.7
      - - 51404.78
        - 47.8
        - 23.7
      - - 51407.82
        - 14.7
        - 34.2
      - - 51411.7
        - 141.6
        - 32.7
      - - 51420.68
        - 281.0
        - 24.0
      - - 51423.71
        - 429.1
        - 31.8
      - - 51427.75
        - 321.9
        - 55.3
      - - 51433.67
        - 357.2
        - 26.0
      - - 51435.68
        - 374.1
        - 24.9
      - - 51439.77
        - 186.0
        - 36.7
      - - 51443.78
        - 256.4
        - 30.7
      - - 51450.68
        - 77.9
        - 20.6
      - - 51462.59
        - 117.1
        - 112.0
      - - 51463.76
        - 96.6
        - 33.2
      - - 51470.63
        - 166.0
        - 40.0
      - - 51472.57
        - 134.6
        - 43.4
      - - 51477.65
        - 69.2
        - 44.1
      - - 51479.5
        - 86.9
        - 24.3
      - - 51488.59
        - 87.9
        - 22.9
      - - 51491.63
        - 126.4
        - 43.1
      - - 51493.62
        - 28.1
        - 16.9
      - - 51495.64
        - 70.7
        - 32.5
      - - 51505.6
        - 44.0
        - 31.0
      - - 51510.59
        - -16.6
        - 15.3
      - - 51512.73
        - 58.6
        - 24.0
      - - 51514.62
        - 25.7
        - 17.9
      - - 51515.7
        - 51.3
        - 18.9
      - - 51530.56
        - 12.4
        - 52.1
      - - 51532.7
        - 45.6
        - 25.3
      - - 51542.58
        - -0.9
        - 38.8
    - label: MACHO red (R)
      color: '#c83232'
      style: points
      points:
      - - 51381.75
        - 71.8
        - 115.8
      - - 51390.83
        - 55.4
        - 121.5
      - - 51394.75
        - 78.0
        - 91.8
      - - 51404.78
        - 20.9
        - 67.0
      - - 51407.82
        - 55.4
        - 84.8
      - - 51411.7
        - 104.7
        - 77.1
      - - 51420.68
        - 90.5
        - 44.3
      - - 51423.71
        - 161.5
        - 57.5
      - - 51427.75
        - 450.8
        - 92.9
      - - 51433.67
        - 237.2
        - 43.4
      - - 51435.68
        - 213.7
        - 38.0
      - - 51439.77
        - 317.8
        - 78.3
      - - 51443.78
        - 92.3
        - 94.5
      - - 51450.68
        - 151.1
        - 48.8
      - - 51463.76
        - 176.1
        - 83.4
      - - 51470.63
        - 53.4
        - 111.6
      - - 51472.57
        - 170.4
        - 104.5
      - - 51477.65
        - 147.0
        - 110.9
      - - 51479.5
        - 124.3
        - 68.3
      - - 51488.59
        - 77.0
        - 69.2
      - - 51491.63
        - 104.7
        - 109.4
      - - 51493.62
        - 24.1
        - 47.7
      - - 51495.64
        - 75.7
        - 82.0
      - - 51505.6
        - 85.8
        - 85.1
      - - 51510.59
        - 45.5
        - 35.9
      - - 51512.73
        - 40.5
        - 61.0
      - - 51514.62
        - 40.5
        - 45.4
      - - 51515.7
        - 55.9
        - 53.5
      - - 51530.56
        - 82.5
        - 118.3
      - - 51532.7
        - 59.1
        - 73.1
      - - 51542.58
        - 12.0
        - 85.4
reproduce:
  command: python3 findings/code/macho-forgotten-supernova-candidates/recheck.py findings/code/macho-forgotten-supernova-candidates/candidates.csv
    findings/code/macho-forgotten-supernova-candidates/macho_light_curves.csv
  files:
  - path: findings/code/macho-forgotten-supernova-candidates/recheck.py
    label: Recomputes peak dates, peak brightness and the colour test from the two tables (numpy, pandas)
  - path: findings/code/macho-forgotten-supernova-candidates/candidates.csv
    label: 'All 40 flares looked at closely: place, date, brightness, galaxy, tests, grade'
  - path: findings/code/macho-forgotten-supernova-candidates/macho_light_curves.csv
    label: Binned MACHO brightness of all 40, usual light removed
  - path: findings/code/macho-forgotten-supernova-candidates/planted_lens_test.csv
    label: How many planted lenses the search found again
  - path: findings/code/macho-forgotten-supernova-candidates/scan2.c
    label: First pass over every star (reference)
  - path: findings/code/macho-forgotten-supernova-candidates/fetch_and_scan_tile.sh
    label: Download and scan one MACHO tile (reference)
  - path: findings/code/macho-forgotten-supernova-candidates/lib.py
    label: Reader for the first-pass output (reference)
  - path: findings/code/macho-forgotten-supernova-candidates/fitlib.py
    label: Fitting helpers (reference)
  - path: findings/code/macho-forgotten-supernova-candidates/fit_lens.py
    label: Lens fit (reference)
  - path: findings/code/macho-forgotten-supernova-candidates/photo_difference.py
    label: Photo subtraction (reference; needs MACHO images)
  - path: findings/code/macho-forgotten-supernova-candidates/positions.py
    label: Positions tied to Gaia DR4 (reference)
  - path: findings/code/macho-forgotten-supernova-candidates/supernova_templates.py
    label: Supernova template fits (reference; needs sncosmo)
  - path: findings/code/macho-forgotten-supernova-candidates/lens_against_supernova.py
    label: Lens against supernova templates (reference)
  - path: findings/code/macho-forgotten-supernova-candidates/eros2_lookup.py
    label: EROS-2 lookup at VizieR (reference)
  - path: findings/code/macho-forgotten-supernova-candidates/vista_cutouts.sh
    label: VISTA cutouts from the ESO archive (reference)
  data_inputs: MACHO photometry and images (macho.nci.org.au); EROS-2 light curves (VizieR II/390); VISTA VMC images (ESO archive);
    Gaia DR4 positions; NED redshifts
credit:
  observed_by: The MACHO Project; EROS-2; ESO VISTA (VMC survey); ESA Gaia, DPAC and the Photometric Science Alerts Team (http://gsaweb.ast.cam.ac.uk/alerts)
  measured_by: Claude (Anthropic), for Derek Gathright
  found_by: Derek Gathright (@derek), with Claude (Anthropic)
data:
  survey: MACHO photometry database and images; EROS-2 (VizieR II/390); VISTA VMC; Gaia DR4
  release: Public releases
  usage_rules: MACHO data are in the public domain. VISTA images are CC BY 4.0 (ESO). The EROS-2 light curves are not copied here; get
    them from VizieR II/390.
known_check:
  date: '2026-12-31'
  sources:
  - 'VSX, 10 arcsec around each flare: no match, except Gaia22cwa 4.2 arcsec from DGM01-06, a separate flare 27 years later'
  - 'Gaia Alerts, 20 arcsec: only that one'
  - 'CBAT list of supernovae (2,524 positions read): none of the 36; SN 1998er, in our fields, was found again as a test'
  - 'SIMBAD (South African mirror) and NED around each flare: no supernova'
  - 'SIMBAD entries of 98-LMC-2 and 99-LMC-3: no references'
  - 'Bennett 2005 (microlensing optical depth paper): 97-LMC-7 is only said to lie outside the fields then studied'
  - 'Skydex main branch at 28d0527b0: none of the 40 MACHO star names'
  - 'Web search for the three alert names with supernova: nothing'
  - 'NOT CHECKED: MACHO''s own archived alert pages (the web archive could not be reached from here), the Transient Name Server, and
    where NED''s redshifts come from'
  result: None of the 36 is reported as a supernova in any list that could be checked
reported_to: not yet
---

## Plain-language summary
In the 1990s the MACHO project watched the two Magellanic Clouds, looking for stars briefly magnified by dark objects passing in front. We searched the parts of its public data that no published paper had covered in full, and found no new lens. Instead we found 36 single flares that look like exploding stars in galaxies far behind the Clouds. Three had been announced at the time as possible lenses. Nobody took a spectrum that we know of, so these remain candidates.

## Introduction
The [main MACHO result for the Large Cloud](https://arxiv.org/abs/astro-ph/0001272) used 30 of its 82 fields, and treated supernovae behind the Cloud as a nuisance to be removed. We searched the other 52 fields and all 6 fields of the Small Cloud. DGM01-01 to DGM01-36 are our own labels: the lead first, then the strong candidates by date, then the possible ones by date.

## Methods
We scanned 12.8 million star records for one rise and fall in both of MACHO's colours, fitted a lens to each survivor, and looked at the leftovers by eye. For each we subtracted MACHO photographs taken before and at the peak, tied the position to Gaia DR4 stars, and looked at the spot in deep VISTA survey pictures.

The peak is the brightest 16 days in both colours together. For the colour test we divided blue by red extra light from 25 days before to 8 days after the peak, and again 18 to 75 days after it. A lens leaves this ratio unchanged; an expanding, cooling supernova turns redder.

A candidate is strong if it lies on or beside a clear galaxy and passes at least two of four tests: EROS-2 saw it too; it stands out by 5 sigma in both colours of the photographs; it turned redder by 2 sigma or more; or a supernova template fits better than a lens by at least 10 in chi-squared. The others are possible.

## Results
Of the 36, 28 lie on or beside a clear galaxy and 3 on a faint smudge; 5 show no galaxy. At 48 random spots in the same fields, one showed a clear galaxy. EROS-2, a separate telescope in Chile, recorded 11 of the flares on the same dates.

![Blue-to-red ratio of the extra light near the peak and later; every flare lies below the line where a lens would sit](assets/macho-forgotten-supernova-candidates/colour_test.webp)

All 22 flares with enough data turned redder, 14 of them by 2 sigma or more.

The lead, DGM01-01, is absent in 1997, bright on 2 September 1999, and lies in the outer light of a galaxy at redshift 0.0302. DGM01-19 peaked near V = 18.9 in August 1999 in an edge-on galaxy, 2MFGC 4185, at redshift 0.0545. It stayed bright for about 70 days and then dropped, as type II supernovae with a plateau do. Its peak was near absolute magnitude -18.

The galaxy of DGM01-06, which flared in October 1995, had another flare in July 2022: Gaia22cwa, a "blue transient" of magnitude 18.0 that faded by 2.7 magnitudes in ten weeks. The two lie 4.2 arcseconds apart, well beyond the position error, so this galaxy may have shown us two supernovae in 27 years.

Of the three old alerts, 97-LMC-7 (DGM01-14) is strong and was seen by EROS-2. 98-LMC-2 (DGM01-29) and 99-LMC-3 (DGM01-33) lie on or beside galaxies but pass only one test each.

## Discussion
These are candidates from brightness alone. For 10 of the 36, the lead, DGM01-19 and 99-LMC-3 among them, a lens curve fits the shape better than the few supernova templates we tried. For the lead and DGM01-19 the change of colour, the galaxy and the second telescope argue against a lens. For 99-LMC-3 the case is weaker, since it reddened by only 1.9 sigma. At least 11 of the 36 lie close to a galaxy's centre, where a flare from the core is possible. The five with no galaxy could be outbursting stars. Four more flares fit neither picture and are in the table without a label.

The light is long gone. Spectra of the galaxies would give distances and true brightness, starting with 97-LMC-7, and MACHO's own notes on its three alerts may say more than we could reach.

This paper utilizes public domain data obtained by the MACHO Project, jointly funded by the US Department of Energy through the University of California, Lawrence Livermore National Laboratory under contract No. W-7405-Eng-48, by the National Science Foundation through the Center for Particle Astrophysics of the University of California under cooperative agreement AST-8809616, and by the Mount Stromlo and Siding Spring Observatory, part of the Australian National University. EROS-2 data: EROS collaboration, [arXiv 2512.12745](https://arxiv.org/abs/2512.12745). We acknowledge ESA Gaia, DPAC and the Photometric Science Alerts Team (http://gsaweb.ast.cam.ac.uk/alerts).
