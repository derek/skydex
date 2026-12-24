"""Do Gaia DR4 "microlensing" brightenings come from a close neighbour's light?

Reads events.csv (291 events with another Gaia DR4 source within 1 arcsec) and
visits_1.csv, visits_2.csv (Gaia DR4 epoch photometry with the scan angle of each visit),
writes results.csv and prints every number quoted.   Needs numpy, pandas, scipy.
Run:  python check_neighbours.py [folder]
"""
import sys, numpy as np, pandas as pd
from pathlib import Path
from scipy.stats import fisher_exact, spearmanr
here = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
ev = pd.read_csv(here/"events.csv", dtype={"source_id": str, "neighbour_id": str})
v = pd.concat([pd.read_csv(here/f"visits_{i}.csv") for i in (1, 2)])

def lens_mag(t, tm, te, u0):                       # Paczynski curve, Gaia's own simplest fit
    u2 = u0**2 + ((t-tm)/te)**2
    return 2.5*np.log10((u2+2)/np.sqrt(u2*(u2+4)))

rows = []
for k, d in v.groupby("event"):
    e = ev.iloc[k]; t = d.t.values
    a = lens_mag(t, e.tmax, e.te, e.u0); quiet = a < 0.1*a.max()
    if quiet.sum() < 8: quiet = a < np.quantile(a, 0.4)
    # distance of the neighbour from the star, measured along the direction of the scan
    along = e.sep_arcsec*np.abs(np.cos(np.radians(d.scan.values-e.pa_deg)))
    ref = quiet & (along > 0.2)
    if ref.sum() < 5: ref = quiet
    o = dict(event=k, t=t, scan=d.scan.values, along=along, during=~quiet)
    for c in ("g", "rp"):
        f = d[c].values.astype(float); n = np.isfinite(f[ref]).sum()
        base = np.nanmedian(f[ref]) if n >= 4 else np.nan
        o[c] = f/base-1
    o["rpe"] = d.rpe.values.astype(float)/base
    rows.append(pd.DataFrame(o))
w = pd.concat(rows); w["ratio"] = ev.neighbour_light_ratio.values[w.event]

# How much of the neighbour's light gets in, learnt ONLY from visits outside the listed events
q = w[~w.during & w.ratio.between(0.25, 3)]
edges = np.arange(0, 0.31, 0.02); mid = (edges[1:]+edges[:-1])/2
share = np.array([(q.g/q.ratio)[(q.along >= a) & (q.along < b)].median() for a, b in zip(edges[:-1], edges[1:])])
leak = lambda x: np.where(x < 0.3, np.interp(x, mid, share), 0)
print("share of neighbour light by along-scan distance:"); print(dict(zip(mid.round(2), share.round(2))), "from", len(q), "visits")

def judge(along, g, ratio):
    hi = g > 0.5*g.max(); lined = along[hi] < 0.13
    r = np.median(g[hi])/max(np.median(ratio*leak(along[hi])), 1e-3)
    if lined.all() and 0.6 < r < 1.67: return "neighbour"
    return "brightens anyway" if (~lined).mean() >= 1/3 else "unclear"

out = []
for k, d in w.groupby("event"):
    e = ev.iloc[k]; s = d[d.during]; r = dict(source_id=e.source_id, n_event_visits=len(s))
    if len(s) < 3 or s.g.max() < 0.08:
        out.append({**r, "cause": "too few visits"}); continue
    hi = s.g > 0.5*s.g.max(); rng = np.random.default_rng(1)
    turned = [judge(e.sep_arcsec*np.abs(np.cos(np.radians(s.scan.values-x))), s.g.values, e.neighbour_light_ratio) == "neighbour" for x in rng.uniform(0, 180, 200)]
    z = d[~d.during & (d.along < 0.06)]
    out.append({**r, "cause": judge(s.along.values, s.g.values, e.neighbour_light_ratio), "n_bright_visits": int(hi.sum()),
        "g_rise": s.g[hi].median(), "expected_rise": e.neighbour_light_ratio*np.median(leak(s.along[hi].values)),
        "rp_rise": s.rp[hi].median(), "rp_rise_err": np.sqrt((s.rpe[hi]**2).sum())/hi.sum(),
        "along_bright_arcsec": s.along[hi].median(), "chance_if_turned": np.mean(turned),
        "n_lined_up_outside_event": len(z), "g_rise_lined_up_outside_event": z.g.median()})
r = pd.DataFrame(out).merge(ev, on="source_id"); r.round(4).to_csv(here/"results.csv", index=False)

print("\ncause of the listed brightening:"); print(r.cause.value_counts().to_string())
ok = r.cause != "too few visits"; n = r[r.cause == "neighbour"]; real = r[r.cause == "brightens anyway"]
print(f"tested {ok.sum()}; neighbour {len(n)}; expected with the neighbour turned to random directions {r.chance_if_turned[ok].sum():.1f}")
print(f"rise / neighbour light let in: median {(n.g_rise/n.expected_rise).median():.2f}, middle half {(n.g_rise/n.expected_rise).quantile(.25):.2f} to {(n.g_rise/n.expected_rise).quantile(.75):.2f}; rank correlation {spearmanr(n.g_rise, n.expected_rise).statistic:.2f}")
l = n[n.n_lined_up_outside_event > 0]
print(f"lined up again outside the event: {len(l)}; jump came back in {(l.g_rise_lined_up_outside_event > 0.5*l.expected_rise).sum()}")
for name, x in (("neighbour", n), ("brightens anyway", real)):
    m = x[x.rp_rise_err/x.g_rise < 0.15]; y = m.rp_rise/m.g_rise
    print(f"{name}: RP rise / G rise, median {y.median():.2f}, middle half {y.quantile(.25):.2f} to {y.quantile(.75):.2f} (n={len(m)})")
col = "ogle_events_within_2.5as"
def ogle(x):
    return isinstance(x, str) and min(abs(float(p.split(":dt")[1].split(":")[0])) for p in x.split(";")) < 60
b = r.ra.between(262, 275) & r.dec.between(-36, -22); g = r[col].map(ogle)
for name, m in (("all sky", r.ra > -1), ("bulge box", b)):
    A = [(g & m & (r.cause == c)).sum() for c in ("neighbour", "brightens anyway")]; N = [(m & (r.cause == c)).sum() for c in ("neighbour", "brightens anyway")]
    print(f"{name}: also an OGLE event within 60 d: neighbour {A[0]}/{N[0]}, brightens anyway {A[1]}/{N[1]}, Fisher p {fisher_exact([[A[0], N[0]-A[0]], [A[1], N[1]-A[1]]])[1]:.1e}")
x = w[w.event.isin(ev.index[ev.source_id.isin(n.source_id)])]; y = x.g/x.ratio
for a, bb in ((0, .05), (.05, .1), (.1, .15), (.15, .2), (.2, 1)):
    k = (x.along >= a) & (x.along < bb); print(f"along-scan {a}-{bb} arcsec: {k.sum()} visits, median {y[k].median():.2f} of the neighbour light, {(y[k] > .5).mean()*100:.1f}% above half")
print(f"magnitudes {n.G_mag.min():.1f} to {n.G_mag.max():.1f}; peak before 7 Oct 2014 (t<1740): {(n.tmax < 1740).sum()}; north of dec 0: {(n.dec > 0).sum()}")
