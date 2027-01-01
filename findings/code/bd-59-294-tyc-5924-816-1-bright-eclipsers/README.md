`python3 replay.py` refits both pairs from the TESS tables, then compares the curves with Gaia's visits and ASAS (seconds, no network). It writes `results.json`.

- `two_bright_pairs.csv`: the adopted numbers. Mass errors use Gaia's speed errors made 2.3 times larger.
- `*_tess_eclipses.csv`: TESS full-frame light (QLP) around each dip, with a straight trend beside the dip removed, and the fitted model. Times are BTJD (BJD - 2457000).
- `*_gaia_visits.csv`: Gaia DR4 G-band epoch photometry divided by the median, and the model fitted to TESS alone.
- `tyc5924_asas.csv`: ASAS-3 V-band brightness, quality A and B, divided by the median.
- `eclipse_forecast_2027_new_pairs.csv`: dips from January to May 2027.
- `chart.csv`: the numbers behind the chart on the page.
- `search.py`: how the pairs were picked: TESS light of 5,635 Gaia DR4 two-speed orbits, tested when Gaia's orbit says the stars line up.
- `phot.py`: photometry from TESScut pictures, used for the 2026 dips of TYC 5924-816-1. Its depths there are shallower because a magnitude 11.7 star 16 arcseconds away falls in the same pixels.
- `ebfit.py`: two limb-darkened stars on a Kepler orbit.

Gaia DR4 orbit times count from J2017.5 (BTJD = t + 936.875); its epoch photometry times need -1802.5 to become BTJD.
