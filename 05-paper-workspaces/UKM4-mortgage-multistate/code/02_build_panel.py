"""
02_build_panel.py — UK-M4 stage-2: state parts -> the modelling panel.

INPUT   (from 01_extract_states.py, in the local parts directory):
    states_YYYYQn.parquet  [loan_id, month (YYYYMM int32), state (uint8)]
    static_YYYYQn.parquet  [loan_id, origination covariates, terminal info]

OUTPUT
    <parts-dir>/panel.parquet          the person-period transition panel
                                       (ONE file; one parquet row group per
                                       origination quarter, appended
                                       incrementally so peak memory stays at
                                       one quarter regardless of how many
                                       quarters are on disk)
    ../results/transition_counts.json  regime x from-state x to-state counts
                                       (the paper's Table 1 raw material)
    stdout                             the same tables, human-readable

PANEL DEFINITION (discrete-time person-period, monthly)
=======================================================
One row per loan-month t where
  (a) the loan's state s_t is NON-ABSORBING (0 CURRENT, 1 DELINQ_EARLY,
      2 DELINQ_SERIOUS, 3 FORB_MOD), and
  (b) the NEXT CALENDAR month t+1 is observed for that loan.
The 7-class target is s_{t+1} (states 0-6; entries into 6 OTHER_EXIT are
retained in the panel but are CENSORING, not events, at modelling time —
dropping them here would hide the censoring volume from Table 1). Loan-months
with no observed successor (last observation, or a reporting gap) yield NO
row: that is right-censoring, and it is counted and reported.

FEATURES (leakage audit — every feature is knowable at month t)
===============================================================
  * origination covariates      fixed at origination by construction; joined
                                from the static table which contains ONLY
                                origination-file fields (the terminal/loss
                                fields in static are NEVER joined here)
  * from_state (s_t)            the month-t state itself
  * duration                    months spent in the current UNINTERRUPTED run
                                of s_t up to and including t (a reporting gap
                                or state change resets the run) — computable
                                at t from the history alone
  * loan_age                    whole months from first_payment_date to t
                                (0 in the FPD month; can be negative for the
                                odd pre-FPD reporting row) — origination
                                field + calendar, no outcome content
  * cal_idx                     calendar month index, (year-1999)*12 +
                                (month-1); 199901 -> 0 — pure calendar
  No terminal state, no loss field, no future month enters any feature; the
  target s_{t+1} is the only forward-looking column and it is the label.

CALENDAR REGIMES (tagged from the TRANSITION month, i.e. the month of the
TARGET state s_{t+1} — the regime that "receives" the transition)
=========================================================================
    calm_pre    <= 200612
    gfc         200701 - 201012
    post_gfc    201101 - 201912
    covid       202003 - 202112
    rate_shock  202203 - 202412
    post        >= 202501
The stated windows leave two 2-month seams (202001-202002, 202201-202202,
i.e. the months before the COVID onset and before the first Fed hike); each
seam is assigned to the PRECEDING regime (post_gfc and covid respectively) so
the taxonomy partitions the calendar with no unlabelled months. Documented
design decision; the JSON records the effective windows.

Deterministic throughout (no sampling, no randomness). Run with the shared
venv:
    .../_shared-credit-data/.venv/bin/python 02_build_panel.py \
        [--quarters 2003Q1 2022Q3] [--parts-dir DIR]
"""
from __future__ import annotations

import argparse
import json
import re
import time
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

# --------------------------------------------------------------------------- #
# Paths / constants                                                           #
# --------------------------------------------------------------------------- #
HERE = Path(__file__).resolve().parent                      # UKM4 .../code
WORKSPACE = HERE.parent                                     # UKM4 workspace
RESULTS_DIR = WORKSPACE / "results"
JSON_OUT = RESULTS_DIR / "transition_counts.json"

DEFAULT_PARTS_DIR = Path(
    "/private/tmp/claude-501/-Users-kieranzhane-Desktop-Desktop---Kieran-s-"
    "MacBook-Air-Portfolio-Summer-2026-Research/"
    "a17ac252-ae41-477b-a41c-7db93c05ed9c/scratchpad/ukm4_parts"
)

STATE_NAMES = ["CURRENT", "DELINQ_EARLY", "DELINQ_SERIOUS", "FORB_MOD",
               "PREPAID", "CREDIT_EVENT", "OTHER_EXIT"]
