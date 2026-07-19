"""Foundation build for the methods trio on real Freddie SFLLD data.

Streams every downloaded quarter once (one quarter in memory at a time), and:
  1. records the FULL-POPULATION per-vintage loan count + default rate (the
     authoritative macro table) -> data/processed/freddie_vintage_summary.csv;
  2. writes a fixed stratified SAMPLE (<= N_PER_Q loans/quarter, seeded) as a
     per-quarter parquet under data/processed/freddie_sample_parts/ for the
     compute-heavy conformal / model / XAI experiments.

Both outputs live under a gitignored data/processed/ dir; licensed GSE rows are
never committed. Resumable: quarters already in the summary CSV are skipped.

Run (background):  ../.venv/bin/python build_freddie_foundation.py
"""
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research")
CODE = ROOT / "05-paper-workspaces/_shared-credit-data/code"
sys.path.insert(0, str(CODE))
import gse_freddie as g  # noqa: E402

RAW = ROOT / "02-datasets/Freddie Data"
OUT = ROOT / "05-paper-workspaces/_shared-credit-data/data/processed"
SAMPLE_DIR = OUT / "freddie_sample_parts"
SUMMARY = OUT / "freddie_vintage_summary.csv"
SAMPLE_DIR.mkdir(parents=True, exist_ok=True)

N_PER_Q = 50_000     # stratified sample cap per origination quarter
SEED = 0

quarters = g.discover_files(RAW)
print(f"discovered {len(quarters)} quarters: {quarters[0].key} .. {quarters[-1].key}",
      flush=True)

done: set[str] = set()
rows: list[dict] = []
if SUMMARY.exists():
    prev = pd.read_csv(SUMMARY)
    rows = prev.to_dict("records")
    done = set(prev["key"].astype(str))
    print(f"resuming: {len(done)} quarters already summarised", flush=True)

rng = np.random.default_rng(SEED)
t_all = time.time()
for i, q in enumerate(quarters):
    if q.key in done:
        continue
    t = time.time()
    o = g.read_origination(q.origination)
    p = g.read_performance(q.performance)
    frame = g.build_modelling_frame(o, p, keep_diagnostics=True)   # rich sample
    n = len(frame)
    nd = int(frame[g.DEFAULT_COL].sum())
    regime = str(g.assign_regime(pd.Series([int(q.key[:4])]))[0])   # from vintage key
    rows.append({"key": q.key, "regime": regime, "n": n, "n_default": nd,
                 "rate": (nd / n) if n else np.nan, "secs": round(time.time() - t, 1)})
    pd.DataFrame(rows).to_csv(SUMMARY, index=False)  # incremental / resumable

    k = min(n, N_PER_Q)
    idx = np.sort(rng.choice(n, size=k, replace=False))
    frame.iloc[idx].to_parquet(SAMPLE_DIR / f"{q.key}.parquet", index=False)

    print(f"[{i + 1}/{len(quarters)}] {q.key} {regime:<16} "
          f"n={n:>8,} def={ (nd/n if n else 0):.3%}  ({rows[-1]['secs']}s)", flush=True)
    del o, p, frame

# regime-level rollup on the FULL population. Recompute regime from the vintage key
# for ALL rows (robust: the old iloc[0] label mislabelled 2005Q2), and rewrite.
summ = pd.DataFrame(rows)
summ["regime"] = [str(g.assign_regime(pd.Series([int(str(k)[:4])]))[0]) for k in summ["key"]]
summ.to_csv(SUMMARY, index=False)
roll = (summ.groupby("regime")
        .apply(lambda d: pd.Series({"loans": d["n"].sum(),
                                    "defaults": d["n_default"].sum(),
                                    "default_rate": d["n_default"].sum() / d["n"].sum()}))
        .reset_index())
roll.to_csv(OUT / "freddie_regime_summary.csv", index=False)
print("\n=== FULL-POPULATION DEFAULT RATE BY REGIME ===", flush=True)
print(roll.to_string(index=False), flush=True)
print(f"\nDONE in {round((time.time() - t_all) / 60, 1)} min. "
      f"sample parts -> {SAMPLE_DIR}", flush=True)
