#!/usr/bin/env python3
"""A-2. The volume decomposition is not least favourable on its own base family.

OVERTURNED if any derived base yields a recovery share below 83.1 pc.
WEAKENED if the minimum lies in [83.1, 87.4). SURVIVES only if the minimum over
the derived space is 87.4 pc or above.
"""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

import v2lib as V
from v2lib import L


def e2_share(cen_sub, rates):
    """E2 template-mix HMRC share of an arbitrary census subset."""
    if len(cen_sub) == 0:
        return np.nan
    return float(cen_sub.template.map(rates).mean())


def base_space(months):
    """Derived programmatically: contiguous windows of 3, 6 and 12 months over the
    census month grid, starting on or after 2022-04, ending on or before 2024-12."""
    out = []
    for ln in (3, 6, 12):
        for i in range(len(months) - ln + 1):
            w = months[i:i + ln]
            if w[0] >= "2022-04" and w[-1] <= "2024-12":
                out.append((ln, w))
    return out


def run_attack(cen, lab, label):
    rates = {t: float(lab[lab.template == t].hmrc_v2.mean())
             for t in L.TEMPLATE_ORDER if len(lab[lab.template == t])}
    months = sorted(cen.month.unique())
    c25 = cen[cen.year == "2025"]
    tot25 = float(len(c25))
    hm25 = tot25 * e2_share(c25, rates)

    rows = []
    for ln, w in base_space(months):
        sub = cen[cen.month.isin(w)]
        if len(sub) == 0:
            continue
        ann = len(sub) * 12.0 / ln
        sh = e2_share(sub, rates)
        hm = ann * sh
        d_tot, d_hm = tot25 - ann, hm25 - hm
        if d_tot == 0:
            continue
        rows.append({"len": ln, "start": w[0], "end": w[-1],
                     "annualised_base": round(ann, 1),
                     "base_hmrc_share": round(sh, 4),
                     "delta_total": round(d_tot, 1),
                     "recovery_share": round(d_hm / d_tot, 4)})
    df = pd.DataFrame(rows)
    pos = df[df.delta_total > 0]          # a recovery share is defined on a rise
    mn = float(pos.recovery_share.min())
    win = pos.loc[pos.recovery_share.idxmin()].to_dict()
    if mn < 0.831:
        v = "OVERTURNED"
    elif mn < 0.874:
        v = "WEAKENED"
    else:
        v = "SURVIVES"
    return {"label": label, "n_bases": int(len(df)),
            "n_bases_with_positive_delta": int(len(pos)),
            "min_recovery_share": round(mn, 4),
            "winning_base": {k: (float(v2) if isinstance(v2, (int, float, np.floating))
                                 else v2) for k, v2 in win.items()},
            "quartiles": [round(float(x), 4) for x in
                          np.quantile(pos.recovery_share, [0, .25, .5, .75, 1])],
            "n_below_831": int((pos.recovery_share < 0.831).sum()),
            "n_below_874": int((pos.recovery_share < 0.874).sum()),
            "verdict": v,
            "all_bases": rows}


def synth_census(cen, mode):
    """Synthetic census on the real month grid. Every row is ChD (labelled HMRC
    rate 1.0) or BPC (labelled rate 0.0), so E2 reproduces the intended volumes."""
    months = sorted(cen.month.unique())
    recs = []
    for t, m in enumerate(months):
        if mode == "false_nonhmrc_3x":
            h, o = 100 + 2 * t, 100 + 6 * t
        else:                                   # true_flat_nonhmrc
            h, o = 50 + 5 * t, 100
        recs += [{"month": m, "year": m[:4], "template": "ChD_CompaniesCourt"}] * h
        recs += [{"month": m, "year": m[:4], "template": "BPC"}] * o
    return pd.DataFrame(recs)


def main():
    cen, lab = V.load_census(), V.load_labelled()
    res = {"attack": "A-2", "controls": {}}
    for mode, need in [("false_nonhmrc_3x", "OVERTURNED"),
                       ("true_flat_nonhmrc", "SURVIVES")]:
        r = run_attack(synth_census(cen, mode), lab, mode)
        r.pop("all_bases")
        r["required"] = need
        r["control_passes"] = bool(r["verdict"] == need)
        res["controls"][mode] = r
        print(f"CONTROL {mode:20s} min={r['min_recovery_share']:.4f} "
              f"{r['verdict']:11s} -> {'PASS' if r['control_passes'] else 'FAIL'}")
    res["admissible"] = all(c["control_passes"] for c in res["controls"].values())
    if res["admissible"]:
        r = run_attack(cen, lab, "real")
        allb = r.pop("all_bases")
        res["real"] = r
        (V.SCRATCH / "a2_bases.json").write_text(json.dumps(allb, indent=1))
        print(f"\nREAL  {r['n_bases_with_positive_delta']} bases with a rise, "
              f"min recovery share {r['min_recovery_share']:.4f}")
        print(f"      winning base {r['winning_base']['start']} to "
              f"{r['winning_base']['end']} (length {int(r['winning_base']['len'])})")
        print(f"      quartiles {r['quartiles']}  below 0.831: {r['n_below_831']}  "
              f"below 0.874: {r['n_below_874']}")
        print(f"      VERDICT {r['verdict']}")
    (V.SCRATCH / "a2.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
