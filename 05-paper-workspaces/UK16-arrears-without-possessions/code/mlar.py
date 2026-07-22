"""Shared MLAR table 1.7 reader for UK16.

Every UK16 script that touches MLAR table 1.7 imports this module. It exists
because of a measured parsing fault recorded at Stage-0: the FCA publishes some
cells with a footnote marker glued to the number, for example the regulated
arrears-stock cell at 2015 Q1 stored as the string `(a)      131507`. A plain
pd.to_numeric returns NaN and a nan_to_num sum then reports the cell as zero,
understating that quarter's arrears stock by 62 per cent (78,754 against the
true 210,261). Any code that reads this workbook without stripping markers is
wrong, silently.

Table 1.7 has a rigid structure that this module exploits rather than assumes,
and verifies on load:

  section A  Residential loans to individuals: Regulated
  section B  Residential loans to individuals: Non-regulated
  section C  Residential loans to individuals: All (Regulated and Non-regulated)

Each section carries the same 36 numbered items. The item map below is read off
the workbook's own label column and is checked against the published labels at
import time, so a change of layout in a future MLAR vintage raises rather than
silently mis-keys.

Item numbers used by UK16:
   1 new arrears cases in quarter, number of loan accounts (the entry FLOW)
   5 arrears cases at end of quarter, number of loan accounts (the STOCK)
   6 of which per cent with a temporary concession
   7 of which per cent with a formal arrangement
   8 of which per cent with no concession or arrangement
  21-26 arrears cases by severity band as per cent of total number of loans
        (1.5<2.5, 2.5<5.0, 5.0<7.5, 7.5<10, 10+, In possession)
  27 total of 21-26; 28 total excluding the 1.5<2.5 band
  29 new possessions in quarter; 30 possession sales; 31 possession stock
  35 loan book, number of loan accounts
  36 loan book, balances outstanding, £m

Measured fact that the item map makes visible and that every downstream
denominator must respect: item 5 (arrears cases at end of quarter) EQUALS
item 27 times item 35, and item 27 is the sum of items 21 to 26 INCLUDING the
in-possession line. The published arrears-case count therefore contains cases
already in possession.
"""

import re
from pathlib import Path

import numpy as np
import pandas as pd

WS = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
          "Summer 2026 Research/05-paper-workspaces/UK16-arrears-without-possessions")
RAW = WS / "data" / "raw"
RESULTS = WS / "results"
PROC = WS / "data" / "processed"

_FOOTNOTE = re.compile(r"^\s*\((?:[a-z]|r|p)\)\s*")
_SECTION = re.compile(r"^\s*([ABC])(\s*\(cont\.\))?\s*$")

BANDS = {21: "1.5-2.5", 22: "2.5-5.0", 23: "5.0-7.5", 24: "7.5-10",
         25: "10+", 26: "in_possession"}

# labels the item map must reproduce, checked at load (substring, lowercased)
_EXPECT = {1: "number of loan accounts", 5: "number of loan accounts",
           6: "temporary concession", 7: "formal arrangement",
           21: "1.5 < 2.5", 22: "2.5 < 5.0", 23: "5.0 < 7.5",
           24: "7.5 < 10", 25: "10 % or more", 26: "in possession",
           27: "total", 28: "total (exc",
           29: "new possessions in quarter",
           30: "possession sales in quarter",
           31: "stocks of possessions at end quarter",
           35: "loan book: number of loan accounts",
           36: "loan book: balances outstanding"}


