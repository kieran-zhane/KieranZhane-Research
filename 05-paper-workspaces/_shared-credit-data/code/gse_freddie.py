"""
gse_freddie.py — ingestion adapter: Freddie Mac Single-Family Loan-Level
Dataset (SFLLD) -> the shared conformal-credit modelling frame.

WHAT THIS IS
============
A user licenses and downloads Freddie Mac's SFLLD (registration-walled — see
``../docs/DATA-ACCESS.md``). This module turns that raw download into the
*data-adapter contract* the rest of ``code/`` speaks (see ``README.md`` and
``data.py``): a DataFrame of numeric origination features (X) + a binary
``default`` label (D) + a ``regime``/``date`` column mapped to the macro
taxonomy in ``splits.py``. It ALSO emits discrete-time person-period rows for
the survival arm (``survival.py`` contract).

Nothing here downloads anything or touches an account. The parser is pinned to
Freddie's PUBLIC published file layout (General User Guide, January 2026) and is
exercised end-to-end against a small synthetic fixture in ``tests/``. On the
first REAL run it MUST be validated against Freddie's own sample file — see the
checklist in ``GSE_INGEST_README.md``.

LICENCE DISCIPLINE
==================
GSE loan-level rows may NEVER be committed or redistributed (Freddie Terms of
Use). The expected input directory ``../data/raw/gse-freddie/`` is gitignored.
This module reads that data locally and emits an in-memory modelling frame; it
never writes raw rows anywhere tracked.

PINNED LAYOUT FACTS (source: Freddie Mac SFLLD General User Guide, Jan 2026,
https://www.freddiemac.com/research/datasets/sf-loanlevel-dataset ; file-layout
xlsx https://www.freddiemac.com/fmac-resources/research/pdf/file_layout.xlsx)
-----------------------------------------------------------------------------
* Delimiter: pipe ``|``. Header record removed from ALL files; column order is
  fixed (this module supplies the names).
* Standard dataset naming:
    origination : historical_data_YYYYQn.txt        (32 fields)
    performance : historical_data_time_YYYYQn.txt   (32 fields)
    zipped as   : historical_data_YYYYQn.zip (contains both)
  Non-Standard: historical_data_excl_[time_]YYYYQn.txt ; Sample:
  sample_orig_YYYY.txt / sample_svcg_YYYY.txt inside sample_YYYY.zip.
* Origination key fields: Loan Sequence Number (pos 20, "PYYQnXXXXXXX", encodes
  origination year+quarter), First Payment Date (pos 2, YYYYMM).
* Performance key fields: Loan Sequence Number (pos 1), Monthly Reporting Period
  (pos 2, YYYYMM), Current Loan Delinquency Status (pos 4), Zero Balance Code
  (pos 9), Zero Balance Effective Date (pos 10).

STANDARD DEFAULT DEFINITION (documented, D)
-------------------------------------------
A loan is coded ``default = 1`` iff it EVER experiences a credit event:
  (a) D180 — Current Loan Delinquency Status reaches >= 6 at any performance
      month. Freddie's own FAQ (Jan 2026, Q51) states verbatim that
      "a Current Loan Delinquency Status of 6 would indicate the loan to be
      between D180 and D210", i.e. status 6 = 180-209 days delinquent under the
      MBA method, so status >= 6 == ever 180+ days past due; OR
  (b) a credit-event Zero Balance Code at termination in
      ``DEFAULT_ZB_CODES`` (default {'02','03','09'} = Third-Party Sale, Short
      Sale/Charge-Off, REO Disposition — Freddie FAQ Q58/Q59 groups 02/03/09 as
      the loss/disposition codes). ``'RA'`` (REO Acquisition) in the delinquency
      field also counts as a credit event.
Everything else (still performing, voluntary prepay ZB '01', matured,
whole-loan sale '15', RPL securitization '16') is ``default = 0``.

NOTE on code '06': the task brief mentions "03/06/09"; **'06' is NOT a Freddie
SFLLD code** (Freddie uses '96' for defect/repurchase-prior-to-termination;
'06' is the Fannie Mae "Repurchase" convention). It is therefore not in the
Freddie default set. If you additionally want repurchases-as-default, add '96';
if you reuse this logic for a Fannie frame, add '06'. All configurable below.
"""
from __future__ import annotations

import io
import re
import zipfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable, Optional, Sequence, Union

import numpy as np
import pandas as pd

# Canonical target/regime/date column names — imported so this frame is a
# byte-for-byte drop-in for data.frame_to_xy / splits.regime_ordered_split.
try:  # normal in-package use (code/ on sys.path)
    from data import DATE_COL, DEFAULT_COL, REGIME_COL