STATE_ABBR = ["CUR", "D30", "D90", "FMOD", "PRE", "CE", "OTH"]
NON_ABSORBING = (0, 1, 2, 3)

# Effective regime boundaries (upper YYYYMM inclusive); see module docstring
# for the stated windows and the seam-month assignment rule.
REGIME_EDGES: list[tuple[int, str]] = [
    (200612, "calm_pre"),
    (201012, "gfc"),
    (202002, "post_gfc"),      # stated end 201912 + seam 202001-202002
    (202202, "covid"),         # stated end 202112 + seam 202201-202202
    (202412, "rate_shock"),
]
REGIME_FINAL = "post"          # >= 202501
REGIME_ORDER = [name for _, name in REGIME_EDGES] + [REGIME_FINAL]

ORIG_NUMERIC = ["credit_score", "mi_pct", "number_of_units", "original_cltv",
                "original_dti", "original_upb", "original_ltv",
                "original_interest_rate", "original_loan_term",
                "number_of_borrowers", "msa", "postal_code"]
ORIG_STRING = ["first_time_homebuyer_flag", "occupancy_status", "channel",
               "loan_purpose", "property_state"]

# One explicit schema so every appended row group is byte-compatible.
PANEL_SCHEMA = pa.schema(
    [("loan_id", pa.string()),
     ("month", pa.int32()),                 # YYYYMM of t (the FROM month)
     ("from_state", pa.uint8()),
     ("from_fsrc", pa.uint8()),             # FORB_MOD trigger bitmask at t (0 outside state 3)
     ("to_state", pa.uint8()),
     ("duration", pa.int16()),
     ("loan_age", pa.int16()),
     ("cal_idx", pa.int16()),
     ("regime", pa.string())]
    + [(c, pa.float64()) for c in ORIG_NUMERIC]
    + [(c, pa.string()) for c in ORIG_STRING]
    + [("first_payment_date", pa.int32())]
)


def regime_of(yyyymm: np.ndarray) -> np.ndarray:
    """Vectorised YYYYMM -> regime name (effective, gap-free windows)."""
    out = np.full(yyyymm.shape, REGIME_FINAL, dtype=object)
    # walk the edges from the top so earlier windows overwrite later ones
    for upper, name in reversed(REGIME_EDGES):
        out[yyyymm <= upper] = name
    return out


