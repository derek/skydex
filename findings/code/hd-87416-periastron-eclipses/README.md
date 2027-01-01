# Where each file comes from

- `tess_eclipses.csv`: TESS 2-minute light of TIC 309025566 within 0.3 d of each eclipse, divided by a smooth trend through the light outside eclipse. Sectors 9, 35 and 110 use SPOC PDCSAP. In sector 62 the eclipse fell in the first, flagged hours after data restarted, so raw SAP light is used there.
- `ebmodel.py`: two round stars with limb darkening on the published orbit (Tokovinin 2020).
- `analysis.py`: fits the eclipses and recomputes every number; writes `results.json`.
- `figure.py`: draws the figure.
- `next_eclipses.csv`: coming eclipses, Barycentric time and UTC.
- `dipsearch.py`: the single-dip search that flagged the star in sector 110.

Light curves: public MAST copy on AWS, `stpubdata/tess/public/tid/`.
Sector 89 (QLP, full-frame light) also shows the eclipse, at about BTJD 3745.85. It looks deeper there (27%), which we did not explain, so it is used for timing only and is left out of the fit.
