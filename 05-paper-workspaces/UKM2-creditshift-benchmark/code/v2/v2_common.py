"""Shared helpers for the UK-M2 protocol v2 adversarial run.

Reuses the paper's own pipeline rather than rebuilding it: run_creditshift_gse.py
is executed verbatim in a fresh namespace with exactly two source substitutions,
both recorded in attacks/V2-RUN.md:
  1. the loaded column list gains loan_sequence_number  (the register's read-only
     fold-identifier hook for A2; the pipeline otherwise never materialises ids);
  2. the output directory is redirected to a scratch path so the committed
     results/creditshift_gse.json is never clobbered by an attack run.
Nothing else in the pipeline source is altered.
"""
from __future__ import annotations

import os
import sys
import types
from pathlib import Path

import numpy as np

WS = Path(__file__).resolve().parents[2]
SHARED = WS.parent / "_shared-credit-data"
FRAME = SHARED / "data" / "processed" / "freddie_sample_parts"
SCRATCH = Path(
    "/private/tmp/claude-501/-Users-kieranzhane-Desktop-Desktop---Kieran-s-MacBook-Air"
    "-Portfolio-Summer-2026-Research/a17ac252-ae41-477b-a41c-7db93c05ed9c/scratchpad/ukm2"
)
SCRATCH.mkdir(parents=True, exist_ok=True)

_OLD_COLS = 'COLS = FEATURES + ["default", "default_period", "date", "regime"]'
_NEW_COLS = ('COLS = FEATURES + ["default", "default_period", "date", "regime", '
             '"loan_sequence_number"]')
_OLD_OUT = 'OUT = ROOT / "05-paper-workspaces/UKM2-creditshift-benchmark"'


def load_pipeline(frame: Path = FRAME, with_ids: bool = True):
    """Execute run_creditshift_gse.py verbatim (two substitutions) and return its namespace."""
    src_path = WS / "code" / "run_creditshift_gse.py"
    src = src_path.read_text()
    if with_ids:
        assert _OLD_COLS in src, "column-list hook anchor missing"
        src = src.replace(_OLD_COLS, _NEW_COLS)
    assert _OLD_OUT in src, "output-path anchor missing"
    src = src.replace(_OLD_OUT, f'OUT = Path({str(SCRATCH / "pipeline_out")!r})')
    (SCRATCH / "pipeline_out").mkdir(parents=True, exist_ok=True)

    mod = types.ModuleType("creditshift_pipeline_v2")
    mod.__file__ = str(src_path)
    old_argv = list(sys.argv)
    sys.argv = ["run_creditshift_gse.py", "--frame", str(frame)]
    try:
        exec(compile(src, str(src_path), "exec"), mod.__dict__)
    finally:
        sys.argv = old_argv
    return mod


# --------------------------------------------------------------------------- #
def wilson_hw(p: float, n: int, z: float = 1.96) -> float:
    """95 per cent Wilson interval half-width for a proportion."""
    if n is None or n <= 0 or p is None or not np.isfinite(p):
        return float("nan")
    p = float(p)
    n = float(n)
    denom = 1.0 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = (z / denom) * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    lo, hi = centre - half, centre + half
    return float((hi - lo) / 2.0)


def n_def(panel: dict) -> int:
    """Defaulter count of an eval panel row emitted by the pipeline."""
    return int(round(panel["n"] * panel["default_rate"]))
