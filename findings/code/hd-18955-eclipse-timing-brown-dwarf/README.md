# Where each file comes from

- `tess_eclipses.csv`: TESS light of TIC 98827212 within 0.46 d of each eclipse. Sector 4: SPOC 2-minute light. Sectors 31 and 109: light summed from the public full-frame pixels (TESScut), times corrected for the star's own place on the sky.
- `speeds.csv`: published speeds: 23 pairs from Fekel et al. 2004 (`new` = 0) and 8 from HERMES (`new` = 1), BJD - 2450000, km/s.
- `positions.csv`: ten published star-to-star positions from the PIONIER interferometer (Halbwachs et al. 2016), mas and degrees.
- `gaia_visits.csv`: Gaia DR4 epoch astrometry of 5154084145316239744, averaged per visit. `psi` scan angle (rad), `al` along-scan position (mas), `pf` parallax factor, `yr` years from the middle of the visits.
- `pairmodel.py`, `trio.py`, `clock.py`: star discs with limb darkening; the three-body model (rebound IAS15 with a relativity term, light travel included); every eclipse time.
- `fits.json`: the best fit, the fit made without sector 31, and the error sizes used.
- `analysis.py`: recomputes every number, writes `results.json` and `next_eclipses.csv`. With `--refit` it fits again.
- `figure.py`: draws the figure from the tables `eclipse_chart.csv`, `eclipse_times.csv`, `model_clock.csv`, `gaia_sway.csv`, `sway_curve.csv`.
- `clock_chart.csv`: the numbers in the page chart, the same as `eclipse_chart.csv` with one column per eclipse.
- `dipsearch.py`: the single-dip search that flagged the star.