except Exception:  # pragma: no cover - standalone fallback
    DEFAULT_COL, REGIME_COL, DATE_COL = "default", "regime", "date"

DELIMITER = "|"

# Default input location (gitignored). Callers may override.
DEFAULT_RAW_DIR = (
    Path(__file__).resolve().parent.parent / "data" / "raw" / "gse-freddie"
)

# --------------------------------------------------------------------------- #
# 1. Pinned column layouts (Freddie SFLLD General User Guide, January 2026)   #
#    Order is load-bearing: the files carry NO header, positions are fixed.   #
# --------------------------------------------------------------------------- #
ORIGINATION_COLUMNS: list[str] = [
    "credit_score",                     # 1
    "first_payment_date",               # 2   YYYYMM
    "first_time_homebuyer_flag",        # 3
    "maturity_date",                    # 4   YYYYMM
    "msa",                              # 5
    "mi_pct",                           # 6
    "number_of_units",                  # 7
    "occupancy_status",                 # 8
    "original_cltv",                    # 9
    "original_dti",                     # 10
    "original_upb",                     # 11
    "original_ltv",                     # 12
    "original_interest_rate",           # 13
    "channel",                          # 14
    "ppm_flag",                         # 15
    "amortization_type",                # 16
    "property_state",                   # 17
    "property_type",                    # 18
    "postal_code",                      # 19
    "loan_sequence_number",             # 20
    "loan_purpose",                     # 21
    "original_loan_term",               # 22
    "number_of_borrowers",              # 23
    "seller_name",                      # 24
    "servicer_name",                    # 25
    "super_conforming_flag",            # 26
    "pre_relief_refinance_loan_seq_num",# 27
    "program_indicator",                # 28  (Special Eligibility Program)
    "relief_refinance_indicator",       # 29
    "property_valuation_method",        # 30
    "interest_only_indicator",          # 31
    "mi_cancellation_indicator",        # 32
]

PERFORMANCE_COLUMNS: list[str] = [
    "loan_sequence_number",             # 1
    "monthly_reporting_period",         # 2   YYYYMM
    "current_actual_upb",               # 3
    "current_loan_delinquency_status",  # 4   0,1,2,...,'RA'
    "loan_age",                         # 5
    "remaining_months_to_legal_maturity",# 6
    "defect_settlement_date",           # 7
    "modification_flag",                # 8
    "zero_balance_code",                # 9
    "zero_balance_effective_date",      # 10  YYYYMM
    "current_interest_rate",            # 11
    "current_non_interest_bearing_upb", # 12
    "ddlpi",                            # 13  Due Date of Last Paid Installment
    "mi_recoveries",                    # 14
    "net_sale_proceeds",                # 15
    "non_mi_recoveries",                # 16
    "total_expenses",                   # 17
    "legal_costs",                      # 18
    "maintenance_preservation_costs",   # 19
    "taxes_and_insurance",              # 20
    "miscellaneous_expenses",           # 21
    "actual_loss_calculation",          # 22
    "cumulative_modification_cost",     # 23
    "interest_rate_step_indicator",     # 24
    "payment_deferral_flag",            # 25
    "estimated_loan_to_value",          # 26  (ELTV)
    "zero_balance_removal_upb",         # 27
    "delinquent_accrued_interest",      # 28
    "delinquency_due_to_disaster",      # 29
    "borrower_assistance_status_code",  # 30
    "current_month_modification_cost",  # 31
    "interest_bearing_upb",             # 32
]

N_ORIG_COLS = len(ORIGINATION_COLUMNS)   # 32
N_PERF_COLS = len(PERFORMANCE_COLUMNS)   # 32

# --------------------------------------------------------------------------- #
# 2. Default / regime configuration (all documented, all overridable)         #
# --------------------------------------------------------------------------- #
D180_STATUS = 6            # CLDS >= 6  <=>  ever 180+ days delinquent (FAQ Q51)
REO_ACQUISITION_TOKEN = "RA"   # delinquency-field code for REO Acquisition
# Credit-event zero-balance codes that count as default (Freddie FAQ Q58/Q59
# group 02/03/09/15 as loss/disposition codes; 15 whole-loan sale is NOT a
# default, so it is excluded). Add '96' to treat repurchase/defect as default.
DEFAULT_ZB_CODES: frozenset[str] = frozenset({"02", "03", "09"})

# Numeric sentinels ("Not Available") per the layout -> mapped to NaN so they
# never enter a model as real numbers.
ORIG_NUMERIC_SENTINELS: dict[str, set[float]] = {
    "credit_score": {9999},
    "mi_pct": {999},
    "number_of_units": {99},
    "occupancy_status": set(),
    "original_cltv": {999},
    "original_dti": {999},
    "original_ltv": {999},
    "original_loan_term": set(),
    "number_of_borrowers": {99},
    "original_upb": set(),
    "original_interest_rate": set(),
}

