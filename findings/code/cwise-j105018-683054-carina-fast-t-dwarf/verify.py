"""Recompute the numbers quoted in the entry from the tables beside this file. Needs numpy and pandas."""
from pathlib import Path
import numpy as np, pandas as pd
D = Path(__file__).resolve().parent
p = pd.read_csv(D / "pick.csv").iloc[0]
s = pd.read_csv(D / "shuffled_dates_J1050.csv").moving_light_sn
print("CatWISE2020: W1-W2", round(p.W1_catwise - p.W2_catwise, 2), "| motion", round(np.hypot(p.pmra_catwise, p.pmdec_catwise), 3), "arcsec/yr")
pm = np.hypot(p.pmra_moving_fit, p.pmdec_moving_fit)
print("Our fit to the unWISE pictures: W1-W2", round(p.W1_moving_fit - p.W2_moving_fit, 2), "| motion", round(pm, 3), "arcsec/yr | J-W2", round(p.J_vista_ap3 - p.W2_moving_fit, 2))
print("Moving light: %.1f sigma (W2), %.1f (W1), %.1f in 2010-2017, %.1f in 2018-2024" % (p.picture_fit_sn_W2, p.picture_fit_sn_W1, p.fit_sn_2010_2017, p.fit_sn_2018_2024))
print("Dates shuffled %d times: highest %.1f, median %.1f, 95 per cent below %.1f" % (len(s), s.max(), s.median(), s.quantile(.95)))
u = np.array([p.pmra_moving_fit, p.pmdec_moving_fit]) / pm  # direction of the WISE motion
for b in "Yz":
    o = np.array([p[f"decam_{b}_east"], p[f"decam_{b}_north"]]); along = o @ u; across = o @ np.array([-u[1], u[0]])
    n = p[f"decam_{b}_peaks_as_high_in_3600_arcsec2"]
    print("DECam %s: %.2f arcsec along the WISE track from the VISTA place, %.2f across; that is where WISE puts it in %.1f; chance of an unrelated peak this high within 0.5 arcsec of a 5 arcsec stretch of track: %.1f per cent" % (b, along, across, 2000 + (p.vista_mjd - 51544.5) / 365.25 + along / pm, 100 * n / 3600 * 5 * 1.0))
print("Sideways speed at 29, 35 and 40 pc (km/s):", [int(round(4.74 * d * pm)) for d in (29, 35, 40)])
c = pd.read_csv(D / "checked_objects.csv"); print("Sources looked at in this run:", c.result.value_counts().to_dict())
v = pd.read_csv(D / "vizier_check_J1050.csv"); print("VizieR tables checked:", len(v))
