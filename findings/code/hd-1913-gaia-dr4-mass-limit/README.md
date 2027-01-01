# HD 1913, files

- `analysis.py`: recomputes every number in the entry from the three CSV files below (`python3 analysis.py`, about a minute; numpy, scipy, pandas). Writes `results.json` and `gaia_mass_limits.csv`.
- `tess_dip_10min.csv`: TESS sector 104, SPOC 2-minute light, 10-minute averages within 2.2 d of the dip. Times are BJD - 2457000.
- `tess_all_sectors_30min.csv`: all 12 sectors in 30-minute medians. Sectors 28, 29, 102-105: SPOC 2-minute. Sectors 1, 2, 68, 69: TESS-SPOC full-frame. Sectors 95, 96: QLP full-frame.
- `gaia_dr4_visits.csv`: Gaia DR4 epoch astrometry, one weighted mean position per visit along the scan, in milliarcseconds.
- `dipsearch.py`: the single-dip search used on every light curve.
- `locate.py`: finds which star in the TESS pixels lost the light (needs the network: MAST pixel file, TESS pixel response files, Gaia DR3).
- `limit_chart.csv`: the numbers in the chart (a round orbit, and the worst case over orbits of eccentricity 0, 0.3 and 0.6).

Data: NASA TESS (MAST), ESA Gaia DR4.