# Numeric origination features selected into X by default. These are exactly the
# numeric columns the layout defines at origination; keeping non-feature numerics
# (year/quarter/postal/msa) OUT of the frame lets data.frame_to_xy auto-select
# this set unchanged.
DEFAULT_NUMERIC_FEATURES: list[str] = [
    "credit_score",
    "mi_pct",
    "number_of_units",
    "original_cltv",
    "original_dti",
    "original_upb",
    "original_ltv",
    "original_interest_rate",
    "original_loan_term",
    "number_of_borrowers",
]

# Categorical origination fields kept alongside (as strings) for optional
# Mondrian / fairness grouping and one-hot encoding by the caller. They are
# NON-numeric, so data.frame_to_xy ignores them automatically.
DEFAULT_CATEGORICAL_FIELDS: list[str] = [
    "first_time_homebuyer_flag",
    "occupancy_status",
    "channel",
    "property_state",
    "property_type",
    "loan_purpose",
    "amortization_type",
]

# Regime taxonomy (splits.py) keyed on ORIGINATION YEAR of the loan's vintage.
# These macro windows are an ANALYST CHOICE (Freddie does not publish regimes);
# they mirror the paper's three named regimes plus surrounding calm eras.
# Rationale: GFC crisis vintages 2005-2008 (NBER recession Dec-2007->Jun-2009,
# but the heavily-defaulting *origination cohorts* are 2005-2008); COVID +
# CARES-Act forbearance 2020-2021; Fed rate-hiking cycle from Mar-2022 -> 2024.
# Each tuple is (start_year, end_year_inclusive, regime_name).
DEFAULT_REGIME_BINS: list[tuple[int, int, str]] = [
    (1999, 2004, "pre_gfc"),
    (2005, 2008, "gfc"),
    (2009, 2019, "post_gfc_calm"),
    (2020, 2021, "covid_forbearance"),
    (2022, 2024, "rate_shock"),
    (2025, 2100, "post_rate_shock"),
]


# --------------------------------------------------------------------------- #
# 3. File discovery                                                           #
# --------------------------------------------------------------------------- #
FileRef = Union[Path, tuple[Path, str]]  # a .txt path, or (zip_path, member)

_PERF_RE = re.compile(
    r"(?:historical_data(?:_excl)?_time_|sample_svcg_)(\d{4}(?:Q[1-4])?)",
    re.IGNORECASE,
)
_ORIG_RE = re.compile(
    r"(?:historical_data(?:_excl)?_|sample_orig_)(\d{4}(?:Q[1-4])?)",
    re.IGNORECASE,
)


@dataclass
class QuarterFiles:
    """One origination-quarter's paired files (either may live inside a zip)."""
    key: str                 # e.g. "2005Q1" or "2005" (sample by year)
    origination: FileRef
    performance: FileRef

    def describe(self) -> str:
        def _s(r: FileRef) -> str:
            return f"{r[0].name}:{r[1]}" if isinstance(r, tuple) else r.name
        return f"{self.key}: orig={_s(self.origination)} perf={_s(self.performance)}"


def _classify(name: str) -> Optional[tuple[str, str]]:
    """Return ('perf'|'orig', key) for a file/member name, else None.

    Performance is tested first because time files also contain the
    'historical_data' prefix that the origination pattern matches.
    """
    m = _PERF_RE.search(name)
    if m:
        return "perf", m.group(1).upper()
    m = _ORIG_RE.search(name)
    if m:
        return "orig", m.group(1).upper()
    return None


def discover_files(raw_dir: Union[str, Path] = DEFAULT_RAW_DIR) -> list[QuarterFiles]:
    """Find and pair the SFLLD origination/performance files under ``raw_dir``.

    Handles: loose ``.txt`` files, per-quarter Standard ``.zip`` archives, the
    ``sample_YYYY.zip`` archives, and Non-Standard (``_excl``) files. Files are
    paired by their origination-quarter (or sample year) key.

    Raises ``FileNotFoundError`` if the directory is missing or nothing matches.
    """
    raw_dir = Path(raw_dir)
    if not raw_dir.exists():
        raise FileNotFoundError(
            f"SFLLD directory not found: {raw_dir}\n"
            "Place your licensed Freddie download here (this path is gitignored). "
            "See GSE_INGEST_README.md."
        )

    orig: dict[str, FileRef] = {}
    perf: dict[str, FileRef] = {}

    for p in sorted(raw_dir.rglob("*")):
        if p.is_dir():
            continue
        suffix = p.suffix.lower()
        if suffix == ".zip":
            try:
                with zipfile.ZipFile(p) as zf:
                    members = zf.namelist()
            except zipfile.BadZipFile:
                continue
            for member in members:
                base = Path(member).name
                kind = _classify(base)
                if kind is None:
                    continue
                role, key = kind
                (orig if role == "orig" else perf)[key] = (p, member)
        elif suffix == ".txt":
            kind = _classify(p.name)
            if kind is None:
                continue
            role, key = kind
            (orig if role == "orig" else perf)[key] = p

    keys = sorted(set(orig) & set(perf))
    unpaired = (set(orig) ^ set(perf))
    if not keys:
        raise FileNotFoundError(
            f"No paired SFLLD origination/performance files under {raw_dir}. "
            f"Found orig keys={sorted(orig)}, perf keys={sorted(perf)}."
        )
    out = [QuarterFiles(k, orig[k], perf[k]) for k in keys]
    if unpaired:
        # Not fatal, but worth surfacing (e.g. an orig file whose perf is absent).
        out_keys = ", ".join(sorted(unpaired))
        import warnings
        warnings.warn(f"SFLLD files without a matching pair (skipped): {out_keys}")
    return out


