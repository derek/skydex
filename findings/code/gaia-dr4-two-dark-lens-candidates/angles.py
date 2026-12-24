"""Do brightness and position agree on which way the lens moved? The two are fitted separately, sharing only t0, tE and u0."""
import json, os, numpy as np
from weigh import C
import run, extra, vet
def angles(sid):
    o, ev, fj, fp = run.weigh_event(sid, extra=extra.both(sid), verbose=True); out = dict(source_id=sid, gain_joint=o["dchi_ast"], M=o["M"], te=o["te"], G=o["G"]); B = []
    for sg in (1, -1):
        s = [[fp.q[0], fp.q[1], sg*(abs(fp.q[2]) + .01), h*np.cos(a), h*np.sin(a)] for h in (.05, .3) for a in np.arange(0, 6.28, np.pi/2)]
        f = ev.fit(s, joint=False); p = f.q; cv = np.linalg.pinv(f.jac.T @ f.jac); g = np.array([-p[4], p[3]])/max(p[3]**2 + p[4]**2, 1e-12)
        B.append((f.chi2, p, np.degrees(np.arctan2(p[4], p[3])), np.degrees(np.sqrt(g @ cv[3:, 3:] @ g)), sg))
    B.sort(key=lambda x: x[0]); t, psi, pf, w, e = ev.A; M0, Y0 = vet.base(ev); r0, _ = vet.rss(M0, Y0)
    out.update(chi_nopar=o["dchi_par"], n_sol=1 + int(B[1][0] - B[0][0] < 4))
    for i, (c, p, an, ea, sg) in enumerate(B):
        A = np.arange(-180, 180, 4.); G = []; T = []; h = max(np.hypot(p[3], p[4]), 1e-3)
        for a in np.radians(A):
            d = (ev.deflect([p[0], p[1], p[2], h*np.cos(a), h*np.sin(a)], t, psi, ev.SA)/e)[:, None]; rr, cc = vet.rss(np.c_[M0, d], Y0); G.append((r0 - rr)*np.sign(cc[-1])); T.append(cc[-1])
        G = np.array(G); j = G.argmax(); wt = np.exp(.5*(G - G.max())); z = (wt*np.exp(1j*np.radians(A))).sum()/wt.sum(); s = np.degrees(np.sqrt(-2*np.log(min(abs(z), 1 - 1e-9))))
        dif = (A[j] - an + 180) % 360 - 180
        out.update({f"phot_chi2_{i}": c, f"u0_{i}": p[2], f"piE_{i}": np.hypot(p[3], p[4]), f"phot_angle_{i}": an, f"phot_angle_err_{i}": ea, f"pos_angle_{i}": A[j], f"pos_angle_err_{i}": s, f"pos_gain_{i}": G[j], f"pos_thE_{i}": T[j], f"diff_{i}": dif})
    out = {k: (float(v) if isinstance(v, (float, int, np.floating, np.integer)) else v) for k, v in out.items()}
    json.dump(out, open(f"{C}/ang/{sid}.json", "w")); return out
def one(s):
    try: angles(s); return s
    except Exception as e: json.dump(dict(source_id=s, note=repr(e)[:200]), open(f"{C}/ang/{s}.json", "w")); return s + repr(e)[:60]
