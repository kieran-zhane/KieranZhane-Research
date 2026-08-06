"""A7: the shared Freddie backbone, manifest against Methods.

Registered falsification condition (ATTACK-REGISTER-V2.md, A7):
  OVERTURNED if realised sample size differs from the stated figure by > 5.0 per
    cent, OR more than 0.01 per cent of rows carry a regime inconsistent with
    their own origination year, OR any regime's realised date range crosses a
    Section 4.8 boundary.
  WEAKENED  if the size discrepancy lies in [1.0, 5.0] per cent, or any
    per-quarter count exceeds the stated cap.
  SURVIVES  if size matches within 1.0 per cent and both integrity counts zero.

Both controls run the identical check function.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import (PAPER, SEED, derive_part_files, dump, worst)  # noqa: E402


# --------------------------------------------------------------------------- #
# Stated figures parsed from the manuscript, not transcribed                   #
# --------------------------------------------------------------------------- #
def parse_manuscript_claims() -> dict:
    t = (PAPER / "manuscript/MANUSCRIPT.md").read_text()
    m = re.search(r"at most ([\d,]+) loans per origination quarter", t)
    cap = int(m.group(1).replace(",", ""))
    m = re.search(r"roughly ([\d.]+) million loans", t)
    stated_size = int(float(m.group(1)) * 1_000_000)
    # Section 4.8 regime year bins, parsed from the taxonomy sentence.
    sec = t.split("### 4.8 The regime taxonomy")[1].split("###")[0]
    bins = {}
    for name, lo, hi in re.findall(r"\((\w+), (\d{4}) to (\d{4})\)", sec):
        bins[name] = (int(lo), int(hi))
    for name, lo, hi in re.findall(r"\((\w+), (\d{4}) to (\d{4}) origination vintages", sec):
        bins[name] = (int(lo), int(hi))
    for name, yr in re.findall(r"\((\w+), (\d{4})\)", sec):
        bins.setdefault(name, (int(yr), int(yr)))
    return {"per_quarter_cap": cap, "stated_size": stated_size, "regime_year_bins": bins}


# --------------------------------------------------------------------------- #
# The check itself: identical code path for real run and both controls         #
# --------------------------------------------------------------------------- #
def a7_check(files, stated_size: int, cap: int, bins: dict,
             regime_rotate_frac: float = 0.0, seed: int = SEED) -> dict:
    rows_by_q, defaults_by_q, frames = {}, {}, []
    for p in files:
        d = pd.read_parquet(p, columns=["default", "date", "regime",
                                        "orig_year", "orig_quarter"])
        q = p.stem
        rows_by_q[q] = int(len(d))
        defaults_by_q[q] = int(d["default"].sum())
        d["part"] = q
        frames.append(d)
    df = pd.concat(frames, ignore_index=True)
    df["reg"] = df["regime"].astype(str)

    if regime_rotate_frac > 0:
        rng = np.random.default_rng(seed)
        cats = sorted(df["reg"].unique())
        idx = rng.choice(len(df), size=int(round(regime_rotate_frac * len(df))),
                         replace=False)
        nxt = {c: cats[(i + 1) % len(cats)] for i, c in enumerate(cats)}
        df.loc[df.index[idx], "reg"] = df.loc[df.index[idx], "reg"].map(nxt)

    n = int(len(df))
    size_pct = 100.0 * abs(n - stated_size) / stated_size

    # regime vs the bin of its own origination year
    def bin_of(yr):
        for name, (lo, hi) in bins.items():
            if lo <= yr <= hi:
                return name
        return None
    exp = df["orig_year"].map(bin_of)
    bad_regime = int((exp.notna() & (exp != df["reg"])).sum())
    bad_regime_pct = 100.0 * bad_regime / n

    # origination date inside its own part file's nominal quarter
    pq = df["part"].str.extract(r"(\d{4})Q(\d)").astype(int)
    exp_q = pq[0] * 10 + pq[1]
    got_q = df["orig_year"] * 10 + df["orig_quarter"]
    bad_quarter = int((exp_q.values != got_q.values).sum())

    # realised date range per regime against the Section 4.8 boundaries
    crossings = {}
    for r, g in df.groupby("reg"):
        lo, hi = bins.get(r, (None, None))
        y0, y1 = int(g["orig_year"].min()), int(g["orig_year"].max())
        crossings[r] = {"years": [y0, y1], "bin": [lo, hi],
                        "crosses": bool(lo is None or y0 < lo or y1 > hi)}
    any_cross = any(v["crosses"] for v in crossings.values())
    over_cap = {q: c for q, c in rows_by_q.items() if c > cap}

    v = []
    if size_pct > 5.0 or bad_regime_pct > 0.01 or any_cross:
        v.append("OVERTURNED")
    if 1.0 <= size_pct <= 5.0 or over_cap:
        v.append("WEAKENED")
    if size_pct < 1.0 and bad_regime == 0 and bad_quarter == 0 and not any_cross:
        v.append("SURVIVES")
    if not v:
        v.append("WEAKENED")
    return {"n_files": len(files), "rows": n, "stated_size": stated_size,
            "size_pct_diff": size_pct, "defaults": int(df["default"].sum()),
            "per_quarter_cap": cap, "quarters_over_cap": len(over_cap),
            "min_rows_per_quarter": min(rows_by_q.values()),
            "max_rows_per_quarter": max(rows_by_q.values()),
            "bad_regime_rows": bad_regime, "bad_regime_pct": bad_regime_pct,
            "bad_quarter_rows": bad_quarter, "regime_ranges": crossings,
            "any_regime_crosses_bin": any_cross, "verdict": worst(v)}


def main():
    claims = parse_manuscript_claims()
    files = derive_part_files()
    cap, bins = claims["per_quarter_cap"], claims["regime_year_bins"]
    self_size = sum(len(pd.read_parquet(p, columns=["date"])) for p in files)

    out = {"claims_parsed": claims, "self_computed_size": self_size, "controls": {}}

    # CONTROL, CLAIM TRUE: stated size computed from the files, untouched regime.
    out["controls"]["claim_true"] = a7_check(files, self_size, cap, bins)
    # CONTROL, CLAIM FALSE (a): 20 quarter files removed.
    out["controls"]["claim_false_20q_removed"] = a7_check(files[:-20], self_size, cap, bins)
    # CONTROL, CLAIM FALSE (b): 1 per cent of regime values rotated.
    out["controls"]["claim_false_regime_rotated"] = a7_check(
        files, self_size, cap, bins, regime_rotate_frac=0.01)

    ok_true = out["controls"]["claim_true"]["verdict"] == "SURVIVES"
    ok_false = (out["controls"]["claim_false_20q_removed"]["verdict"] == "OVERTURNED"
                and out["controls"]["claim_false_regime_rotated"]["verdict"] == "OVERTURNED")
    out["admissible"] = bool(ok_true and ok_false)

    if out["admissible"]:
        out["real"] = a7_check(files, claims["stated_size"], cap, bins)
    else:
        out["real"] = None
    dump("a7", out)
    print(f"A7 admissible={out['admissible']} "
          f"true={out['controls']['claim_true']['verdict']} "
          f"false20q={out['controls']['claim_false_20q_removed']['verdict']} "
          f"falserot={out['controls']['claim_false_regime_rotated']['verdict']}")
    if out["real"]:
        r = out["real"]
        print(f"  REAL rows={r['rows']:,} stated={r['stated_size']:,} "
              f"diff={r['size_pct_diff']:.2f}%  badregime={r['bad_regime_rows']} "
              f"badquarter={r['bad_quarter_rows']} cross={r['any_regime_crosses_bin']} "
              f"-> {r['verdict']}")


if __name__ == "__main__":
    main()
