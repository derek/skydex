`python3 analysis.py` recomputes every number in the finding and writes `results.json` and `mass_curves.csv`. `figure.py` then draws the figure as `figure.png`.

- `orbit_dr4.csv`: Gaia DR4 `nss_two_body_orbit` (AstroSpectroSB1) and `nss_masses`.
- `rv_epochs.csv`: Gaia DR4 DataLink `EPOCH_PARAMETERS_RVS_SINGLE`, valid velocities; times are JD (TCB).
- `controls.csv`: 450 Gaia DR4 stars with BP-RP 1.11-1.175, M_G 5.75-6.55, |b| > 30 deg and parallax > 5 mas, each with its nearest GALEX GUVcat_AIS source (VizieR II/335). 345 have a near-ultraviolet match.
- `montreal_da.csv`, `montreal_db.csv`: absolute G, NUV and FUV magnitudes of hydrogen and helium white dwarfs (Bedard et al. 2020, ApJ 901, 93), as packaged in github.com/SihaoCheng/WD_models and copied from the Skydex finding tyc-901-644-1-dark-companion-uv.

Numbers written into `analysis.py`: deep GALEX image photometry from MAST (FUV 19.767 +- 0.045, NUV 18.947 +- 0.019, 1,696 s), with 0.05 and 0.03 mag added for calibration; RAVE DR6 velocity 16.18 +- 1.09 km/s from 3 October 2011; Gaia DR4 parallax offset 0.066 mas; dust E(B-V) from 0 to 0.0174. The K dwarf's FUV-NUV is drawn from 5.5 +- 1.2, never bluer than 2.2.
