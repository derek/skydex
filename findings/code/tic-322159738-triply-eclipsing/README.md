`python3 analysis.py` recomputes the numbers and writes `results.json`; `python3 figure.py` then draws `figure.png`.

- `tess_s19.csv`: TESS sector 19 full-frame pixels (TESScut), summed within 1.8 pixels of the star, sky removed. `quiet_pair_model` is a 4-harmonic fit at 0.258044 d outside the dip.
- `ztf.csv`: ZTF PSF magnitudes (SNAD copy of the public data release, 1,004 points, 2018-2025), times moved to the solar-system barycentre. `below_usual_mag` is the magnitude minus the median at the same 0.258 d phase in the same filter.
- `wise.csv`: WISE and NEOWISE single exposures (IRSA), 2010-2024, as a share of the median flux, times at the barycentre.
- `spectra_speeds.csv`: the big star's speed in ten groups of the 47 Gaia DR4 RVS visit spectra (`EPOCH_SPECTRUM_RVS`), each measured against the sum of the other groups after shifting every visit by the best orbit, and LAMOST DR10 observation 180012177 against the same Gaia sum. Zero is the mean Gaia speed. The errors come from noise only.
- `spectra_visits.csv`: times of the 47 visits. `swing.py` reads the spectra from the public ESA file (link inside) and shows the 155-day swing with a shuffle control.
- `orbit_dr4.csv`: Gaia DR4 `nss_two_body_orbit` and `nss_masses`; `t_periastron` counts from J2017.5 (BTJD = t + 936.875).
- `next_eclipses.csv`: predicted line-ups to 2028.
- `candidates.csv`: the other stars from the same search: three with one extra dip each, one ruled out, five triples that were already known.
