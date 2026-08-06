"""UK-20 v2, attack A6: the predecessor's composition mechanism applied to the
survivor.

Two limbs, both registered.

Limb 1.  The retired design's between / within decomposition, run on the
RESOLUTION indicator instead of on the deprivation shift, over the eight-class
RUC21 code of the gain-site district and of the permitting district separately.
Credited-unit weighted, 4,000-draw cluster bootstrap over gain sites, MDE at
2.802 se, exactly as code/05_attack.py does it.

Limb 2.  Post-stratify the resolved sample to the whole register's composition
on RUC21 class of gain-site district x RUC21 class of permitting district x
responsible-body decile, and recompute H and P.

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

SEED = 0
NBOOT = 4000
t0 = time.time()
RURAL_CODES = {"RIF", "RIN", "RMF", "RMN"}


# --------------------------------------------------------------------------- #
# panel: every allocation of the register that carries credited area units
# --------------------------------------------------------------------------- #
def panel():
    full = L.load_real()
    A = L.register_tables(full)
    A, S, g_of = L.estimate(A)
    al = pd.read_parquet(L.PROC / "allocations.parquet")
    keep = ["ref", "dev_ref", "orig_ruc_cd", "dest_ruc_cd", "orig_ruc", "dest_ruc",
            "body"]
    d = A.merge(al[keep].drop_duplicates(["ref", "dev_ref"]),
                on=["ref", "dev_ref"], how="left")
    d = d[d.area_units > 0].copy()
    d["res"] = d.m.notna()
    # responsible-body decile: bodies ranked by total credited units in the
    # whole register, cut into ten groups
    tot = d.groupby("body").area_units.sum().sort_values()
    rank = pd.Series(np.arange(len(tot)), index=tot.index)
    dec = pd.qcut(rank, 10, labels=False, duplicates="drop")
    d["body_dec"] = d.body.map(dec).fillna(-1).astype(int)
    return d


# --------------------------------------------------------------------------- #
# limb 1: between / within decomposition of the resolution indicator
# --------------------------------------------------------------------------- #
def decompose(d, cls_col, w="area_units"):
    dd = d[d[cls_col].notna()]
    u = dd[w].to_numpy(float)
    r = dd.res.to_numpy(float)
    c = dd[cls_col].to_numpy()
    U = u.sum()
    Rbar = float((u * r).sum() / U)
    between = 0.0
    within = 0.0
    for k in np.unique(c):
        msk = c == k
        Uk = u[msk].sum()
        Rk = float((u[msk] * r[msk]).sum() / Uk)
        between += (Uk / U) * (Rk - Rbar) ** 2
        within += (Uk / U) * Rk * (1.0 - Rk)
    total = between + within
    return between, within, total, Rbar


def decomp_stats(d, cls_col, label, seed=SEED, nboot=NBOOT):
    b, w, t, Rbar = decompose(d, cls_col)
    share = b / t if t > 0 else np.nan
    rng = np.random.default_rng(seed)
    sites = d.ref.to_numpy()
    uniq, inv = np.unique(sites, return_inverse=True)
    groups = [np.where(inv == k)[0] for k in range(len(uniq))]
    draws = np.empty(nboot)
    for j in range(nboot):
        rows = np.concatenate([groups[p] for p in rng.integers(0, len(uniq), len(uniq))])
        bb, ww, tt, _ = decompose(d.iloc[rows], cls_col)
        draws[j] = bb / tt if tt > 0 else np.nan
    lo, hi = np.nanpercentile(draws, [2.5, 97.5])
    se = float(np.nanstd(draws, ddof=1))
    cls_rates = {}
    dd = d[d[cls_col].notna()]
    for k, sub in dd.groupby(cls_col):
        cls_rates[str(k)] = round(
            float((sub.area_units * sub.res).sum() / sub.area_units.sum()), 4)
    o = {"class_column": cls_col, "resolution_rate": round(Rbar, 4),
         "between": round(b, 6), "within": round(w, 6), "total": round(t, 6),
         "between_share_pct": round(100 * share, 2),
         "ci_pct": [round(100 * lo, 2), round(100 * hi, 2)],
         "se_pct": round(100 * se, 2), "mde_pct": round(100 * 2.802 * se, 2),
         "class_resolution_rates": cls_rates}
    print(f"    {label:38s} between {100*share:6.2f} per cent of the gap "
          f"[{100*lo:5.2f}, {100*hi:5.2f}]  mde {100*2.802*se:.2f}")
    return o


# --------------------------------------------------------------------------- #
# limb 2: post-stratification of the resolved sample
# --------------------------------------------------------------------------- #
def poststratify(d, cells, mcol="m"):
    """Reweight the resolved sample to the whole register's credited-unit
    composition over `cells`.  Cells with no resolved units cannot be
    represented; their register share is reported and the target renormalised."""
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
    P_un = float((res.area_units / m).sum() / res.area_units.sum())
    P_rw = float((w / m).sum() / w.sum())
    return {"cells": cells, "n_cells_register": int(full_u.size),
            "n_cells_resolved": int(res_u.size),
            "register_units_covered": round(covered, 4),
            "H_unweighted": round(H_un, 4), "H_reweighted": round(H_rw, 4),
            "H_move": round(H_rw - H_un, 4),
            "P_unweighted": round(P_un, 4), "P_reweighted": round(P_rw, 4),
            "n_resolved": int(len(res))}


CELLS = ["dest_ruc_cd", "orig_ruc_cd", "body_dec"]
CELLS_COARSE = ["dest_ruc", "orig_ruc", "body_dec"]


def run_a6(d, label, nboot=NBOOT):
    print(f"  [{label}]")
    o = {"decomp_gain_site": decomp_stats(d, "dest_ruc_cd",
                                          "gain-site district, 8 class", nboot=nboot),
         "decomp_permitting": decomp_stats(d, "orig_ruc_cd",
                                           "permitting district, 8 class", nboot=nboot)}
    ps = poststratify(d, CELLS)
    psc = poststratify(d, CELLS_COARSE)
    o["poststrat_full"] = ps
    o["poststrat_coarse"] = psc
    print(f"    post-stratified {CELLS}: H {ps['H_unweighted']:.4f} -> "
          f"{ps['H_reweighted']:.4f} (move {ps['H_move']:+.4f}), "
          f"{ps['n_cells_resolved']}/{ps['n_cells_register']} cells, "
          f"{100*ps['register_units_covered']:.1f} per cent of register units")
    print(f"    post-stratified {CELLS_COARSE}: H {psc['H_unweighted']:.4f} -> "
          f"{psc['H_reweighted']:.4f} (move {psc['H_move']:+.4f}), "
          f"{psc['n_cells_resolved']}/{psc['n_cells_register']} cells, "
          f"{100*psc['register_units_covered']:.1f} per cent of register units")
    o["between_max_pct"] = max(o["decomp_gain_site"]["between_share_pct"],
                               o["decomp_permitting"]["between_share_pct"])
    o["H_move_max"] = max(abs(ps["H_move"]), abs(psc["H_move"]))
    return o


# --------------------------------------------------------------------------- #
# controls
# --------------------------------------------------------------------------- #
d0 = panel()
print(f"panel: {len(d0)} allocations, {d0.area_units.sum():.2f} credited units, "
      f"resolution rate {float((d0.area_units*d0.res).sum()/d0.area_units.sum()):.4f}")
print(f"       body deciles {sorted(d0.body_dec.unique())}, "
      f"largest body holds "
      f"{100*d0[d0.res].groupby('body').area_units.sum().max()/d0.loc[d0.res,'area_units'].sum():.1f}"
      f" per cent of resolved credited units")

# true multiplier for the controls: 0.95 on the rural half of the gain-site
# flag, 0.80 on the urban half, so true H differs by 0.150 between the halves
m_ctl = np.where(d0.dest_ruc_cd.isin(RURAL_CODES), 0.95, 0.80)

# the deterministic function of the eight-class code: resolve every class whose
# real credited-unit-weighted resolution rate is at or above the median class
# rate.  Fixed by that rule, not chosen after seeing the answer.
rates = (d0.groupby("dest_ruc_cd")
         .apply(lambda s: float((s.area_units * s.res).sum() / s.area_units.sum()),
                include_groups=False))
med = float(rates.median())
HIGH = set(rates[rates >= med].index)
print(f"\n  class resolution rates {rates.round(4).to_dict()}")
print(f"  median {med:.4f}; classes resolving in the deterministic control: "
      f"{sorted(HIGH)}")

print("\nA6 POSITIVE CONTROLS")

# --- OVERTURNED (a): resolution a strict deterministic function of the class -- #
dFa = d0.copy()
dFa["res"] = dFa.dest_ruc_cd.isin(HIGH)
dFa["m"] = np.where(dFa.res, m_ctl, np.nan)
cFa = run_a6(dFa, "control OVERTURNED a: resolution deterministic in the 8-class code",
             nboot=500)

# --- OVERTURNED (b): resolution rate a function of the class, 0.95 / 0.05 ----- #
rng = np.random.default_rng(SEED)
p = np.where(d0.dest_ruc_cd.isin(HIGH), 0.95, 0.05)
dFb = d0.copy()
dFb["res"] = rng.random(len(d0)) < p
dFb["m"] = np.where(dFb.res, m_ctl, np.nan)
cFb = run_a6(dFb, "control OVERTURNED b: resolution rate a function of the class",
             nboot=500)

# --- SURVIVES: seeded Bernoulli at the observed overall resolution rate ------- #
# The indicator being simulated is per allocation, so "the observed overall
# resolution rate" is read as the allocation-level rate.  The credited-unit
# weighted rate is reported alongside as a sensitivity; both are printed and
# neither was chosen after seeing a verdict.
rate_alloc = float(d0.res.mean())
rate_unit = float((d0.area_units * d0.res).sum() / d0.area_units.sum())
print(f"\n  observed resolution rate: {rate_alloc:.4f} per allocation, "
      f"{rate_unit:.4f} per credited unit")
ctlT = {}
for tag, rate in (("allocation rate", rate_alloc), ("credited-unit rate", rate_unit)):
    rngT = np.random.default_rng(SEED)
    dT = d0.copy()
    dT["res"] = rngT.random(len(d0)) < rate
    dT["m"] = np.where(dT.res, m_ctl, np.nan)
    ctlT[tag] = run_a6(
        dT, f"control SURVIVES ({tag}): Bernoulli resolution, independent", nboot=500)
cT = ctlT["allocation rate"]

ok_false = (cFa["between_max_pct"] >= 100.0 and cFb["H_move_max"] >= 0.0243)
ok_true = (cT["between_max_pct"] < 20.0 and cT["H_move_max"] < 0.010)
print(f"\n  control OVERTURNED requires between >= 100 per cent (strict "
      f"determinism: {cFa['between_max_pct']:.2f}) and reweighted H to move by "
      f">= 0.0243 (class-rate draw: {cFb['H_move_max']:.4f}) -> "
      f"{'PASS' if ok_false else 'FAIL'}")
print(f"  control SURVIVES requires between < 20 per cent "
      f"({cT['between_max_pct']:.2f}) and H move < 0.010 "
      f"({cT['H_move_max']:.4f}) -> {'PASS' if ok_true else 'FAIL'}")
admissible = bool(ok_false and ok_true)
print(f"  A6 ADMISSIBLE: {admissible}")

res = {"controls": {"overturned_deterministic": cFa,
                    "overturned_class_rate": cFb,
                    "survives_bernoulli": cT,
                    "survives_bernoulli_unit_rate": ctlT["credited-unit rate"]},
       "deterministic_rule_classes": sorted(HIGH),
       "control_overturned_pass": bool(ok_false),
       "control_survives_pass": bool(ok_true),
       "admissible": admissible}

if admissible:
    print("\nA6 ON THE REAL REGISTER")
    real = run_a6(d0, "real register")
    bmax = real["between_max_pct"]
    Hrw = real["poststrat_full"]["H_reweighted"]
    Hrwc = real["poststrat_coarse"]["H_reweighted"]
    leaves = (not (0.834 <= Hrw <= 0.906)) or (not (0.834 <= Hrwc <= 0.906))
    move = real["H_move_max"]
    if bmax >= 100.0 or leaves:
        v = "OVERTURNED"
    elif bmax >= 50.0 or move >= 0.0243:
        v = "WEAKENED"
    else:
        v = "SURVIVES"
    print(f"\n  between component, larger of the two: {bmax:.2f} per cent "
          f"(overturned at 100, weakened at 50)")
    print(f"  reweighted H {Hrw:.4f} (fine cells) and {Hrwc:.4f} (coarse cells); "
          f"stated range 0.834 to 0.906")
    print(f"  largest move in H {move:.4f} (weakened at 0.0243)")
    print(f"  A6 VERDICT: {v}")
    res["real"] = real
    res["verdict"] = v
else:
    res["verdict"] = "INADMISSIBLE, claim UNTESTED"

res["runtime_s"] = round(time.time() - t0, 1)
json.dump(res, open(L.V2 / "_a6.json", "w"), indent=1, default=str)
print(f"\n{res['runtime_s']}s")
