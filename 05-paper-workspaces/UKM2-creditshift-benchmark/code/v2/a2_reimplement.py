"""A2 stage 1. Independent reimplementation of the CreditShift split rule.

Written from the SHIPPED DOCUMENTS ONLY, before any pipeline source was opened:
  - SPLITS.md (sections 1 to 5)
  - data/processed/SPLIT_RULE.json
  - manuscript/MANUSCRIPT.md sections 3.1, 3.2, 3.3 and Appendix C
  - code/README.md (the reproduce block)

The author of this file had NOT read code/run_creditshift_gse.py or
code/build_splits.py at the time of writing. Its sha256 is appended to
attacks/ATTACK-REGISTER-V2.md before stage 2 materialises any pipeline fold.

Deliberately no import of anything under code/ of this workspace, and no import
of gse_freddie: the point is what a third party can rebuild from the recipe.

Public data only. SEED comes from the rule object. No loan identifier is written
anywhere outside the caller-supplied scratch directory.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import numpy as np
import pandas as pd

# Documented default frame (SPLITS.md s5, code/README.md: the sample directory).
DEFAULT_FRAME = (
    Path(__file__).resolve().parents[3]
    / "_shared-credit-data"
    / "data"
    / "processed"
    / "freddie_sample_parts"
)

# Columns the documents name as needed to rebuild folds and the label.
# SPLITS.md s2 (label): default, default_period, date.
# SPLITS.md s1 (regime): origination year.
# SPLIT_RULE.json "features": the ten predictors (not needed to build folds).
NEEDED = ["loan_sequence_number", "default", "default_period", "date"]


def load_rule(rule_path: str | os.PathLike) -> dict:
    with open(rule_path, "r", encoding="utf-8") as fh:
        obj = json.load(fh)
    return obj["rule"]


def _months(yyyymm: pd.Series) -> pd.Series:
    """YYYYMM integer to an absolute month index."""
    y = (yyyymm // 100).astype("float64")
    m = (yyyymm % 100).astype("float64")
    return y * 12.0 + m


def load_frame(frame_dir: str | os.PathLike = DEFAULT_FRAME) -> pd.DataFrame:
    """Concatenate the per-origination-quarter parquet shards in quarter order.

    The documents describe the frame as a directory of loan-level parquet shards
    produced by the shared frame-preparation step, one per origination quarter
    (MANUSCRIPT Appendix C, code/README.md stage 1). They do not state a
    concatenation order; sorted shard name is chronological here and is the only
    order the documents make available. Recorded as an ambiguity by the caller.
    """
    frame_dir = Path(frame_dir)
    parts = sorted(frame_dir.glob("*.parquet"))
    frames = []
    for p in parts:
        frames.append(pd.read_parquet(p, columns=NEEDED))
    df = pd.concat(frames, ignore_index=True)
    return df


def apply_label_and_window(df: pd.DataFrame, rule: dict) -> pd.DataFrame:
    """SPLITS.md s2: fixed-horizon label plus the full-observation window filter."""
    H = int(rule["label"]["horizon_months"])
    cutoff = int(rule["observation_window"]["cutoff_vintage"])

    # Only vintages fully observed for H are kept (origination on or before cutoff).
    df = df.loc[df["date"] <= cutoff].copy()

    # y = 1 iff default == 1 and 0 <= (default_period - date) in months <= H.
    lag = _months(df["default_period"].fillna(-1e9).astype("int64")) - _months(
        df["date"].astype("int64")
    )
    is_def = df["default"].fillna(0).astype("int64") == 1
    df["y"] = (is_def & (lag >= 0) & (lag <= H)).astype("int8")
    df["orig_year"] = (df["date"] // 100).astype("int64")
    return df


def assign_regime(df: pd.DataFrame, rule: dict) -> pd.DataFrame:
    """SPLITS.md s1: regime from origination year via the versioned year bins."""
    reg = pd.Series(pd.NA, index=df.index, dtype="object")
    for lo, hi, name in rule["regime_bins_year"]:
        m = (df["orig_year"] >= int(lo)) & (df["orig_year"] <= int(hi))
        reg = reg.mask(m, name)
    df = df.copy()
    df["regime_v2"] = reg
    return df


def build_folds(df: pd.DataFrame, rule: dict) -> dict[str, list[str]]:
    """Return fold name -> ORDERED list of loan_sequence_number.

    SPLITS.md s3: the calm block is shuffled once with
    DataFrame.sample(frac=1.0, random_state=0) and sliced by position into
    train (first 300,000), calib (next 60,000), control (next 50,000).

    SPLITS.md s4: for each later regime present before the cutoff, draw
    min(60,000, n_regime) rows with random_state = 0 + canonical_index + 1,
    canonical_index being the regime's fixed position in the ordered list
    [gfc, post_gfc_calm, covid_forbearance, rate_shock].
    """
    cp = rule["calm_partition"]
    src = cp["source_regime"]
    shuffle_seed = int(cp["shuffle_seed"])
    n_train = int(cp["train"])
    n_calib = int(cp["calib"])
    n_control = int(cp["control"])

    calm = df.loc[df["regime_v2"] == src]
    calm = calm.sample(frac=1.0, random_state=shuffle_seed)

    folds: dict[str, list[str]] = {}
    a = 0
    folds["train"] = calm.iloc[a : a + n_train]["loan_sequence_number"].tolist()
    a += n_train
    folds["calib"] = calm.iloc[a : a + n_calib]["loan_sequence_number"].tolist()
    a += n_calib
    folds["control"] = calm.iloc[a : a + n_control]["loan_sequence_number"].tolist()

    oot = rule["oot_test"]
    cap = int(oot["cap_per_regime"])
    order = list(oot["canonical_test_order"])
    for name in order:
        sub = df.loc[df["regime_v2"] == name]
        if len(sub) == 0:
            continue
        seed = 0 + order.index(name) + 1
        take = min(cap, len(sub))
        drawn = sub.sample(n=take, random_state=seed)
        folds[name] = drawn["loan_sequence_number"].tolist()
    return folds


def build_all(frame_dir=DEFAULT_FRAME, rule_path=None) -> dict[str, list[str]]:
    if rule_path is None:
        rule_path = (
            Path(__file__).resolve().parents[2]
            / "data"
            / "processed"
            / "SPLIT_RULE.json"
        )
    rule = load_rule(rule_path)
    df = load_frame(frame_dir)
    df = apply_label_and_window(df, rule)
    df = assign_regime(df, rule)
    return build_folds(df, rule)


if __name__ == "__main__":
    import sys

    out = sys.argv[1] if len(sys.argv) > 1 else None
    rule_path = sys.argv[2] if len(sys.argv) > 2 else None
    folds = build_all(rule_path=rule_path)
    for k, v in folds.items():
        print(k, len(v))
    if out:
        Path(out).mkdir(parents=True, exist_ok=True)
        for k, v in folds.items():
            with open(Path(out) / f"{k}.txt", "w", encoding="utf-8") as fh:
                fh.write("\n".join(v))
