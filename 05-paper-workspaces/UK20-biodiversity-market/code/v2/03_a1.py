"""UK-20 v2, attack A1: the identifying assumption is falsifiable within parcel,
and the estimator files its falsifying cases as missing data.

Controls first, unchanged, then the real register.
"""
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib_ladder as L  # noqa: E402
import build_synth as B  # noqa: E402

SEED = 0
U_HALF, H_HALF = 0.005, 0.00005
STAT = (1.0, 0.75, 0.5)
TEMPORAL = [0.965 ** k for k in range(0, 33)]   # workbook sheet G-4 column C
t0 = time.time()


def parcel_table(full):
    """Allocations citing exactly one area parcel, positive units and hectares."""
    rows = []
    for s in full:
        for a in s.get("allocations") or []:
            ar = (a.get("habitats") or {}).get("areas") or []
            if len(ar) == 1 and float(a.get("areaUnits") or 0) > 0 \
                    and float(ar[0].get("size") or 0) > 0:
                rows.append({"parcel": ar[0]["habitatReference"],
                             "u": float(a["areaUnits"]), "h": float(ar[0]["size"])})
    return pd.DataFrame(rows)


def feasible(u, h, mult):
    """Return (all_feasible, best_covered_units) for one parcel over multiplier
    set `mult`, sweeping g over every interval endpoint and midpoint."""
    mult = np.asarray(sorted(set(mult), reverse=True), float)
    lo = ((u - U_HALF) / (h + H_HALF))[:, None] / mult[None, :]
    hi = ((u + U_HALF) / np.maximum(h - H_HALF, 1e-12))[:, None] / mult[None, :]
    ev = np.unique(np.concatenate([lo.ravel(), hi.ravel()]))
    cand = np.unique(np.concatenate([ev, (ev[:-1] + ev[1:]) / 2])) if len(ev) > 1 else ev
    bestu, alln = 0.0, False
    for g in cand:
        cov = ((lo <= g) & (g <= hi)).any(axis=1)
        cu = float(u[cov].sum())
        if cu > bestu:
            bestu = cu
        if cov.all():
            alln = True
            bestu = float(u.sum())
            break
    return alln, bestu


def a1_stats(full, label):
    SP = parcel_table(full)
    grp = [(p, sub) for p, sub in SP.groupby("parcel", sort=True) if len(sub) >= 2]
    tot_units = float(sum(s.u.sum() for _, s in grp))
    out = {}
    for tag, mult in (("statutory", STAT),
                      ("statutory x temporal",
                       [m * t for m in STAT for t in TEMPORAL])):
        n_inf, u_inf, u_cov = 0, 0.0, 0.0
        for p, sub in grp:
            u = sub.u.to_numpy(float)
            h = sub.h.to_numpy(float)
            ok, bu = feasible(u, h, mult)
            if not ok:
                n_inf += 1
                u_inf += float(u.sum())
            u_cov += bu
        out[tag] = {
            "parcels": len(grp),
            "share_parcels_infeasible": round(n_inf / len(grp), 4),
            "share_units_infeasible": round(u_inf / tot_units, 4),
            "share_units_dropped_by_best_density": round(1 - u_cov / tot_units, 4),
            "multi_buyer_units": round(tot_units, 2),
        }
    print(f"  [{label}]")
    for tag, v in out.items():
        print(f"    {tag:22s} parcels {v['parcels']:4d}  infeasible parcels "
              f"{v['share_parcels_infeasible']:.4f}  infeasible units "
              f"{v['share_units_infeasible']:.4f}  dropped units "
              f"{v['share_units_dropped_by_best_density']:.4f}")
    return out


def verdict(b, c):
    if b >= 0.2500 or c >= 0.1000:
        return "OVERTURNED"
    if b >= 0.1250 or c >= 0.0500:
        return "WEAKENED"
    return "SURVIVES"


res = {}
print("A1 POSITIVE CONTROLS")
full = L.load_real()
idx = B.alloc_index(full)

