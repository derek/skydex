"""Refit one orbit per world to orbit_sightings.csv, then leave out each later group of sightings and forecast it.
Needs numpy, scipy, astropy. Run from any folder: python3 replay.py  (about a minute)"""
import csv, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import orbit_fit as orb

def start(F, obs):
    """parameters of orbit F, written for the sightings in obs"""
    Y = F["state"](F["p"])
    a, d = np.radians(np.mean([o[1] for o in obs])), np.radians(np.mean([o[2] for o in obs]))
    n = np.array([np.cos(a) * np.cos(d), np.sin(a) * np.cos(d), np.sin(d)])
    A = np.array([-np.sin(a), np.cos(a), 0]); D = np.cross(n, A); z = Y[:3] @ n
    return np.r_[Y[:3] @ A, Y[:3] @ D, 1, Y[3:] @ A, Y[3:] @ D, Y[3:] @ n] / z

rows = list(csv.DictReader(open(os.path.join(HERE, "orbit_sightings.csv"))))
for w in ("2014 RS63", "2015 FM562", "2015 BR646"):
    R = [r for r in rows if r["world"] == w]
    obs = [(float(r["mjd_utc"]), float(r["ra_deg"]), float(r["dec_deg"]),
            tuple(float(r["euclid_%s_au" % k]) for k in "xyz") if r["site"] == "273" else r["site"]) for r in R]
    sig = np.array([float(r["sigma_arcsec"]) for r in R])
    # grow the orbit outwards from the sightings behind the name
    order = {"named": 0, "unlinked": 1, "photo": 2, "second name": 3}
    keep = [i for i, r in enumerate(R) if r["kind"] == "named"]
    F = orb.fit([obs[i] for i in keep], sig[keep])
    todo = sorted((i for i in range(len(R)) if i not in keep), key=lambda i: (order[R[i]["kind"]], obs[i][0]))
    while todo:
        name = R[todo[0]]["name_or_tracklet"]
        g = [i for i in todo if R[i]["name_or_tracklet"] == name]
        sub = sorted(keep + g)
        p = orb.predict(F, [obs[g[0]][0]], obs[g[0]][3])
        dx = ((obs[g[0]][1] - p["ra"][0] + 180) % 360 - 180) * 3600 * np.cos(np.radians(obs[g[0]][2]))
        dy = (obs[g[0]][2] - p["dec"][0]) * 3600
        C = p["cov"][0] + np.eye(2) * sig[g[0]] ** 2
        d = np.array([dx, dy])
        print("  %s: %s forecast from earlier groups, MJD %.1f: off by %.1f, %.1f arcsec; error ellipse %.1f x %.1f; distance %.1f sigma"
              % (w, name, obs[g[0]][0], dx, dy, *np.sqrt(np.linalg.eigvalsh(C))[::-1], np.sqrt(d @ np.linalg.solve(C, d))))
        F = orb.fit([obs[i] for i in sub], sig[sub], x0=start(F, [obs[i] for i in sub]), t0=F["t0"], prior=False, it=80)
        keep, todo = sub, [i for i in todo if i not in g]
    print(w, "all %d sightings: chi2 %.1f for %d free numbers, largest miss %.2f arcsec" % (len(R), F["chi2"], 2 * len(R) - 6, np.hypot(*F["res"]).max()),
          {k: round(float(v), 3) for k, v in orb.elements(F).items()})
