#!/usr/bin/env python3
"""
06_reliability.py - UK35 G2 supporting artefact: the standard test-retest
reliability statistics and the per-register band-transition matrices, on
the same pair populations 04_headline.py fixed.

For a test-retest reliability paper the disagreement rate is the headline
but the field expects agreement-beyond-chance: Cohen's kappa and the
linearly and quadratically weighted kappa (bands are ordered, so a C<->D
disagreement is milder than a C<->F disagreement and weighted kappa
credits that). Computed on:
  - the raw short-interval (1-730 day) population, and
  - the headline characteristics-identical within-method population,
per register, with the full 7x7 band0->band1 transition matrix (counts).
The transition matrices are the released artefact the design promised.

Outputs: results/reliability.json. Deterministic: SEED=0, no sampling.
"""

from __future__ import annotations

import json
import time
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 0
np.random.seed(SEED)

WS = Path(__file__).resolve().parent.parent
PROC = WS / "data" / "processed"
RES = WS / "results"
LETTERS = list("ABCDEFG")
K = 7


def kappas(b0: np.ndarray, b1: np.ndarray) -> dict:
    """Cohen's kappa and linear/quadratic weighted kappa on a 7-class
    ordered rating pair. Weighted kappa uses disagreement weights
    w_ij (0 on the diagonal); kappa_w = 1 - sum(w_ij p_ij)/sum(w_ij e_ij)."""
    n = len(b0)
    if n == 0:
        return {"n": 0}
    O = np.zeros((K, K), dtype=np.float64)
    for i, j in zip(b0.astype(int), b1.astype(int)):
        O[i, j] += 1
    P = O / n
    r = P.sum(axis=1)
    c = P.sum(axis=0)
    E = np.outer(r, c)
    idx = np.arange(K)
    d = np.abs(idx[:, None] - idx[None, :])
    w_unw = (d != 0).astype(float)
    w_lin = d / (K - 1)
    w_quad = (d ** 2) / ((K - 1) ** 2)
    out = {"n": int(n)}
    for name, w in (("cohen", w_unw), ("linear_weighted", w_lin),
                    ("quadratic_weighted", w_quad)):
        num = float((w * P).sum())
        den = float((w * E).sum())
        out[f"kappa_{name}"] = round(1 - num / den, 5) if den > 0 else None
    out["observed_agreement"] = round(float(np.trace(P)), 5)
    out["expected_agreement"] = round(float(np.trace(E)), 5)
    return out


def transition(b0: np.ndarray, b1: np.ndarray) -> dict:
    O = np.zeros((K, K), dtype=np.int64)
    for i, j in zip(b0.astype(int), b1.astype(int)):
        O[i, j] += 1
    return {
        "matrix_counts": {LETTERS[i]: {LETTERS[j]: int(O[i, j])
                          for j in range(K)} for i in range(K)},
        "row_totals": {LETTERS[i]: int(O[i].sum()) for i in range(K)},
        "n": int(O.sum()),
        "diagonal_share": round(float(np.trace(O) / O.sum()), 5)
        if O.sum() else None,
    }


def block(b0: np.ndarray, b1: np.ndarray) -> dict:
    out = kappas(b0, b1)
    out["transition"] = transition(b0, b1)
    return out


def main() -> None:
    t0 = time.time()
    out: dict = {"seed": SEED, "date": time.strftime("%Y-%m-%d"),
                 "note": ("Cohen and weighted kappa plus the band0->band1 "
                          "transition matrices on the raw short-interval "
                          "and the headline characteristics-identical "
                          "populations, per register.")}

    # England and Wales
    ew = pd.read_parquet(PROC / "ew_pairs.parquet")
    g = ew["gap"].to_numpy()
    wm = (ew["same_era"] & ew["same_rt"]).to_numpy()
    fs = ew["fabric_strict"].to_numpy()
    b0 = ew["band0"].to_numpy()
    b1 = ew["band1"].to_numpy()
    le2 = (g >= 1) & (g <= 730)
    head = le2 & wm & fs
    out["england_wales"] = {
        "raw_le2y": block(b0[le2], b1[le2]),
        "headline_char_identical_within_method": block(b0[head], b1[head]),
    }

    # France
    fr = pd.read_parquet(PROC / "fr_pairs.parquet")
    g = fr["gap"].to_numpy()
    same_era = (fr["era0"] == fr["era1"]).to_numpy()
    surf0 = fr["surf0"].to_numpy()
    surf1 = fr["surf1"].to_numpy()
    s_ok = ~np.isnan(surf0) & ~np.isnan(surf1)
    surf_strict = s_ok & (surf0 == surf1)
    chr_ok = np.ones(len(fr), dtype=bool)
    for c in ("per", "hen"):
        c0 = fr[f"{c}0"].to_numpy()
        c1 = fr[f"{c}1"].to_numpy()
        chr_ok &= (c0 == c1) & (c0 != 0)
    hg0 = fr["hgen0"].to_numpy()
    hg1 = fr["hgen1"].to_numpy()
    chr_ok &= (hg0 == hg1) | (hg0 == 0) | (hg1 == 0)
    full_strict = surf_strict & chr_ok
    ok_key = ~fr["key_conflict"].to_numpy()
    b0 = fr["band0"].to_numpy()
    b1 = fr["band1"].to_numpy()
    kind = fr["kind"].to_numpy()
    le2 = (g >= 1) & (g <= 730)
    head = le2 & same_era & ok_key & full_strict
    out["france"] = {
        "raw_le2y": block(b0[le2], b1[le2]),
        "headline_char_identical_within_era": block(b0[head], b1[head]),
        "headline_maison_only": block(
            b0[head & (kind == "maison")], b1[head & (kind == "maison")]),
    }

    out["runtime_seconds"] = round(time.time() - t0, 1)
    (RES / "reliability.json").write_text(json.dumps(out, indent=2))
    ew_h = out["england_wales"]["headline_char_identical_within_method"]
    fr_h = out["france"]["headline_char_identical_within_era"]
    print("E&W headline kappa (cohen/lin/quad):",
          ew_h["kappa_cohen"], ew_h["kappa_linear_weighted"],
          ew_h["kappa_quadratic_weighted"])
    print("FR  headline kappa (cohen/lin/quad):",
          fr_h["kappa_cohen"], fr_h["kappa_linear_weighted"],
          fr_h["kappa_quadratic_weighted"])
    print(f"done in {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
