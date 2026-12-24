`python3 analysis.py` recomputes the numbers and writes `results.json`; `figure.py` then draws `figure.png`.

- `tess_s19.csv`: TESS sector 19 full-frame pixels (TESScut), summed within 1.8 pixels of the star, sky removed. `quiet_pair_model` is a 4-harmonic fit at 0.258044 d outside the dip; `model` hides two equal discs behind one large disc.
- `ztf.csv`: ZTF PSF magnitudes (SNAD copy of the public data release, 1,004 points, 2018-2025), times moved to the solar-system barycentre. `below_usual_mag` is the magnitude minus the median at the same 0.258 d phase in the same filter.
- `eclipse_shape.csv`: share of the pair's light hidden against time, from the TESS model.
- `orbit_dr4.csv`: Gaia DR4 `nss_two_body_orbit` and `nss_masses`; `t_periastron` counts from J2017.5 (BTJD = t + 936.875).
- `next_eclipses.csv`: predicted line-ups to 2028.
- `candidates.csv`: the other stars from the same search: three with one extra dip each, one ruled out, five triples that were already known.
