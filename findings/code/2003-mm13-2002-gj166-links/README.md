# Two lost worlds joined to recent ones

- `replay.py`: refits both orbits from `orbit_sightings.csv`, then leaves out the 2002 and 2003 sightings and forecasts them.
- `orbit_fit.py`: the orbit fitter (Sun and four giant planets, least squares on sky positions).
- `measure_photo.py`: fetches one public DECam chip image from the Legacy Surveys viewer and measures light at a place.
- `orbit_sightings.csv`: every position used, with its error and its miss from the joint orbit.
- `photo_sightings.csv`: every clean old photo, also those where nothing clear was seen.
- `steady_light.csv`: steady light at the 16 sighting spots in the stacked Legacy Surveys DR10 pictures.
- `made_up_spots.csv`: the same photo test at 400 made-up offsets per world.
- `matches.csv`: every pair that passed the matching rule, in the real sky and in two shifted skies.
- `orbits.csv`: heliocentric orbits (ecliptic J2000; `anom` is the mean anomaly in degrees).

Matching rule: chi2 below 3 per free number, misses of the lost world's sightings below 0.8 arcseconds.
Needs numpy, scipy and astropy; `measure_photo.py` also needs sep and requests.
