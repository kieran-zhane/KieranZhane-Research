"""
01_extract_states.py — UK-M4 stage-1: per-quarter, RESUMABLE multistate
state-sequence extractor (Freddie SFLLD -> compact loan-month state parts).

WHAT THIS DOES
==============
For every origination quarter on disk (1999Q1..2025Q3), this script:

  1. reads the quarter's origination file and draws a DETERMINISTIC sample of
     ``SAMPLE_SIZE`` (8,000) loans (sampling rule below), keeping the
     origination covariates the UK-M4 panel needs;
  2. streams the quarter's monthly performance file in bounded-memory chunks
     (12 of 32 columns via usecols, C engine — the adapter pattern), keeping
     ONLY the sampled loans' rows;
  3. collapses each kept loan-month to ONE compact state (uint8, semantics
     below) and truncates each loan at its first absorbing state;
  4. writes two parquet parts per quarter to a LOCAL scratch directory:
         states_YYYYQn.parquet  [loan_id, month (YYYYMM int32), state (uint8)]
         static_YYYYQn.parquet  [loan_id, origination covariates, terminal
                                 info, loss fields, reporting window]

RESUMABLE: a quarter is skipped iff BOTH of its parts already exist AND their
parquet footers read cleanly (crashed/partial writes are additionally ruled
out by atomic tmp-then-rename writes). Re-running after an interruption
continues where the last run stopped.

STATE SEMANTICS (uint8; Stage-0 verified all are observable on disk)
====================================================================
  0 CURRENT        CLDS == 0, no assistance/modification this month
  1 DELINQ_EARLY   CLDS 1-2 (30-89 days past due)
  2 DELINQ_SERIOUS CLDS >= 3 (90+ dpd; excludes 'RA', see 5)
  3 FORB_MOD       modification_flag == 'Y' (modified IN THIS PERIOD — 'P'
                   means modified in a PRIOR period and does NOT trigger the
                   state, per STAGE0.md semantics note) OR
                   borrower_assistance_status_code in {F, R, T} OR
                   payment_deferral_flag == 'Y' ('P' is a prior-period deferral
                   and is near-permanent once set, so it does NOT trigger the
                   state either; including it trapped performing loans in
                   FORB_MOD and manufactured a zero exit rate).
                   OVERRIDE RULE: state 3 overrides 0/1/2 in the month the
                   assistance is reported — a delinquent loan in forbearance
                   is in the forbearance pathway, not the delinquency ladder
                   (this is the paper's COVID-representability wedge). It
                   does NOT override terminal states 4/5/6.
  4 PREPAID        zero_balance_code 01 — ABSORBING, dated at the
                   zero-balance EFFECTIVE month (falls back to the ZB row's
                   reporting month when the effective date is blank)
  5 CREDIT_EVENT   zero_balance_code 02/03/09, or CLDS == 'RA' (REO
                   acquisition) — ABSORBING at first occurrence; an RA month
                   absorbs BEFORE any later ZB 09 disposition row (the loss
                   fields are still harvested from the loan's FULL history,
                   see static table)
  6 OTHER_EXIT     zero_balance_code 15/16/96 (whole-loan sale, RPL
                   securitisation, repurchase/defect) — ABSORBING; the panel
                   builder treats entry into 6 as CENSORING, not an event
  Months with an unknown delinquency status (blank / legacy 'XX') and no ZB
  and no assistance are DROPPED (counted and reported) — the loan's state is
  simply unobserved that month; loans end by CENSORING at their last observed
  month when no absorbing state occurs.

  Precedence per row: ZB terminal code > CLDS 'RA' > assistance override (3)
  > delinquency ladder (0/1/2).

SAMPLING RULE (deterministic, subset-invariant — document once, use forever)
============================================================================
  qidx = (year - 1999) * 4 + (quarter_number - 1)     # 1999Q1=0 .. 2025Q3=106
  rng  = numpy.random.default_rng(SEED + qidx)        # SEED = 0
  Origination rows are de-duplicated on loan_sequence_number and sorted by
  loan_sequence_number (a canonical order, independent of file row order);
  rng.choice(n, size=8000, replace=False) picks positions in that sorted
  order (all loans kept if n <= 8000). The seed depends only on the quarter
  KEY, so the sample for any quarter is identical whether the script runs one
  quarter or all 107 — resumability and --quarters subsets never change it.

WHY A LOCAL PARTS DIRECTORY
===========================
The repo lives on iCloud Drive, which stalls on many-small-file IO; parts are
written to a local scratch dir (override with --parts-dir) and anything
durable is mirrored into the repo by a later copy step. Raw SFLLD rows are
licence-restricted and NEVER leave the machine either way.

Memory discipline: one quarter at a time; 1.5M-row chunks of 12 columns; the
per-quarter filtered frame is at most ~8,000 loans x ~330 months. Peak RSS
stays well under 2 GB.

Run with the shared venv:
    .../_shared-credit-data/.venv/bin/python 01_extract_states.py \
        [--quarters 2003Q1 2022Q3] [--parts-dir DIR]
"""
from __future__ import annotations

