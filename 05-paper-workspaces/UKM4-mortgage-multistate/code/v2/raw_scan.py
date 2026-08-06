"""UK-M4 protocol-v2 shared raw-file scanner for attacks A1 and A2.

Streams the licensed Freddie SFLLD monthly performance files (zip members, never
unpacked to disk), one chunk at a time, and accumulates the two aggregates the
register needs. A MUTATOR may be injected between the reader and the accumulator;
the accumulator and the verdict functions never see whether one was applied, which
is how the two positive controls run "with the attack code unchanged".

Public data only. Deterministic. SEED fixed by the caller and printed.
"""
from __future__ import annotations

import sys
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd

RESEARCH_ROOT = Path(__file__).resolve().parents[4]
SHARED_CODE = RESEARCH_ROOT / "05-paper-workspaces" / "_shared-credit-data" / "code"
FREDDIE_ROOT = RESEARCH_ROOT / "02-datasets" / "Freddie Data"
sys.path.insert(0, str(SHARED_CODE))
from gse_freddie import PERFORMANCE_COLUMNS, _open_text, discover_files  # noqa: E402

# Positional names taken from the shared adapter's own pinned layout, not typed.
C_LOAN = PERFORMANCE_COLUMNS[PERFORMANCE_COLUMNS.index("loan_sequence_number")]
C_MONTH = PERFORMANCE_COLUMNS[PERFORMANCE_COLUMNS.index("monthly_reporting_period")]
C_MOD = PERFORMANCE_COLUMNS[PERFORMANCE_COLUMNS.index("modification_flag")]
C_PDEF = PERFORMANCE_COLUMNS[PERFORMANCE_COLUMNS.index("payment_deferral_flag")]
C_BAC = PERFORMANCE_COLUMNS[PERFORMANCE_COLUMNS.index("borrower_assistance_status_code")]

USE_NAMES = [C_LOAN, C_MONTH, C_MOD, C_PDEF, C_BAC]
CHUNK = 3_000_000


def quarters() -> dict:
    return {p.key: p for p in discover_files(FREDDIE_ROOT)}


def stream(ref, chunksize: int = CHUNK):
    """Yield chunks of the five needed columns, code fields stripped/uppercased."""
    with _open_text(ref) as fh:
        reader = pd.read_csv(
            fh, sep="|", header=None, names=PERFORMANCE_COLUMNS,
            usecols=USE_NAMES, dtype=str, na_filter=False,
            chunksize=chunksize, engine="c", quoting=3,
        )
        for ch in reader:
            for c in (C_MOD, C_PDEF, C_BAC):
                ch[c] = ch[c].str.strip().str.upper()
            yield ch


def month_int(ch: pd.DataFrame) -> np.ndarray:
    m = pd.to_numeric(ch[C_MONTH], errors="coerce").to_numpy()
    return np.nan_to_num(m, nan=0.0).astype(np.int64)


