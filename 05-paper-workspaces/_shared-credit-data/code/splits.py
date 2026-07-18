"""
splits.py — train / calibration / test partitioning.

Two regimes of use, kept deliberately separate so a temporal claim can never be
made on a shuffled split:

  * ``random_split`` — an EXCHANGEABLE split (uniform random). Legitimate ONLY
    for the exchangeable sanity check on a single-period cross-section
    (UCI Taiwan / German), where there is no time/regime structure to respect.
    Using it anywhere a regime claim is implied is the failure mode the whole
    quality system exists to catch — do not.

  * ``regime_ordered_split`` — a TIME-ORDERED split for the regime-shift study.
    Proper-train and calibration are both drawn from the *source* era (regimes
    strictly before the boundary); test is the *target* era (regimes at/after
    the boundary). Crucially there is NO shuffling ACROSS the boundary: no
    target-era row ever enters train or calibration. The proper-train vs
    calibration split *within* the source era is random, which is valid because
    those rows are mutually exchangeable (same era) — that is not a cross-regime
    shuffle.

Both return a ``Split`` with integer positional indices into the array/frame
passed in, so the same object works for numpy arrays and DataFrames.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Optional, Sequence

import numpy as np
import pandas as pd


@dataclass
class Split:
    train: np.ndarray        # proper-training rows (fit the base PD model)
    cal: np.ndarray          # calibration rows (conformal calibration)
    test: np.ndarray         # evaluation rows
    meta: dict               # human-readable description of the split

    def sizes(self) -> dict:
        return {"train": len(self.train), "cal": len(self.cal), "test": len(self.test)}


def random_split(n: int, seed: int = 0,
                 train_frac: float = 0.5, cal_frac: float = 0.25) -> Split:
    """Uniform random train/cal/test split (EXCHANGEABLE — sanity check only)."""
    rng = np.random.default_rng(seed)
    idx = rng.permutation(n)
    n_tr = int(round(train_frac * n))
    n_ca = int(round(cal_frac * n))
    train = np.sort(idx[:n_tr])
    cal = np.sort(idx[n_tr:n_tr + n_ca])
    test = np.sort(idx[n_tr + n_ca:])
    return Split(train, cal, test,
                 meta={"kind": "random", "seed": seed,
                       "train_frac": train_frac, "cal_frac": cal_frac})


def regime_ordered_split(
    df: pd.DataFrame,
    date_col: str = "date",
    boundary=None,
    source_regimes: Optional[Sequence] = None,
    target_regimes: Optional[Sequence] = None,
    regime_col: str = "regime",
    cal_frac: float = 0.4,
    seed: int = 0,
) -> Split:
    """Time-ordered split with no cross-boundary leakage.

    Specify the source/target partition EITHER by
      * ``boundary`` on ``date_col`` (rows with date < boundary are source,
        date >= boundary are target), OR
      * explicit ``source_regimes`` / ``target_regimes`` lists on ``regime_col``.

    The source era is randomly divided into proper-train and calibration
    (``cal_frac`` of the source going to calibration). The target era is the
    test set in full. No target row is ever placed in train or calibration.
    """
    n = len(df)
    pos = np.arange(n)

    if source_regimes is not None or target_regimes is not None:
        reg = df[regime_col].astype(object).to_numpy()
        if source_regimes is None or target_regimes is None:
            raise ValueError("provide BOTH source_regimes and target_regimes, or use boundary")
        src_mask = np.isin(reg, np.asarray(source_regimes, dtype=object))
        tgt_mask = np.isin(reg, np.asarray(target_regimes, dtype=object))
        desc = {"kind": "regime_ordered", "source_regimes": list(source_regimes),
                "target_regimes": list(target_regimes)}
    else:
        if boundary is None:
            raise ValueError("either boundary or (source_regimes, target_regimes) required")
        dates = df[date_col].to_numpy()
        src_mask = dates < boundary
        tgt_mask = dates >= boundary
        desc = {"kind": "regime_ordered", "date_col": date_col, "boundary": boundary}

    src_pos = pos[src_mask]
    tgt_pos = pos[tgt_mask]
    if len(src_pos) == 0 or len(tgt_pos) == 0:
        raise ValueError("source or target era is empty; check boundary/regime lists")

    # Random proper-train / calibration split WITHIN the source era only.
    rng = np.random.default_rng(seed)
    perm = rng.permutation(len(src_pos))
    n_cal = int(round(cal_frac * len(src_pos)))
    cal = np.sort(src_pos[perm[:n_cal]])
    train = np.sort(src_pos[perm[n_cal:]])
    test = np.sort(tgt_pos)

    desc.update({"cal_frac": cal_frac, "seed": seed})
    return Split(train, cal, test, meta=desc)
