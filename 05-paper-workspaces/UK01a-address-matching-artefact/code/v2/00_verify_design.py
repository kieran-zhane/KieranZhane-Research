#!/usr/bin/env python3
"""Prerequisite check: the rebuilt design reproduces the paper's own estimator.

`_v2design.verify_matches_paper` claims in its docstring that the reconstruction
reproduces `code/03_analysis.py::fit_logit` before any attack uses it, but no
attack script called it. It is called here once, on the paper's primary sample,
and the comparison is written out. Attacks that need a covariance or a Wald test
on added terms (A1, A2, A5, A6, A8, A9) run on this reconstruction, so a
mismatch would put every one of them in doubt.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _v2common import RESULTS, dump, load_sample, primary  # noqa: E402
from _v2design import verify_matches_paper  # noqa: E402


def main() -> None:
    prim = primary(load_sample())
    r = verify_matches_paper(prim)
    worst = max((abs(v["paper_or"] - v["rebuilt_or"]) for v in r["terms"].values()),
                default=0.0)
    r["max_abs_or_difference"] = float(f"{worst:.3e}")
    r["published_M1_band_F"] = {"or": 2.034, "ci": [1.380, 2.999], "p": 3.4e-4}
    r["rebuilt_M1_band_F"] = r["terms"].get("band_F")
    r["published_M1_band_A"] = {"or": 0.466, "ci": [0.271, 0.799], "p": 0.0055}
    r["rebuilt_M1_band_A"] = r["terms"].get("band_A")
    print("identical:", r["identical"], "n:", r["n_paper"], r["n_rebuilt"],
          "events:", r["events_paper"], r["events_rebuilt"],
          "max |dOR|:", r["max_abs_or_difference"])
    for k in ("band_A", "band_F"):
        print(" ", k, r["terms"].get(k))
    dump(r, RESULTS / "v2_design_check.json")


if __name__ == "__main__":
    main()