def month_index(yyyymm: np.ndarray) -> np.ndarray:
    """YYYYMM -> absolute month ordinal, so +1 means the next calendar month."""
    return (yyyymm // 100) * 12 + (yyyymm % 100) - 1


# --------------------------------------------------------------------------- #
# A1 accumulator: field population by calendar month and by distinct value     #
# --------------------------------------------------------------------------- #
class A1Acc:
    def __init__(self):
        self.cells: Counter = Counter()        # (field, month, value) -> n
        self.rows_by_month: Counter = Counter()

    def add(self, ch: pd.DataFrame) -> None:
        mon = month_int(ch)
        self.rows_by_month.update(Counter(mon.tolist()))
        for field, col in (("bac", C_BAC), ("pdef", C_PDEF)):
            vals = ch[col].to_numpy()
            nz = vals != ""
            if not nz.any():
                continue
            g = pd.Series(1, index=pd.MultiIndex.from_arrays(
                [mon[nz], vals[nz]])).groupby(level=[0, 1]).size()
            for (m, v), n in g.items():
                self.cells[(field, int(m), str(v))] += int(n)

    def merge(self, other: "A1Acc") -> None:
        self.cells.update(other.cells)
        self.rows_by_month.update(other.rows_by_month)


def a1_verdict(acc: A1Acc) -> dict:
    """Registered A1 falsification condition, applied verbatim.

    OVERTURNED if n_pre > 0.001 * n_all, or n_pre > 10_000 in absolute terms.
    WEAKENED   if 0 < n_pre <= 0.001 * n_all.
    SURVIVES   if n_pre == 0 for the assistance code AND for the deferral flag.
    """
    out: dict = {}
    for field, boundary in (("bac", 201401), ("pdef", 201601)):
        rows = [(m, v, n) for (f, m, v), n in acc.cells.items() if f == field]
        n_all = sum(n for _, _, n in rows)
        n_pre = sum(n for m, _, n in rows if m < boundary)
        first_by_value: dict = {}
        for m, v, _ in sorted(rows):
            first_by_value.setdefault(v, int(m))
        pre_by_value: dict = {}
        for m, v, n in rows:
            if m < boundary:
                pre_by_value[v] = pre_by_value.get(v, 0) + int(n)
        if n_pre > 0.001 * n_all or n_pre > 10_000:
            verdict = "OVERTURNED"
        elif n_pre > 0:
            verdict = "WEAKENED"
        else:
            verdict = "SURVIVES"
        out[field] = dict(
            boundary=boundary, n_all=int(n_all), n_pre=int(n_pre),
            frac_pre=(n_pre / n_all if n_all else 0.0),
            earliest_month=min((int(m) for m, _, _ in rows), default=None),
            first_month_by_value=first_by_value,
            pre_boundary_by_value=pre_by_value,
            verdict=verdict,
        )
    order = {"SURVIVES": 0, "WEAKENED": 1, "OVERTURNED": 2}
    out["verdict"] = max((out["bac"]["verdict"], out["pdef"]["verdict"]),
                         key=lambda v: order[v])
    return out


# --------------------------------------------------------------------------- #
# A2 accumulator: consecutive runs of the current-period modification flag     #
# --------------------------------------------------------------------------- #
class A2Acc:
    """Run lengths of modification_flag == 'Y' spells with all months < cutoff.

    Flagged pre-cutoff loan-months are a small fraction of the file, so they are
    collected and the run decomposition is done once, per file, which removes any
    chunk-boundary special case.
    """

    def __init__(self, cutoff: int = 201401):
        self.cutoff = cutoff
        self._loan: list = []
        self._mi: list = []
        self.runlen_by_year: Counter = Counter()   # (year of first month, len)
        self.flagged_by_year: Counter = Counter()

    def add(self, ch: pd.DataFrame) -> None:
        mon = month_int(ch)
        sel = (ch[C_MOD].to_numpy() == "Y") & (mon < self.cutoff) & (mon > 0)
        if not sel.any():
            return
        self._loan.append(ch[C_LOAN].to_numpy()[sel])
        self._mi.append(mon[sel])
        self.flagged_by_year.update(Counter((mon[sel] // 100).tolist()))

    def close(self) -> None:
        if not self._loan:
            return
        loans = np.concatenate(self._loan)
        mon = np.concatenate(self._mi)
        self._loan, self._mi = [], []
        order = np.lexsort((mon, loans))          # stable: loan, then month
        loans, mon = loans[order], mon[order]
        mi = month_index(mon)
        new = np.ones(len(mi), dtype=bool)
        if len(mi) > 1:
            new[1:] = (loans[1:] != loans[:-1]) | (mi[1:] != mi[:-1] + 1)
        rid = np.cumsum(new) - 1
        lens = np.bincount(rid)
        start_years = (mon[new] // 100)
        for y, L in zip(start_years.tolist(), lens.tolist()):
            self.runlen_by_year[(int(y), int(L))] += 1

    def merge(self, other: "A2Acc") -> None:
        self.runlen_by_year.update(other.runlen_by_year)
        self.flagged_by_year.update(other.flagged_by_year)


def a2_verdict(acc: A2Acc, n_panel_calm: int) -> dict:
    """Registered A2 falsification condition, applied verbatim.

    OVERTURNED if R_pop >= 3, or R_pop == 2 and q >= 0.20.
    WEAKENED   if R_pop == 2 and q < 0.20.
    SURVIVES   if R_pop == 1 in every calendar year up to the cutoff.
    """
    by_year: dict[int, Counter] = {}
    for (y, L), n in acc.runlen_by_year.items():
        by_year.setdefault(int(y), Counter())[int(L)] += int(n)
    R_pop = max((L for (_, L) in acc.runlen_by_year), default=0)
    year_max = {int(y): int(max(c)) for y, c in sorted(by_year.items())}
    months_multi = sum(L * n for (_, L), n in acc.runlen_by_year.items() if L >= 2)
    months_all = sum(L * n for (_, L), n in acc.runlen_by_year.items())
    r = months_multi / months_all if months_all else 0.0
    q = float((1.0 - r) ** n_panel_calm)
    if R_pop >= 3 or (R_pop == 2 and q >= 0.20):
        verdict = "OVERTURNED"
    elif R_pop == 2:
        verdict = "WEAKENED"
    else:
        verdict = "SURVIVES"
    hist: Counter = Counter()
    for (_, L), n in acc.runlen_by_year.items():
        hist[int(L)] += int(n)
    return dict(
        R_pop=int(R_pop), max_run_by_year=year_max,
        run_rate_multi=r, q_zero=q, n_panel_calm=int(n_panel_calm),
        flagged_loan_months=int(months_all),
        months_in_multi_runs=int(months_multi),
        n_loans_with_run_ge2=int(sum(n for (_, L), n in acc.runlen_by_year.items()
                                     if L >= 2)),
        runlen_hist={str(k): int(v) for k, v in sorted(hist.items())},
        verdict=verdict,
    )
