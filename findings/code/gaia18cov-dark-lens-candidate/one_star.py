"""Weigh one lens from scratch and test it: python3 one_star.py 4043405529565027072 [KMT-2018-BLG-1687 ...]

Needs numpy, scipy, pandas, requests, emcee. Downloads Gaia DR4 (ESA) and, if names are given, KMTNet light curves
into ./lens_data (or $LENS4). Uses the ZTF (SNAD) and VISTA (ESO, VIRAC2) light curves shipped beside it if there are any. Prints the crossing time, the weight and the two directions of motion. Takes a few minutes.
"""
import os, shutil, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
C = os.environ.setdefault("LENS4", os.path.abspath("lens_data"))
for d in ("ep", "ea", "pos", "kmt", "vv", "ztf", "vet", "ang", "res"): os.makedirs(f"{C}/{d}", exist_ok=True)
import pandas as pd, requests


def get(url, **k):
    for i in range(5):
        try:
            r = requests.get(url, timeout=170, **k)
            if r.status_code == 200: return r
            print("  server said", r.status_code)
        except requests.RequestException as e: print("  retry:", type(e).__name__)
        time.sleep(5)
    sys.exit(f"could not download {url}")


def adql(q):
    import io
    r = get("https://gea.esac.esa.int/tap-server/tap/sync", params=dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", QUERY=q))
    return pd.read_csv(io.StringIO(r.text), dtype={"source_id": str})


def fetch(sid, kmt=()):
    a = adql(f"SELECT * FROM gaiadr4.vari_microlensing WHERE source_id={int(sid)}")
    b = adql(f"SELECT source_id,ra,dec,l,b,phot_g_mean_mag,bp_rp FROM gaiadr4.gaia_source WHERE source_id={int(sid)}")
    a.merge(b, on="source_id").to_csv(f"{C}/ml.csv", index=False)
    u = "https://gea.esac.esa.int/data-server/data"
    for d, t in (("ep", "EPOCH_PHOTOMETRY"), ("ea", "EPOCH_ASTROMETRY")):
        r = get(u, params=dict(RETRIEVAL_TYPE=t, ID=sid, FORMAT="csv", RELEASE="Gaia DR4", DATA_STRUCTURE="DATAMODEL_STANDARD"))
        open(f"{C}/{d}/{sid}.csv", "wb").write(r.content)
    for n in kmt:
        y, k = n.split("-")[1], n.split("-")[3]
        open(f"{C}/kmt/{n}.tgz", "wb").write(get(f"https://kmtnet.kasi.re.kr/ulens/event/{y}/data/KB{y[2:]}{k}/pysis/pysis.tar.gz").content)
    pd.DataFrame(dict(kmt=list(kmt), source_id=[sid]*len(kmt)), columns=["kmt", "source_id"]).to_csv(f"{C}/kmt_match.csv", index=False)


if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    sid, kmt = sys.argv[1], sys.argv[2:]
    fetch(sid, kmt); here = os.path.dirname(os.path.abspath(__file__))
    for end, to in (("_ztf.json", f"ztf/{sid}.json"), ("_vista.csv", f"vv/{sid}.csv")):     # extra light curves shipped beside this file
        if os.path.exists(f"{here}/{sid}{end}"): shutil.copy(f"{here}/{sid}{end}", f"{C}/{to}")
    import vet, angles
    o = vet.vet(sid); a = angles.angles(sid)
    print(f"crossing time {o['te_med']:.0f} d ({o['te_lo']:.0f} to {o['te_hi']:.0f})")
    print(f"weight {o['M_med']:.2f} Suns (68%: {o['M_lo']:.2f} to {o['M_hi']:.2f}; 95%: {o['M_p2']:.2f} to {o['M_p97']:.2f})")
    print(f"position signal: chi2 gain {o['gain']:.1f}; {o['gain_after_blend']:.1f} after a neighbour's light; {o['gain_harm']:.1f} with scan-angle terms; luck p = {o['p_shuffle']:.4f}")
    for i in (0, 1):
        print(f"solution {i+1}: brightness {a[f'phot_angle_{i}']:.0f} +/- {a[f'phot_angle_err_{i}']:.0f} deg, position {a[f'pos_angle_{i}']:.0f} +/- {a[f'pos_angle_err_{i}']:.0f} deg, chi2 {a[f'phot_chi2_{i}']:.1f}")
