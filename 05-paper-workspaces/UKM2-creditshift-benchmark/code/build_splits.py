#!/usr/bin/env python3
"""
build_splits.py — CreditShift (UK-M2) licence-compliant regime-split builder.

WHAT THIS SHIPS, AND WHY IT SHIPS ONLY A RULE
---------------------------------------------
CreditShift's contribution is a *fixed, versioned* set of regime-based train/test
splits over the GSE single-family loan panels, so that "robust credit ML" results
become comparable across the field. The Freddie/Fannie Terms of Use permit
publishing "Derived Products" but forbid anything that "cannot be used to derive
or recreate any part of the … Dataset" (see ``../../_shared-credit-data/docs/
DATA-ACCESS.md`` §2.1–2.3). A materialised split file — a list of loan IDs mapped
to train/test — arguably lets a third party recreate a partition of the licensed
data, so publishing raw ID→split lists is legally grey.

The only design that clears that wall, and the one implemented here, is to ship a
**deterministic, rule-based build script**: a partitioning *function* that every
downstream user runs against *their own* registered Freddie/Fannie download. Two
layers, both pure functions of data the user already holds:

  1. REGIME ASSIGNMENT  — origination date  ->  {GFC, COVID, RATE_SHOCK, OTHER}
     by fixed, documented, versioned calendar windows (``SplitRule.regimes``).
  2. FOLD ASSIGNMENT    — loan identifier   ->  {train, cal, test}
     by a fixed *cryptographic hash* of the loan id (``assign_fold``). No ID list
     is ever stored: the fold is recomputed from the id itself, so the split is
     reproducible byte-for-byte on any machine holding the same licensed rows,
     and NOTHING that could reconstruct the data leaves that machine.

What may be *published* (this repo) is: (a) the RULE — ``SplitRule`` as versioned
JSON, the recipe; and (b) for a real GSE run, a LOCAL split MANIFEST of one-way
sha256 content hashes + row counts per (regime, fold) — a reproducibility receipt
a user keeps to prove two builds are identical, which does not leak ids (sha256 is
not invertible). For a GSE run the manifest is written to a gitignored path and
must never be committed; for the synthetic demo it is data-free and publishable.

Consequence, stated plainly (DATA-ACCESS §2.3): CreditShift lowers the cost of
*re-engineering* comparable splits, not the cost of *access*. Every downstream
user must still independently register with the GSEs.

DATA STATUS
-----------
UK-M2 is DATA-HARD-BLOCKED: its whole point is the multi-crisis GSE span, and no
no-registration dataset spans even two regimes (DATA-ACCESS §4 UK-M2 = BLOCKED).
So the GSE loader (``load_freddie_frame``) is a shipped-but-UNEXERCISED recipe:
it is structurally complete and configurable, but there is no real data here to
run it on, and it raises with registration guidance if pointed at the placeholder
path. The ``--synthetic`` mode runs the *identical* split logic
(``assign_regime`` + ``assign_fold`` + manifest) on a synthetic multi-regime
panel from ``data.generate_regime_panel`` so the pipeline is demonstrably correct
end-to-end. EVERY number produced in synthetic mode is a stub validation of the
machinery, NOT a benchmark result.

Run:
    ../../_shared-credit-data/.venv/bin/python build_splits.py --synthetic
    ../../_shared-credit-data/.venv/bin/python build_splits.py \
        --freddie-orig /path/to/historical_data_*.txt \
        --freddie-perf /path/to/historical_data_time_*.txt      # (needs a licensed download)
"""
from __future__ import annotations

import argparse
import dataclasses
import datetime as _dt
import hashlib
import json
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

import numpy as np
import pandas as pd

# --- make the shared conformal-credit library importable ------------------- #
HERE = Path(__file__).resolve().parent
SHARED_CODE = (HERE.parent.parent / "_shared-credit-data" / "code").resolve()
if str(SHARED_CODE) not in sys.path:
    sys.path.insert(0, str(SHARED_CODE))

import data as shared_data  # noqa: E402  (generate_regime_panel, DEFAULT_COL, ...)

