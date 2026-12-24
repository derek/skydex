`python3 analysis.py` downloads the spectra (about 55 MB, public) into `spectra/`, runs the search and writes `results.json`.

- `spectra.csv`: APOGEE DR17 IDs, telescope and field. `lookalike`: the 170 stars nearest to HD 220798 in effective temperature (5612 K, scale 60), surface gravity (3.97, scale 0.08), metallicity (+0.34, scale 0.05) and spin, with signal-to-noise above 90; stars as nitrogen-rich as the target were left out. `k_dwarf`: 24 metal-rich dwarfs of 4000 to 4400 K. `m_dwarf`: 26 dwarfs of 3350 to 3650 K with the highest metallicity.
- `spectrum_scan.csv`: share of light against velocity (4 km/s steps, 85 look-alikes) from a finer run of the same search; `analysis.py` uses 8 km/s steps and every fourth look-alike to stay quick, so planted minima differ slightly between runs.

Expected light shares: typical absolute H magnitudes 4.78 (0.66 Msun), 6.30 (0.44 Msun); HD 220798 has H = 8.973 (2MASS) at 205 pc.
