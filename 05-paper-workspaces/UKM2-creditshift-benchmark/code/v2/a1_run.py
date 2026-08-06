"""A1. The regime boundary is confounded with plain out-of-time displacement.

A placebo benchmark identical to the real one except that it crosses NO regime
boundary: train/calibrate/control on pre_gfc 1999-2001, out-of-time fold from
pre_gfc 2002-2004. Built with the pipeline's own fitting entry point and its own
conformal machinery.

Controls (attack script unchanged apart from the one substituted late fold):
  PC1 late fold drawn from gfc          (claim false, must OVERTURN)
  PC2 late fold drawn from the SAME 1999-2001 block at a fresh seed
                                        (claim true, must SURVIVE)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import v2_common as C  # noqa: E402

SEED = 0
N_TRAIN, N_CALIB, N_CONTROL, N_OOT = 300_000, 60_000, 50_000, 60_000
# SPLITS.md s4 draw rule: random_state = 0 + canonical_index(regime) + 1. The
# placebo late fold takes the first canonical index, so random_state = 1.
PLACEBO_OOT_SEED = 0 + 0 + 1
FRESH_SEED = 4242  # PC2 only: "a fresh seed" for an exchangeable re-draw


def cov_default(mod, model, panel, qk):
    """Default-class coverage of a panel under per-class thresholds qk."""
    Pt = mod.proba_matrix(model, panel[mod.FEATURES])
    y = panel["y"].values
    S = mod.cc_sets(Pt, qk)
    cc = mod.mx.group_coverage(S, y, y)
    n_d = int((y == 1).sum())
    return float(cc.get(1, {}).get("coverage")), n_d


def verdict_from(cells):
    over = [c for c in cells if c["T_placebo"] - c["D_min"] > c["tol"]]
    weak = [c for c in cells if c["T_placebo"] > 0.5 * c["D_min"] + c["tol"]]
    if over:
        return "OVERTURNED", over, weak
    if weak:
        return "WEAKENED", over, weak
    return "SURVIVES", over, weak


def main() -> int:
    mod = C.load_pipeline()
    df = mod.df
    ALPHAS = list(mod.ALPHAS)
    MODELS = list(mod.zoo)
    REGIMES = list(mod.obs_regimes)

    pre = df[df["reg"] == "pre_gfc"]
    yr = (pre["date"] // 100).astype(int)
    early = pre[(yr >= 1999) & (yr <= 2001)]
    late = pre[(yr >= 2002) & (yr <= 2004)]
    print(f"placebo blocks: early(1999-2001)={len(early):,} late(2002-2004)={len(late):,}",
          flush=True)
    print(f"36m default rate early={early['y'].mean():.5f} late={late['y'].mean():.5f}",
          flush=True)

    sh = early.sample(frac=1.0, random_state=SEED)
    p_train = sh.iloc[:N_TRAIN]
    p_calib = sh.iloc[N_TRAIN:N_TRAIN + N_CALIB]
    p_control = sh.iloc[N_TRAIN + N_CALIB:N_TRAIN + N_CALIB + N_CONTROL]
    rest = sh.iloc[N_TRAIN + N_CALIB + N_CONTROL:]

    folds = {
        "REAL": late.sample(min(N_OOT, len(late)), random_state=PLACEBO_OOT_SEED),
        "PC1": df[df["reg"] == "gfc"].sample(N_OOT, random_state=PLACEBO_OOT_SEED),
        "PC2": rest.sample(min(N_OOT, len(rest)), random_state=FRESH_SEED),
    }
    print("late-fold sizes: " + " ".join(f"{k}={len(v):,}" for k, v in folds.items()),
          flush=True)

    Xtr, ytr = p_train[mod.FEATURES], p_train["y"].values
    out = {"placebo_block_sizes": {"early": int(len(early)), "late": int(len(late))},
           "placebo_default_rates": {"early": float(early["y"].mean()),
                                     "late": float(late["y"].mean())},
           "cells": {}}

    cells = {"REAL": [], "PC1": [], "PC2": []}
    for kind in MODELS:
        m = mod.make_model(kind)
        m.fit(Xtr, ytr)
        Pc = mod.proba_matrix(m, p_calib[mod.FEATURES])
        yc = p_calib["y"].values
        qk = {a: mod.class_cond_thresholds(Pc, yc, a) for a in ALPHAS}
        for a in ALPHAS:
            cov_ctrl, nd_ctrl = cov_default(mod, m, p_control, qk[a])
            # D_min: smallest genuine cross-boundary decay, computed in-run.
            real_ctrl = mod.suite[kind]["pre_gfc_control"]["by_alpha"][str(a)]["cov_default"]
            per_reg = {r: real_ctrl - mod.suite[kind][r]["by_alpha"][str(a)]["cov_default"]
                       for r in REGIMES}
            D_min = min(per_reg.values())
            argmin = min(per_reg, key=per_reg.get)
            for tag, fold in folds.items():
                cov_oot, nd_oot = cov_default(mod, m, fold, qk[a])
                tol = 2 * C.wilson_hw(cov_ctrl, nd_ctrl) + 2 * C.wilson_hw(cov_oot, nd_oot)
                cells[tag].append({
                    "model": kind, "alpha": a,
                    "cov_placebo_control": cov_ctrl, "n_def_control": nd_ctrl,
                    "cov_placebo_oot": cov_oot, "n_def_oot": nd_oot,
                    "T_placebo": cov_ctrl - cov_oot,
                    "D_min": D_min, "D_min_regime": argmin, "tol": tol,
                })
        print(f"  [{kind}] placebo done", flush=True)

    for tag in ("PC1", "PC2", "REAL"):
        v, over, weak = verdict_from(cells[tag])
        worst = max(cells[tag], key=lambda c: c["T_placebo"] - c["D_min"])
        out["cells"][tag] = {
            "verdict": v, "n_over": len(over), "n_weak": len(weak),
            "worst_cut": {k: worst[k] for k in ("model", "alpha", "T_placebo", "D_min",
                                                "D_min_regime", "tol", "n_def_oot")},
            "max_T_minus_Dmin": worst["T_placebo"] - worst["D_min"],
            "all": cells[tag],
        }
        print(f"{tag}: {v}  worst cut model={worst['model']} alpha={worst['alpha']} "
              f"T={worst['T_placebo']:.4f} D_min={worst['D_min']:.4f}"
              f" ({worst['D_min_regime']}) tol={worst['tol']:.4f} "
              f"T-D_min={worst['T_placebo']-worst['D_min']:.4f}", flush=True)

    admissible = (out["cells"]["PC1"]["verdict"] == "OVERTURNED"
                  and out["cells"]["PC2"]["verdict"] == "SURVIVES")
    out["admissible"] = bool(admissible)
    out["verdict"] = out["cells"]["REAL"]["verdict"] if admissible else "INADMISSIBLE"
    print("A1 admissible:", admissible, "| verdict:", out["verdict"], flush=True)
    (C.SCRATCH / "a1_result.json").write_text(json.dumps(out, indent=2, default=float))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