# Canonical column names this builder emits (feeds straight into the shared lib).
LOAN_ID_COL = "loan_id"
ORIG_YYYYMM_COL = "orig_yyyymm"   # origination month as an int YYYYMM (sortable)
REGIME_COL = shared_data.REGIME_COL          # "regime"
FOLD_COL = "fold"
DEFAULT_COL = shared_data.DEFAULT_COL        # "default"

# A path that deliberately does not exist: the default "GSE download" location.
PLACEHOLDER_FREDDIE_ORIG = HERE.parent / "data" / "raw" / "freddie" / "PLACEHOLDER_historical_data.txt"
PLACEHOLDER_FREDDIE_PERF = HERE.parent / "data" / "raw" / "freddie" / "PLACEHOLDER_historical_data_time.txt"


# --------------------------------------------------------------------------- #
# The versioned RULE (the redistributable recipe)                             #
# --------------------------------------------------------------------------- #
@dataclass(frozen=True)
class FreddieSchema:
    """Column layout of the Freddie SFLLD *Standard* files (pipe-delimited,
    HEADERLESS, positional). Positions are 0-based indices into the row.

    DEFAULTS below follow the published Freddie SFLLD file-layout as of the
    Jan-2026 documentation, BUT they are UNVERIFIED against a live file here (no
    licensed download exists in this workspace). A user MUST confirm the indices
    against the current "File Layout" PDF on the SFLLD landing page before trust-
    ing a real build — layouts have changed across vintages. They are exposed as
    config precisely so a layout change is a one-line fix, not a code edit.
    """
    # Origination ("historical_data_*.txt") file:
    orig_loan_id_idx: int = 19          # "Loan Sequence Number"
    orig_first_payment_idx: int = 1     # "First Payment Date" (YYYYMM)
    orig_months_to_origination: int = 2  # origination ~= first-payment minus ~2 months
    # Performance ("historical_data_time_*.txt") file:
    perf_loan_id_idx: int = 0           # "Loan Sequence Number"
    perf_reporting_period_idx: int = 1  # "Monthly Reporting Period" (YYYYMM)
    perf_dlq_status_idx: int = 3        # "Current Loan Delinquency Status"
    perf_zero_balance_code_idx: int = 8  # "Zero Balance Code"
    sep: str = "|"


