# Files

`python3 recount.py` recounts the stars on the shared run of speeds and their median offset from both models. It needs no packages. It does not repeat the choice of stars from the full public tables or the fit of the run.

- `desi.csv`: DESI DR1 stars. `group`: `stream_motion` (sky motion within 1.5 mas/yr of the published Sagittarius simulations) or `comparison` (2.5 to 5 mas/yr away, listed for RA 40 and up). `speed`: line-of-sight speed from the Sun, km/s. `dist_kpc`: SPDist (VizieR I/370). `model_lmc_speed`, `model_nolmc_speed`: speed of the simulated stream at that place, from a flat fit to its particles, with and without the Large Magellanic Cloud.
- `sdss.csv`: the same test for SDSS stars that are not in DESI.

**Choice of stars.** DESI DR1 with [Fe/H] below -0.8, RA 25 to 75, Dec -14 to +10, 4 to 16 kpc away, SPDist and SpecDis distances agreeing within half. Speed is never used to choose, only iron, distance, place and sky motion.

**The run.** Speed = 213.7 + 21.0 x (RA - 55)/10 km/s with a spread of 42 km/s, fitted to RA 40 to 75 as a line plus a background shaped like the comparison stars. "On the run" means within twice the spread. For RA 25 to 40 the run is flat at 167 km/s with a spread of 37 km/s; there ordinary stars mix in more, so no expected count is quoted for it.

Sources: DESI DR1 (CC BY 4.0); SDSS DR17 and earlier, sppParams; Gaia DR3 and DR4 (ESA, DPAC); simulation of Vasiliev, Belokurov and Erkal 2021, Zenodo 4300977 (CC BY 4.0).
