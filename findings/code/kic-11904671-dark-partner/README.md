`python3 analysis.py` recomputes every number in the finding and writes `results.json`, `marvels_star_corrected.csv` and `marvels_controls.csv`. `figure.py` then draws `figure.png`.

- `orbit_dr4.csv`: Gaia DR4 `nss_two_body_orbit` (AstroSpectroSB1) and `nss_masses` for source 2133653685808783872.
- `gaia_visits.csv`: 82 Gaia DR4 visits from DataLink `EPOCH_ASTROMETRY`. `jd` is the Julian year. Position, proper motion and parallax are already taken out of `along_scan_mas`.
- `marvels_plate.csv`: SDSS DR12 MARVELS velocities (SkyServer `marvelsVelocityCurveUF1D`, `Keep = 1`) for all 60 stars on plate KEPLER3.TRES-2.
- `spectrum_test.csv`: share of near-infrared light that matches a red-dwarf spectrum at the companion's expected velocity, in APOGEE DR17 spectra of 161 similar stars and the target; and the same after planting 16.7% or 6.7% of red-dwarf light. The template is the median of 19 dwarfs with Teff 3,860 to 4,250 K.
- `siblings_infrared.csv`: 828 similar APOGEE stars; `dG*` are G minus J, H, K and W2 after a fit against colour, in magnitudes.
- `siblings_ultraviolet.csv`: 700 similar Kepler-field stars with GALEX near-ultraviolet magnitudes (Olmedo et al. 2015).
- `red_dwarfs.csv`: rounded absolute magnitudes used for an ordinary companion.
- `montreal_da.csv`: hydrogen white-dwarf magnitudes (Bedard et al. 2020), 0.5 to 0.7 Msun.

The spectra themselves are not included. `analysis.py` reads the measured shares, so that test has to be redone from the APOGEE `aspcapStar` files to be checked in full.