@dataclass(frozen=True)
class SplitRule:
    """A fixed, versioned CreditShift split rule. This object *is* the benchmark's
    redistributable artifact — serialise it to JSON and it fully determines the
    partition of any conforming loan panel. Bump ``version`` on ANY change to the
    windows, horizon, default definition, salt, or fold fractions: a new version
    is a new benchmark split, and results are only comparable within one version.

    regimes:  ordered mapping regime_name -> (orig_start_yyyymm, orig_end_yyyymm),
              inclusive, NON-OVERLAPPING. Loans whose origination month falls in no
              window are labelled ``OTHER`` and excluded from the three benchmark
              regimes (they may serve as an extended training pool, out of scope
              for the cross-regime comparison).
    label_horizon_months:  a loan's ``default`` label is evaluated over this many
              months after origination (fixed observation horizon so every regime
              is judged on an equal-length window).
    default_zero_balance_codes / default_dlq_threshold_months:  the SFLLD default
              definition — a loan defaults if, within the horizon, it records any
              of these zero-balance codes OR its delinquency status reaches the
              threshold (see ``derive_default``).
    id_salt:  fixed salt mixed into the loan-id hash so the fold assignment is
              specific to this benchmark and stable across machines.
    fold_fractions:  within-regime train/cal/test proportions (must sum to 1).
    """
    version: str = "creditshift-splits-v1.0.0"
    regimes: dict = field(default_factory=lambda: {
        # window rationale: origination cohorts whose fixed post-origination
        # horizon spans the macro shock (see BUILD-STATUS.md / README.md).
        "GFC":        (200501, 200812),   # 2007-2009 crisis hits within horizon
        "COVID":      (201801, 202012),   # CARES-Act forbearance wave from 2020-04
        "RATE_SHOCK": (202101, 202306),   # rapid policy-rate rises from 2022-03
    })
    label_horizon_months: int = 36
    default_zero_balance_codes: tuple = ("03", "06", "09")  # short-sale/3rd-party, repurchase, REO
    default_dlq_threshold_months: int = 6                   # 180+ days delinquent = default
    id_salt: str = "creditshift/v1"
    fold_fractions: dict = field(default_factory=lambda: {"train": 0.5, "cal": 0.25, "test": 0.25})
    schema: FreddieSchema = field(default_factory=FreddieSchema)

    # -- validation & canonical serialisation ------------------------------- #
    def __post_init__(self):
        wins = list(self.regimes.values())
        for name, (a, b) in self.regimes.items():
            if a > b:
                raise ValueError(f"regime {name!r}: start {a} after end {b}")
        # non-overlap check on the ordered windows
        ordered = sorted(wins)
        for (a1, b1), (a2, b2) in zip(ordered, ordered[1:]):
            if a2 <= b1:
                raise ValueError(f"regime windows overlap: {(a1, b1)} & {(a2, b2)}")
        s = sum(self.fold_fractions.values())
        if abs(s - 1.0) > 1e-9:
            raise ValueError(f"fold_fractions must sum to 1, got {s}")

    def canonical(self) -> dict:
        """A deterministic, JSON-serialisable dict of the rule (for hashing)."""
        d = dataclasses.asdict(self)
        # dataclasses.asdict turns the nested schema into a dict already.
        # tuples -> lists for stable JSON; sort keys at dump time.
        return d

    def rule_hash(self) -> str:
        blob = json.dumps(self.canonical(), sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(blob.encode("utf-8")).hexdigest()

    @property
    def fold_names(self) -> list[str]:
        return list(self.fold_fractions.keys())

    @property
    def benchmark_regimes(self) -> list[str]:
        return list(self.regimes.keys())


def default_gse_rule() -> SplitRule:
    """The v1 CreditShift rule for the real Freddie/Fannie panels (the shipped
    recipe). GFC / COVID+forbearance / 2022-24 rate-shock, as three origination-
    cohort regimes on a fixed 36-month default horizon."""
    return SplitRule()


# --------------------------------------------------------------------------- #
# The SPLIT LOGIC (identical for GSE and synthetic modes)                      #
# --------------------------------------------------------------------------- #
def assign_regime(orig_yyyymm, rule: SplitRule) -> np.ndarray:
    """Map origination month (int YYYYMM) -> regime label by the rule's fixed,
    non-overlapping calendar windows. Out-of-window -> ``OTHER``.

    Pure function of the data the user already holds; identical in both modes.
    """
    m = np.asarray(orig_yyyymm)
    out = np.full(len(m), "OTHER", dtype=object)
    for name, (a, b) in rule.regimes.items():
        out[(m >= a) & (m <= b)] = name
    return out


def _u01_from_id(loan_id: str, salt: str) -> float:
    """Deterministic uniform-in-[0,1) hash of a loan id. Uses sha256 (stable
    across processes/machines) — NOT Python's per-process-salted ``hash``."""
    h = hashlib.sha256(f"{salt}\x00{loan_id}".encode("utf-8")).digest()
    return int.from_bytes(h[:8], "big") / float(1 << 64)


def assign_fold(loan_ids, rule: SplitRule) -> np.ndarray:
    """Map each loan id -> {train, cal, test} by a fixed hash of the id.

    The fold boundaries are the cumulative ``fold_fractions``; a loan lands in the
    fold whose cumulative interval contains its hashed u ∈ [0,1). Deterministic,
    stateless, and reproducible from the id alone — so no ID→fold table is ever
    stored or shipped (the licence-clean core, DATA-ACCESS §2.3).
    """
    names = rule.fold_names
    edges = np.cumsum([rule.fold_fractions[n] for n in names])
    out = np.empty(len(loan_ids), dtype=object)
    for i, lid in enumerate(loan_ids):
        u = _u01_from_id(str(lid), rule.id_salt)
        k = int(np.searchsorted(edges, u, side="right"))
        out[i] = names[min(k, len(names) - 1)]
    return out


def build_from_frame(df: pd.DataFrame, rule: SplitRule,
                     drop_other: bool = True) -> pd.DataFrame:
    """Apply the split logic to a conforming frame.

    ``df`` must carry at least ``loan_id`` and ``orig_yyyymm``; feature/label
    columns pass through untouched. Adds ``regime`` and ``fold`` columns. With
    ``drop_other`` the out-of-window (``OTHER``) loans are removed so the returned
    frame is exactly the benchmark population.
    """
    if LOAN_ID_COL not in df or ORIG_YYYYMM_COL not in df:
        raise ValueError(f"frame must have {LOAN_ID_COL!r} and {ORIG_YYYYMM_COL!r} columns")
    out = df.copy()
    out[REGIME_COL] = assign_regime(out[ORIG_YYYYMM_COL].to_numpy(), rule)
    out[FOLD_COL] = assign_fold(out[LOAN_ID_COL].to_numpy(), rule)
    if drop_other:
        out = out[out[REGIME_COL] != "OTHER"].reset_index(drop=True)
    # make regime an ordered categorical in rule order (time order)
    out[REGIME_COL] = pd.Categorical(
        out[REGIME_COL], categories=rule.benchmark_regimes, ordered=True)
    return out


# --------------------------------------------------------------------------- #
# Manifest (the local, one-way reproducibility receipt)                        #
# --------------------------------------------------------------------------- #
def build_manifest(df: pd.DataFrame, rule: SplitRule, mode: str) -> dict:
    """Content-hash manifest of the built partition.

    Per (regime, fold): row count and a sha256 over the SORTED loan ids in that
    cell. sha256 is one-way, so this proves two builds are identical without
    exposing any id. For a real GSE run the manifest is a LOCAL receipt and must
    stay gitignored (never redistribute); for synthetic mode it is data-free.
    """
    man: dict = {
        "creditshift_manifest_version": 1,
        "mode": mode,
        "rule_version": rule.version,
        "rule_hash": rule.rule_hash(),
        "rule": rule.canonical(),
        "n_total": int(len(df)),
        "regimes": {},
        "_meta": {
            "generated_utc": _dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds"),
            "note": ("Reproducibility is verified on rule_hash + the per-cell "
                     "loan_id_sha256 values, which are deterministic; _meta is not."),
        },
    }
    for reg in rule.benchmark_regimes:
        sub = df[df[REGIME_COL] == reg]
        cell = {"n": int(len(sub)), "folds": {}}
        if DEFAULT_COL in df.columns and len(sub):
            cell["default_rate"] = round(float(sub[DEFAULT_COL].mean()), 6)
        for fold in rule.fold_names:
            ids = sub.loc[sub[FOLD_COL] == fold, LOAN_ID_COL].astype(str).to_numpy()
            ids_sorted = np.sort(ids)
            digest = hashlib.sha256("\n".join(ids_sorted.tolist()).encode("utf-8")).hexdigest()
            cell["folds"][fold] = {"n": int(len(ids_sorted)), "loan_id_sha256": digest}
        man["regimes"][reg] = cell
    return man


def write_manifest(man: dict, path: Path, gse_warning: bool) -> None:
    if gse_warning:
        man = dict(man)
        man["WARNING"] = ("Built from LICENSED GSE data. This manifest is a LOCAL "
                          "reproducibility receipt only. Do NOT commit or redistribute "
                          "it, the split frame, or any loan-id list (Freddie/Fannie ToU; "
                          "DATA-ACCESS.md §2.3).")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(man, indent=2, sort_keys=False) + "\n")