def _open_text(ref: FileRef) -> io.TextIOBase:
    """Open a FileRef (plain path or zip member) as a UTF-8 text stream."""
    if isinstance(ref, tuple):
        zip_path, member = ref
        zf = zipfile.ZipFile(zip_path)
        return io.TextIOWrapper(zf.open(member, "r"), encoding="utf-8", newline="")
    return open(ref, "r", encoding="utf-8", newline="")


# --------------------------------------------------------------------------- #
# 4. Raw parsers                                                              #
# --------------------------------------------------------------------------- #
_HEADER_HINTS = ("credit score", "loan sequence", "monthly reporting",
                 "credit_score", "loan_sequence")


def _read_pipe(ref: FileRef, columns: list[str], *, expect: str,
               usecols: Optional[Sequence[str]] = None) -> pd.DataFrame:
    """Read a headerless pipe-delimited SFLLD file into a string DataFrame.

    Reads everything as ``str`` (blank -> "") so sentinel handling and numeric
    coercion are explicit downstream. Sniffs for (and skips) a stray header row,
    and validates the column count against the pinned layout. ``usecols`` (a
    subset of ``columns``) limits parsing to the needed fields — essential at
    GSE scale, where a single quarter's performance file is ~10M rows.

    Uses the fast C parser (single-character literal separator) and peeks the
    first line via a fresh open rather than ``seek(0)`` — zip member streams are
    not reliably seekable.
    """
    with _open_text(ref) as fh:
        first = fh.readline()
    if first == "":
        return pd.DataFrame(columns=list(usecols) if usecols is not None else columns)
    n_fields = first.count(DELIMITER) + 1
    if n_fields != len(columns):
        raise ValueError(
            f"{expect} file has {n_fields} pipe-delimited fields; the pinned "
            f"layout expects {len(columns)}. This usually means a legacy "
            f"layout or a changed release — re-pin the columns before use "
            f"(ref: {ref}). First line:\n{first[:200]}"
        )
    has_header = any(h in first.lower() for h in _HEADER_HINTS)
    with _open_text(ref) as fh:
        df = pd.read_csv(
            fh,
            sep=DELIMITER,          # single literal char -> fast C engine
            header=None,
            names=columns,
            usecols=list(usecols) if usecols is not None else None,
            dtype=str,
            keep_default_na=False,
            na_filter=False,
            skiprows=1 if has_header else 0,
        )
    # normalise: strip whitespace, blanks -> NA (only the retained columns)
    for c in df.columns:
        df[c] = df[c].str.strip()
    df = df.replace("", pd.NA)
    return df


def read_origination(ref: FileRef) -> pd.DataFrame:
    """Parse one origination file -> typed DataFrame (32 columns).

    Numeric fields are coerced to float with layout sentinels ('Not Available')
    mapped to NaN; date fields (YYYYMM) to nullable Int; the rest stay string.
    """
    df = _read_pipe(ref, ORIGINATION_COLUMNS, expect="origination")
    numeric = ["credit_score", "mi_pct", "number_of_units", "original_cltv",
               "original_dti", "original_upb", "original_ltv",
               "original_interest_rate", "original_loan_term",
               "number_of_borrowers", "msa", "postal_code"]
    for c in numeric:
        s = pd.to_numeric(df[c], errors="coerce").astype(float)
        for sent in ORIG_NUMERIC_SENTINELS.get(c, set()):
            s = s.mask(s == sent)
        df[c] = s
    for c in ("first_payment_date", "maturity_date"):
        df[c] = pd.to_numeric(df[c], errors="coerce").astype("Int64")
    return df


