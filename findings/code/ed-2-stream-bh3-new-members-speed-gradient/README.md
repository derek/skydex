# Tables

**desi.csv**: DESI DR1 stars with [Fe/H] between -2.65 and -1.85, within 8 kpc. `offset_widths` is the distance, in widths, from a speed model that changes in a straight line with place. Below 2.5: on the stream. 5 to 9: the comparison shell. Stars between 2.5 and 5 are left out.

- Model at x, y, z (kpc, Sun at x = -8.122): out = -121.5 + 1.2(x+8.1) - 6.8y + 6.5(z-1.5); around = -263.6 - 12.1(x+8.1) + 4.9y + 10.9(z-1.5); up = -124.8 - 2.4(x+8.1) + 3.6y + 1.1(z-1.5). Widths 6.0, 15.8 and 9.2 km/s.
- `v_out`, `v_around`, `v_up`: speeds in the Milky Way's frame (km/s). Negative "around" is against the disc's turn. `speed_from_sun`: the measured line-of-sight speed.
- `dist_kpc`: the DESI SPDist distance. `earlier_list`: Kim2025 or Dodd2023 (which also stands for Balbinot and others 2023).

**sdss.csv**: SDSS stars not in DESI, RA 150 to 300. For each star the model predicts speed and motion on the sky, leaving the distance free (`motion_dist_kpc`, best fit). `misfit` is the chi-squared of three numbers. `brightness_ok` is 1 when the star's colour suits that distance. "Reversed" rows repeat the test with one speed of the model reversed.

**speeds-chart.csv**: the chart. Outward speeds corrected to x = -8.1, z = 1.5.

**near-sun.csv**: Gaia DR4 stars near the Sun on the stream's speed model. `speed_kms`: measured line-of-sight speed, empty when there is none. `v_out`, `v_spin`, `v_up`: speeds in the Milky Way's frame (km/s). `from_sheet_pc`: height from the flat sheet fitted to the stars with measured speeds within 1 kpc. `kind`: how the star was picked. Gaia BH3 is source 4318465066420528000.

Run `python3 recount.py`.
