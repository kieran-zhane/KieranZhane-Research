"""UK-20 v2, attack A2: the headline is one point in a derived estimand grid.

Grid = tie-break x weight x coverage x printed-precision x unit currency,
enumerated programmatically from the dimensions code/08_ladder.py and
code/09_ladder_attack.py actually vary.  Controls first.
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
lad_nb, nca_nb = geo.nb(250.0, 500.0)
RT = G.required_tier_fn(geo.lad_ncas("min1"), lad_nb, nca_nb)
ALLOCS = geo.allocs.drop_duplicates(["ref", "dev_ref"])

TIEBREAKS = ["highest", "lowest", "mid"]
WEIGHTS = ["credited units u", "conveyed value u/m", "conveyed hectares h",
           "unweighted allocation count"]
COVERAGE = ["within-parcel identified only", "directly recovered", "geography imputed"]
PRECISION = [None, 0.05, 0.02, 0.01, 0.005]
CURRENCY = [("areas",), ("areas", "hedgerows", "watercourses")]


def weighted_H(df, weight, mcol="m"):
    m = df[mcol].to_numpy(float)
    if weight == "credited units u":
        w = df.area_units.to_numpy(float)
    elif weight == "conveyed value u/m":
        w = df.area_units.to_numpy(float) / m
    elif weight == "conveyed hectares h":
        w = df.alloc_ha.to_numpy(float)
    else:
        w = np.ones(len(df))
    ok = np.isfinite(w) & (w > 0)
    return float(np.sum(w[ok] * m[ok]) / np.sum(w[ok]))


def cells_for(full, tiebreak, prec, currency, with_geo=True):
    A = L.register_tables(full, modules=currency)
    A, S, g_of = L.estimate(A, tiebreak=tiebreak, relprec=prec)
    res = A[A.m.notna()].copy()
    if not len(res):
        return []
    A2 = A.merge(ALLOCS[["ref", "dev_ref", "orig_lad24cd", "site_lad24cd"]],
                 on=["ref", "dev_ref"], how="left")
    out = []
    for cov in COVERAGE:
        if cov == "within-parcel identified only":
            d = res[res.informative].copy()
        elif cov == "directly recovered":
            d = res.copy()
        else:
            if not with_geo:
                continue
            rr = A2[A2.m.notna()].copy()
            rr["req"] = [RT(o, dd, geo.site_nca.get(r))
                         for o, dd, r in zip(rr.orig_lad24cd, rr.site_lad24cd, rr.ref)]
            mm = rr[rr.req.notna()].groupby("req").m.mean().to_dict()
            d = A2[A2.area_units > 0].copy()
            d["req"] = [RT(o, dd, geo.site_nca.get(r))
                        for o, dd, r in zip(d.orig_lad24cd, d.site_lad24cd, d.ref)]
            d["m"] = np.where(d.m.notna(), d.m, d.req.map(mm))
            d = d[d.m.notna()]
        if not len(d):
            continue
        for w in WEIGHTS:
            out.append({"tiebreak": tiebreak, "weight": w, "coverage": cov,
                        "precision": "all" if prec is None else f"{prec:g}",
                        "currency": "area only" if len(currency) == 1 else "area+hedge+water",
                        "n": int(len(d)), "units": round(float(d.area_units.sum()), 2),
                        "H": round(weighted_H(d, w), 4)})
    return out


# --------------------------------------------------------------------------- #
# controls
# --------------------------------------------------------------------------- #
full = L.load_real()
idx = B.alloc_index(full)
allp = sorted({p for ps in idx.parcels for p in ps})
g0 = B.draw_g(allp, SEED)
base_v = np.array([sum(g0[p] * round(h, 4) for p, h in zip(r.parcels, r.ha))
                   if r.real_units > 0 else 0.0 for r in idx.itertuples()])
comp = B.components(idx)


def realised_H(m):
    u = m * base_v
    ok = u > 0
    return float(np.sum(u[ok] * m[ok]) / np.sum(u[ok]))


def target_assign(target, groups, seed=SEED):
    lo, hi = 0.40, 1.00
    for _ in range(40):
        mid = (lo + hi) / 2
        m = B.assign_to_target(base_v, mid, groups=groups, seed=seed)
        h = realised_H(m)
        if h > target:
            hi = mid
        else:
            lo = mid
    return B.assign_to_target(base_v, (lo + hi) / 2, groups=groups, seed=seed)


print("A2 POSITIVE CONTROLS")
mF = target_assign(0.700, comp)
print(f"  control OVERTURNED: one true rung per parcel, true H = {realised_H(mF):.4f}")
synF, _, _ = B.synth_register(full, idx, mF, g_of=g0, seed=SEED)

# survives control: restricted to parcels with two or more single-parcel buyers,
# every such parcel carrying at least two distinct true rungs
cnt = {}
for r in idx.itertuples():
    if len(r.parcels) == 1 and r.real_units > 0 and r.ha[0] > 0:
        cnt[r.parcels[0]] = cnt.get(r.parcels[0], 0) + 1
keep = np.array([len(r.parcels) == 1 and r.real_units > 0 and r.ha[0] > 0
                 and cnt.get(r.parcels[0], 0) >= 2 for r in idx.itertuples()])


def two_rung_target(target, seed=SEED):
    rng = np.random.default_rng(seed)
    byp = {}
    for k, r in enumerate(idx.itertuples()):
        if keep[k]:
            byp.setdefault(r.parcels[0], []).append(k)
    lo, hi = 0.0, 1.0
    best = None
    for _ in range(40):
        q = (lo + hi) / 2
        m = np.ones(len(idx))
        rr = np.random.default_rng(seed)
        for p in sorted(byp):
            ks = byp[p]
            low = 0.5 if rr.random() < q else 0.75
            order = rr.permutation(len(ks))
            m[ks[order[0]]] = 1.0
            m[ks[order[1]]] = low
            for j in order[2:]:
                m[ks[j]] = rr.choice([1.0, low])
        h = float(np.sum((m * base_v)[keep] * m[keep]) / np.sum((m * base_v)[keep]))
        best = m
        if h > target:
            lo = q
        else:
            hi = q
    return best


mT = two_rung_target(0.850)
hT = float(np.sum((mT * base_v)[keep] * mT[keep]) / np.sum((mT * base_v)[keep]))
print(f"  control SURVIVES: two or more true rungs per parcel, true H = {hT:.4f} "
      f"on {int(keep.sum())} allocations")
synT, _, _ = B.synth_register(full, idx, mT, g_of=g0, keep_subset=keep, seed=SEED)

ctl = {}
for lab, syn, truth in (("overturned_case", synF, realised_H(mF)),
                        ("survives_case", synT, hT)):
    hs = {}
    for tb in TIEBREAKS:
        c = cells_for(syn, tb, None, ("areas",), with_geo=False)
        h = [x for x in c if x["weight"] == "credited units u"
             and x["coverage"] == "directly recovered"]
        hs[tb] = h[0]["H"] if h else float("nan")
    spread = max(hs.values()) - min(hs.values())
    ctl[lab] = {"true_H": round(truth, 4), "H_by_tiebreak": hs,
                "tiebreak_spread": round(spread, 4)}
    print(f"  [{lab}] true H {truth:.4f}  recovered {hs}  spread {spread:.4f}")

ok_false = (ctl["overturned_case"]["tiebreak_spread"] >= 0.0924
            and ctl["overturned_case"]["H_by_tiebreak"]["highest"] >= 0.95)
ok_true = (ctl["survives_case"]["tiebreak_spread"] < 0.0462
           and all(abs(v - 0.850) <= 0.010
                   for v in ctl["survives_case"]["H_by_tiebreak"].values()))
print(f"\n  control OVERTURNED (spread >= 0.0924 and highest >= 0.95): "
      f"{'PASS' if ok_false else 'FAIL'}")
print(f"  control SURVIVES (spread < 0.0462 and all within 0.010 of 0.850): "
      f"{'PASS' if ok_true else 'FAIL'}")
admissible = bool(ok_false and ok_true)
print(f"  A2 ADMISSIBLE: {admissible}")

res = {"controls": ctl, "control_overturned_pass": bool(ok_false),
       "control_survives_pass": bool(ok_true), "admissible": admissible}

if admissible:
    print("\nA2 ON THE REAL REGISTER: derived estimand grid")
    grid = []
    for cur in CURRENCY:
        for prec in PRECISION:
            for tb in TIEBREAKS:
                grid += cells_for(full, tb, prec, cur)
                print(f"    ran currency={len(cur)} precision={prec} tiebreak={tb} "
                      f"({time.time()-t0:.0f}s)")
    gdf = pd.DataFrame(grid)
    gdf = gdf.sort_values("H")
    print(f"\n  grid cells: {len(gdf)}")
    print("  lowest five:\n" + gdf.head(5).to_string(index=False))
    print("  highest five:\n" + gdf.tail(5).to_string(index=False))
    outside = gdf[(gdf.H > 0.9110) | (gdf.H < 0.8290)]
    paper = gdf[(gdf.weight == "credited units u") & (gdf.precision == "all")
                & (gdf.currency == "area only") & (gdf.coverage == "directly recovered")]
    tb_spread = float(paper.H.max() - paper.H.min())
    print(f"\n  cells outside 0.8290 to 0.9110: {len(outside)} of {len(gdf)}")
    if len(outside):
        print(outside.to_string(index=False))
    print(f"  tie-break spread at the paper's own weight and coverage: "
          f"{tb_spread:.4f} (threshold 0.0924, weakened at 0.0462)")
    print(paper.to_string(index=False))
    v_range = "OVERTURNED" if len(outside) else "SURVIVES"
    v_tb = ("OVERTURNED" if tb_spread >= 0.0924
            else "WEAKENED" if tb_spread >= 0.0462 else "SURVIVES")
    print(f"\n  A2 stated-range verdict: {v_range}")
    print(f"  A2 tie-break verdict:    {v_tb}")
    res["grid"] = gdf.to_dict("records")
    res["n_cells"] = int(len(gdf))
    res["cells_outside_range"] = outside.to_dict("records")
    res["tiebreak_spread_paper_cell"] = round(tb_spread, 4)
    res["H_min"] = float(gdf.H.min())
    res["H_max"] = float(gdf.H.max())
    res["verdict_range"] = v_range
    res["verdict_tiebreak"] = v_tb
else:
    res["verdict_range"] = res["verdict_tiebreak"] = "INADMISSIBLE, claim UNTESTED"

res["runtime_s"] = round(time.time() - t0, 1)
json.dump(res, open(L.V2 / "_a2.json", "w"), indent=1, default=str)
print(f"\n{res['runtime_s']}s")
