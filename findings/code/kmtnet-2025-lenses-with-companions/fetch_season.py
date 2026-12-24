"""Download every public KMTNet light curve of one season (KMTNet data are public from 1 July of the next year).

Usage: fetch_season.py 2025"""
import io, os, re, sys, tarfile
from concurrent.futures import ThreadPoolExecutor
import requests
Y = sys.argv[1]; S = requests.Session()
def kmt(n):
    d = f"kmt/KMT-{Y}-BLG-{n}"
    if os.path.exists(d + "/ok"): return 1
    for k in range(3):
        try:
            r = S.get(f"https://kmtnet.kasi.re.kr/ulens/event/{Y}/data/KB{Y[2:]}{n}/pysis/pysis.tar.gz", timeout=60)
            if r.status_code == 404: return 0
            r.raise_for_status(); os.makedirs(d, exist_ok=True)
            with tarfile.open(fileobj=io.BytesIO(r.content)) as t:
                for m in t.getmembers():
                    if m.isfile() and m.name.endswith(".pysis"):
                        open(f"{d}/{os.path.basename(m.name)}", "wb").write(t.extractfile(m).read())
            open(d + "/ok", "w").close(); return 1
        except Exception as e: err = e
    print(n, repr(err)[:100], flush=True); return 0
os.makedirs("lists", exist_ok=True)   # the event list, read by bumps.events()
r = S.get(f"https://kmtnet.kasi.re.kr/ulens/event/{Y}/", timeout=60); r.raise_for_status(); open(f"lists/k{Y}", "w").write(r.text)
with ThreadPoolExecutor(5) as ex: print(sum(ex.map(kmt, [f"{i:04d}" for i in range(1, 3500)])), "light curves")
