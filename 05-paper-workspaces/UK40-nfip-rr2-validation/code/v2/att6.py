"""ATT-6, for K1: is `RE` the whole of Risk Rating 2.0?

Enumerate every rateMethod value present in the pulled six-state policy rows,
with its first effective month holding at least 1,000 rows and its share of the
2023 and 2024 effective cohorts, and flag candidate unmarked RR2.0 codes and
candidate surviving-legacy anomalies.  OVERTURNED if {RE} and {RE} union
{candidates} differ by more than 2.0 per cent of 2022-cohort policies, or if any
surviving-legacy anomaly is flagged; SURVIVES if the difference is at or below
0.5 per cent and none is flagged.
"""

import numpy as np
import pandas as pd

from v2lib import PROC, SEED

LEGACY = set("123456789") | set("ABEFGPQRSTW")
RR2 = "RE"
ROW_FLOOR = 1000
NEW_CODE_SHARE = 0.005   # 0.5 per cent of the 2023 effective cohort
LEGACY_ANOM_SHARE = 0.010  # 1.0 per cent of the 2024 effective cohort
REFORM_MONTH = "2021-10"


def load_pol():
    parts = []
    for p in sorted(PROC.glob("pol_*.parquet")):
        d = pd.read_parquet(p, columns=["propertyState", "rateMethod",
                                        "policyEffectiveDate"])
        parts.append(d)
    d = pd.concat(parts, ignore_index=True)
    eff = pd.to_datetime(d["policyEffectiveDate"], errors="coerce", utc=True
                         ).dt.tz_localize(None)
    d["eff"] = eff
    d["ym"] = eff.dt.to_period("M").astype(str)
    d["rm"] = d["rateMethod"].astype("string").fillna("(null)")
    return d[d["eff"].notna()].reset_index(drop=True)


def load_clm_months():
    parts = [pd.read_parquet(p, columns=["rateMethod", "dateOfLoss"])
             for p in sorted(PROC.glob("clm_*.parquet"))]
    c = pd.concat(parts, ignore_index=True)
    dol = pd.to_datetime(c["dateOfLoss"], errors="coerce", utc=True
                         ).dt.tz_localize(None)
    c["ym"] = dol.dt.to_period("M").astype(str)
    c["rm"] = c["rateMethod"].astype("string").fillna("(null)")
    return c[dol.notna()]


def enumerate_codes(d, c):
    """Steps 1 to 3: value list read from the data, never written down."""
    y23 = d[d["eff"].dt.year == 2023]
    y24 = d[d["eff"].dt.year == 2024]
    n23, n24 = len(y23), len(y24)
    s23 = y23["rm"].value_counts()
    s24 = y24["rm"].value_counts()
    clm_by = c.groupby("rm").size()
    tab = {}
    for v, g in d.groupby("rm"):
        by_m = g.groupby("ym").size().sort_index()
        big = by_m[by_m >= ROW_FLOOR]
        first_big = str(big.index[0]) if len(big) else None
        tab[str(v)] = {
            "policy_rows": int(len(g)),
            "first_month_any": str(by_m.index[0]),
            "first_month_ge_1000": first_big,
            "share_2023_cohort": float(s23.get(v, 0) / n23) if n23 else None,
            "share_2024_cohort": float(s24.get(v, 0) / n24) if n24 else None,
            "claim_rows": int(clm_by.get(v, 0)),
            "claim_first_loss_month": (str(c[c["rm"] == v]["ym"].min())
                                       if clm_by.get(v, 0) else None)}
    new_cands, leg_anom = [], []
    for v, r in tab.items():
        if v == RR2 or v == "(null)":
            continue
        fm = r["first_month_ge_1000"]
        if (fm is not None and fm >= REFORM_MONTH
                and (r["share_2023_cohort"] or 0) >= NEW_CODE_SHARE):
            new_cands.append(v)
        if (v in LEGACY and v != "G"
                and (r["share_2024_cohort"] or 0) >= LEGACY_ANOM_SHARE):
            leg_anom.append(v)
    return tab, sorted(new_cands), sorted(leg_anom), n23, n24


def cohort_diff(d, cands):
    """Step 4: 2022-cohort RR2.0 count under {RE} and under {RE} u {cands}."""
    y22 = d[d["eff"].dt.year == 2022]
    n22 = len(y22)
    n_re = int((y22["rm"] == RR2).sum())
    n_un = int(y22["rm"].isin([RR2] + list(cands)).sum())
    return {"cohort_2022_policies": n22, "n_RE": n_re, "n_union": n_un,
            "abs_diff": n_un - n_re,
            "pct_of_2022_cohort": (100.0 * (n_un - n_re) / n22) if n22 else 0.0,
            "pct_of_RE": (100.0 * (n_un - n_re) / n_re) if n_re else 0.0}


