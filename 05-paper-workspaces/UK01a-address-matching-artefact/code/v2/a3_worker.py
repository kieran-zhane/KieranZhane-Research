#!/usr/bin/env python3
"""One A3 refit per process, so the peak memory of a fit is returned on exit.

Called by `a3_leave_self_out.fit_row`. The spec is either

    lso:<k>                    the leave-self-out screen at k, arm (ii)
    placebo:<name>:<k>:<j>     draw j of the event-count-matched placebo at k

Both are recomputed from the pipeline's own analysis sample and the same
leave-self-out counts the parent computes, with the same seeds, so a row
produced here is the row the parent's own loop would have produced. `m4`
appends it to the checkpoint before this process exits.
"""
from __future__ import annotations

import gc
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _v2common import PROC  # noqa: E402
from a3_leave_self_out import COLS, lso_counts, m4, placebo_drop  # noqa: E402


def main() -> None:
    spec = sys.argv[1]
    df = pd.read_parquet(PROC / "analysis_sample.parquet", columns=COLS)
    d = lso_counts(df)
    parts = spec.split(":")
    if parts[0] == "lso":
        k = int(parts[1])
        fl = (d["eligible"] & (d["k_others"] >= k)).to_numpy()
        del d
        gc.collect()
        r = m4(df[~fl], label=f"lso k>={k}")
    elif parts[0] == "placebo":
        nm, k, j = parts[1], int(parts[2]), int(parts[3])
        dfx, drop = placebo_drop(df, d, k, j)
        del d, df
        gc.collect()
        r = m4(dfx.drop(index=drop), label=f"placebo {nm} draw{j}")
    else:
        raise SystemExit(f"unknown spec {spec!r}")
    print(f"    worker {spec}: A={r.get('band_A_or')} F={r.get('band_F_or')} "
          f"n={r['n']:,} ev={r['events']:,}", flush=True)


if __name__ == "__main__":
    main()
