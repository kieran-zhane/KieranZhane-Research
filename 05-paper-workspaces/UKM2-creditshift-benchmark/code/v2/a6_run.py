"""A6. The boosted tree cluster over the complete subset lattice, not three cuts.

All 2**k - 1 non-empty subsets of the discovered out-of-time regimes, crossed with
the discovered alphas.

Controls (enumerator unchanged):
  PC1 swap a boosted model's decay vector with the logistic scorecard's
                                                (claim false, must OVERTURN)
  PC2 synthetic boosted 0.30 / non-boosted 0.60, real defaulter counts
                                                (claim true, must SURVIVE)
"""
from __future__ import annotations

import itertools
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import v2_common as C  # noqa: E402

# The pipeline carries no model-family attribute, so the mapping is explicit and
# printed with the results, as the register requires.
BOOSTED = {"gbm", "xgboost", "lightgbm"}


def build_inputs(mod):
    """decay[model][alpha][regime], plus the defaulter counts of every cell."""
    decay, nd = {}, {}
    for kind in mod.zoo:
        ctrl = mod.suite[kind]["pre_gfc_control"]
        nd[(kind, "control")] = C.n_def(ctrl)
        decay[kind] = {}
        for a in mod.ALPHAS:
            decay[kind][a] = {}
            for r in mod.obs_regimes:
                cell = mod.suite[kind][r]
                decay[kind][a][r] = (ctrl["by_alpha"][str(a)]["cov_default"]
                                     - cell["by_alpha"][str(a)]["cov_default"])
                nd[(kind, r)] = C.n_def(cell)
    return decay, nd


def enumerate_cuts(mod, decay, nd):
    regimes = list(mod.obs_regimes)
    cuts = []
    for m in range(1, len(regimes) + 1):
        for sub in itertools.combinations(regimes, m):
            for a in mod.ALPHAS:
                means = {k: sum(decay[k][a][r] for r in sub) / len(sub) for k in mod.zoo}
                boosted = [k for k in mod.zoo if k in BOOSTED]
                other = [k for k in mod.zoo if k not in BOOSTED]
                worst_b = max(boosted, key=lambda k: means[k])
                best_o = min(other, key=lambda k: means[k])
                SEP = means[best_o] - means[worst_b]
                # propagated 95 per cent half-width of SEP from the defaulter
                # counts of the cells entering the two means
                var = 0.0
                for k in (worst_b, best_o):
                    var += (C.wilson_hw(0.5, nd[(k, "control")]) / 1.96) ** 2
                    for r in sub:
                        var += (C.wilson_hw(0.5, nd[(k, r)]) / 1.96) ** 2 / (len(sub) ** 2)
                tol_cut = 2 * 1.96 * math.sqrt(var)
                cuts.append({"subset": list(sub), "alpha": a, "SEP": SEP,
                             "tol_cut": tol_cut, "margin": SEP - tol_cut,
                             "worst_boosted": worst_b, "best_non_boosted": best_o})
    return cuts


def verdict(cuts):
    mn = min(c["SEP"] for c in cuts)
    mn_m = min(c["margin"] for c in cuts)
    if mn <= 0:
        return "OVERTURNED", mn, mn_m
    if mn_m <= 0:
        return "WEAKENED", mn, mn_m
    return "SURVIVES", mn, mn_m


def main() -> int:
    mod = C.load_pipeline()
    decay, nd = build_inputs(mod)
    n_cuts = (2 ** len(mod.obs_regimes) - 1) * len(mod.ALPHAS)
    print(f"family mapping: boosted={sorted(BOOSTED)} "
          f"non_boosted={sorted(set(mod.zoo) - BOOSTED)}", flush=True)
    print(f"lattice cuts = (2**{len(mod.obs_regimes)} - 1) * {len(mod.ALPHAS)} "
          f"= {n_cuts}", flush=True)

    # PC1: relabelling that swaps one boosted decay vector with the logistic one.
    d1 = {k: {a: dict(v) for a, v in decay[k].items()} for k in decay}
    d1["gbm"], d1["logistic"] = decay["logistic"], decay["gbm"]
    v1, mn1, _ = verdict(enumerate_cuts(mod, d1, nd))
    print(f"PC1 (claim false): {v1}  min SEP={mn1:.4f}", flush=True)

    # PC2: synthetic separation of 0.30 with the real defaulter counts.
    d2 = {k: {a: {r: (0.30 if k in BOOSTED else 0.60) for r in mod.obs_regimes}
              for a in mod.ALPHAS} for k in mod.zoo}
    v2, mn2, mnm2 = verdict(enumerate_cuts(mod, d2, nd))
    print(f"PC2 (claim true): {v2}  min SEP={mn2:.4f} min margin={mnm2:.4f}", flush=True)

    admissible = (v1 == "OVERTURNED" and v2 == "SURVIVES")
    cuts = enumerate_cuts(mod, decay, nd)
    vr, mn, mnm = verdict(cuts)
    worst = min(cuts, key=lambda c: c["margin"])
    worst_sep = min(cuts, key=lambda c: c["SEP"])
    out = {"n_cuts": len(cuts), "family_mapping": {"boosted": sorted(BOOSTED),
           "non_boosted": sorted(set(mod.zoo) - BOOSTED)},
           "PC1_verdict": v1, "PC2_verdict": v2, "admissible": bool(admissible),
           "verdict": vr if admissible else "INADMISSIBLE",
           "min_SEP": mn, "min_margin": mnm,
           "worst_margin_cut": worst, "worst_sep_cut": worst_sep,
           "cuts": cuts}
    print(f"REAL: {vr}  min SEP={mn:.4f} at {worst_sep['subset']} a={worst_sep['alpha']} "
          f"(worst boosted {worst_sep['worst_boosted']} vs best non-boosted "
          f"{worst_sep['best_non_boosted']})", flush=True)
    print(f"  min margin={mnm:.4f} at {worst['subset']} a={worst['alpha']} "
          f"SEP={worst['SEP']:.4f} tol={worst['tol_cut']:.4f}", flush=True)
    print(f"A6 admissible={admissible} verdict={out['verdict']}", flush=True)
    (C.SCRATCH / "a6_result.json").write_text(json.dumps(out, indent=2, default=float))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