def run(d, c, tag):
    tab, cands, anom, n23, n24 = enumerate_codes(d, c)
    diff = cohort_diff(d, cands)
    print(f"  [{tag}] {len(tab)} distinct rateMethod values; "
          f"2023 cohort {n23:,}, 2024 cohort {n24:,}")
    for v, r in sorted(tab.items(), key=lambda kv: -kv[1]["policy_rows"])[:12]:
        print(f"      {v:<7} rows={r['policy_rows']:>9,} "
              f"first>=1k={str(r['first_month_ge_1000']):<8} "
              f"s2023={0 if r['share_2023_cohort'] is None else r['share_2023_cohort']:.5f} "
              f"s2024={0 if r['share_2024_cohort'] is None else r['share_2024_cohort']:.5f} "
              f"clm={r['claim_rows']:,}")
    print(f"  [{tag}] candidate unmarked RR2.0 codes: {cands or 'none'}; "
          f"surviving-legacy anomalies: {anom or 'none'}")
    print(f"  [{tag}] 2022 cohort {diff['cohort_2022_policies']:,}: "
          f"RE {diff['n_RE']:,} vs union {diff['n_union']:,} = "
          f"{diff['pct_of_2022_cohort']:.4f} per cent of the cohort")
    if diff["pct_of_2022_cohort"] > 2.0 or anom:
        v = "OVERTURNED"
    elif diff["pct_of_2022_cohort"] <= 0.5 and not anom:
        v = "SURVIVES"
    else:
        v = "WEAKENED"
    print(f"  [{tag}] VERDICT {v}")
    return {"tag": tag, "codes": tab, "new_candidates": cands,
            "legacy_anomalies": anom, "cohort_2023_rows": int(n23),
            "cohort_2024_rows": int(n24), "cohort_diff": diff, "verdict": v}


def relabel(d, new_code, month_pool, frac=0.05):
    """Relabel `frac` of RE rows at default_rng(0) and redraw their effective
    months from `month_pool`."""
    rng = np.random.default_rng(SEED)
    out = d.copy()
    idx = np.flatnonzero((out["rm"] == RR2).to_numpy())
    pick = rng.choice(idx, size=int(round(frac * len(idx))), replace=False)
    months = rng.choice(np.asarray(month_pool, dtype=object), size=len(pick))
    out.loc[out.index[pick], "rm"] = new_code
    newe = pd.to_datetime(pd.Series(months) + "-01").to_numpy()
    out.loc[out.index[pick], "eff"] = newe
    out["ym"] = pd.to_datetime(out["eff"]).dt.to_period("M").astype(str)
    return out


def main():
    d = load_pol()
    c = load_clm_months()
    print("ATT-6 (K1) code exhaustiveness")
    re_post = d[(d["rm"] == RR2) & (d["ym"] >= REFORM_MONTH)]["ym"].to_numpy()
    code1 = d[d["rm"] == "1"]["ym"].to_numpy()
    print(f"  RE rows {int((d['rm'] == RR2).sum()):,}; post-{REFORM_MONTH} RE "
          f"months {len(re_post):,}; code-1 rows {len(code1):,}")
    print(" CONTROL-FALSE: 5 per cent of RE relabelled to fabricated Z9 with "
          "post-reform effective months (must OVERTURN)")
    cf = run(relabel(d, "Z9", re_post), c, "control_false")
    print(" CONTROL-TRUE: 5 per cent of RE relabelled to legacy code 1 with "
          "code-1 effective months (must SURVIVE)")
    ct = run(relabel(d, "1", code1), c, "control_true")
    admissible = (cf["verdict"] == "OVERTURNED" and ct["verdict"] == "SURVIVES")
    print(f" ADMISSIBLE: {admissible}")
    out = {"attack": "ATT-6", "claim": "K1",
           "control_false_verdict": cf["verdict"],
           "control_true_verdict": ct["verdict"],
           "attack_admissible": admissible,
           "control_false": cf, "control_true": ct}
    if admissible:
        print(" REAL RUN")
        out["real"] = run(d, c, "real")
        out["verdict"] = out["real"]["verdict"]
    else:
        out["real"] = None
        out["verdict"] = "INADMISSIBLE"
    return out


if __name__ == "__main__":
    main()
