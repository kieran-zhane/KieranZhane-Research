"""UK-41: the vintage displacement audit on the closure outcome.

The closure margin is dated from a single SIRENE stock vintage, 2026-07-01. Every
window label in the envelope ('post', 'post_1yr', 'post_ext') is therefore also a
label on that one vintage's recording state, and any statement about a period is
partly a statement about the vintage. This script measures the two things that
make the confound concrete rather than rhetorical:

  (1) the annual volume of recorded establishment closures in the frozen panel,
      including the truncated 2026 stub that runs only to the vintage; and
  (2) the 31 December bulk-dating convention, which SIRENE uses to date a large
      and highly variable share of closures onto the last day of the year.

Neither is a verdict. Both are printed because the closure margin's envelope is
widest exactly where these two things move, and a reader is entitled to see them.

Deterministic, stdlib plus numpy and pyarrow, no network. Writes
results/v2/vintage.json.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pyarrow.parquet as pq

HERE = Path(__file__).resolve().parent
WS = HERE.parents[1]
sys.path.insert(0, str(WS / "code"))

from uk41_lib import PANEL, date_i  # noqa: E402

VINTAGE = "2026-07-01"
cl = pq.read_table(PANEL / "universe.parquet", columns=["closure_days"]) \
    .column("closure_days").to_numpy()
live = cl[cl < 2_000_000_000]

out = {"sirene_stock_vintage": VINTAGE,
       "panel_rows": int(len(cl)),
       "rows_with_a_recorded_closure": int(len(live)),
       "last_recorded_closure_day_index": int(live.max()),
       "closures_by_year": {}, "december_closures_by_year": {},
       "closures_on_31_december_by_year": {}, "share_on_31_december": {}}

for y in range(2021, 2027):
    a, b = date_i(f"{y}-01-01"), date_i(f"{y}-12-31")
    n = int(((cl >= a) & (cl <= b)).sum())
    dec = int(((cl >= date_i(f"{y}-12-01")) & (cl <= b)).sum())
    d31 = int((cl == b).sum())
    out["closures_by_year"][str(y)] = n
    out["december_closures_by_year"][str(y)] = dec
    out["closures_on_31_december_by_year"][str(y)] = d31
    out["share_on_31_december"][str(y)] = round(d31 / n, 6) if n else None

out["note_2026_is_truncated"] = (
    "the 2026 count runs only to the 2026-07-01 stock vintage and is not a "
    "calendar year")
out["max_31_december_count"] = max(out["closures_on_31_december_by_year"].values())
out["min_31_december_count"] = min(
    v for k, v in out["closures_on_31_december_by_year"].items() if k != "2026")

(WS / "results" / "v2" / "vintage.json").write_text(json.dumps(out, indent=2))
print(json.dumps(out, indent=2))
print("\nwrote results/v2/vintage.json")
