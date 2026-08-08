"""Merge the seven attack results into results/v2_results.json and compute the
two supporting lattice statistics the manuscript claims turn on."""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import v2_common as C  # noqa: E402


def main() -> int:
    mod = C.load_pipeline()

    # Appendix A, earlier draft: "the two marginals behave identically"
    # (that wording is since withdrawn; the repaired appendix quantifies the gap).
    worst, gaps = None, []
    for kind in mod.zoo:
        for panel in ["pre_gfc_control"] + list(mod.obs_regimes):
            for a in mod.ALPHAS:
                b = mod.suite[kind][panel]["by_alpha"][str(a)]
                g = abs(b["cc_marginal"] - b["split_marginal"])
                gaps.append(g)
                if worst is None or g > worst["gap"]:
                    worst = {"model": kind, "panel": panel, "alpha": a, "gap": g,
                             "cc_marginal": b["cc_marginal"],
                             "split_marginal": b["split_marginal"]}

    # Abstract, earlier draft (boundary attribution since withdrawn):
    # default-class coverage degrades across EVERY regime boundary.
    mind = None
    for kind in mod.zoo:
        ctrl = mod.suite[kind]["pre_gfc_control"]
        for r in mod.obs_regimes:
            for a in mod.ALPHAS:
                d = (ctrl["by_alpha"][str(a)]["cov_default"]
                     - mod.suite[kind][r]["by_alpha"][str(a)]["cov_default"])
                if mind is None or d < mind["decay"]:
                    mind = {"model": kind, "regime": r, "alpha": a, "decay": d}

    out = {"paper": "UK-M2 CreditShift", "protocol": "adversarial v2",
           "run_date": "2026-08-06", "seed": 0,
           "frame": str(C.FRAME), "eligible_rows": int(len(mod.df)),
           "supporting": {
               "appendix_A_two_marginals_max_abs_gap": worst,
               "appendix_A_n_cells": len(gaps),
               "abstract_min_default_cov_decay_over_lattice": mind},
           "attacks": {}}

    for tag in "a1 a2 a3 a4 a5 a6 a7".split():
        p = C.SCRATCH / f"{tag}_result.json"
        if p.exists():
            out["attacks"][tag.upper()] = json.loads(p.read_text())

    dest = C.WS / "results" / "v2_results.json"
    dest.write_text(json.dumps(out, indent=2, default=float))
    print("max |cc_marginal - split_marginal| =", worst, flush=True)
    print("min default-cov decay over lattice =", mind, flush=True)
    print("wrote", dest, flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