import argparse
import os
import sys
import time
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

# --------------------------------------------------------------------------- #
# Paths / adapter import                                                      #
# --------------------------------------------------------------------------- #
HERE = Path(__file__).resolve().parent                      # UKM4 .../code
WORKSPACE = HERE.parent                                     # UKM4 workspace
RESEARCH_ROOT = WORKSPACE.parent.parent                     # Summer 2026 Research
SHARED_CODE = RESEARCH_ROOT / "05-paper-workspaces" / "_shared-credit-data" / "code"
FREDDIE_ROOT = RESEARCH_ROOT / "02-datasets" / "Freddie Data"

# Local (non-iCloud) scratch for the many parquet parts; see module docstring.
DEFAULT_PARTS_DIR = Path(
    "/private/tmp/claude-501/-Users-kieranzhane-Desktop-Desktop---Kieran-s-"
    "MacBook-Air-Portfolio-Summer-2026-Research/"
    "a17ac252-ae41-477b-a41c-7db93c05ed9c/scratchpad/ukm4_parts"
)

sys.path.insert(0, str(SHARED_CODE))
from gse_freddie import (  # noqa: E402  (path injection above is deliberate)
    DELIMITER,
    ORIG_NUMERIC_SENTINELS,
    ORIGINATION_COLUMNS,
    PERFORMANCE_COLUMNS,
    _open_text,
    _read_pipe,
    discover_files,
)

SEED = 0
SAMPLE_SIZE = 8_000
CHUNK_ROWS = 1_500_000

STATE_NAMES = ["CURRENT", "DELINQ_EARLY", "DELINQ_SERIOUS", "FORB_MOD",
               "PREPAID", "CREDIT_EVENT", "OTHER_EXIT"]
UNKNOWN = 255                                   # dropped, never written

# Terminal zero-balance code -> state (any OTHER non-null code also maps to
# OTHER_EXIT/censoring, with a warning count — the guide defines no others).
ZB_STATE = {"01": 4, "02": 5, "03": 5, "09": 5, "15": 6, "16": 6, "96": 6}

# The 12 performance columns this extractor needs (of 32).
PERF_USECOLS: list[str] = [
    "loan_sequence_number",
    "monthly_reporting_period",
    "current_loan_delinquency_status",
    "zero_balance_code",
    "zero_balance_effective_date",
    "modification_flag",
    "borrower_assistance_status_code",
    "payment_deferral_flag",
    "current_actual_upb",
    "actual_loss_calculation",
    "net_sale_proceeds",
    "total_expenses",
]

# Origination covariates kept in the static table (all fixed at origination —
# nothing here can leak post-origination information into the panel features).
ORIG_KEEP: list[str] = [
    "loan_sequence_number",
    "credit_score", "mi_pct", "number_of_units", "original_cltv",
    "original_dti", "original_upb", "original_ltv", "original_interest_rate",
    "original_loan_term", "number_of_borrowers",
    "first_time_homebuyer_flag", "occupancy_status", "channel",
    "loan_purpose", "property_state", "msa", "postal_code",
    "first_payment_date",
]
ORIG_NUMERIC = ["credit_score", "mi_pct", "number_of_units", "original_cltv",
                "original_dti", "original_upb", "original_ltv",
                "original_interest_rate", "original_loan_term",
                "number_of_borrowers", "msa", "postal_code"]
ORIG_STRING = ["first_time_homebuyer_flag", "occupancy_status", "channel",
               "loan_purpose", "property_state"]


# --------------------------------------------------------------------------- #
# Quarter enumeration / resumability                                          #
# --------------------------------------------------------------------------- #
def quarter_index(key: str) -> int:
    """Canonical quarter index: 1999Q1 -> 0, ..., 2025Q3 -> 106 (seed input)."""
    year, qn = int(key[:4]), int(key[5])
    return (year - 1999) * 4 + (qn - 1)


