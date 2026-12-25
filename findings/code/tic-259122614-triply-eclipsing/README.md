`python3 analysis.py` recomputes the model's misfit for both star orders, the pair's tidal ripple and the next eclipses, and writes `results.json` (numpy, scipy, pandas; seconds).

- `threestars.py`: the three-star model. Nineteen numbers: three masses, tilt and direction of the pair's orbit, shape, direction, period and timing of the outer orbit, its tilt, three radii, two light shares, unblocked light, a timing shift for the pair, the mean speed and how much the pair's blended lines follow the brighter star. `de` is the search, `chain` the error-bar sampler.
- `tess_s12.csv`, `tess_s99.csv`: TESS full-frame pixels (TESScut) summed within 1.6 pixels of the star, sky removed, the pair's 1.185 d ripple divided out; times in BTJD (TDB). Sector 99 keeps points flagged for pointing jitter, because the eclipse sits among them.
- `gaia_speeds.csv`: 33 Gaia DR4 visit speeds (`EPOCH_PARAMETERS_RVS_SINGLE`), times moved to BTJD (t - 1802.5).
- `quiet_light.csv`: light in which no eclipse was seen (Gaia's 107 brightness visits, TESS sector 65, sector 100 before BTJD 4078), used to penalise models that forecast eclipses there.
- `neighbours_2026.csv`: the same 2.4-hour window of 1 February 2026 measured for the star and 31 neighbours in the same pictures.
- `gaia_forecast.csv`: 1,000 draws of Gaia DR4's orbit carried to the 2019 and 2026 line-ups.
- `next_eclipses.csv`: eclipse forecasts to 2030 from the model's error-bar chains (early, middle, late).

Gaia DR4 orbit times count from J2017.5 (BTJD = t + 936.875).
