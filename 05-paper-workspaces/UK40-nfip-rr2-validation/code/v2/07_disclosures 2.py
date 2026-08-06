"""UK-40 v2: computed disclosures that the run produced but that are NOT
verdicts.

Nothing here adjudicates a claim.  Each item is a number an attack's own
machinery produced and that it would be selection in the paper's favour to
suppress.  Patches results/v2_results.json with a `disclosures` block.
"""

import json

import numpy as np
import pandas as pd

from v2lib import PROC, PROC_V2, RESULTS

LEGACY = set("123456789") | set("ABEFGPQRSTW")
d = pd.read_parquet(PROC_V2 / "att5_claims_2015_2021.parquet")
d["dol"] = pd.to_datetime(d["dateOfLoss"], errors="coerce", utc=True
                          ).dt.tz_localize(None)
pre = d[d["dol"] < pd.Timestamp("2021-10-01")]
rm = pre["rateMethod"].astype("string").fillna("")
coded = rm.isin(list(LEGACY) + ["RE"])
by_year = {str(int(y)): round(float(100 * (g == "RE").mean()), 3)
           for y, g in rm.groupby(pre["dol"].dt.year)}
by_state = {str(s): round(float(100 * (g == "RE").mean()), 3)
            for s, g in rm.groupby(pre["state"].astype(str))}
d5 = {
  "att5_backfill_observation": {
    "what": "RE share among six-state claims whose dateOfLoss precedes "
            "2021-10-01, the published RR2.0 new-business start. Produced by "
            "ATT-5's own CONTROL-TRUE, which is a no-op on this window because "
            "the in-force RR2.0 exposure share is 0.000000 in every month "
            "before 2021-10, so the control reproduces the real data.",
    "status": "DISCLOSED DATA OBSERVATION, NOT A VERDICT. ATT-5 is "
              "INADMISSIBLE; K6 is not adjudicated here.",
    "rows_pre_reform": int(len(pre)),
    "regime_coded_pre_reform": int(coded.sum()),
    "n_RE": int((rm == "RE").sum()),
    "pct_of_all_pre_reform_rows": round(float(100 * (rm == "RE").mean()), 3),
    "pct_of_regime_coded_pre_reform": round(
        float(100 * (rm == "RE").sum() / coded.sum()), 3),
    "earliest_RE_coded_loss_date": str(pre.loc[rm == "RE", "dol"].min().date()),
    "pct_by_loss_year": by_year, "pct_by_state": by_state,
    "code_counts": {str(k): int(v) for k, v in
                    rm.replace("", "(null)").value_counts().head(12).items()}}}

# ATT-2: why the tract level of the enumerated partition space is degenerate
panel = pd.read_parquet(PROC / "panel_w1.parquet")
k = panel[panel["n_pol"] >= 20].groupby(["tract", "regime"], observed=True).size()
d5["att2_tract_level_degenerate"] = {
    "what": "At tract level a tract-by-regime cell panel holds exactly one "
            "cell per arm, so the within-arm score is constant and the "
            "weighted AUC is 0.5 for both arms by construction.",
    "max_cells_per_tract_regime": int(k.max()),
    "share_tract_regime_with_one_cell": round(float((k == 1).mean()), 4),
    "consequence": "The tract row of the ATT-2 partition table is mechanical, "
                   "not evidence. The falsification condition uses only the "
                   "state and county levels, so the verdict is unaffected."}

# ATT-1: the registered injection family is one-sided in lambda
res = json.loads((RESULTS / "v2_results.json").read_text())
cf = res["attacks"]["ATT-1"]["control_false"]
d5["att1_injection_one_sided"] = {
    "what": "The registered blend s(lambda) with lambda in [0, 1] can only "
            "raise delta-AUC above the panel's own baseline, so a target "
            "below that baseline is unreachable.",
    "control_false_baseline_delta": round(float(cf["baseline_delta"]), 4),
    "targets_unsolved": [t for t, v in cf["targets"].items()
                         if not v["solved"]],
    "control_false_se": round(float(cf["targets"]["0.1"]["se"]), 4)}

res["disclosures"] = d5
(RESULTS / "v2_results.json").write_text(json.dumps(res, indent=2, default=float))
print(json.dumps(d5, indent=1)[:2000])
print("\nresults/v2_results.json patched with disclosures")