def month_index(yyyymm: np.ndarray) -> np.ndarray:
    """YYYYMM -> consecutive month integer ((year-1999)*12 + month-1)."""
    return ((yyyymm // 100) - 1999) * 12 + (yyyymm % 100) - 1


def index_month(mi: np.ndarray) -> np.ndarray:
    """Inverse of month_index: consecutive integer -> YYYYMM."""
    return (mi // 12 + 1999) * 100 + (mi % 12) + 1


# --------------------------------------------------------------------------- #
# Per-quarter panel construction                                              #
# --------------------------------------------------------------------------- #
def build_quarter_panel(states: pd.DataFrame, static: pd.DataFrame
                        ) -> tuple[pd.DataFrame, dict]:
    """One quarter's state part -> its person-period transition rows.

    Transitions never cross loans and every loan lives entirely inside its
    origination-quarter part, so per-quarter processing is exact, not an
    approximation.
    """
    df = states.sort_values(["loan_id", "month"], kind="mergesort") \
               .reset_index(drop=True)
    mi = month_index(df["month"].to_numpy(np.int64))
    lid = df["loan_id"].to_numpy()
    st = df["state"].to_numpy()

    same_prev = np.empty(len(df), dtype=bool)
    same_prev[0] = False
    same_prev[1:] = lid[1:] == lid[:-1]
    contig_prev = np.zeros(len(df), dtype=bool)
    contig_prev[1:] = same_prev[1:] & (mi[1:] == mi[:-1] + 1)

    # duration-in-state: cumulative count within runs of (same loan, contiguous
    # months, same state); a gap or state change starts a new run at 1.
    same_state_prev = np.zeros(len(df), dtype=bool)
    same_state_prev[1:] = contig_prev[1:] & (st[1:] == st[:-1])
    run_id = np.cumsum(~same_state_prev)
    duration = (np.arange(len(df))
                - np.maximum.accumulate(np.where(~same_state_prev,
                                                 np.arange(len(df)), 0)) + 1)
    assert len(df) == 0 or duration.min() >= 1

    # transition rows: non-absorbing s_t with an observed contiguous t+1
    has_next = np.zeros(len(df), dtype=bool)
    has_next[:-1] = contig_prev[1:]
    from_ok = np.isin(st, NON_ABSORBING)
    rows = from_ok & has_next

    censored_no_next = int((from_ok & ~has_next).sum())   # right-censoring

    fsrc = (df["fsrc"].to_numpy(np.uint8) if "fsrc" in df.columns
            else np.zeros(len(df), np.uint8))
    panel = pd.DataFrame({
        "loan_id": lid[rows],
        "month": df["month"].to_numpy()[rows],
        "from_state": st[rows],
        "from_fsrc": fsrc[rows],
        "to_state": st[1:][rows[:-1]],
        "duration": np.clip(duration[rows], 1, np.iinfo(np.int16).max)
                      .astype(np.int16),
        "cal_idx": mi[rows].astype(np.int16),
    })
    to_month = index_month(mi[rows] + 1)                  # month of s_{t+1}
    panel["regime"] = regime_of(to_month)

    # join origination covariates (ONLY origination-file fields — terminal and
    # loss columns in static are deliberately not selected: leakage audit)
    cov = static.set_index("loan_id")[
        ORIG_NUMERIC + ORIG_STRING + ["first_payment_date"]]
    panel = panel.join(cov, on="loan_id")

    fpd = pd.to_numeric(panel["first_payment_date"], errors="coerce")
    fpd_mi = month_index(fpd.fillna(-1).to_numpy(np.int64))
    age = np.where(fpd.notna(), month_index(panel["month"].to_numpy(np.int64))
                   - fpd_mi, np.iinfo(np.int16).min)
    panel["loan_age"] = np.clip(age, np.iinfo(np.int16).min,
                                np.iinfo(np.int16).max).astype(np.int16)
    panel["first_payment_date"] = fpd.astype("Int32")

    diag = {"state_rows": int(len(df)),
            "loans": int(df["loan_id"].nunique()),
            "panel_rows": int(len(panel)),
            "censored_no_successor": censored_no_next,
            "run_ids": int(run_id[-1]) if len(df) else 0}
    return panel, diag


# --------------------------------------------------------------------------- #
# Reporting                                                                   #
# --------------------------------------------------------------------------- #
def print_matrix(title: str, counts: pd.Series) -> None:
    """Print one from-state x to-state count matrix (rows 0-3, cols 0-6)."""
    print(f"\n--- {title} ---")
    mat = counts.unstack(fill_value=0) if len(counts) else pd.DataFrame()
    header = f"{'from \\ to':<12}" + "".join(f"{a:>12}" for a in STATE_ABBR)
    print(header)
    total = 0
    for s in NON_ABSORBING:
        vals = [int(mat.loc[s, t]) if (len(mat) and s in mat.index
                                       and t in mat.columns) else 0
                for t in range(7)]
        total += sum(vals)
        print(f"{STATE_ABBR[s]:<12}" + "".join(f"{v:>12,}" for v in vals))
    print(f"{'(rows)':<12}{total:>12,}")


def counts_to_nested(counts: pd.Series) -> dict:
    """(regime, from, to) count Series -> nested JSON-ready dict."""
    out: dict = {}
    for (reg, s, t), n in counts.items():
        out.setdefault(reg, {}).setdefault(STATE_NAMES[int(s)], {})[
            STATE_NAMES[int(t)]] = int(n)
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    ap.add_argument("--quarters", nargs="+", default=None, metavar="YYYYQn",
                    help="restrict to these quarters' parts "
                         "(default: every states_*.parquet in the parts dir)")
    ap.add_argument("--parts-dir", type=Path, default=DEFAULT_PARTS_DIR,
                    help="directory holding the stage-1 parquet parts; the "
                         "panel is written here too")
    args = ap.parse_args()

    if args.quarters is None:
        keys = sorted(m.group(1) for p in args.parts_dir.glob("states_*.parquet")
                      if (m := re.match(r"states_(\d{4}Q[1-4])\.parquet$", p.name)))
    else:
        keys = list(args.quarters)
    missing = [k for k in keys
               if not (args.parts_dir / f"states_{k}.parquet").exists()
               or not (args.parts_dir / f"static_{k}.parquet").exists()]
    if missing:
        raise FileNotFoundError(
            f"parts missing under {args.parts_dir}: {missing} "
            "(run 01_extract_states.py first)")
    if not keys:
        raise FileNotFoundError(f"no state parts found under {args.parts_dir}")

    panel_path = args.parts_dir / "panel.parquet"
    print(f"panel builder: {len(keys)} quarter part(s) -> {panel_path}",
          flush=True)

    t0 = time.time()
    writer: pq.ParquetWriter | None = None
    all_counts: pd.Series | None = None       # (regime, from, to) -> n
    monthly_state_counts = np.zeros(7, dtype=np.int64)
    tot = {"state_rows": 0, "loans": 0, "panel_rows": 0,
           "censored_no_successor": 0}
    try:
        for key in keys:
            states = pd.read_parquet(args.parts_dir / f"states_{key}.parquet")
            static = pd.read_parquet(args.parts_dir / f"static_{key}.parquet")
            panel, diag = build_quarter_panel(states, static)
            monthly_state_counts += np.bincount(states["state"], minlength=7)
            del states, static

            c = panel.groupby(["regime", "from_state", "to_state"],
                              observed=True).size()
            all_counts = c if all_counts is None else all_counts.add(c, fill_value=0)
            for k in tot:
                tot[k] += diag[k]

            table = pa.Table.from_pandas(
                panel[[f.name for f in PANEL_SCHEMA]],
                schema=PANEL_SCHEMA, preserve_index=False)
            if writer is None:
                writer = pq.ParquetWriter(panel_path, PANEL_SCHEMA)
            writer.write_table(table)
            print(f"[{key}] state_rows={diag['state_rows']:,} "
                  f"loans={diag['loans']:,} panel_rows={diag['panel_rows']:,} "
                  f"censored(no successor)={diag['censored_no_successor']:,}",
                  flush=True)
            del panel, table
    finally:
        if writer is not None:
            writer.close()
    all_counts = all_counts.astype(np.int64)

    # ---------------- stdout: Table 1 raw material ------------------------- #
    print(f"\npanel written: {panel_path}")
    print(f"quarters={len(keys)}  loans={tot['loans']:,}  "
          f"state_rows={tot['state_rows']:,}  panel_rows={tot['panel_rows']:,}  "
          f"right-censored loan-months (no successor)="
          f"{tot['censored_no_successor']:,}")
    print("\nmonthly state distribution (all loan-months in the state parts):")
    for i, n in enumerate(monthly_state_counts):
        print(f"  {i} {STATE_NAMES[i]:<15} {int(n):>12,}")

    print("\nTRANSITION COUNTS (rows: from-state at t; cols: to-state at t+1)")
    print_matrix("ALL REGIMES POOLED",
                 all_counts.groupby(level=[1, 2]).sum())
    for reg in REGIME_ORDER:
        if reg in all_counts.index.get_level_values(0):
            print_matrix(f"regime: {reg}", all_counts.xs(reg, level=0))

    # ---------------- JSON: results/transition_counts.json ----------------- #
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    payload = {
        "generated": time.strftime("%Y-%m-%d %H:%M:%S"),
        "script": "05-paper-workspaces/UKM4-mortgage-multistate/code/02_build_panel.py",
        "parts_dir": str(args.parts_dir),
        "panel_path": str(panel_path),
        "quarters": keys,
        "state_names": STATE_NAMES,
        "regime_windows_stated": {
            "calm_pre": "<=200612", "gfc": "200701-201012",
            "post_gfc": "201101-201912", "covid": "202003-202112",
            "rate_shock": "202203-202412", "post": ">=202501"},
        "regime_windows_effective_note":
            "seam months 202001-202002 -> post_gfc, 202201-202202 -> covid "
            "(assigned to the preceding regime; gap-free partition)",
        "totals": tot,
        "monthly_state_counts":
            {STATE_NAMES[i]: int(n) for i, n in enumerate(monthly_state_counts)},
        "transitions_pooled": {},          # filled below
        "transitions_by_regime": counts_to_nested(all_counts),
    }
    pooled: dict = {}
    for (s, t), n in all_counts.groupby(level=[1, 2]).sum().items():
        pooled.setdefault(STATE_NAMES[int(s)], {})[STATE_NAMES[int(t)]] = int(n)
    payload["transitions_pooled"] = pooled
    JSON_OUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"\nwrote {JSON_OUT}")
    print(f"total {time.time() - t0:,.1f}s")


if __name__ == "__main__":
    main()
