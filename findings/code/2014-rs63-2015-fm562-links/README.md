# Two lost worlds joined to later sightings

2015 BR646 is in these files too. Its later sightings were already in F. M. Giorgi's catalogue (Zenodo 25157200, 13 December 2026), so it serves as a test and not as a result.

- `replay.py`: starts from the sightings behind each name, adds the later groups one by one, and prints how well each was forecast.
- `orbit_fit.py`: the orbit fitter (Sun and four giant planets, least squares on sky positions).
- `orbit_sightings.csv`: all 125 positions, with errors, misses and Euclid's place in space where it was the observer.
- `orbits.csv`: heliocentric orbits (ecliptic J2000). `forecast_2027.csv`: where to look in 2027, seen from Cerro Tololo.
- `photo_checks.csv`: every old Dark Energy Camera photo that we measured, also those with nothing clear.
- `random_spots_2015fm562.csv`: the same photo score at 1,000 random offsets of 6 to 50 arcseconds.
- `tracklet_matches.csv`: all matches with a joining cost under 20, in the real sky (shift 0) and four shifted skies. The matches other than those in the entry were not checked one by one; some may be reported elsewhere.
- `giorgi_catalogue_check.csv`: how far that catalogue's positions (HSC0611, HSC0895; CC BY 4.0) lie from our orbits.
- `measure_photo.py`: fetches one public camera chip and makes the matched-filter maps.
- `search_trk.py`, `search_pairs.py`, `search_fast.py`: the search itself, for reading. They expect Minor Planet Center files in `data/`, which are not copied here.

Needs numpy, scipy and astropy; `measure_photo.py` also needs sep and requests, the search also numba.
Joining cost: chi2 of one orbit through everything, minus the chi2 of the two parts fitted alone.
