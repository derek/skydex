"""Refit one orbit per world to every sighting in orbit_sightings.csv, and check the joint orbit.
Needs numpy, scipy, astropy. Run from any folder: python3 replay.py  (about a minute)"""
import csv, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import orbit_fit as orb
rows = list(csv.DictReader(open(os.path.join(HERE, "orbit_sightings.csv"))))
for w in ("2003 MM13", "2002 GJ166"):
    R = [r for r in rows if r["world"] == w]
    obs = [(float(r["mjd_utc"]), float(r["ra_deg"]), float(r["dec_deg"]), r["site"]) for r in R]
    sig = np.array([float(r["sigma_arcsec"]) for r in R])
    # newest sightings alone, asked where the world was at the time of the oldest ones
    new = [i for i, r in enumerate(R) if r["kind"] == "published" and obs[i][0] > 55000]
    photo = [i for i, r in enumerate(R) if r["kind"] != "published"]
    old = [i for i, r in enumerate(R) if r["kind"] == "published" and obs[i][0] < 55000]
    k = new + photo
    G = orb.fit([obs[i] for i in k], sig[k], prior=False)
    # start the joint fit from that orbit
    Y = G["state"](G["p"])
    a0, d0 = np.radians(np.mean([o[1] for o in obs])), np.radians(np.mean([o[2] for o in obs]))
    n = np.array([np.cos(a0) * np.cos(d0), np.sin(a0) * np.cos(d0), np.sin(d0)])
    A = np.array([-np.sin(a0), np.cos(a0), 0])
    D = np.cross(n, A)
    z = Y[:3] @ n
    x0 = np.r_[Y[:3] @ A, Y[:3] @ D, 1, Y[3:] @ A, Y[3:] @ D, Y[3:] @ n] / z
    F = orb.fit(obs, sig, x0=x0, t0=G["t0"], prior=False)
    miss = np.hypot(*F["res"])
    print(w, "chi2 %.1f for %d free numbers" % (F["chi2"], 2 * len(obs) - 6),
          "largest miss %.2f arcsec" % miss.max(),
          {k: round(float(v), 4) for k, v in orb.elements(F).items()})
    for i in old:
        p = orb.predict(G, [obs[i][0]], obs[i][3])
        dx = ((obs[i][1] - p["ra"][0] + 180) % 360 - 180) * 3600 * np.cos(np.radians(obs[i][2]))
        dy = (obs[i][2] - p["dec"][0]) * 3600
        print("   forecast without the %s sightings, MJD %.2f: miss %.2f, %.2f arcsec" % (w[:4], obs[i][0], dx, dy))
