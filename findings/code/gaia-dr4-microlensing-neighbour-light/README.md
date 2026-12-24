# How the input tables were made

- `events.csv`: the 291 rows of `gaiadr4.vari_microlensing` whose star has another `gaiadr4.gaia_source` entry within 1 arcsec. `sep_arcsec` and `pa_deg` point from the event star to the nearest one, `neighbour_light_ratio` is 10^(-0.4 (G_neighbour - G_star)). `tmax`, `te`, `u0` are the `paczynski0` values, times are JD - 2455197.5. The OGLE column lists OGLE-IV early-warning events (2013 to 2019) within 2.5 arcsec, with the offset, the peak time difference and the OGLE timescale in days.
- `visits_1.csv`, `visits_2.csv`: Gaia DR4 epoch photometry (fluxes in e-/s) for those stars; `event` is the row number in `events.csv`, from 0. `scan` is the scan position angle in degrees from `gaiadr4.commanded_scan_law`, taken from the row nearest in time whose field centre lies within 0.5 degrees of the star.
- `results.csv`: written by `check_neighbours.py`. Extra light is given as a fraction of the quiet level (0.5 = 50 per cent brighter).

Rule for "neighbour": every event visit brighter than half the peak rise has the two stars within 0.13 arcsec along the scan, and the middle rise is 0.6 to 1.67 times the neighbour light expected to enter the window.
