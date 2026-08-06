"""A7. The moneyness range and the weight behind its endpoints.

Falsification condition (A7): the range as a statement about the template is
OVERTURNED if it falls below GBP 100.13/MWh at any threshold at or below
500 GWh; WEAKENED if it falls below GBP 120.15/MWh at 250 GWh.

Controls: a synthetic 2025 cross-section with a 1 GWh outlier endpoint (must
OVERTURN by the 5 GWh threshold); one whose cells all exceed 1,000 GWh with
gaps spanning +130 to -3 (must SURVIVE at every threshold at or below 1,000).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from common import ANL, SEED, jdump

THRESHOLDS = [0, 1, 5, 10, 50, 100, 250, 500, 1000, 2500]
OVERTURN_BELOW, WEAKEN_BELOW = 100.13, 120.15


def ranges(cells: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for v in THRESHOLDS:
        q = cells[cells["gen_GWh"] >= v]
        if len(q) < 2:
            rows.append(dict(threshold_GWh=v, n_cells=len(q), rng=np.nan,
                             hi_cell=None, lo_cell=None))
            continue
        hi = q.loc[q["gap"].idxmax()]
        lo = q.loc[q["gap"].idxmin()]
        rows.append(dict(threshold_GWh=v, n_cells=int(len(q)),
                         rng=float(hi["gap"] - lo["gap"]),
                         hi_cell=f"{hi['label']} {hi['gap']:.2f} ({hi['gen_GWh']:.1f} GWh)",
                         lo_cell=f"{lo['label']} {lo['gap']:.2f} ({lo['gen_GWh']:.1f} GWh)"))
    return pd.DataFrame(rows)


def verdict(t: pd.DataFrame) -> str:
    le500 = t[(t["threshold_GWh"] <= 500) & t["rng"].notna()]
    if (le500["rng"] < OVERTURN_BELOW).any():
        return "OVERTURNED"
    r250 = t.loc[t["threshold_GWh"] == 250, "rng"]
    if len(r250) and np.isfinite(r250.iloc[0]) and r250.iloc[0] < WEAKEN_BELOW:
        return "WEAKENED"
    return "SURVIVES"


def main() -> dict:
    # ---- controls first ------------------------------------------------------
    cf = pd.DataFrame([dict(label=f"R{i}", gen_GWh=2000.0, gap=10.0) for i in range(4)]
                      + [dict(label="THIN", gen_GWh=1.0, gap=-100.0)])
    tf = ranges(cf)
    f_by5 = tf[(tf["threshold_GWh"] <= 5) & tf["rng"].notna()]["rng"].min()
    f_verdict = verdict(tf)
    ct = pd.DataFrame([dict(label="A", gen_GWh=11000.0, gap=130.0),
                       dict(label="B", gen_GWh=5000.0, gap=60.0),
                       dict(label="C", gen_GWh=1200.0, gap=-3.0)])
    tt = ranges(ct)
    t_verdict = verdict(tt)
    ctl = dict(claim_false_range_at_5GWh=float(f_by5), claim_false_verdict=f_verdict,
               claim_false_pass=bool(f_verdict == "OVERTURNED"),
               claim_true_ranges=[float(x) for x in tt["rng"].dropna()],
               claim_true_verdict=t_verdict, claim_true_pass=bool(t_verdict == "SURVIVES"))
    admissible = bool(ctl["claim_false_pass"] and ctl["claim_true_pass"])
    out = dict(attack="A7", seed=SEED, controls=ctl, admissible=admissible)
    if not admissible:
        out["verdict"] = "INADMISSIBLE"
        return out

    # ---- real attack ---------------------------------------------------------
    rs = pd.read_csv(ANL / "realized_strike_vs_reference.csv")
    c = rs[rs["year"] == 2025].rename(columns={"topup_gap_GBP_MWh": "gap",
                                               "Allocation_round": "label"})
    c = c[["label", "gen_GWh", "gap"]].copy()
    t = ranges(c)
    gwsd = float(np.sqrt(np.average((c["gap"] - np.average(c["gap"], weights=c["gen_GWh"])) ** 2,
                                    weights=c["gen_GWh"])))
    out.update(cells_2025=c.to_dict("records"), by_threshold=t.to_dict("records"),
               reported_range=133.50, gen_weighted_sd_gap=gwsd, verdict=verdict(t))
    return out


if __name__ == "__main__":
    import json
    print(json.dumps(jdump(main()), indent=1)[:5000])
