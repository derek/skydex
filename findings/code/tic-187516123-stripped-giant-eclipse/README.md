Files behind the entry. The three `hunt_code*.py` files are the analysis cells in the order they ran (search and eclipse fit; speeds and first mass estimate; stress tests and joint estimate). They download public data (ESA Gaia archive, SNAD ZTF copy, MAST TESScut) as they go.

- `star_light_curve.csv`: ZTF g and r, Gaia DR4 G and TESS brightness (TESS corrected for the neighbour's light), with phase on 50.093118 d.
- `eclipse_fit.json`: the two-sphere eclipse fit. Times mix UTC (ZTF) and barycentric (Gaia, TESS); the offset is under 9 minutes.
- `giant_speeds.csv`: the giant's speed in phase groups of the Gaia DR4 visit spectra.
- `masses_2.json`: the joint mass estimate. It depends on Gaia's tentative parallax bias; an independent analysis found the giant's mass only loosely bounded (0.2-2 Suns).
- `next_eclipses.csv`: predicted mid-eclipse times; an independent fit puts them about 8 minutes earlier.
