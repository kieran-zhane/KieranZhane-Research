"""UK-20 v2, attack A5: the least favourable cut is manufactured by the
instrument the paper itself calls generous.

Sweeps the NCA membership rule, the neighbour vertex tolerance and the tier
imputation statistic over a grid derived from code/03_build_panel.py and
code/09_ladder_attack.py, and recomputes the geography-imputed cut in each cell.
Controls first.
"""
import json
import pickle
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib_ladder as L  # noqa: E402
import lib_geo as G  # noqa: E402
import build_synth as B  # noqa: E402

SEED = 0
t0 = time.time()
CACHE = Path("/private/tmp/claude-501/-Users-kieranzhane-Desktop-Desktop---Kieran-s-MacBook-Air-Portfolio-Summer-2026-Research/a17ac252-ae41-477b-a41c-7db93c05ed9c/scratchpad/uk20_geo.pkl")
geo = pickle.loads(CACHE.read_bytes())
ALLOCS = geo.allocs.drop_duplicates(["ref", "dev_ref"])
lads = pd.read_parquet(L.PROC / "lads.parquet")

# ---- membership rules, derived from the build's own dimensions -------------- #
kd = geo.k_percentiles()                                  # per-district counts
cell_counts = [n for v in geo.centroid_counts.values() for n in v.values()]
kc = [max(1, int(round(np.percentile(cell_counts, q)))) for q in (25, 50, 75)]
RULES = ["min1", "modal", "intersect"] + [f"mink{k}" for k in sorted(set(kd + kc))]
NEIGH = [(250.0, 500.0), (250.0, 250.0), (500.0, 500.0)]
STATS = ["mean", "median", "mode"]
print(f"per-district centroid-count percentiles {kd}; "
      f"per district-NCA cell percentiles {kc}")
print(f"membership rules {RULES}")


def nca_within_50km():
    """The over-generous geography used by the OVERTURNED control."""
    cen = {}
    for i, c in enumerate(geo.NCA.codes):
        pts = np.vstack(geo.NCA.rings[i])
        cen[c] = (pts[:, 0].mean(), pts[:, 1].mean())
    out = {}
    for r in lads.itertuples():
        if not np.isfinite(r.lad_e):
            continue
        s = {c for c, (x, y) in cen.items()
             if (x - r.lad_e) ** 2 + (y - r.lad_n) ** 2 <= 50000.0 ** 2}
        if s:
            out[r.lad24cd] = s
    return out


def tier_stat(series, how):
    if how == "mean":
        return float(series.mean())
    if how == "median":
        return float(series.median())
    vc = series.value_counts()
    return float(vc.index[vc.to_numpy().argmax()])


def imputed_cut(A, rule_sets, lad_tol, nca_tol, how, exact_req=None):
    lad_nb, nca_nb = geo.nb(lad_tol, nca_tol)
    rt = G.required_tier_fn(rule_sets, lad_nb, nca_nb)
    d = A.merge(ALLOCS[["ref", "dev_ref", "orig_lad24cd", "site_lad24cd"]],
                on=["ref", "dev_ref"], how="left")
    if exact_req is None:
        d["req"] = [rt(o, s, geo.site_nca.get(r))
                    for o, s, r in zip(d.orig_lad24cd, d.site_lad24cd, d.ref)]
    else:
        d["req"] = exact_req
    rr = d[d.m.notna() & d.req.notna()]
    mmap = {t: tier_stat(sub.m, how) for t, sub in rr.groupby("req")}
    p = d[d.area_units > 0].copy()
    p["m_imp"] = np.where(p.m.notna(), p.m, p.req.map(mmap))
    p = p[p.m_imp.notna()]
    H = float(np.sum(p.area_units * p.m_imp) / np.sum(p.area_units))
    P = float(np.sum(p.area_units / p.m_imp) / np.sum(p.area_units))
    return H, P, float(p.area_units.sum()), mmap


def sweep(A, label, extra_rules=None, exact_req=None):
    rules = dict()
    for r in RULES:
        try:
            rules[r] = geo.lad_ncas(r)
        except Exception as e:                       # noqa: BLE001
            print(f"    rule {r} unavailable: {e}")
    if extra_rules:
        rules.update(extra_rules)
    rows = []
    for rn, rs in rules.items():
        for lt, nt in NEIGH:
            for how in STATS:
                H, P, u, mm = imputed_cut(A, rs, lt, nt, how, exact_req=exact_req)
                rows.append({"membership": rn, "lad_tol": lt, "nca_tol": nt,
                             "statistic": how, "H": round(H, 4),
                             "premium": round(P, 4),
                             "overdelivery_pct": round(100 * (P - 1), 2),
                             "units": round(u, 2)})
    df = pd.DataFrame(rows).sort_values("H")
    print(f"  [{label}] {len(df)} cells, H {df.H.min():.4f} to {df.H.max():.4f}, "
          f"spread {df.H.max()-df.H.min():.4f}, over-delivery "
          f"{df.overdelivery_pct.min():.2f} to {df.overdelivery_pct.max():.2f} per cent")
    return df


full = L.load_real()
idx = B.alloc_index(full)
allp = sorted({p for ps in idx.parcels for p in ps})
g0 = B.draw_g(allp, SEED)
base_v = np.array([sum(g0[p] * round(h, 4) for p, h in zip(r.parcels, r.ha))
                   if r.real_units > 0 else 0.0 for r in idx.itertuples()])


