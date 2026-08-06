"""A4. Does marginal coverage really rise, on the whole lattice, both constructions.

Lattice MODELS x REGIMES_OOT x ALPHAS, discovered at run time from the pipeline.

Controls (counter unchanged, pure relabelling of its input array):
  PC1 feed it default-class coverage      (claim false, must OVERTURN)
  PC2 feed it non-default class coverage  (claim true, must SURVIVE)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import v2_common as C  # noqa: E402


def counter(mod, key):
    """Count BELOW and NOTRISE over the full lattice for one coverage array."""
    below, notrise = [], []
    for kind in mod.zoo:
        ctrl = mod.suite[kind]["pre_gfc_control"]
        for r in mod.obs_regimes:
            cell = mod.suite[kind][r]
            for a in mod.ALPHAS:
                v = cell["by_alpha"][str(a)][key]
                vc = ctrl["by_alpha"][str(a)][key]
                n = cell["n"]
                hw = C.wilson_hw(v, n)
                cut = {"model": kind, "regime": r, "alpha": a, "value": v,
                       "control": vc, "n": n, "hw": hw}
                if v < (1.0 - a) - 2 * hw:
                    below.append(cut)
                if v < vc - 2 * C.wilson_hw(v, n):
                    notrise.append(cut)
    return below, notrise


def verdict(res):
    if any(r["N_below"] >= 1 for r in res.values()):
        return "OVERTURNED"
    if any(r["N_notrise"] >= 1 for r in res.values()):
        return "WEAKENED"
    return "SURVIVES"


def run(mod, keys):
    res = {}
    for label, key in keys.items():
        below, notrise = counter(mod, key)
        res[label] = {"N_below": len(below), "N_notrise": len(notrise),
                      "below_cuts": below[:8], "notrise_cuts": notrise[:8]}
    return res, verdict(res)


def main() -> int:
    mod = C.load_pipeline()
    n_cells = len(mod.zoo) * len(mod.obs_regimes) * len(mod.ALPHAS)
    print(f"lattice cells per construction: {n_cells}", flush=True)

    pc1, v1 = run(mod, {"default_class": "cov_default"})
    print(f"PC1 (claim false): {v1}  N_below={pc1['default_class']['N_below']}", flush=True)
    pc2, v2 = run(mod, {"nondefault_class": "cov_nondefault"})
    print(f"PC2 (claim true): {v2}  N_below={pc2['nondefault_class']['N_below']} "
          f"N_notrise={pc2['nondefault_class']['N_notrise']}", flush=True)

    admissible = (v1 == "OVERTURNED" and v2 == "SURVIVES")
    real, vr = run(mod, {"cc_marginal": "cc_marginal", "split_marginal": "split_marginal"})
    out = {"n_cells_per_construction": n_cells, "PC1": pc1, "PC1_verdict": v1,
           "PC2": pc2, "PC2_verdict": v2, "admissible": bool(admissible),
           "real": real, "verdict": vr if admissible else "INADMISSIBLE"}
    for k, v in real.items():
        print(f"REAL {k}: N_below={v['N_below']} N_notrise={v['N_notrise']}", flush=True)
        for c in v["below_cuts"]:
            print(f"    BELOW {c['model']} {c['regime']} a={c['alpha']} "
                  f"cov={c['value']:.4f} nominal={1-c['alpha']:.2f} hw={c['hw']:.4f}",
                  flush=True)
        for c in v["notrise_cuts"]:
            print(f"    NOTRISE {c['model']} {c['regime']} a={c['alpha']} "
                  f"cov={c['value']:.4f} control={c['control']:.4f}", flush=True)
    print(f"A4 admissible={admissible} verdict={out['verdict']}", flush=True)
    (C.SCRATCH / "a4_result.json").write_text(json.dumps(out, indent=2, default=float))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
