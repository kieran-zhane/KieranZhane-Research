"""Regenerate the stratified sample WITH diagnostics (default_period etc.), so the
modelling can build a fixed-horizon default label (censoring-safe across vintages).

The first foundation pass wrote keep_diagnostics=False samples (ever-default only).
This overwrites each quarter's sample parquet with the richer frame. Resumable /
incremental: a quarter whose parquet already carries 'default_period' is skipped, so
re-running after the COVID (2020/2021) years land processes only the new quarters.

Run (background):  ../.venv/bin/python regen_rich_sample.py
"""
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.parquet as pq

ROOT = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research")
CODE = ROOT / "05-paper-workspaces/_shared-credit-data/code"
sys.path.insert(0, str(CODE))
import gse_freddie as g  # noqa: E402

RAW = ROOT / "02-datasets/Freddie Data"
SAMPLE_DIR = ROOT / "05-paper-workspaces/_shared-credit-data/data/processed/freddie_sample_parts"
N_PER_Q = 50_000
SEED = 0

quarters = g.discover_files(RAW)
rng = np.random.default_rng(SEED)
t_all = time.time()
for i, q in enumerate(quarters):
    out = SAMPLE_DIR / f"{q.key}.parquet"
    if out.exists():
        try:
            if "default_period" in pq.read_schema(out).names:
                print(f"[{i + 1}/{len(quarters)}] {q.key} already rich, skip", flush=True)
                continue
        except Exception:
            pass
    t = time.time()
    o = g.read_origination(q.origination)
    p = g.read_performance(q.performance)
    frame = g.build_modelling_frame(o, p, keep_diagnostics=True)
    n = len(frame)
    k = min(n, N_PER_Q)
    idx = np.sort(rng.choice(n, size=k, replace=False))
    frame.iloc[idx].to_parquet(out, index=False)
    print(f"[{i + 1}/{len(quarters)}] {q.key} n={n:,} -> sample {k:,} "
          f"cols={frame.shape[1]} ({round(time.time() - t, 1)}s)", flush=True)
    del o, p, frame

print(f"DONE rich-sample regen in {round((time.time() - t_all) / 60, 1)} min", flush=True)