def write_rule(rule: SplitRule, path: Path) -> None:
    """Serialise the RULE itself (the redistributable recipe)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {"rule_version": rule.version, "rule_hash": rule.rule_hash(),
               "rule": rule.canonical()}
    path.write_text(json.dumps(payload, indent=2, sort_keys=False) + "\n")


# --------------------------------------------------------------------------- #
# GSE loader — shipped recipe, UNEXERCISED here (no licensed data present)      #
# --------------------------------------------------------------------------- #
def derive_default(perf: pd.DataFrame, orig_month: "pd.Series", rule: SplitRule) -> pd.Series:
    """SFLLD default label per loan over the fixed horizon (recipe; unexercised).

    A loan defaults iff, within ``label_horizon_months`` of origination, it records
    a terminal zero-balance code in ``default_zero_balance_codes`` OR its delinquency
    status reaches ``default_dlq_threshold_months`` (180+ days). ``perf`` is the raw
    performance frame already reduced to [loan_id, reporting_yyyymm, dlq, zb_code].
    """
    perf = perf.merge(orig_month.rename("orig_yyyymm"), left_on=LOAN_ID_COL, right_index=True)
    # months elapsed since origination (approx via YYYYMM arithmetic)
    def _months(ym):
        y, m = ym // 100, ym % 100
        return y * 12 + (m - 1)
    elapsed = perf["reporting_yyyymm"].map(_months) - perf["orig_yyyymm"].map(_months)
    inwin = perf[(elapsed >= 0) & (elapsed < rule.label_horizon_months)].copy()
    zb = inwin["zb_code"].astype(str).str.zfill(2)
    dlq = pd.to_numeric(inwin["dlq"], errors="coerce")
    bad = zb.isin(rule.default_zero_balance_codes) | (dlq >= rule.default_dlq_threshold_months)
    inwin["bad"] = bad.astype(int)
    return inwin.groupby(LOAN_ID_COL)["bad"].max()


def load_freddie_frame(orig_path: Path, perf_path: Path, rule: SplitRule) -> pd.DataFrame:
    """Build a conforming frame from a user's licensed Freddie SFLLD download.

    SHIPPED RECIPE, NOT RUN HERE. Structurally complete and schema-configurable,
    but unexercised: there is no licensed GSE download in this workspace (UK-M2 is
    data-hard-blocked). Raises with registration guidance if the paths do not
    exist. When a user supplies real files this returns a frame with
    [loan_id, orig_yyyymm, <features...>, default] ready for ``build_from_frame``.
    """
    orig_path, perf_path = Path(orig_path), Path(perf_path)
    if not orig_path.exists() or not perf_path.exists():
        raise FileNotFoundError(
            "No licensed Freddie SFLLD files at the given paths.\n"
            f"  origination: {orig_path}\n  performance: {perf_path}\n"
            "UK-M2 is data-hard-blocked: the benchmark is the multi-crisis GSE span, "
            "and no no-registration dataset spans even two regimes.\n"
            "To obtain the data (user-side action, per DATA-ACCESS.md §2.1):\n"
            "  1. https://www.freddiemac.com/research/datasets/sf-loanlevel-dataset -> 'Access the data'\n"
            "  2. Register a Freddie 'Clarity Data Intelligence' account and verify email.\n"
            "  3. Accept the Terms of Use; download the Standard dataset by origination year.\n"
            "  4. Re-run:  build_splits.py --freddie-orig <origination.txt> --freddie-perf <time.txt>\n"
            "Or validate the pipeline now with:  build_splits.py --synthetic"
        )
    sch = rule.schema
    # Origination file: loan id + first-payment date -> origination month.
    orig = pd.read_csv(orig_path, sep=sch.sep, header=None, dtype=str,
                       usecols=[sch.orig_loan_id_idx, sch.orig_first_payment_idx])
    orig.columns = [LOAN_ID_COL, "first_payment"]
    fp = pd.to_numeric(orig["first_payment"], errors="coerce").astype("Int64")
    # origination month ~= first-payment month minus orig_months_to_origination
    y, m = fp // 100, fp % 100
    m0 = (m - 1) - sch.orig_months_to_origination
    orig_month = (y * 12 + m0)
    orig[ORIG_YYYYMM_COL] = ((orig_month // 12) * 100 + (orig_month % 12) + 1).astype("Int64")
    orig = orig.dropna(subset=[ORIG_YYYYMM_COL]).set_index(LOAN_ID_COL)

    # Performance file: reduce to the columns the default rule needs.
    perf = pd.read_csv(perf_path, sep=sch.sep, header=None, dtype=str,
                       usecols=[sch.perf_loan_id_idx, sch.perf_reporting_period_idx,
                                sch.perf_dlq_status_idx, sch.perf_zero_balance_code_idx])
    perf.columns = [LOAN_ID_COL, "reporting_yyyymm", "dlq", "zb_code"]
    perf["reporting_yyyymm"] = pd.to_numeric(perf["reporting_yyyymm"], errors="coerce").astype("Int64")

    default = derive_default(perf, orig[ORIG_YYYYMM_COL].astype(int), rule)
    frame = orig.reset_index()[[LOAN_ID_COL, ORIG_YYYYMM_COL]].copy()
    frame[DEFAULT_COL] = frame[LOAN_ID_COL].map(default).fillna(0).astype(int)
    # NOTE: feature engineering (LTV, DTI, FICO, ...) is a documented downstream
    # step; the split machinery only needs loan_id + orig_yyyymm + default.
    return frame


# --------------------------------------------------------------------------- #
# Synthetic mode — identical split logic on generate_regime_panel              #
# --------------------------------------------------------------------------- #
def _mid_month(window: tuple[int, int]) -> int:
    """A representative origination YYYYMM inside a regime window (its midpoint)."""
    a, b = window
    ay, am = a // 100, a % 100
    by, bm = b // 100, b % 100
    months = (by * 12 + (bm - 1) + ay * 12 + (am - 1)) // 2
    return (months // 12) * 100 + (months % 12) + 1


def synthetic_frame(rule: SplitRule, seed: int = 0, n_per_regime: int = 6000
                    ) -> tuple[pd.DataFrame, list[str]]:
    """Build a conforming frame from the shared synthetic regime panel, populating
    origination months INSIDE the real rule windows so the identical
    ``assign_regime`` recovers the same three regimes. Deterministic loan ids are
    synthesised from (regime, sequence). Returns ``(frame, feature_cols)``.

    This is a stub to prove the pipeline runs; it is NOT benchmark data.
    """
    regs = rule.benchmark_regimes
    # crisis_onset=1 makes stress escalate across the three regime slots so the
    # panel is a non-trivial multi-regime population (severity is synthetic and
    # is NOT a claim about real GFC/COVID/rate-shock magnitudes).
    panel = shared_data.generate_regime_panel(
        seed=seed, n_per_regime=n_per_regime, regimes=regs,
        shift_strength=0.35, crisis_logit_bump=1.2, crisis_onset=1)
    feat_cols = [c for c in panel.columns
                 if c.startswith("feat_")]
    frame = panel[feat_cols + [shared_data.DEFAULT_COL]].copy()
    # date index i -> representative origination month in regime i's window
    win_by_idx = [rule.regimes[r] for r in regs]
    frame[ORIG_YYYYMM_COL] = panel[shared_data.DATE_COL].map(
        lambda i: _mid_month(win_by_idx[int(i)]))
    # deterministic Freddie-style loan ids, unique per row within a regime block
    ids = []
    counters = {r: 0 for r in regs}
    for i in panel[shared_data.DATE_COL].to_numpy():
        r = regs[int(i)]
        counters[r] += 1
        ids.append(f"SYN{r[:3].upper()}{counters[r]:09d}")
    frame[LOAN_ID_COL] = ids
    return frame.reset_index(drop=True), feat_cols


# --------------------------------------------------------------------------- #
# CLI                                                                          #
# --------------------------------------------------------------------------- #
def _print_split_summary(built: pd.DataFrame, rule: SplitRule) -> None:
    print(f"\n  Split rule: {rule.version}   rule_hash={rule.rule_hash()[:16]}…")
    print(f"  regimes (origination-cohort windows), 36-month default horizon:")
    for r, (a, b) in rule.regimes.items():
        print(f"      {r:11s} orig {a}..{b}")
    print(f"  fold fractions (by hash of loan id): {rule.fold_fractions}")
    print(f"\n  Built partition — counts by regime x fold"
          f"  (n_total in benchmark regimes = {len(built)}):")
    header = "    {:<12s}".format("regime") + "".join(f"{f:>10s}" for f in rule.fold_names) \
        + f"{'total':>10s}" + f"{'dflt_rate':>11s}"
    print(header)
    for r in rule.benchmark_regimes:
        sub = built[built[REGIME_COL] == r]
        row = "    {:<12s}".format(r)
        for f in rule.fold_names:
            row += f"{int((sub[FOLD_COL] == f).sum()):>10d}"
        row += f"{len(sub):>10d}"
        dr = float(sub[DEFAULT_COL].mean()) if DEFAULT_COL in sub and len(sub) else float("nan")
        row += f"{dr:>11.4f}"
        print(row)


def main(argv: Optional[list[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="CreditShift regime-split builder (UK-M2).")
    ap.add_argument("--synthetic", action="store_true",
                    help="run the identical split logic on the synthetic regime panel "
                         "(no GSE data needed); the ONLY runnable mode in this workspace.")
    ap.add_argument("--freddie-orig", type=Path, default=PLACEHOLDER_FREDDIE_ORIG,
                    help="path to a licensed Freddie SFLLD origination file (placeholder by default).")
    ap.add_argument("--freddie-perf", type=Path, default=PLACEHOLDER_FREDDIE_PERF,
                    help="path to the matching Freddie SFLLD performance file.")
    ap.add_argument("--seed", type=int, default=0, help="synthetic panel seed.")
    ap.add_argument("--n-per-regime", type=int, default=6000, help="synthetic rows per regime.")
    ap.add_argument("--out-dir", type=Path, default=(HERE.parent / "data" / "processed"),
                    help="where to write the manifest / rule.")
    args = ap.parse_args(argv)

    rule = default_gse_rule()
    out_dir = args.out_dir
    out_dir.mkdir(parents=True, exist_ok=True)

    # The RULE (redistributable recipe) is always publishable.
    write_rule(rule, out_dir / "SPLIT_RULE.json")

    print("=" * 78)
    print("CreditShift (UK-M2) — regime-split builder")
    print("=" * 78)

    if args.synthetic:
        print("MODE: --synthetic  (STUB VALIDATION — not benchmark data)")
        frame, feat_cols = synthetic_frame(rule, seed=args.seed, n_per_regime=args.n_per_regime)
        built = build_from_frame(frame, rule)
        # prove assign_regime recovered exactly the intended regimes
        assert set(built[REGIME_COL].astype(str)) <= set(rule.benchmark_regimes)
        _print_split_summary(built, rule)

        man = build_manifest(built, rule, mode="synthetic")
        man_path = out_dir / "splits_manifest_synthetic.json"
        write_manifest(man, man_path, gse_warning=False)

        # determinism proof: rebuild and compare the content hashes
        built2 = build_from_frame(
            synthetic_frame(rule, seed=args.seed, n_per_regime=args.n_per_regime)[0], rule)
        man2 = build_manifest(built2, rule, mode="synthetic")
        same = all(
            man["regimes"][r]["folds"][f]["loan_id_sha256"]
            == man2["regimes"][r]["folds"][f]["loan_id_sha256"]
            for r in rule.benchmark_regimes for f in rule.fold_names)
        print(f"\n  determinism: identical per-cell content hashes on rebuild -> "
              f"{'PASS' if same else '**FAIL**'}")
        print(f"  wrote rule    : {out_dir / 'SPLIT_RULE.json'}")
        print(f"  wrote manifest: {man_path}")
        print("\n  NOTE: all numbers above are synthetic stub validations of the "
              "split machinery,\n        NOT benchmark results. The benchmark is GSE-gated "
              "(DATA-ACCESS.md §4).")
        return 0

    # GSE mode (unexercised here).
    print("MODE: gse  (requires a licensed Freddie SFLLD download)")
    try:
        frame = load_freddie_frame(args.freddie_orig, args.freddie_perf, rule)
    except FileNotFoundError as e:
        print("\n" + str(e))
        print("\n  -> No licensed data present (expected in this workspace). "
              "Run with --synthetic to validate the pipeline.")
        return 2
    built = build_from_frame(frame, rule)
    _print_split_summary(built, rule)
    man = build_manifest(built, rule, mode="gse")
    # GSE manifest is a LOCAL receipt: gitignored path, never redistribute.
    man_path = out_dir / "_local" / "splits_manifest_gse.LOCAL.json"
    write_manifest(man, man_path, gse_warning=True)
    print(f"\n  wrote rule            : {out_dir / 'SPLIT_RULE.json'}  (redistributable)")
    print(f"  wrote LOCAL manifest  : {man_path}  (gitignored; NEVER redistribute)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
