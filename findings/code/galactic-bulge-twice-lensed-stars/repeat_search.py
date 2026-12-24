"""Find KMTNet microlensing events that happened twice at the same place, with a luck control.

Downloads the public KMTNet event lists of 2015 to 2025 into lists/ (11 files), pairs events
within 2 arcsec that peaked more than 200 days apart, and repeats the count after shifting one list
by 12, 15, 20 and 25 arcsec in six directions each. Writes repeat_pairs.csv. Needs numpy, pandas, scipy, requests.
"""
import os, re
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd, requests
from scipy.spatial import cKDTree

# KMTNet keeps a year's events proprietary until 1 July of the next year, so 2026 is left out.
URL = {f"k{y}": f"https://kmtnet.kasi.re.kr/ulens/event/{y}/" for y in range(2015, 2026)}


def get(k):
    f = f"lists/{k}"
    if not os.path.exists(f):
        r = requests.get(URL[k], timeout=90); r.raise_for_status()
        open(f, "wb").write(r.content)
    return k, open(f, errors="ignore").read()


def deg(s, hours):
    a = [float(x) for x in s.split(":")]
    return (-1 if s.startswith("-") else 1) * (abs(a[0]) + a[1] / 60 + a[2] / 3600) * hours


def number(x):
    try:
        return float(x)
    except ValueError:
        return np.nan


def jd(t):
    return t - 2450000 if t > 2.4e6 else (t - 50000 if t > 5e4 else t)


def read_lists():
    os.makedirs("lists", exist_ok=True); ev = []
    with ThreadPoolExecutor(3) as ex:
        for k, text in ex.map(get, URL):
            for tr in re.findall(r"<tr align=center>(.*?)</tr>", text, re.S):
                c = [re.sub(r"<[^>]*>|&nbsp;", "", x).strip() for x in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
                p = [i for i, x in enumerate(c) if re.match(r"^\d\d:\d\d:\d\d", x)]
                if c and c[0].startswith("KMT-") and p:
                    q = 4 if k == "k2015" else p[0] + 2
                    ev.append((c[0], c[p[0]], c[p[0] + 1], *map(number, c[q:q + 3])))
    e = pd.DataFrame(ev, columns=["name", "ra", "dec", "t0", "te", "u0"])
    e["t"] = e.t0.map(jd); e["ra"] = [deg(x, 15) for x in e.ra]; e["dec"] = [deg(x, 1) for x in e.dec]
    return e.dropna(subset=["t"]).drop_duplicates("name").reset_index(drop=True)


def vec(ra, dec):
    a, d = np.radians(ra), np.radians(dec)
    return np.c_[np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)]


if __name__ == "__main__":
    e = read_lists(); v = vec(e.ra, e.dec); tree = cKDTree(v); t = e.t.values
    r = 2 * np.sin(np.radians(2 / 3600) / 2); bins = [0, .15, .3, .5, 1, 2]
    p = tree.query_pairs(r, output_type="ndarray"); p = p[abs(t[p[:, 0]] - t[p[:, 1]]) > 200]
    sep = np.degrees(np.linalg.norm(v[p[:, 0]] - v[p[:, 1]], axis=1)) * 3600
    print(len(e), "events;", len(p), "pairs within 2 arcsec;", np.histogram(sep, bins)[0], "by separation", bins)
    luck = np.zeros(5)
    for shift, ang in ((s / 3600, a * np.pi / 3) for s in (12, 15, 20, 25) for a in range(6)):
        w = vec(e.ra + shift * np.cos(ang) / np.cos(np.radians(e.dec)), e.dec + shift * np.sin(ang))
        for i, js in enumerate(cKDTree(w).query_ball_tree(tree, r)):
            for j in js:
                if abs(t[i] - t[j]) > 200:
                    luck += np.histogram(np.degrees(np.linalg.norm(w[i] - v[j])) * 3600, bins)[0] / 48
    print("expected by luck:", luck.round(2), "total", luck.sum().round(1))
    pd.DataFrame(dict(first=e.name.values[p[:, 0]], second=e.name.values[p[:, 1]], ra=e.ra.values[p[:, 0]].round(6),
                      dec=e.dec.values[p[:, 0]].round(6), sep_arcsec=sep.round(3), t_first=t[p[:, 0]].round(2),
                      t_second=t[p[:, 1]].round(2))).sort_values("sep_arcsec").to_csv("repeat_pairs.csv", index=False)
