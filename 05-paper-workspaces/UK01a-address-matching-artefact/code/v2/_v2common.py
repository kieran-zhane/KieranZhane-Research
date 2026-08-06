#!/usr/bin/env python3
"""Shared loader for the UK-1a adversarial protocol v2 attack run.

Reuses the paper's own pipeline objects wherever the register calls for the
paper as it stands: `code/03_analysis.py::fit_logit` is imported and executed
unchanged, and the analysis sample is the pipeline's own
`data/processed/analysis_sample.parquet`.

SEED = 0 everywhere. No network. No pip installs.
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 0
ROOT = Path(__file__).resolve().parents[2]
CODE = ROOT / "code"
PROC = ROOT / "data" / "processed"
RESULTS = ROOT / "results"
SCRATCH = Path("/private/tmp/claude-501/-Users-kieranzhane-Desktop-Desktop---"
               "Kieran-s-MacBook-Air-Portfolio-Summer-2026-Research/"
               "a17ac252-ae41-477b-a41c-7db93c05ed9c/scratchpad/uk1a")

sys.path.insert(0, str(CODE))


def _load_paper_module(name: str):
    spec = importlib.util.spec_from_file_location(f"paper_{name}", CODE / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)          # main() is __main__-guarded
    return mod


A03 = _load_paper_module("03_analysis")
fit_logit = A03.fit_logit                 # the paper's own estimator, unchanged
INSOLVENT_STATUS = A03.INSOLVENT_STATUS


def load_sample() -> pd.DataFrame:
    """The pipeline's own T1 analysis sample (485,112 firms)."""
    return pd.read_parquet(PROC / "analysis_sample.parquet")


def primary(df: pd.DataFrame) -> pd.DataFrame:
    """The paper's primary sample: T1 and c(a) <= 5."""
    return df[df["n_companies_at_address"] <= 5].copy()


def band_terms(res: dict, cluster: str = "premises_key") -> dict:
    """{band letter: (or, p, lo, hi)} from a fit_logit result's clustered block."""
    blk = res.get("clustered", {}).get(cluster, {})
    t = blk.get("terms", res.get("terms", {}))
    out = {}
    for k, v in t.items():
        if k.startswith("band_"):
            out[k[5:]] = (v["odds_ratio"], v["p"], v["or_ci_low"], v["or_ci_high"])
    return out


def dump(obj, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as fh:
        json.dump(obj, fh, indent=1, default=str)
    print(f"wrote {path}")


def rng(offset: int = 0) -> np.random.Generator:
    return np.random.default_rng(SEED + offset)