# The only performance columns the default-label builder needs. Reading just
# these (of 32) is the difference between a ~10M-row quarter fitting in memory
# quickly and not. Callers wanting the full record can pass usecols=None.
PERF_LABEL_COLUMNS: list[str] = [
    "loan_sequence_number",
    "monthly_reporting_period",
    "current_loan_delinquency_status",
    "zero_balance_code",
]


def read_performance(ref: FileRef, *,
                     usecols: Optional[Sequence[str]] = PERF_LABEL_COLUMNS
                     ) -> pd.DataFrame:
    """Parse one monthly-performance file -> typed DataFrame.

    Delinquency status is kept RAW (string) because it carries non-numeric codes
    ('RA' = REO Acquisition, and legacy 'XX'/space for unknown); numeric parsing
    is done in the label builder. Reporting/effective dates -> nullable Int. By
    default only the label-relevant columns (``PERF_LABEL_COLUMNS``) are read;
    pass ``usecols=None`` for the full 32-column record. Coercions are guarded on
    column presence so any usecols subset works.
    """
    df = _read_pipe(ref, PERFORMANCE_COLUMNS, expect="performance", usecols=usecols)
    for c in ("monthly_reporting_period", "zero_balance_effective_date",
              "loan_age", "ddlpi", "defect_settlement_date"):
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce").astype("Int64")
    if "current_actual_upb" in df.columns:
        df["current_actual_upb"] = pd.to_numeric(df["current_actual_upb"],
                                                 errors="coerce")
    # keep zero_balance_code as a zero-padded 2-char string ('9' -> '09'); NA stays
    if "zero_balance_code" in df.columns:
        zb = df["zero_balance_code"]
        df["zero_balance_code"] = zb.where(zb.isna(), zb.astype("string").str.zfill(2))
    return df


# --------------------------------------------------------------------------- #
# 5. Default label from performance history                                   #
# --------------------------------------------------------------------------- #
def _clds_numeric(status: pd.Series) -> pd.Series:
    """Map Current Loan Delinquency Status to a numeric severity.

    Numeric strings -> their int; 'RA' (REO Acquisition) -> a large sentinel so
    it trips the D180 test; unknown/space/'XX' -> NaN.
    """
    s = status.astype("string").str.strip().str.upper()
    num = pd.to_numeric(s, errors="coerce")
    num = num.mask(s == REO_ACQUISITION_TOKEN, 999.0)
    return num


def compute_default_labels(
    perf: pd.DataFrame,
    *,
    d180_status: int = D180_STATUS,
    zb_codes: Iterable[str] = DEFAULT_ZB_CODES,
) -> pd.DataFrame:
    """Reduce monthly performance to ONE row per loan with the default label.

    Returns a DataFrame indexed by ``loan_sequence_number`` with columns:
      default            : int {0,1} per the standard definition
      ever_d180          : bool, reached CLDS >= d180_status (incl. 'RA')
      credit_event_zb    : bool, terminated with a ZB code in ``zb_codes``
      default_period     : Int64 YYYYMM of the FIRST credit-event month (NA if
                           never defaulted) — earliest of D180 month / ZB month
      first_reporting    : Int64 YYYYMM of earliest performance record
      last_reporting     : Int64 YYYYMM of latest performance record
      terminal_zb        : the terminal zero-balance code (string, may be NA)
    """
    zb_codes = frozenset(str(z).zfill(2) for z in zb_codes)
    p = perf.copy()
    p["_clds"] = _clds_numeric(p["current_loan_delinquency_status"])
    p["_mrp"] = p["monthly_reporting_period"]

    g = p.groupby("loan_sequence_number", sort=False)

    ever_d180 = g["_clds"].max().ge(d180_status).fillna(False)

    # month at which each condition first fires
    d180_month = (p.loc[p["_clds"] >= d180_status]
                  .groupby("loan_sequence_number")["_mrp"].min())
    is_ce_zb = p["zero_balance_code"].isin(zb_codes)
    zb_month = (p.loc[is_ce_zb]
                .groupby("loan_sequence_number")["_mrp"].min())
    # vectorised (was a per-group Python .apply — prohibitive at ~10M rows/quarter)
    credit_event_zb = is_ce_zb.groupby(p["loan_sequence_number"], sort=False).any()

    # terminal ZB = the (single) non-null zero-balance code on the loan. A loan has
    # at most one zero-balance event, so last-of-non-null is unambiguous.
    terminal_zb = (p.loc[p["zero_balance_code"].notna()]
                   .groupby("loan_sequence_number")["zero_balance_code"].last())

    out = pd.DataFrame(index=g.size().index)
    out["ever_d180"] = ever_d180.reindex(out.index).fillna(False)
    out["credit_event_zb"] = credit_event_zb.reindex(out.index).fillna(False)
    out["default"] = (out["ever_d180"] | out["credit_event_zb"]).astype(int)

    dm = d180_month.reindex(out.index)
    zm = zb_month.reindex(out.index)
    out["default_period"] = (pd.concat([dm, zm], axis=1).min(axis=1)
                             .astype("Int64"))
    out["first_reporting"] = g["_mrp"].min().reindex(out.index).astype("Int64")
    out["last_reporting"] = g["_mrp"].max().reindex(out.index).astype("Int64")
    out["terminal_zb"] = terminal_zb.reindex(out.index)
    return out


