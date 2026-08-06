"""A5. Does the matched repair repair, off the one cell it was demonstrated on.

The adaptation comparison is run at every REGIMES_OOT x MODELS x ALPHAS cell using
the pipeline's OWN adaptation_gfc source, with only the boundary and the model and
alpha substituted (the regime literal is turned into a parameter by a source edit,
so the executed code is the pipeline's).

Controls (counter unchanged):
  PC1 matched cov_default overwritten with 0.50 in one seeded cell
                                              (claim false, must OVERTURN, F = 1)
  PC2 counter restricted to the published GFC / gbm / alpha 0.1 cell
                                              (claim true, must SURVIVE, F = 0, S = 0)
"""
from __future__ import annotations

import inspect
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import v2_common as C  # noqa: E402

MATCHED = "isotonic_plus_conformal"
STRATEGIES = ["no_adaptation", "platt_recal", "isotonic_recal", "conformal_wrapper",
              MATCHED]


def generalise(mod):
    """Turn the pipeline's adaptation_gfc into adaptation_any(regime=...)."""
    src = inspect.getsource(mod.adaptation_gfc)
    old_def = 'def adaptation_gfc(kind="gbm", n_slice=10_000, alpha=0.1):'
    new_def = 'def adaptation_any(kind="gbm", n_slice=10_000, alpha=0.1, regime="gfc"):'
    assert old_def in src and 'df[df["reg"] == "gfc"]' in src
    src = src.replace(old_def, new_def).replace('df[df["reg"] == "gfc"]',
                                                'df[df["reg"] == regime]')
    exec(compile(src, "<adaptation_any>", "exec"), mod.__dict__)
    return mod.adaptation_any


def score(cell, alpha, n_def_eval, override=None):
    """COV_OK / ECE_OK / BOTH per strategy, registered definitions."""
    base_ece = cell["no_adaptation"]["ece"]
    out = {}
    for s in STRATEGIES:
        cov = cell[s]["cov_default"]
        if override is not None and s == MATCHED:
            cov = override
        hw = C.wilson_hw(cov, n_def_eval)
        cov_ok = cov >= (1.0 - alpha) - 2 * hw
        ece_ok = cell[s]["ece"] <= base_ece
        out[s] = {"cov_default": cov, "ece": cell[s]["ece"], "COV_OK": bool(cov_ok),
                  "ECE_OK": bool(ece_ok), "BOTH": bool(cov_ok and ece_ok)}
    return out


def counter(scored_lattice):
    F, S = [], []
    for key, sc in scored_lattice.items():
        if not sc[MATCHED]["BOTH"]:
            F.append(key)
        others = [s for s in STRATEGIES if s != MATCHED and sc[s]["BOTH"]]
        if others:
            S.append({"cell": key, "strategies": others})
    if F:
        v = "OVERTURNED"
    elif S:
        v = "WEAKENED"
    else:
        v = "SURVIVES"
    return v, F, S


def main() -> int:
    mod = C.load_pipeline()
    adapt = generalise(mod)
    lattice, meta = {}, {}
    for r in mod.obs_regimes:
        for kind in mod.zoo:
            for a in mod.ALPHAS:
                cell = adapt(kind=kind, alpha=a, regime=r)
                key = f"{r}|{kind}|{a}"
                n_eval = cell["n_eval"]
                # defaulter count of the held-out evaluation fold of this cell
                nd = int(round(n_eval * mod.suite[kind][r]["default_rate"]))
                lattice[key] = score(cell, a, nd)
                meta[key] = {"n_eval": n_eval, "n_def_eval": nd}
        print(f"  adaptation lattice done for {r}", flush=True)

    v_real, F, S = counter(lattice)

    pub = "gfc|gbm|0.1"
    v_pc2, F2, S2 = counter({pub: lattice[pub]})
    print(f"PC2 (claim true, published cell only): {v_pc2} F={len(F2)} S={len(S2)} "
          f"{S2}", flush=True)

    rnd = random.Random(0)
    chosen = rnd.choice(sorted(lattice))
    cell_pc1 = dict(lattice)
    cell_pc1[chosen] = dict(lattice[chosen])
    cell_pc1[chosen][MATCHED] = dict(cell_pc1[chosen][MATCHED])
    hw = C.wilson_hw(0.50, meta[chosen]["n_def_eval"])
    a_ch = float(chosen.split("|")[2])
    cell_pc1[chosen][MATCHED]["COV_OK"] = bool(0.50 >= (1 - a_ch) - 2 * hw)
    cell_pc1[chosen][MATCHED]["cov_default"] = 0.50
    cell_pc1[chosen][MATCHED]["BOTH"] = bool(cell_pc1[chosen][MATCHED]["COV_OK"]
                                             and cell_pc1[chosen][MATCHED]["ECE_OK"])
    v_pc1, F1, S1 = counter(cell_pc1)
    print(f"PC1 (claim false, cell {chosen} matched cov -> 0.50): {v_pc1} "
          f"F={len(F1)} named={F1[:3]}", flush=True)

    admissible = (v_pc1 == "OVERTURNED" and len(F1) == 1 and F1[0] == chosen
                  and v_pc2 == "SURVIVES")
    out = {"n_cells": len(lattice), "PC1": {"cell": chosen, "verdict": v_pc1,
                                            "F": F1},
           "PC2": {"cell": pub, "verdict": v_pc2, "F": F2, "S": S2},
           "admissible": bool(admissible),
           "verdict": v_real if admissible else "INADMISSIBLE",
           "F_cells": F, "S_cells": S[:12], "n_F": len(F), "n_S": len(S),
           "lattice": lattice, "meta": meta}
    print(f"REAL: {v_real}  F={len(F)}/{len(lattice)}  S={len(S)}", flush=True)
    for k in F[:10]:
        print(f"    F cell {k} matched cov={lattice[k][MATCHED]['cov_default']:.3f} "
              f"COV_OK={lattice[k][MATCHED]['COV_OK']} "
              f"ECE_OK={lattice[k][MATCHED]['ECE_OK']}", flush=True)
    print(f"A5 admissible={admissible} verdict={out['verdict']}", flush=True)
    (C.SCRATCH / "a5_result.json").write_text(json.dumps(out, indent=2, default=float))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
