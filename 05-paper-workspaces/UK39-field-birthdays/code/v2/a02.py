"""A2 against C2. Confound: the 2014-01 onset is cohort seasoning.

Registered condition: OVERTURNED if n_distinct >= 2 among vintages originated
at or before 2013, or if |b| >= 1.0 months per origination year with an
interval excluding zero. WEAKENED if n_distinct = 1 and 0.25 <= |b| < 1.0.
SURVIVES if n_distinct = 1 and |b| < 0.25.
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib  # noqa: E402

FIELD = "borrower_assistance_status_code"


def mcode(yyyymm):
    y, m = divmod(int(yyyymm), 100)
    return (y - 1999) * 12 + (m - 1)


def ols_slope(x, y):
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    n = len(x)
    if n < 3 or np.allclose(x, x[0]):
        return 0.0, (0.0, 0.0)
    X = np.column_stack([np.ones(n), x])
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    resid = y - X @ beta
    dof = n - 2
    s2 = float((resid ** 2).sum()) / dof if dof > 0 else 0.0
    xtx_inv = np.linalg.pinv(X.T @ X)
    se = float(np.sqrt(max(s2 * xtx_inv[1, 1], 0.0)))
    t = 1.96 if dof > 30 else 2.2
    return float(beta[1]), (float(beta[1] - t * se), float(beta[1] + t * se))


def stats(rows):
    """rows: list of (orig_year, orig_month_code, first_month_code)."""
    if not rows:
        return {"n": 0, "n_distinct": 0, "b": 0.0, "ci": (0.0, 0.0), "ages": []}
    firsts = [r[2] for r in rows]
    b, ci = ols_slope([r[0] for r in rows], firsts)
    ages = [r[2] - r[1] for r in rows]
    return {"n": len(rows), "n_distinct": len(set(firsts)), "b": b, "ci": ci,
            "ages": ages}


def attack(vintages):
    """vintages: key -> {orig_year, orig_month_code, first_month_code or None}."""
    rows_all, rows_pre = [], []
    unpopulated = []
    for k, v in sorted(vintages.items()):
        if v["first"] is None:
            unpopulated.append(k)
            continue
        r = (v["orig_year"], v["orig_m"], v["first"])
        rows_all.append(r)
        if v["orig_year"] <= 2013:
            rows_pre.append(r)
    pre, alls = stats(rows_pre), stats(rows_all)
    b, ci = pre["b"], pre["ci"]
    excl0 = not (ci[0] <= 0.0 <= ci[1])
    if pre["n_distinct"] >= 2 or (abs(b) >= 1.0 and excl0):
        v = lib.OVERTURNED
    elif abs(b) >= 0.25:
        v = lib.WEAKENED
    else:
        v = lib.SURVIVES
    return v, {
        "pre2013": {"n_vintages": pre["n"], "n_distinct_first_months": pre["n_distinct"],
                    "b_months_per_origination_year": round(b, 4),
                    "ci95": [round(ci[0], 4), round(ci[1], 4)],
                    "interval_excludes_zero": excl0,
                    "loan_age_months_min": int(min(pre["ages"])) if pre["ages"] else None,
                    "loan_age_months_max": int(max(pre["ages"])) if pre["ages"] else None},
        "all_vintages": {"n_vintages": alls["n"],
                         "n_distinct_first_months": alls["n_distinct"],
                         "b_months_per_origination_year": round(alls["b"], 4),
                         "ci95": [round(alls["ci"][0], 4), round(alls["ci"][1], 4)],
                         "loan_age_months_min": int(min(alls["ages"])) if alls["ages"] else None,
                         "loan_age_months_max": int(max(alls["ages"])) if alls["ages"] else None},
        "vintages_without_any_population": unpopulated}


def synth(rule):
    """27 vintages, one per origination year 1999..2025, panel ends 2025-12."""
    out = {}
    end = mcode(202512)
    for y in range(1999, 2026):
        om = mcode(y * 100 + 7)
        if rule == "age60":
            f = om + 60
        else:
            f = max(om, mcode(201401))
        out[f"{y}Q3"] = {"orig_year": y, "orig_m": om,
                         "first": f if f <= end else None}
    return out


cf_v, cf_d = attack(synth("age60"))
ct_v, ct_d = attack(synth("calendar"))
print("controls:", cf_v, cf_d["pre2013"], "|", ct_v, ct_d["pre2013"], flush=True)

prep = json.loads((lib.RES / "v2_prep_freddie.json").read_text())
vint = {}
for k, fm in prep["first_populated_month_by_vintage"].items():
    y, q = int(k[:4]), int(k[5])
    om = mcode(y * 100 + (q - 1) * 3 + 1)
    f = fm.get(FIELD)
    vint[k] = {"orig_year": y, "orig_m": om,
               "first": mcode(f) if f else None}
real_v, real_d = attack(vint)
real_d["n_vintages_enumerated"] = prep["n_vintages"]
real_d["field"] = FIELD
real_d["first_populated_month_by_vintage"] = {
    k: prep["first_populated_month_by_vintage"][k].get(FIELD) for k in sorted(vint)}
lib.report("A2", "C2", cf_v, ct_v, real_d, real_v,
           {"control_false": cf_d, "control_true": ct_d})