# geography-required rung for every allocation, from the paper's own build
import pickle  # noqa: E402
CACHE = Path("/private/tmp/claude-501/-Users-kieranzhane-Desktop-Desktop---Kieran-s-MacBook-Air-Portfolio-Summer-2026-Research/a17ac252-ae41-477b-a41c-7db93c05ed9c/scratchpad/uk20_geo.pkl")
import lib_geo as G  # noqa: E402
geo = pickle.loads(CACHE.read_bytes())
lad_nb, nca_nb = geo.nb(250.0, 500.0)
rt = G.required_tier_fn(geo.lad_ncas("min1"), lad_nb, nca_nb)
al = geo.allocs.drop_duplicates(["ref", "dev_ref"]).set_index(["ref", "dev_ref"])
req = []
for r in idx.itertuples():
    try:
        row = al.loc[(r.ref, r.dev_ref)]
    except KeyError:
        req.append(1.0)
        continue
    t = rt(row.orig_lad24cd, row.site_lad24cd, geo.site_nca.get(r.ref))
    req.append(1.0 if not np.isfinite(t) else float(t))
req = np.array(req)
print(f"  geography-required rung assigned to {len(req)} allocations, "
      f"mean {req.mean():.4f}")

rng = np.random.default_rng(SEED)
kdraw = rng.integers(0, 5, len(idx))
tau_false = 0.965 ** kdraw

synF, gF, _ = B.synth_register(full, idx, req, tau=tau_false, seed=SEED)
resF = a1_stats(synF, "control OVERTURNED: true m x 0.965^k, k ~ U{0..4}")
synT, gT, _ = B.synth_register(full, idx, req, tau=None, g_of=gF, seed=SEED)
resT = a1_stats(synT, "control SURVIVES: tau = 1, spatial rung only")

cf = resF["statutory"]
ct = resT["statutory"]
ok_false = cf["share_units_infeasible"] >= 0.2500
ok_true = (ct["share_units_infeasible"] < 0.1250
           and ct["share_units_dropped_by_best_density"] < 0.0500)
print(f"\n  control OVERTURNED requires infeasible unit share >= 0.2500: "
      f"got {cf['share_units_infeasible']:.4f} -> {'PASS' if ok_false else 'FAIL'}")
print(f"  control SURVIVES requires < 0.1250 and dropped < 0.0500: "
      f"got {ct['share_units_infeasible']:.4f} and "
      f"{ct['share_units_dropped_by_best_density']:.4f} -> "
      f"{'PASS' if ok_true else 'FAIL'}")
admissible = bool(ok_false and ok_true)
print(f"  A1 ADMISSIBLE: {admissible}")

res["controls"] = {"overturned_case": resF, "survives_case": resT,
                   "control_overturned_pass": bool(ok_false),
                   "control_survives_pass": bool(ok_true),
                   "admissible": admissible}

if admissible:
    print("\nA1 ON THE REAL REGISTER")
    real = a1_stats(full, "real register")
    b = real["statutory"]["share_units_infeasible"]
    c = real["statutory"]["share_units_dropped_by_best_density"]
    v = verdict(b, c)
    bt = real["statutory x temporal"]["share_units_infeasible"]
    print(f"\n  (b) infeasible credited-unit share {b:.4f} (threshold 0.2500)")
    print(f"  (c) dropped credited-unit share      {c:.4f} (threshold 0.1000)")
    print(f"  temporal factor absorbs infeasibility from {b:.4f} to {bt:.4f}")
    print(f"  A1 VERDICT: {v}")
    res["real"] = real
    res["verdict"] = v
else:
    res["verdict"] = "INADMISSIBLE, claim UNTESTED"
    print("\n  A1 not run on real data: inadmissible.")

res["runtime_s"] = round(time.time() - t0, 1)
json.dump(res, open(L.V2 / "_a1.json", "w"), indent=1)
print(f"\n{res['runtime_s']}s")