def part_paths(parts_dir: Path, key: str) -> tuple[Path, Path]:
    return parts_dir / f"states_{key}.parquet", parts_dir / f"static_{key}.parquet"


def part_ok(path: Path) -> bool:
    """A part counts as done iff its parquet footer reads cleanly."""
    if not path.exists():
        return False
    try:
        import pyarrow.parquet as pq
        pq.read_metadata(path)
        return True
    except Exception:
        return False


def atomic_write_parquet(df: pd.DataFrame, path: Path) -> None:
    """Write via tmp-then-rename so a crash never leaves a plausible part."""
    tmp = path.with_name(path.name + ".tmp")
    df.to_parquet(tmp, engine="pyarrow", index=False)
    os.replace(tmp, path)


# --------------------------------------------------------------------------- #
# Deterministic origination sample                                            #
# --------------------------------------------------------------------------- #
def sample_origination(ref, key: str) -> pd.DataFrame:
    """Read the origination file and draw the quarter's deterministic sample.

    Returns a typed frame of ``ORIG_KEEP`` columns (numeric sentinels -> NaN
    per the adapter's pinned map), sorted by loan_sequence_number.
    """
    orig = _read_pipe(ref, ORIGINATION_COLUMNS, expect="origination",
                      usecols=ORIG_KEEP)
    orig = (orig.drop_duplicates("loan_sequence_number", keep="last")
                .sort_values("loan_sequence_number", kind="mergesort")
                .reset_index(drop=True))
    n = len(orig)
    if n > SAMPLE_SIZE:
        rng = np.random.default_rng(SEED + quarter_index(key))
        pick = np.sort(rng.choice(n, size=SAMPLE_SIZE, replace=False))
        orig = orig.iloc[pick].reset_index(drop=True)
    for c in ORIG_NUMERIC:
        s = pd.to_numeric(orig[c], errors="coerce").astype(float)
        for sent in ORIG_NUMERIC_SENTINELS.get(c, set()):
            s = s.mask(s == sent)
        orig[c] = s
    for c in ORIG_STRING:
        orig[c] = orig[c].astype("string")
    orig["first_payment_date"] = pd.to_numeric(
        orig["first_payment_date"], errors="coerce").astype("Int32")
    return orig


# --------------------------------------------------------------------------- #
# Chunked performance streaming (adapter layout, C engine, usecols)           #
# --------------------------------------------------------------------------- #
def stream_performance(ref, usecols: list[str], chunksize: int):
    """Yield raw string chunks of a performance file (stage-0 pattern)."""
    with _open_text(ref) as fh:
        first = fh.readline()
    if first == "":
        return
    n_fields = first.count(DELIMITER) + 1
    if n_fields != len(PERFORMANCE_COLUMNS):
        raise ValueError(
            f"performance file has {n_fields} fields, layout expects "
            f"{len(PERFORMANCE_COLUMNS)} (ref: {ref})"
        )
    fh = _open_text(ref)
    reader = pd.read_csv(
        fh,
        sep=DELIMITER,
        header=None,
        names=PERFORMANCE_COLUMNS,
        usecols=usecols,
        dtype=str,
        keep_default_na=False,
        na_filter=False,
        chunksize=chunksize,
    )
    try:
        yield from reader
    finally:
        reader.close()
        fh.close()


def perf_member_bytes(ref) -> int | None:
    """Uncompressed size of the performance member (throughput reporting)."""
    if isinstance(ref, tuple):
        zip_path, member = ref
        try:
            with zipfile.ZipFile(zip_path) as zf:
                return zf.getinfo(member).file_size
        except Exception:
            return None
    try:
        return ref.stat().st_size
    except Exception:
        return None