# --------------------------------------------------------------------------- #
# 6. Regime / date from the origination vintage                               #
# --------------------------------------------------------------------------- #
_SEQ_RE = re.compile(r"^[A-Z](\d{2})Q([1-4])", re.IGNORECASE)


def origination_year_quarter(
    loan_seq: pd.Series, first_payment_date: Optional[pd.Series] = None
) -> pd.DataFrame:
    """Derive (orig_year, orig_quarter) from the Loan Sequence Number.

    The seq number 'PYYQnXXXXXXX' encodes the origination year+quarter and is
    Freddie's own vintage key (the files are named by it). Falls back to the
    First Payment Date year when the seq number cannot be parsed. YY pivots at
    99: 99->1999, 00..98->2000..2098 (SFLLD begins 1999).
    """
    yy = loan_seq.astype("string").str.extract(_SEQ_RE, expand=True)
    year = pd.to_numeric(yy[0], errors="coerce")
    quarter = pd.to_numeric(yy[1], errors="coerce")
    year = year.where(year.isna(), np.where(year >= 99, 1900 + year, 2000 + year))

    if first_payment_date is not None:
        fpd = pd.to_numeric(first_payment_date, errors="coerce")
        fpd_year = (fpd // 100).where(fpd.notna())
        fpd_q = (((fpd % 100 - 1) // 3) + 1).where(fpd.notna())
        year = year.fillna(fpd_year)
        quarter = quarter.fillna(fpd_q)

    return pd.DataFrame({
        "orig_year": year.astype("Int64"),
        "orig_quarter": quarter.astype("Int64"),
    }, index=loan_seq.index)


def assign_regime(
    orig_year: pd.Series,
    regime_bins: Sequence[tuple[int, int, str]] = DEFAULT_REGIME_BINS,
) -> pd.Series:
    """Map origination year -> ordered categorical regime label (splits.py)."""
    year = pd.to_numeric(orig_year, errors="coerce")
    labels = pd.Series(pd.NA, index=year.index, dtype="object")
    for lo, hi, name in regime_bins:
        labels = labels.mask((year >= lo) & (year <= hi), name)
    ordered = [name for _, _, name in regime_bins]
    return pd.Categorical(labels, categories=ordered, ordered=True)


def _orig_date_yyyymm(orig_year: pd.Series, orig_quarter: pd.Series) -> pd.Series:
    """A sortable integer origination date: YYYYMM at the quarter's first month."""
    y = pd.to_numeric(orig_year, errors="coerce")
    q = pd.to_numeric(orig_quarter, errors="coerce")
    month = (q - 1) * 3 + 1                       # Q1->1, Q2->4, Q3->7, Q4->10
    return (y * 100 + month).astype("Int64")


# --------------------------------------------------------------------------- #
# 7. Loan-level modelling frame  (the data-adapter contract)                  #
# --------------------------------------------------------------------------- #
def build_modelling_frame(
    orig: pd.DataFrame,
    perf: pd.DataFrame,
    *,
    numeric_features: Sequence[str] = DEFAULT_NUMERIC_FEATURES,
    categorical_fields: Sequence[str] = DEFAULT_CATEGORICAL_FIELDS,
    regime_bins: Sequence[tuple[int, int, str]] = DEFAULT_REGIME_BINS,
    zb_codes: Iterable[str] = DEFAULT_ZB_CODES,
    d180_status: int = D180_STATUS,
    keep_diagnostics: bool = False,
) -> pd.DataFrame:
    """Join origination + performance into the shared modelling frame.

    Output columns (see README 'Data-adapter contract'):
      * numeric feature columns (X)  -> exactly ``numeric_features``
      * ``default``                  -> binary D (standard definition)
      * ``regime``                   -> ordered categorical (splits.py taxonomy)
      * ``date``                     -> sortable Int origination YYYYMM
      * ``loan_sequence_number``     -> string id (non-numeric; ignored by X)
      * categorical extras (strings) -> for Mondrian / fairness grouping
      * (if keep_diagnostics) ever_d180, credit_event_zb, default_period, ...

    ``data.frame_to_xy(frame)`` auto-selects exactly ``numeric_features`` because
    every other column is either reserved (default/regime/date) or non-numeric.

    Loans present in origination but absent from performance are DROPPED (no
    observable outcome), with a warning.
    """
    orig = orig.drop_duplicates("loan_sequence_number", keep="last").copy()
    labels = compute_default_labels(perf, d180_status=d180_status, zb_codes=zb_codes)

    frame = orig.set_index("loan_sequence_number")
    matched = frame.index.intersection(labels.index)
    missing = frame.index.difference(labels.index)
    if len(missing):
        import warnings
        warnings.warn(
            f"{len(missing)} origination loans have no performance rows; dropped."
        )
    frame = frame.loc[matched]
    labels = labels.loc[matched]

    yq = origination_year_quarter(
        pd.Series(frame.index, index=frame.index),
        frame["first_payment_date"],
    )

    out = pd.DataFrame(index=frame.index)
    for c in numeric_features:
        if c not in frame.columns:
            raise KeyError(f"numeric feature {c!r} not in origination layout")
        out[c] = pd.to_numeric(frame[c], errors="coerce").astype(float)
    for c in categorical_fields:
        if c in frame.columns:
            out[c] = frame[c].astype("string")

    out[DEFAULT_COL] = labels["default"].astype(int).to_numpy()
    date_series = _orig_date_yyyymm(yq["orig_year"], yq["orig_quarter"])
    if date_series.isna().any():
        # keep NA-bearing dates as nullable Int (unparseable vintages)
        out[DATE_COL] = date_series.to_numpy()
    else:
        # plain int64 so splits.regime_ordered_split's `dates < boundary` is clean
        out[DATE_COL] = date_series.astype("int64").to_numpy()
    out[REGIME_COL] = assign_regime(yq["orig_year"], regime_bins)

    if keep_diagnostics:
        out["orig_year"] = yq["orig_year"].to_numpy()
        out["orig_quarter"] = yq["orig_quarter"].to_numpy()
        for c in ("ever_d180", "credit_event_zb", "default_period",
                  "terminal_zb", "first_reporting", "last_reporting"):
            out[c] = labels[c].to_numpy()

    out = out.reset_index()  # loan_sequence_number back to a column (string)
    return out


# --------------------------------------------------------------------------- #
# 8. Discrete-time person-period frame  (survival.py contract)                #
# --------------------------------------------------------------------------- #
def _yyyymm_diff(a: pd.Series, b: pd.Series) -> pd.Series:
    """Whole-month difference a - b for YYYYMM integers."""
    a = pd.to_numeric(a, errors="coerce")
    b = pd.to_numeric(b, errors="coerce")
    return (a // 100 - b // 100) * 12 + (a % 100 - b % 100)


def build_person_period_frame(
    orig: pd.DataFrame,
    perf: pd.DataFrame,
    *,
    period_months: int = 12,
    horizon: Optional[int] = None,
    numeric_features: Sequence[str] = DEFAULT_NUMERIC_FEATURES,
    regime_bins: Sequence[tuple[int, int, str]] = DEFAULT_REGIME_BINS,
    zb_codes: Iterable[str] = DEFAULT_ZB_CODES,
    d180_status: int = D180_STATUS,
) -> dict:
    """Expand to discrete-time person-period rows for the survival arm.

    One row per (loan, period) for every period the loan is AT RISK (alive at the
    period's start). ``period`` = floor(months_since_origination / period_months)
    (default 12 -> loan-YEARS). ``event`` = 1 in the period the loan first hits a
    credit event (D180 or a credit-event ZB), 0 otherwise; NO rows after the event
    (the loan leaves the risk set). Non-defaulters are right-censored at their
    last observed period.

    Mirrors ``survival.generate_survival_panel``'s return shape so it is a
    drop-in for ``PooledLogisticHazard`` / ``ConformalLifetimePD``:
      {
        "person_period": long df [loan_id, period, event, <features>, regime, date],
        "loans"        : per-loan df [loan_id, lifetime_default, default_period_idx,
                                      last_period, <features>, regime, date],
        "feature_names": list[str],
        "horizon"      : int,
      }
    ``PooledLogisticHazard(horizon=H).fit(pp[feature_names], pp['period'],
    pp['event'])`` then trains directly; ``loans['lifetime_default']`` is the
    realised multi-period indicator ``ConformalLifetimePD`` calibrates on.
    """
    # loan-level frame gives features + regime + date + default + default_period
    loanframe = build_modelling_frame(
        orig, perf, numeric_features=numeric_features, categorical_fields=(),
        regime_bins=regime_bins, zb_codes=zb_codes, d180_status=d180_status,
        keep_diagnostics=True,
    ).set_index("loan_sequence_number")

    # origination month per loan (for months-since-origination)
    orig_month = _orig_date_yyyymm(loanframe["orig_year"], loanframe["orig_quarter"])

    # per-loan last observed month & default month
    last_month = loanframe["last_reporting"]
    default_month = loanframe["default_period"]

    def _period_of(month: pd.Series) -> pd.Series:
        return (_yyyymm_diff(month, orig_month) // period_months)

    last_period = _period_of(last_month).clip(lower=0)
    default_period_idx = _period_of(default_month)

    if horizon is None:
        H = int(pd.to_numeric(last_period, errors="coerce").max()) + 1
    else:
        H = int(horizon)
        last_period = last_period.clip(upper=H - 1)
        default_period_idx = default_period_idx.clip(upper=H - 1)

    feats = list(numeric_features)
    pp_rows = []
    loan_rows = []
    for lid, row in loanframe.iterrows():
        is_def = int(row[DEFAULT_COL]) == 1
        dpi = default_period_idx.get(lid, pd.NA)
        lp = last_period.get(lid, 0)
        lp = 0 if pd.isna(lp) else int(lp)
        if is_def and not pd.isna(dpi):
            end = int(dpi)
        else:
            end = lp
            is_def = False  # censored if no usable default period
        end = max(end, 0)
        if horizon is not None:
            end = min(end, H - 1)

        fvals = {f: (float(row[f]) if pd.notna(row[f]) else np.nan) for f in feats}
        for t in range(0, end + 1):
            rec = {"loan_id": lid, "period": t,
                   "event": 1 if (is_def and t == end) else 0}
            rec.update(fvals)
            rec[REGIME_COL] = row[REGIME_COL]
            rec[DATE_COL] = row[DATE_COL]
            pp_rows.append(rec)

        lrec = {"loan_id": lid,
                "lifetime_default": 1 if is_def else 0,
                "default_period_idx": end if is_def else pd.NA,
                "last_period": end}
        lrec.update(fvals)
        lrec[REGIME_COL] = row[REGIME_COL]
        lrec[DATE_COL] = row[DATE_COL]
        loan_rows.append(lrec)

    pp = pd.DataFrame(pp_rows)
    loans = pd.DataFrame(loan_rows)
    if not pp.empty:
        pp[REGIME_COL] = pd.Categorical(
            pp[REGIME_COL], categories=[n for _, _, n in regime_bins], ordered=True)
    return {"person_period": pp, "loans": loans,
            "feature_names": feats, "horizon": H}


# --------------------------------------------------------------------------- #
# 9. End-to-end convenience loader                                            #
# --------------------------------------------------------------------------- #
def load_freddie_frame(
    raw_dir: Union[str, Path] = DEFAULT_RAW_DIR,
    *,
    person_period: bool = False,
    **kwargs,
):
    """Discover -> parse -> build. The one call a downstream paper makes.

    ``person_period=False`` (default) returns the loan-level modelling frame
    (the data-adapter contract). ``person_period=True`` returns the survival
    dict from ``build_person_period_frame``. Extra kwargs pass through to the
    builder (e.g. ``regime_bins=``, ``zb_codes=``, ``period_months=``).

    Reduces ONE quarter at a time (a quarter's ~10M-row performance file is read,
    collapsed to loan-level, then freed) so peak memory stays bounded to a single
    quarter rather than the whole multi-billion-row dataset.
    """
    quarters = discover_files(raw_dir)
    if not quarters:
        raise FileNotFoundError(f"No SFLLD quarters discovered under {raw_dir}.")

    if person_period:
        dicts = []
        for q in quarters:
            o = read_origination(q.origination)
            p = read_performance(q.performance)
            dicts.append(build_person_period_frame(o, p, **kwargs))
            del o, p
        horizon = max(d["horizon"] for d in dicts)
        return {
            "person_period": pd.concat([d["person_period"] for d in dicts],
                                       ignore_index=True),
            "loans": pd.concat([d["loans"] for d in dicts], ignore_index=True),
            "feature_names": dicts[0]["feature_names"],
            "horizon": horizon,
        }

    parts = []
    for q in quarters:
        o = read_origination(q.origination)
        p = read_performance(q.performance)
        parts.append(build_modelling_frame(o, p, **kwargs))
        del o, p
    return pd.concat(parts, ignore_index=True)


__all__ = [
    "ORIGINATION_COLUMNS", "PERFORMANCE_COLUMNS", "DELIMITER",
    "DEFAULT_ZB_CODES", "D180_STATUS", "DEFAULT_REGIME_BINS",
    "DEFAULT_NUMERIC_FEATURES", "DEFAULT_CATEGORICAL_FIELDS",
    "discover_files", "read_origination", "read_performance",
    "compute_default_labels", "origination_year_quarter", "assign_regime",
    "build_modelling_frame", "build_person_period_frame", "load_freddie_frame",
    "QuarterFiles",
]
