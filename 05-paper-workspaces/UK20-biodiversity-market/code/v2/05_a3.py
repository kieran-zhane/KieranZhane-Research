"""UK-20 v2, attack A3: the in-district falsification cannot fail.

A parcel is LEVEL UNIDENTIFIED if it admits a uniform rescaling of its whole
rung vector, that is if two feasible maximal-coverage densities give rung
vectors v and c*v with c not 1.  The estimator's tie-break then sets the level.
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
U_HALF, H_HALF = 0.005, 0.00005
GRID = np.array([1.0, 0.75, 0.5])
t0 = time.time()
CACHE = Path("/private/tmp/claude-501/-Users-kieranzhane-Desktop-Desktop---Kieran-s-MacBook-Air-Portfolio-Summer-2026-Research/a17ac252-ae41-477b-a41c-7db93c05ed9c/scratchpad/uk20_geo.pkl")
geo = pickle.loads(CACHE.read_bytes())
lad_nb, nca_nb = geo.nb(250.0, 500.0)
RT = G.required_tier_fn(geo.lad_ncas("min1"), lad_nb, nca_nb)
ALLOCS = geo.allocs.drop_duplicates(["ref", "dev_ref"])


def level_identified_parcels(A):
    """For each parcel of the Stage A sample, is the level identified?"""
    single = A[(A.n_area_parcels == 1) & (A.area_units > 0)].copy()
    single["parcel"] = single.parcels.str[0]
    single["ha"] = single.parcel_ha.str[0]
    single = single[single.ha > 0]
    out = {}
    for p, sub in single.groupby("parcel", sort=True):
        u = sub.area_units.to_numpy(float)
        h = sub.ha.to_numpy(float)
        lo = ((u - U_HALF) / (h + H_HALF))[:, None] / GRID[None, :]
        hi = ((u + U_HALF) / np.maximum(h - H_HALF, 1e-12))[:, None] / GRID[None, :]
        ev = np.unique(np.concatenate([lo.ravel(), hi.ravel()]))
        cand = np.unique(np.concatenate([ev, (ev[:-1] + ev[1:]) / 2])) if len(ev) > 1 else ev
        best, vecs = 0, []
        for g in cand:
            ok = (lo <= g) & (g <= hi)
            cov = ok.any(axis=1)
            c = int(cov.sum())
            if c < best:
                continue
            ki = np.argmax(ok, axis=1)
            v = tuple(np.where(cov, GRID[ki], np.nan))
            if c > best:
                best, vecs = c, [v]
            elif v not in vecs:
                vecs.append(v)
        unident = False
        for i in range(len(vecs)):
            for j in range(i + 1, len(vecs)):
                a = np.array(vecs[i], float)
                b = np.array(vecs[j], float)
                msk = np.isfinite(a) & np.isfinite(b)
                if msk.sum() == 0:
                    continue
                r = b[msk] / a[msk]
                if np.allclose(r, r[0]) and abs(r[0] - 1.0) > 1e-9:
                    unident = True
        out[p] = not unident
    return out


def run_a3(full, label, m_true=None):
    A = L.register_tables(full)
    A, S, g_of = L.estimate(A)
    lid = level_identified_parcels(A)
    res = A[A.m.notna()].merge(
        ALLOCS[["ref", "dev_ref", "orig_lad24cd", "site_lad24cd"]],
        on=["ref", "dev_ref"], how="left")
    res["dest_nca"] = res.ref.map(geo.site_nca)
    res["tier_req"] = [RT(o, d, n) for o, d, n in
                       zip(res.orig_lad24cd, res.site_lad24cd, res.dest_nca)]
    res = res[res.tier_req.notna()]
    res["lev_id"] = [all(lid.get(p, False) for p in ps) if len(ps) else False
                     for ps in res.parcels]
    ins = res[res.orig_lad24cd == res.site_lad24cd]
    a_all = float((ins.m == 1.0).mean()) if len(ins) else float("nan")
    li = ins[ins.lev_id]
    lu = ins[~ins.lev_id]
    o = {"n_in_district": int(len(ins)),
         "agreement_all": round(a_all, 4),
         "n_level_identified": int(len(li)),
         "units_level_identified": round(float(li.area_units.sum()), 2),
         "agreement_level_identified": round(float((li.m == 1.0).mean()), 4) if len(li) else None,
         "n_level_unidentified": int(len(lu)),
         "units_level_unidentified": round(float(lu.area_units.sum()), 2),
         "agreement_level_unidentified": round(float((lu.m == 1.0).mean()), 4) if len(lu) else None}
    print(f"  [{label}] in-district n {o['n_in_district']}, agreement {o['agreement_all']}")
    print(f"       level identified {o['n_level_identified']} agreement "
          f"{o['agreement_level_identified']}; level unidentified "
          f"{o['n_level_unidentified']} agreement {o['agreement_level_unidentified']}")
    return o


full = L.load_real()
idx = B.alloc_index(full)
al = ALLOCS.set_index(["ref", "dev_ref"])
in_dist, req = [], []
for r in idx.itertuples():
    try:
        row = al.loc[(r.ref, r.dev_ref)]
    except KeyError:
        in_dist.append(False)
        req.append(1.0)
        continue
    in_dist.append(bool(isinstance(row.orig_lad24cd, str)
                        and row.orig_lad24cd == row.site_lad24cd))
    t = RT(row.orig_lad24cd, row.site_lad24cd, geo.site_nca.get(r.ref))
    req.append(1.0 if not np.isfinite(t) else float(t))
in_dist = np.array(in_dist)
req = np.array(req)
allp = sorted({p for ps in idx.parcels for p in ps})
g0 = B.draw_g(allp, SEED)

print("A3 POSITIVE CONTROLS")
# OVERTURNED: every in-district allocation truly at 0.50
mF = np.where(in_dist, 0.50, req)
synF, _, _ = B.synth_register(full, idx, mF, g_of=g0, seed=SEED)
cF = run_a3(synF, "control OVERTURNED: true in-district rung 0.50")

# SURVIVES: in-district truly 1.00, every parcel with two or more distinct rungs
cnt = {}
for r in idx.itertuples():
    if len(r.parcels) == 1 and r.real_units > 0 and r.ha[0] > 0:
        cnt[r.parcels[0]] = cnt.get(r.parcels[0], 0) + 1
byp = {}
for k, r in enumerate(idx.itertuples()):
    if len(r.parcels) == 1 and r.real_units > 0 and r.ha[0] > 0 \
            and cnt.get(r.parcels[0], 0) >= 2:
        byp.setdefault(r.parcels[0], []).append(k)
rng = np.random.default_rng(SEED)
mT = np.ones(len(idx))
keep = np.zeros(len(idx), bool)
dropped_all_in = 0
for p in sorted(byp):
    ks = byp[p]
    if all(in_dist[k] for k in ks):
        dropped_all_in += 1
        continue                      # cannot hold two rungs and 1.00 in-district
    for k in ks:
        keep[k] = True
    free = [k for k in ks if not in_dist[k]]
    order = rng.permutation(len(free))
    low = 0.5 if rng.random() < 0.5 else 0.75
    mT[free[order[0]]] = low
    for j in order[1:]:
        mT[free[j]] = rng.choice([1.0, low])
    if all(in_dist[k] for k in ks if k not in free) and len(free) == 0:
        pass
    for k in ks:
        if in_dist[k]:
            mT[k] = 1.0
    if len(set(mT[k] for k in ks)) < 2:
        mT[free[order[0]]] = low if low != mT[free[order[0]]] else 0.75
synT, _, _ = B.synth_register(full, idx, mT, g_of=g0, keep_subset=keep, seed=SEED)
print(f"  survives control drops {dropped_all_in} parcels whose buyers are all "
      f"in-district; {int(keep.sum())} allocations retained")
cT = run_a3(synT, "control SURVIVES: true in-district rung 1.00, level identified")

ok_false = cF["agreement_all"] >= 0.9500
ok_true = (cT["agreement_all"] >= 0.9500
           and (cT["agreement_level_identified"] or 0) >= 0.9500)
print(f"\n  control OVERTURNED requires agreement >= 0.9500 (a false pass): "
      f"{cF['agreement_all']:.4f} -> {'PASS' if ok_false else 'FAIL'}")
print(f"  control SURVIVES requires >= 0.9500 on full set and on level-identified: "
      f"{cT['agreement_all']:.4f} / {cT['agreement_level_identified']} -> "
      f"{'PASS' if ok_true else 'FAIL'}")
admissible = bool(ok_false and ok_true)
print(f"  A3 ADMISSIBLE: {admissible}")

res = {"controls": {"overturned_case": cF, "survives_case": cT},
       "control_overturned_pass": bool(ok_false),
       "control_survives_pass": bool(ok_true), "admissible": admissible}

if admissible:
    print("\nA3 ON THE REAL REGISTER")
    real = run_a3(full, "real register")
    n_li = real["n_level_identified"]
    a_li = real["agreement_level_identified"] or 0.0
    if a_li < 0.9000 or n_li < 150 or cF["agreement_all"] >= 0.9500:
        v = "OVERTURNED"
    elif 0.9000 <= a_li < 0.9500 and n_li >= 150:
        v = "WEAKENED"
    else:
        v = "SURVIVES"
    print(f"\n  level-identified in-district allocations {n_li} of "
          f"{real['n_in_district']} (threshold 150)")
    print(f"  agreement on them {a_li:.4f} (threshold 0.9000 / 0.9500)")
    print(f"  OVERTURNED control false-pass rate {cF['agreement_all']:.4f} "
          f"(threshold 0.9500)")
    print(f"  A3 VERDICT: {v}")
    res["real"] = real
    res["verdict"] = v
else:
    res["verdict"] = "INADMISSIBLE, claim UNTESTED"

res["runtime_s"] = round(time.time() - t0, 1)
json.dump(res, open(L.V2 / "_a3.json", "w"), indent=1, default=str)
print(f"\n{res['runtime_s']}s")
