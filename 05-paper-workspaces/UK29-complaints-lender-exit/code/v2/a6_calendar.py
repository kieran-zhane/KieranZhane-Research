"""A6 limb 2 with the positive control the register omits.

The register gives A6 one control (CONTROL-F perturbs manuscript numbers),
which exercises the numeric matcher only. The calendar limb therefore had no
control and could not be adjudicated. This adds the missing pair:

  CONTROL-F  one event's h = 4 window end is moved forward 12 months, so the
             minimum gap is below 24 by construction; the check must fire.
  CONTROL-T  the panel unmodified; the check must not fire, and the h = 0 gaps
             must reproduce Table 1 of the manuscript exactly.

Recomputed from cc_panel.csv (end_year, end_month, months) and the roster exit
years. No stored gap value is read.
"""

import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import v2lib as V  # noqa: E402

OUT = os.path.join(V.RESULTS, "v2_a6_calendar.json")

# Table 1 of manuscript/MANUSCRIPT.md, "Months to exit year" column, read off
# the published table. Used only as a cross-check on the recomputation.
TABLE1_H0 = {"wonga": 1, "casheuronet": 1, "instant cash loans": 1,
             "curo transatlantic": 1, "elevate credit": 1, "myjar": 5,
             "provident personal credit": 1, "active securities": 22,
             "amigo": 4, "morses club": 5, "oakam": 19, "bamboo": 1}


def gaps(cc, shift_key=None, shift_months=0):
    ev, exrows, post = V.build_events(cc)
    out = {}
    for k, v in ev.items():
        pre = v["pre_indices"]
        ey = v["exit_year"]
        row = {}
        for h in (0, 4):
            if len(pre) <= h:
                continue
            i = int(pre[-1 - h])
            y, m = cc.at[i, "end_year"], cc.at[i, "end_month"]
            src = "window"
            if not np.isfinite(y) or not np.isfinite(m):
                y, m = V.L.nominal_end(cc.at[i, "period"])
                src = "nominal_period_end"
            y, m = int(y), int(m)
            if shift_key == k and h == 4:
                t = y * 12 + m + shift_months
                y, m = (t - 1) // 12, (t - 1) % 12 + 1
            row[f"h{h}"] = {"gap": (ey - y) * 12 + (1 - m),
                            "end": f"{y}-{m:02d}", "src": src,
                            "period": cc.at[i, "period"],
                            "months": float(cc.at[i, "months"])}
        out[k] = row
    return out


def min_h4(g):
    return min(v["h4"]["gap"] for v in g.values() if "h4" in v)


def main():
    cc = V.load_panel()
    g = gaps(cc)
    m4 = min_h4(g)
    h0 = {k: v["h0"]["gap"] for k, v in g.items()}
    t1_ok = all(h0.get(k) == v for k, v in TABLE1_H0.items())
    mism = {k: (h0.get(k), v) for k, v in TABLE1_H0.items() if h0.get(k) != v}

    # CONTROL-F. Two builds are reported. The fixed 12-month displacement does
    # NOT make the claim false for the two events whose h = 4 gap already
    # exceeds 36 months, so it is not a valid false case for them; the second
    # build displaces each event by exactly enough to put its own gap at 23
    # months, which is false by construction for every event.
    firing12 = 0
    firing23 = 0
    keys = sorted(k for k, v in g.items() if "h4" in v)
    for k in keys:
        if min_h4(gaps(cc, shift_key=k, shift_months=12)) < 24:
            firing12 += 1
        need = g[k]["h4"]["gap"] - 23
        if min_h4(gaps(cc, shift_key=k, shift_months=need)) < 24:
            firing23 += 1
    firing = firing23
    print(f"CONTROL-F(a) fixed 12-month displacement: fires on {firing12}/"
          f"{len(keys)} (invalid for the two long-gap events)")
    print(f"CONTROL-F(b) displacement to a 23-month gap: fires on {firing23}/"
          f"{len(keys)} (need {len(keys)}/{len(keys)})")
    print(f"CONTROL-T: unmodified panel min h=4 gap {m4} months, fires "
          f"{m4 < 24}; Table 1 h=0 reproduces exactly: {t1_ok} {mism}")

    v4 = sorted(v["h4"]["gap"] for v in g.values() if "h4" in v)
    verdict = "OVERTURNED" if m4 < 24 else "SURVIVES"
    out = {"min_h4_gap_months": int(m4), "h4_gaps_sorted": v4,
           "h4_range": [int(v4[0]), int(v4[-1])],
           "h0_gaps": h0, "table1_h0_reproduces": bool(t1_ok),
           "table1_mismatches": mism,
           "control_F_fires_fixed_12m": firing12,
           "control_F_fires_to_23m": firing23,
           "control_F_need": len(keys),
           "control_T_fires": bool(m4 < 24),
           "admissible": bool(firing23 == len(keys)),
           "verdict_C7_at_least_two_years": verdict,
           "per_event": g}
    print(f"h=4 gap range {v4[0]} to {v4[-1]} months; C7 -> {verdict}")
    with open(OUT, "w") as fh:
        json.dump(out, fh, indent=2, default=str)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