# --------------------------------------------------------------------------- #
# State derivation                                                            #
# --------------------------------------------------------------------------- #
def derive_states(perf: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Filtered raw perf rows (strings) -> typed rows with a per-month state.

    Returns (typed frame sorted by [lid, mrp], diagnostics dict). Rows whose
    state is unobservable (unknown CLDS, no ZB, no assistance) are dropped
    and counted; rows with an unparseable reporting month likewise.
    """
    st = perf["current_loan_delinquency_status"].str.strip().str.upper()
    clds = pd.to_numeric(st, errors="coerce")
    mrp = pd.to_numeric(perf["monthly_reporting_period"], errors="coerce")
    zb = perf["zero_balance_code"].str.strip()
    zb = zb.where(zb != "", pd.NA).astype("string").str.zfill(2)
    zbdate = pd.to_numeric(perf["zero_balance_effective_date"], errors="coerce")
    mod = perf["modification_flag"].str.strip().str.upper()
    bac = perf["borrower_assistance_status_code"].str.strip().str.upper()
    pdfl = perf["payment_deferral_flag"].str.strip().str.upper()

    zb_state = zb.map(ZB_STATE)                     # <NA> where no/unknown ZB
    unexpected_zb = int((zb.notna() & zb_state.isna()).sum())
    zb_state = zb_state.where(zb_state.notna() | zb.isna(), 6)  # unknown -> 6

    # ACTIVE assistance only. payment_deferral_flag 'P' means a deferral in a PRIOR
    # period, exactly as modification_flag 'P' does, and it is near-permanent once
    # set: on 2020Q2, 'P' outnumbers 'Y' 290,198 to 10,100 loan-months, the flag
    # clears for only 5.7% of flagged loans, and 87.5% of post-set flagged
    # loan-months carry delinquency status 0 (the servicer calls the loan current).
    # Including 'P' therefore trapped performing loans in FORB_MOD by construction
    # and manufactured a 0.000 forbearance-exit rate. Only current-period 'Y' counts.
    assist = (mod == "Y") | bac.isin(("F", "R", "T")) | (pdfl == "Y")

    # Precedence: ZB terminal > 'RA' credit event > assistance override (3)
    # > delinquency ladder. np.select takes the FIRST matching condition.
    state = np.select(
        [zb.notna().to_numpy(),
         (st == "RA").to_numpy(),
         assist.to_numpy(),
         (clds == 0).to_numpy(),
         ((clds >= 1) & (clds <= 2)).to_numpy(),
         (clds >= 3).to_numpy()],
        [zb_state.fillna(6).astype(int).to_numpy(), 5, 3, 0, 1, 2],
        default=UNKNOWN,
    ).astype(np.uint8)

    # FORB_MOD sub-source bitmask (G2 composition-drift attack): which trigger(s)
    # put the month in state 3 — 1 = modification_flag 'Y', 2 = borrower-assistance
    # F/R/T, 4 = payment-deferral Y/P. Zero outside state 3.
    fsrc = ((mod == "Y").to_numpy().astype(np.uint8)
            + bac.isin(("F", "R", "T")).to_numpy().astype(np.uint8) * 2
            + (pdfl == "Y").to_numpy().astype(np.uint8) * 4)
    fsrc = np.where(state == 3, fsrc, 0).astype(np.uint8)

    out = pd.DataFrame({
        "lid": perf["loan_sequence_number"],
        "mrp": mrp,
        "state": state,
        "fsrc": fsrc,
        "zb": zb,
        "zbdate": zbdate,
        "upb": pd.to_numeric(perf["current_actual_upb"], errors="coerce"),
        "loss": pd.to_numeric(perf["actual_loss_calculation"], errors="coerce"),
        "nsp_raw": perf["net_sale_proceeds"].str.strip().replace("", pd.NA),
        "texp": pd.to_numeric(perf["total_expenses"], errors="coerce"),
    })
    n_bad_month = int(out["mrp"].isna().sum())
    n_unknown = int((out["state"] == UNKNOWN).sum())
    out = out[(out["mrp"].notna()) & (out["state"] != UNKNOWN)]
    out = out.astype({"mrp": np.int32})
    out = out.sort_values(["lid", "mrp"], kind="mergesort").reset_index(drop=True)
    diag = {"rows_unknown_state_dropped": n_unknown,
            "rows_bad_month_dropped": n_bad_month,
            "rows_unexpected_zb_code": unexpected_zb}
    return out, diag


def truncate_at_absorption(typed: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Cut each loan at its FIRST absorbing row; date ZB exits at the
    zero-balance EFFECTIVE month.

    Returns (states, terminals):
      states    [lid, month, state] — in-life months strictly before the
                terminal month, plus exactly one absorbing row per exiting
                loan (censored loans simply end at their last observed month);
      terminals one row per exiting loan [lid, terminal_state, terminal_month].
    In-life rows at/after the terminal month are dropped (a ZB effective date
    can precede the final reporting month; the absorbing state wins).
    """
    absorbing = typed["state"] >= 4
    term = typed.loc[absorbing].groupby("lid", sort=False).head(1).copy()
    use_zbdate = term["zb"].notna() & term["zbdate"].notna()
    term["terminal_month"] = (term["zbdate"].where(use_zbdate, term["mrp"])
                              .astype(np.int32))
    # Cutoff for in-life rows: strictly before min(first absorbing report
    # month, terminal effective month) — no in-life row may coexist with or
    # follow the absorption.
    cutoff = np.minimum(term["mrp"].to_numpy(), term["terminal_month"].to_numpy())
    cutoff_map = pd.Series(cutoff, index=term["lid"].to_numpy())

    inlife = typed.loc[~absorbing, ["lid", "mrp", "state", "fsrc"]].copy()
    lim = inlife["lid"].map(cutoff_map)
    inlife = inlife[lim.isna() | (inlife["mrp"] < lim)]

    term_rows = pd.DataFrame({
        "lid": term["lid"].to_numpy(),
        "mrp": term["terminal_month"].to_numpy(),
        "state": term["state"].to_numpy(),
        "fsrc": np.zeros(len(term), dtype=np.uint8),
    })
    states = pd.concat([inlife, term_rows], ignore_index=True)
    # Stable sort keeps terminal rows (appended last) last within a duplicated
    # (lid, month); keep="last" then lets the absorbing state win.
    states = (states.sort_values(["lid", "mrp"], kind="mergesort")
                    .drop_duplicates(["lid", "mrp"], keep="last")
                    .reset_index(drop=True)
                    .rename(columns={"lid": "loan_id", "mrp": "month"}))
    states["month"] = states["month"].astype(np.int32)
    states["state"] = states["state"].astype(np.uint8)
    states["fsrc"] = states["fsrc"].astype(np.uint8)
    terminals = term[["lid", "state", "terminal_month"]].rename(
        columns={"lid": "loan_id", "state": "terminal_state"})
    return states, terminals


def build_static(orig: pd.DataFrame, typed: pd.DataFrame,
                 states: pd.DataFrame, terminals: pd.DataFrame) -> pd.DataFrame:
    """Per-loan static table: origination covariates + terminal info + loss.

    Loss fields are harvested from the loan's FULL raw history (before the
    absorption truncation) because Freddie populates them on the final ZB
    disposition row, which for RA-absorbed loans lies AFTER the state
    sequence's credit-event month. groupby.last() takes the last NON-NULL
    value per loan. net_sale_proceeds is kept both numeric and raw (the field
    carries non-numeric tokens such as 'C' = covered — STAGE0.md note).
    """
    g = typed.groupby("lid", sort=False)
    zb_first = typed.loc[typed["zb"].notna()].groupby("lid", sort=False).head(1)
    per_loan = pd.DataFrame({
        "first_reporting": g["mrp"].min(),
        "last_reporting": g["mrp"].max(),
        "last_upb": g["upb"].last(),
        "actual_loss": g["loss"].last(),
        "net_sale_proceeds": pd.to_numeric(g["nsp_raw"].last(), errors="coerce"),
        "net_sale_proceeds_raw": g["nsp_raw"].last(),
        "total_expenses": g["texp"].last(),
    })
    per_loan = per_loan.join(
        zb_first.set_index("lid")[["zb"]].rename(columns={"zb": "terminal_zb"}))
    per_loan = per_loan.join(terminals.set_index("loan_id"))
    per_loan = per_loan.join(
        states.groupby("loan_id")["month"].size().rename("n_state_months"))

    static = orig.rename(columns={"loan_sequence_number": "loan_id"}).copy()
    static = static.merge(per_loan, left_on="loan_id", right_index=True,
                          how="left")
    static["has_perf"] = static["loan_id"].isin(per_loan.index)
    static["terminal_state"] = static["terminal_state"].astype("UInt8")
    for c in ("first_reporting", "last_reporting", "terminal_month"):
        static[c] = static[c].astype("Int32")
    static["n_state_months"] = static["n_state_months"].fillna(0).astype(np.int32)
    return static


# --------------------------------------------------------------------------- #
# Per-quarter driver                                                          #
# --------------------------------------------------------------------------- #
def extract_quarter(q, parts_dir: Path) -> dict:
    """Sample + stream + derive + write one quarter. Returns diagnostics."""
    key = q.key
    t0 = time.time()
    states_path, static_path = part_paths(parts_dir, key)

    orig = sample_origination(q.origination, key)
    ids = set(orig["loan_sequence_number"])
    n_orig_sampled = len(orig)

    kept: list[pd.DataFrame] = []
    n_rows = 0
    for raw in stream_performance(q.performance, PERF_USECOLS, CHUNK_ROWS):
        n_rows += len(raw)
        hit = raw[raw["loan_sequence_number"].isin(ids)]
        if len(hit):
            kept.append(hit)
        del raw
    perf = (pd.concat(kept, ignore_index=True) if kept
            else pd.DataFrame(columns=PERF_USECOLS, dtype=str))
    del kept

    typed, diag = derive_states(perf)
    del perf
    n_dups = int(typed.duplicated(["lid", "mrp"]).sum())
    states, terminals = truncate_at_absorption(typed)
    static = build_static(orig, typed, states, terminals)
    del typed

    atomic_write_parquet(states, states_path)
    atomic_write_parquet(static, static_path)

    dist = states["state"].value_counts().sort_index()
    tdist = static.loc[static["terminal_state"].notna(), "terminal_state"] \
                  .value_counts().sort_index()
    mb = perf_member_bytes(q.performance)
    out = {
        "quarter": key, "qidx": quarter_index(key), "seed": SEED + quarter_index(key),
        "orig_sampled": n_orig_sampled,
        "perf_rows_scanned": n_rows,
        "perf_bytes": mb,
        "state_rows": int(len(states)),
        "loans_with_perf": int(static["has_perf"].sum()),
        "loans_no_perf": int((~static["has_perf"]).sum()),
        "dup_loan_months": n_dups,
        "state_dist": {STATE_NAMES[int(k)]: int(v) for k, v in dist.items()},
        "terminal_dist": {STATE_NAMES[int(k)]: int(v) for k, v in tdist.items()},
        "elapsed_s": round(time.time() - t0, 1),
        **diag,
    }
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    ap.add_argument("--quarters", nargs="+", default=None, metavar="YYYYQn",
                    help="restrict to these origination quarters "
                         "(default: every quarter under the Freddie data root)")
    ap.add_argument("--parts-dir", type=Path, default=DEFAULT_PARTS_DIR,
                    help="local output directory for parquet parts")
    args = ap.parse_args()

    args.parts_dir.mkdir(parents=True, exist_ok=True)
    pairs = {p.key: p for p in discover_files(FREDDIE_ROOT)}
    keys = sorted(pairs) if args.quarters is None else list(args.quarters)
    missing = [k for k in keys if k not in pairs]
    if missing:
        raise FileNotFoundError(f"quarters not on disk: {missing}")

    print(f"extractor: {len(keys)} quarter(s), sample={SAMPLE_SIZE}/quarter, "
          f"SEED={SEED}, parts -> {args.parts_dir}", flush=True)
    t0 = time.time()
    done = skipped = 0
    for key in keys:
        states_path, static_path = part_paths(args.parts_dir, key)
        if part_ok(states_path) and part_ok(static_path):
            skipped += 1
            print(f"[{key}] SKIP (parts exist and read cleanly)", flush=True)
            continue
        d = extract_quarter(pairs[key], args.parts_dir)
        done += 1
        mbs = f"{d['perf_bytes'] / 1e6:,.0f} MB" if d["perf_bytes"] else "?"
        print(f"[{key}] qidx={d['qidx']} seed={d['seed']} "
              f"sampled={d['orig_sampled']:,} "
              f"perf_rows={d['perf_rows_scanned']:,} ({mbs}) "
              f"state_rows={d['state_rows']:,} "
              f"no_perf={d['loans_no_perf']} dups={d['dup_loan_months']} "
              f"unknown_dropped={d['rows_unknown_state_dropped']} "
              f"in {d['elapsed_s']}s", flush=True)
        print(f"        states: " + "  ".join(
            f"{k}={v:,}" for k, v in d["state_dist"].items()), flush=True)
        print(f"        terminals: " + ("  ".join(
            f"{k}={v:,}" for k, v in d["terminal_dist"].items()) or "(none)"),
            flush=True)
    print(f"\ndone: {done} extracted, {skipped} skipped, "
          f"total {time.time() - t0:,.1f}s", flush=True)


if __name__ == "__main__":
    main()