def realised_H(m):
    u = m * base_v
    ok = u > 0
    return float(np.sum(u[ok] * m[ok]) / np.sum(u[ok]))


def target_assign(target, seed=SEED):
    lo, hi = 0.30, 1.00
    for _ in range(40):
        mid = (lo + hi) / 2
        m = B.assign_to_target(base_v, mid, seed=seed)
        if realised_H(m) > target:
            hi = mid
        else:
            lo = mid
    return B.assign_to_target(base_v, (lo + hi) / 2, seed=seed)


print("\nA5 POSITIVE CONTROLS")
mF = target_assign(0.750)
print(f"  control OVERTURNED: true register-wide H = {realised_H(mF):.4f}, "
      f"50 km NCA assignment added to the grid")
synF, _, _ = B.synth_register(full, idx, mF, g_of=g0, seed=SEED)
AF, _, _ = L.estimate(L.register_tables(synF))
dfF = sweep(AF, "control OVERTURNED", extra_rules={"within50km": nca_within_50km()})

mT = target_assign(0.887)
print(f"  control SURVIVES: true register-wide H = {realised_H(mT):.4f}, "
      f"exact NCA known so the required rung is the true rung")
synT, _, _ = B.synth_register(full, idx, mT, g_of=g0, seed=SEED)
AT, _, _ = L.estimate(L.register_tables(synT))
kk = AT.merge(ALLOCS[["ref", "dev_ref"]], on=["ref", "dev_ref"], how="left")
exact = pd.Series(mT, index=range(len(idx)))
key = {(r.ref, r.dev_ref): mT[k] for k, r in enumerate(idx.itertuples())}
exact_req = [key.get((r.ref, r.dev_ref)) for r in AT.itertuples()]
dfT = sweep(AT, "control SURVIVES", exact_req=exact_req)

ok_false = bool((dfF.H > 0.9110).any())
ok_true = bool((dfT.H - realised_H(mT)).abs().max() <= 0.010
               and (dfT.H.max() - dfT.H.min()) < 0.0243)
print(f"\n  control OVERTURNED requires some cell with H > 0.9110: "
      f"max {dfF.H.max():.4f} -> {'PASS' if ok_false else 'FAIL'}")
print(f"  control SURVIVES requires every cell within 0.010 of the truth and "
      f"spread < 0.0243: max deviation {(dfT.H - realised_H(mT)).abs().max():.4f}, "
      f"spread {dfT.H.max()-dfT.H.min():.4f} -> {'PASS' if ok_true else 'FAIL'}")
admissible = bool(ok_false and ok_true)
print(f"  A5 ADMISSIBLE: {admissible}")

res = {"rules": RULES, "k_district": kd, "k_cell": kc,
       "controls": {"overturned_case": {"true_H": round(realised_H(mF), 4),
                                        "H_max": float(dfF.H.max()),
                                        "H_min": float(dfF.H.min()),
                                        "grid": dfF.to_dict("records")},
                    "survives_case": {"true_H": round(realised_H(mT), 4),
                                      "H_max": float(dfT.H.max()),
                                      "H_min": float(dfT.H.min())}},
       "control_overturned_pass": ok_false, "control_survives_pass": ok_true,
       "admissible": admissible}

if admissible:
    print("\nA5 ON THE REAL REGISTER")
    A, _, _ = L.estimate(L.register_tables(full))
    df = sweep(A, "real register")
    print(df.head(6).to_string(index=False))
    print(df.tail(6).to_string(index=False))
    breach_H = df[df.H > 0.9110]
    breach_od = df[df.overdelivery_pct.round(1) < 14.2]
    spread = float(df.H.max() - df.H.min())
    paper = df[(df.membership == "min1") & (df.lad_tol == 250.0)
               & (df.nca_tol == 500.0) & (df.statistic == "mean")]
    print(f"\n  the paper's own cell: {paper.to_dict('records')}")
    print(f"  cells with H > 0.9110: {len(breach_H)}")
    print(f"  cells with over-delivery below 14.2 per cent: {len(breach_od)}")
    print(f"  grid spread in H: {spread:.4f} (one bootstrap se is 0.0243)")
    if len(breach_H) or len(breach_od):
        v = "OVERTURNED"
    elif spread >= 0.0243:
        v = "WEAKENED"
    elif df.H.min() >= 0.8960 and df.overdelivery_pct.min() >= 14.2:
        v = "SURVIVES"
    else:
        v = "WEAKENED"
    print(f"  A5 VERDICT: {v}")
    res["real_grid"] = df.to_dict("records")
    res["real_H_min"] = float(df.H.min())
    res["real_H_max"] = float(df.H.max())
    res["real_spread"] = round(spread, 4)
    res["real_od_min"] = float(df.overdelivery_pct.min())
    res["cells_H_above_0911"] = breach_H.to_dict("records")
    res["cells_od_below_142"] = breach_od.to_dict("records")
    res["verdict"] = v
else:
    res["verdict"] = "INADMISSIBLE, claim UNTESTED"

res["runtime_s"] = round(time.time() - t0, 1)
json.dump(res, open(L.V2 / "_a5.json", "w"), indent=1, default=str)
print(f"\n{res['runtime_s']}s")
