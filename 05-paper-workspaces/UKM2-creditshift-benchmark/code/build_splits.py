#!/usr/bin/env python3
"""build_splits.py -- CreditShift (UK-M2) canonical, versioned split RULE.

WHAT THIS IS
------------
This module serialises the ONE canonical CreditShift split rule -- the same rule
that ``run_creditshift_gse.py`` executes to produce every number in the paper and
in ``results/creditshift_gse.json``. It emits ``data/processed/SPLIT_RULE.json``:
the versioned, hashable recipe a third party pins to reproduce the benchmark.

IMPORTANT (supersedes an earlier scaffold). An earlier version of this file
shipped a DIFFERENT, pre-data scaffold: three regimes (GFC/COVID/RATE_SHOCK) with
a loan-id sha256 fold applied WITHIN each regime. That design is RETIRED. It did
not match the pipeline that produced the paper and would have built a benchmark
that reproduces none of Tables 2 to 5. The canonical rule below is the temporal
out-of-time design actually used:

  * regimes are assigned from the ORIGINATION VINTAGE (five in-window regimes plus
    an excluded post_rate_shock), via the shared ``gse_freddie.DEFAULT_REGIME_BINS``;
  * train, calibrate, and the decay-reference control fold are drawn ONLY from the
    pre_gfc calm block (a positional slice of the SEED=0 shuffle), so NO test-regime
    loan ever enters training -- a clean temporal out-of-time split, NOT a
    within-regime hash fold;
  * each later regime is a pure out-of-time test set;
  * the reference numbers are computed on a stratified sample (<=50k loans per
    origination quarter at SEED=0), which is part of the versioned recipe;
  * the observation window (data release; latest reporting month) is part of the
    version identity, because it determines which vintages are fully observed.

Licence: ships the RULE, never the loan rows (Freddie/Fannie ToU). The rule fully
determines the partition of any conforming licensed frame but contains no data.

Run:
    ../../_shared-credit-data/.venv/bin/python build_splits.py
        -> writes data/processed/SPLIT_RULE.json (version + rule_hash + rule)
The benchmark itself (splits + zoo + decay suite + reference ranking) is run by:
    ../../_shared-credit-data/.venv/bin/python run_creditshift_gse.py --frame <licensed_frame>
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SHARED_CODE = (HERE.parent.parent / "_shared-credit-data" / "code").resolve()
if str(SHARED_CODE) not in sys.path:
    sys.path.insert(0, str(SHARED_CODE))

# The regime taxonomy is the shared canonical one the real pipeline uses.
from gse_freddie import DEFAULT_REGIME_BINS  # noqa: E402

VERSION = "creditshift-v1.0.1"
# v1.0.1 (2026-08-07, adversarial audit A3): the rule object now PINS the
# frame-preparation parameters the audit found absent from every shipped
# document (keep_diagnostics, zb_codes, categorical_fields, d180_status, and
# the sampling-stream quartet), and corrects the label.event description,
# which wrongly included repurchase: zb code 96 (repurchase/defect) is NOT in
# the credit-event set {02, 03, 09}. No partition-determining value changed;
# the v1.0.0 description error and the missing pins are recorded as withdrawn
# in attacks/WITHDRAWN.txt. run_creditshift_gse.py re-stamped byte-identical
# computed values under this version.

# Features, zoo and horizon mirror run_creditshift_gse.py exactly.
FEATURES = ["credit_score", "mi_pct", "number_of_units", "original_cltv",
            "original_dti", "original_upb", "original_ltv",
            "original_interest_rate", "original_loan_term", "number_of_borrowers"]
ZOO = ["logistic", "gbm", "mlp", "xgboost", "lightgbm"]
# Canonical ORDER of the out-of-time test regimes: the per-regime draw seed is
# keyed to a regime's position in THIS fixed list (not to its position among the
# regimes that happen to be observable at a given data release), so a future
# release that changes observability does not silently change any regime's draw.
CANONICAL_TEST_ORDER = ["gfc", "post_gfc_calm", "covid_forbearance", "rate_shock"]


def canonical_rule() -> dict:
    """The one canonical CreditShift split rule (matches run_creditshift_gse.py)."""
    return {
        "version": VERSION,
        "design": ("temporal out-of-time: train/calibrate/control drawn ONLY from "
                   "the pre_gfc calm block; each later regime is a pure test set; "
                   "no test-regime loan ever enters training or calibration"),
        "regime_assignment": "by origination vintage (year)",
        "regime_bins_year": [[lo, hi, name] for lo, hi, name in DEFAULT_REGIME_BINS],
        "label": {
            "horizon_months": 36,
            "event": ("default within horizon: 180 days past due (D180, current "
                      "loan delinquency status >= 6) OR a credit-event "
                      "zero-balance code in {02, 03, 09} (third-party sale, "
                      "short sale or charge-off, REO disposition); repurchase/"
                      "defect (code 96) is NOT a credit event under this rule"),
            "d180_status": 6,
            "zb_codes": ["02", "03", "09"],
        },
        "observation_window": {
            "latest_reporting_month": 202509,
            "cutoff_vintage": 202209,
            "note": ("vintages fully observed for the 36m horizon only; the data "
                     "release (latest reporting month) is PART OF THE VERSION "
                     "IDENTITY -- a later release changes the later-regime "
                     "composition, e.g. matures the peak-rate 2023-2024 vintages "
                     "absent from rate_shock at this release"),
        },
        "sampling": {
            "per_origination_quarter_cap": 50000,
            "seed": 0,
            "stream": ("one numpy.random.default_rng(0) generator advanced "
                       "SEQUENTIALLY across origination quarters in "
                       "discover_files order, drawing choice(n, k, "
                       "replace=False) per quarter with the chosen indices "
                       "np.sort-ed before selection; the generator family, the "
                       "single shared stream, the quarter order and the index "
                       "sort all determine which rows land in a quarter "
                       "(regen_rich_sample.py)"),
            "note": ("the reference numbers are computed on this stratified "
                     "sample; the cap equalises quarters and re-weights "
                     "within-regime time composition vs the full population, "
                     "so full-population estimates may differ"),
        },
        "frame_preparation": {
            "entry_point": ("gse_freddie.build_modelling_frame, called per "
                            "origination quarter by regen_rich_sample.py"),
            "keep_diagnostics": True,
            "keep_diagnostics_note": ("REQUIRED: the documented signature default "
                                      "is False, but default_period (from which "
                                      "the 36-month label is computed) exists "
                                      "only under True"),
            "categorical_fields": ["first_time_homebuyer_flag", "occupancy_status",
                                   "channel", "property_state", "property_type",
                                   "loan_purpose", "amortization_type"],
        },
        "calm_partition": {
            "source_regime": "pre_gfc",
            "shuffle_seed": 0,
            "by": "positional slice of the SEED=0 shuffled pre_gfc block",
            "train": 300000, "calib": 60000, "control": 50000,
        },
        "oot_test": {
            "cap_per_regime": 60000,
            "canonical_test_order": CANONICAL_TEST_ORDER,
            "seed_rule": "0 + canonical_index(regime) + 1",
        },
        "features": FEATURES,
        "zoo": ZOO,
        "alphas": [0.1, 0.2],
        "conformal": "per-class least-ambiguous-set (LAC) thresholds; split-conformal marginal also reported",
        "canonical_script": "code/run_creditshift_gse.py",
        "results_artifact": "results/creditshift_gse.json",
    }


def rule_hash(rule: dict) -> str:
    blob = json.dumps(rule, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()


def write_rule(out_dir: Path) -> Path:
    rule = canonical_rule()
    payload = {"rule_version": rule["version"], "rule_hash": rule_hash(rule), "rule": rule}
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "SPLIT_RULE.json"
    path.write_text(json.dumps(payload, indent=2, sort_keys=False) + "\n")
    return path


def main() -> int:
    rule = canonical_rule()
    path = write_rule(HERE.parent / "data" / "processed")
    print("=" * 78)
    print(f"CreditShift (UK-M2) canonical split rule  {rule['version']}")
    print(f"  rule_hash = {rule_hash(rule)}")
    print(f"  design    = temporal out-of-time, 5 regimes by origination vintage")
    print(f"  data release (version axis) = latest {rule['observation_window']['latest_reporting_month']}"
          f", cutoff {rule['observation_window']['cutoff_vintage']}")
    print(f"  wrote {path}")
    print("  the benchmark is executed by run_creditshift_gse.py --frame <licensed_frame>")
    print("=" * 78)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
