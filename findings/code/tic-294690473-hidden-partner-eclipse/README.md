# Where each table comes from

- `tess_dip.csv`: star B's TESS light (TIC 294690473, sector 102, SPOC 2-minute PDCSAP) in 10-minute averages, 0.75 days either side of the dip.
- `gaia_positions.csv`: 118 along-scan visits from Gaia DR4 EPOCH_ASTROMETRY, one weighted mean per visit (t: BTJD; yr: years from J2017.5; psi: scan angle in radians; al, err: mas; pf: parallax factor).
- `gaia_speeds.csv`: star B's speed in each Gaia DR4 EPOCH_SPECTRUM_RVS spectrum, measured against the spectra's own average.
- `pixel_test.csv`: where the missing light sits, for the real dip and for the same dip planted on each star at 50 quiet times. Made with `pairtest.py`, `locate.py` and `dipsearch.py` (these need astropy and a network connection).
- `results.json`: output of `analysis.py`.

Gaia data: https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_ASTROMETRY&ID=Gaia+DR4+5812174942978799360&RELEASE=Gaia+DR4&FORMAT=CSV&DATA_STRUCTURE=DATAMODEL_STANDARD (and EPOCH_SPECTRUM_RVS).
