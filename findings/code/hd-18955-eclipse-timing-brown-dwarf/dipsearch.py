"""Single-dip search in TESS 2-minute light curves (SPOC PDCSAP). Used for hunt dip:1."""
import io, time, warnings, numpy as np, requests
from astropy.io import fits
from requests.adapters import HTTPAdapter
warnings.filterwarnings('ignore')
S = requests.Session(); S.mount('https://', HTTPAdapter(pool_maxsize=16, max_retries=3))
DUR = [2, 3, 4.5, 6, 8, 12]            # hours
BIN = 10 / 1440.                        # 10-minute bins

def url(f):
    s, t = f.split('-')[1:3]
    return f'https://stpubdata.s3.amazonaws.com/tess/public/tid/{s}/{t[0:4]}/{t[4:8]}/{t[8:12]}/{t[12:16]}/{f}'

def fetch(f):
    for k in range(3):
        try:
            r = S.get(url(f), timeout=40)
            if r.status_code == 200: return r.content
        except Exception: pass
        time.sleep(.5)
    return None

def load(f, raw=None):
    raw = raw or fetch(f)
    if raw is None: return None
    with fits.open(io.BytesIO(raw), memmap=False) as h:
        d = h[1].data; hd = h[0].header
        o = {k: np.asarray(d[c], float) for k, c in dict(t='TIME', f='PDCSAP_FLUX', sap='SAP_FLUX', e='PDCSAP_FLUX_ERR', b='SAP_BKG',
             cx='MOM_CENTR1', cy='MOM_CENTR2', px='POS_CORR1', py='POS_CORR2').items()}
        o['q'] = np.asarray(d['QUALITY'])
        o['meta'] = dict(tic=hd['TICID'], sector=hd['SECTOR'], cam=hd['CAMERA'], ccd=hd['CCD'], tmag=hd['TESSMAG'], teff=hd['TEFF'],
                         rad=hd['RADIUS'], crowd=h[1].header.get('CROWDSAP'), cdpp2=h[1].header.get('CDPP2_0'))
    return o

def binned(o):
    ok = (o['q'] == 0) & np.isfinite(o['f']) & np.isfinite(o['t'])
    if ok.sum() < 3000: return None
    t0 = o['t'][ok][0]; i = ((o['t'][ok] - t0) / BIN).astype(int); n = i.max() + 1
    c = np.bincount(i, minlength=n).astype(float)
    m = lambda x: np.where(c >= 3, np.bincount(i, np.nan_to_num(x), minlength=n) / np.maximum(c, 1), np.nan)
    med = np.median(o['f'][ok])
    return t0 + (np.arange(n) + .5) * BIN, m(o['f'][ok] / med), m(o['b'][ok] / med)

def segs(y, gap=0.3):
    g = np.flatnonzero(np.isfinite(y)); br = np.flatnonzero(np.diff(g) > gap / BIN)
    a = np.r_[0, br + 1]; b = np.r_[br, len(g) - 1]
    return [(g[i], g[j] + 1) for i, j in zip(a, b)]

def scan(y, sign=1, DUR=DUR, sideh=9):
    """Dip strength: mean in a box against a straight line through 9 h on each side."""
    n = len(y); g = np.isfinite(y); out = []
    edge = np.zeros(n, bool)
    for a, b in segs(y): edge[a:min(b, a + int(.5 / BIN))] = 1; edge[max(a, b - int(.5 / BIN)):b] = 1
    use = g & ~edge
    cs = np.r_[0, np.cumsum(np.where(use, y, 0))]; cn = np.r_[0, np.cumsum(use)]
    tt = np.arange(n); side = int(sideh / 24 / BIN); guard = int(1 / 24 / BIN)
    for h in DUR:
        w = int(round(h / 24 / BIN)); s = np.arange(side + guard, n - w - side - guard)
        if len(s) < 50: continue
        mean = lambda a, b: ((cs[b] - cs[a]) / np.maximum(cn[b] - cn[a], 1), cn[b] - cn[a])
        inn, ni = mean(s, s + w); l, nl = mean(s - guard - side, s - guard); r, nr = mean(s + w + guard, s + w + guard + side)
        ok = (ni > .8 * w) & (nl > .5 * side) & (nr > .5 * side)
        dep = np.where(ok, sign * ((l + r) / 2 - inn), np.nan); step = np.where(ok, np.abs(l - r), np.nan)
        if ok.sum() < 50: continue
        sd = 1.4826 * np.nanmedian(np.abs(dep - np.nanmedian(dep)))
        wn = 1.4826 * np.nanmedian(np.abs(np.diff(y))) / 2**.5 / w**.5
        sd = max(sd, 1.3 * wn)
        sn = dep / sd
        for _ in range(2):
            if not np.isfinite(sn).any(): break
            k = np.nanargmax(sn)
            out.append((sn[k], dep[k], h, s[k] + w / 2, step[k] / max(dep[k], 1e-9)))
            sn[max(0, k - 2 * w):k + 2 * w] = np.nan
    out.sort(reverse=True); keep = []
    for x in out:
        if all(abs(x[3] - z[3]) * BIN > .5 for z in keep): keep.append(x)
    return keep[:3]

def one(f):
    try:
        o = load(f)
        if o is None: return [dict(f=f, err='download')]
        z = binned(o)
        if z is None: return [dict(f=f, err='too few points')]
        t, y, b = z; sc = 1.4826 * np.nanmedian(np.abs(np.diff(y))) / 2**.5
        amp = np.nanpercentile(y, 95) - np.nanpercentile(y, 5); rows = []
        for sg, kind in ((1,'short'), (-1,'short'), (1,'long'), (-1,'long')):
            for sn, dep, h, k, st in (scan(y, sg) if kind=='short' else scan(y, sg, [18, 27, 40], 18)):
                w = h / 24 / BIN; i0, i1 = int(k - w / 2), int(k + w / 2); p = int(9 / 24 / BIN)
                sb = np.r_[b[max(0, i0 - p):i0], b[i1:i1 + p]]
                rows.append(dict(f=f, **o['meta'], sign=sg, kind=kind, sn=sn, depth=dep, dur=h, t0=t[0] + (k - .5) * BIN, step=st, scatter=sc, amp=amp,
                                 dbkg=np.nanmean(b[i0:i1]) - np.nanmean(sb), sbkg=np.nanstd(sb)))
        return rows
    except Exception as e: return [dict(f=f, err=repr(e)[:80])]
