`python3 analysis.py` recomputes the numbers in the finding and writes `results.json` and `spin_by_sector.csv`. `figure.py` then draws the figure as `figure.png`.

- `rv_epochs.csv`: Gaia DR4 DataLink `EPOCH_PARAMETERS_RVS_SINGLE`, 41 valid velocities; times are BJD (TCB) - 2457000.
- `tess_hourly.csv`: TESS light in hourly means, in percent of the sector's middle value, from simple aperture photometry (SPOC 2-minute for sectors 19 and 26, QLP `SAP_FLUX` for the others). The detrended fluxes are not used because they erase a 5-day signal.
- `cluster_spins.csv`: published spin periods with the color each paper gives (B-V or BP-RP, dereddened): NGC 2516, NGC 3532, Praesepe and NGC 6811, from VizieR.
- `nuv_controls.csv`: 32 Gaia DR4 astrometric binaries with nearly the same BP-RP and a GALEX near-ultraviolet match.
- `active_suns.csv`: fast-spinning young G stars with GALEX far-ultraviolet and V magnitudes.
- `montreal_da.csv`, `montreal_db.csv`: absolute G, NUV and FUV magnitudes and ages of hydrogen and helium white dwarfs (Bedard et al. 2020, ApJ 901, 93), as packaged in github.com/SihaoCheng/WD_models.

Numbers written into `analysis.py`: the Gaia DR4 AstroSpectroSB1 orbit; the G star's mass 0.945 +- 0.067 Msun (Gaia DR4 `nss_masses`); parallax with zero-point correction; GALEX FUV 17.588 +- 0.041 and 17.603 +- 0.071, NUV 17.014 and 16.936 (two visits, averaged, with 0.05 and 0.04 mag added for calibration); dust E(B-V) from 0 to 0.04; Tycho VT 11.88; the initial-final mass relation of Cummings et al. (2018) and a rough stellar lifetime.
