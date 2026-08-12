"""UK-20 measurement stage: is the replacement headline exposed to the
composition mechanism that killed its predecessor?

The v2 adjudication certified A6's decomposition limb (rural-urban composition
accounts for 2.65 / 5.01 per cent of the resolution gap, live controls both
ways) and ruled the post-stratification limb UNTESTED, because the registered
OVERTURNED control (resolution deterministic in dest_ruc_cd) is an identity on
the registered fine cells: with dest_ruc_cd inside the cell key, every resolved
cell is fully resolved and every weight is exactly 1.

This script re-tests the post-stratification limb with a LIVE control pair on
the fine cells, then splits the real register's reweighting move by axis, so
the rural-urban share of it is visible.  No registered threshold is altered;
this is measurement, not adjudication.

  control FALSE-by-construction: resolution Bernoulli at 0.95 / 0.05 by the
    same deterministic class rule 08_a6.py fixed (classes at or above the
    median real resolution rate), true H differing by 0.150 between rural and
    urban gain-site classes.  The fine-cell reweighting must move H by at
    least 0.0243 (one bootstrap se, the registered move threshold).
  control TRUE-by-construction: resolution an independent seeded Bernoulli at
    the observed allocation-level rate.  The fine-cell move must stay below
    0.010.

SEED = 0.  Single process.  Writes code/v2/_composition.json.
"""
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib_ladder as L  # noqa: E402

SEED = 0
t0 = time.time()
RURAL_CODES = {"RIF", "RIN", "RMF", "RMN"}


def panel():
    full = L.load_real()
    A = L.register_tables(full)
    A, S, g_of = L.estimate(A)
    al = pd.read_parquet(L.PROC / "allocations.parquet")
    keep = ["ref", "dev_ref", "orig_ruc_cd", "dest_ruc_cd", "orig_ruc",
            "dest_ruc", "body"]
    d = A.merge(al[keep].drop_duplicates(["ref", "dev_ref"]),
                on=["ref", "dev_ref"], how="left")
    d = d[d.area_units > 0].copy()
    d["res"] = d.m.notna()
    tot = d.groupby("body").area_units.sum().sort_values()
    rank = pd.Series(np.arange(len(tot)), index=tot.index)
    dec = pd.qcut(rank, 10, labels=False, duplicates="drop")
    d["body_dec"] = d.body.map(dec).fillna(-1).astype(int)
    return d


def poststratify(d, cells, mcol="m"):
    """08_a6.py's post-stratification, unchanged."""
    key = ["|".join(str(v) for v in row)
           for row in d[cells].to_numpy(dtype=object)]
    d = d.assign(_cell=key)
    full_u = d.groupby("_cell").area_units.sum()
    res = d[d.res & d[mcol].notna()].copy()
    res_u = res.groupby("_cell").area_units.sum()
    present = res_u.index
    covered = float(full_u.loc[present].sum() / full_u.sum())
    tgt = full_u.loc[present] / full_u.loc[present].sum()
    src = res_u / res_u.sum()
    fac = (tgt / src).to_dict()
    w = res.area_units.to_numpy(float) * res._cell.map(fac).to_numpy(float)
    m = res[mcol].to_numpy(float)
    H_un = float((res.area_units * m).sum() / res.area_units.sum())
    H_rw = float((w * m).sum() / w.sum())
    return {"cells": "+".join(cells),
            "n_cells_resolved": int(res_u.size),
            "n_cells_register": int(full_u.size),
            "register_units_covered": round(covered, 4),
            "H_unweighted": round(H_un, 6), "H_reweighted": round(H_rw, 6),
            "H_move": round(H_rw - H_un, 6)}


FINE = ["dest_ruc_cd", "orig_ruc_cd", "body_dec"]
COARSE = ["dest_ruc", "orig_ruc", "body_dec"]

d0 = panel()
print(f"panel: {len(d0)} allocations, {d0.area_units.sum():.2f} credited units, "
      f"resolution {float((d0.area_units*d0.res).sum()/d0.area_units.sum()):.4f} "
      f"by unit, {float(d0.res.mean()):.4f} by allocation")

m_ctl = np.where(d0.dest_ruc_cd.isin(RURAL_CODES), 0.95, 0.80)
rates = (d0.groupby("dest_ruc_cd")
         .apply(lambda s: float((s.area_units * s.res).sum() / s.area_units.sum()),
                include_groups=False))
HIGH = set(rates[rates >= float(rates.median())].index)

print("\nLIVE CONTROL PAIR FOR THE POST-STRATIFICATION LIMB (fine cells)")
rng = np.random.default_rng(SEED)
p = np.where(d0.dest_ruc_cd.isin(HIGH), 0.95, 0.05)
dF = d0.copy()
dF["res"] = rng.random(len(d0)) < p
dF["m"] = np.where(dF.res, m_ctl, np.nan)
cF = poststratify(dF, FINE)
print(f"  FALSE by construction (class-rate Bernoulli 0.95/0.05, true H differs "
      f"0.150): fine-cell move {cF['H_move']:+.4f}  (must reach +/-0.0243)")

rngT = np.random.default_rng(SEED)
dT = d0.copy()
dT["res"] = rngT.random(len(d0)) < float(d0.res.mean())
dT["m"] = np.where(dT.res, m_ctl, np.nan)
cT = poststratify(dT, FINE)
print(f"  TRUE by construction (independent Bernoulli at the allocation rate): "
      f"fine-cell move {cT['H_move']:+.4f}  (must stay inside +/-0.010)")

live = abs(cF["H_move"]) >= 0.0243 and abs(cT["H_move"]) < 0.010
print(f"  post-stratification limb LIVE on the fine cells: {live}")

print("\nREAL REGISTER: the reweighting move, split by axis")
axes = {
    "fine (registered): dest_ruc_cd x orig_ruc_cd x body_dec": FINE,
    "coarse: dest_ruc x orig_ruc x body_dec": COARSE,
    "rural-urban only, gain-site 8-class": ["dest_ruc_cd"],
    "rural-urban only, permitting 8-class": ["orig_ruc_cd"],
    "rural-urban both, 8-class x 8-class": ["dest_ruc_cd", "orig_ruc_cd"],
    "responsible-body decile only": ["body_dec"],
}
real = {}
for lab, cells in axes.items():
    o = poststratify(d0, cells)
    real[lab] = o
    print(f"  {lab:52s} H {o['H_unweighted']:.4f} -> {o['H_reweighted']:.4f} "
          f"(move {o['H_move']:+.4f}) on {o['n_cells_resolved']}/"
          f"{o['n_cells_register']} cells, {100*o['register_units_covered']:.1f}% of units")

out = {"date": "2026-08-08", "seed": SEED,
       "deterministic_rule_classes": sorted(HIGH),
       "control_false_fine": cF, "control_true_fine": cT,
       "poststrat_limb_live_on_fine_cells": bool(live),
       "real_by_axis": real,
       "adjudicated_decomposition_limb": {
           "between_gain_site_pct": 2.65, "between_permitting_pct": 5.01,
           "verdict": "SURVIVES, certified in V2-ADJUDICATION.md section 3"},
       "runtime_s": round(time.time() - t0, 1)}
(L.V2 / "_composition.json").write_text(json.dumps(out, indent=1, default=str))
print(f"\nwrote code/v2/_composition.json  ({out['runtime_s']} s)")