class MLAR17:
    """Table 1.7 as a (section, item) -> quarterly numpy array map."""

    def __init__(self, path=None):
        self.path = Path(path) if path else (
            RAW / "mlar-statistics-detailed-long-run.xlsx")
        t = pd.read_excel(self.path, sheet_name="1.7", header=None)
        self.raw = t

        years = t.iloc[11].ffill()
        quarters = t.iloc[12]
        qcols, qlabels = [], []
        for j in range(t.shape[1]):
            q = quarters.iloc[j]
            if isinstance(q, str) and q.strip().startswith("Q"):
                try:
                    qlabels.append(f"{int(years.iloc[j])}{q.strip()}")
                    qcols.append(j)
                except (TypeError, ValueError):
                    pass
        self.qcols = qcols
        self.q = qlabels
        self.qi = {lab: k for k, lab in enumerate(qlabels)}
        self.recovered = []          # (row, quarter, raw string) for every fix

        # walk the sheet, tracking the current section letter
        self.rowmap = {}             # (section, item) -> row index
        self.labels = {}             # (section, item) -> published label
        section = None
        for i in range(len(t)):
            v0 = t.iloc[i, 0]
            if isinstance(v0, str) and _SECTION.match(v0):
                section = _SECTION.match(v0).group(1)
                continue
            if section is None:
                continue
            try:
                item = int(float(str(v0)))
            except (TypeError, ValueError):
                continue
            if not 1 <= item <= 36:
                continue
            lab = t.iloc[i, 2]          # column 2 carries the item label
            if not isinstance(lab, str):
                continue
            key = (section, item)
            if key in self.rowmap:       # first occurrence wins
                continue
            self.rowmap[key] = i
            self.labels[key] = lab.strip()

        missing = [(s, it) for s in "ABC" for it in _EXPECT
                   if (s, it) not in self.rowmap]
        if missing:
            raise RuntimeError(f"MLAR 1.7 item map incomplete: {missing}")
        for s in "ABC":
            for it in _EXPECT:
                got = self.labels[(s, it)].lower()
                if _EXPECT[it] not in got:
                    raise RuntimeError(
                        f"MLAR 1.7 label drift at {(s, it)}: expected "
                        f"'{_EXPECT[it]}' inside '{got}'")

        self._cache = {}

    # ------------------------------------------------------------------ rows
    def _row_values(self, i):
        vals = np.full(len(self.qcols), np.nan)
        for k, c in enumerate(self.qcols):
            v = self.raw.iloc[i, c]
            if isinstance(v, str):
                s = v.strip()
                if s in {"-", "..", ""}:
                    continue
                stripped = _FOOTNOTE.sub("", s).replace(",", "")
                num = pd.to_numeric(stripped, errors="coerce")
                if pd.notna(num):
                    if stripped != s:
                        self.recovered.append((int(i), self.q[k], s))
                    vals[k] = float(num)
            else:
                num = pd.to_numeric(v, errors="coerce")
                if pd.notna(num):
                    vals[k] = float(num)
        return vals

    def item(self, section, number):
        """Quarterly series for (section, item number) as a pandas Series."""
        key = (section, number)
        if key not in self._cache:
            self._cache[key] = pd.Series(
                self._row_values(self.rowmap[key]), index=self.q,
                name=f"{section}{number}")
        return self._cache[key]

    # -------------------------------------------------------------- helpers
    def year_sum(self, s, year, require_full=True):
        keys = [f"{year}Q{n}" for n in (1, 2, 3, 4) if f"{year}Q{n}" in self.qi]
        if require_full and len(keys) < 4:
            return np.nan
        v = s[keys]
        return np.nan if v.isna().any() else float(v.sum())

    def year_mean(self, s, year, require_full=True):
        keys = [f"{year}Q{n}" for n in (1, 2, 3, 4) if f"{year}Q{n}" in self.qi]
        if require_full and len(keys) < 4:
            return np.nan
        v = s[keys]
        return np.nan if v.isna().any() else float(v.mean())

    def band_counts(self, section, band_item):
        """Arrears cases in a severity band, as a count of loan accounts."""
        return (self.item(section, band_item) / 100.0
                * self.item(section, 35))

    def section_check(self, number, atol=1.0):
        """A + B must equal the published C total for a count item."""
        a, b, c = (self.item("A", number), self.item("B", number),
                   self.item("C", number))
        d = (a + b - c).abs()
        ok = bool((d.dropna() <= atol).all())
        worst = float(d.max()) if d.notna().any() else float("nan")
        bad = [q for q in self.q if pd.notna(d[q]) and d[q] > atol]
        return {"ok": ok, "max_abs_diff": worst, "quarters_failing": bad}


def load():
    return MLAR17()


def qlab(year, q):
    return f"{year}Q{q}"
