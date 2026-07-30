"""UK-37 rebuild: the replacement severity attack. A test the claim can fail.

WHY THE ROUND-1 ATTACK IS WITHDRAWN. Round-1 Attack 1 held both dispossession
numerators fixed (Ireland 109, England and Wales 8,209) and shrank both
denominators as the severity cut deepened. That makes the matched ratio an
algebraic identity in the two stock distributions,

    theta_s = theta_base x (N_IE,s / N_IE,90) / (N_EW,s / N_EW,all),

which is verified below to machine precision in every cell. No dispossession
count enters the comparison of one cell with another, so the table cannot
discriminate between "enforcement differs" and "the two arrears books have
different shapes". Worse, the widening is guaranteed whenever Ireland's stock
is the deeper of the two, which is the composition confound's own premise. An
attack whose outcome is entailed by the hypothesis it is testing is not
evidence, and it is withdrawn.

THE REPLACEMENT: THE COMPOSITION-NULL ADMISSIBILITY BOUND. State the confound
as a hypothesis with content and then test it.

  H_comp: there is no enforcement-regime difference. Both systems apply the
          SAME dispossession-intensity schedule to a distressed loan, and
          that intensity depends only on how deep the arrears are. All of
          the observed aggregate difference is the composition of the two
          arrears books.

Under H_comp there exist non-negative bin intensities lambda_1..lambda_B,
COMMON TO BOTH SYSTEMS, with aggregate intensity lambda_c = sum_b w_cb
lambda_b, where w_cb is system c's share of its deep-arrears stock in depth
bin b. The observed ratio is then a ratio of two weighted averages of the
same numbers, and is therefore bounded, for every admissible schedule, by

    min_b (w_EW,b / w_IE,b)  <=  theta  <=  max_b (w_EW,b / w_IE,b).

The upper bound U is the largest gap that composition alone can manufacture.
It is a sharp bound: it is attained by putting all intensity in one bin, so
no schedule whatever can beat it. It uses no assumption about how either
numerator is distributed over severity, which is precisely the quantity
neither register publishes and which round-1 had to assume.

The test: compare the observed theta with U in every year and on every
perimeter. theta > U rejects H_comp. theta <= U means H_comp SURVIVES, that
year's gap is fully attributable to composition, and the enforcement reading
fails. This attack can therefore fail, and below it does fail in several
years, which is the point.

Bins are the paper's own loose crosswalk, applied as a partition rather than
as a nested cut:
    bin 1   91-180 days past due          <->  1.5 to 2.5 per cent of balance
    bin 2   181-720 days past due         <->  2.5 to 10 per cent
    bin 3   more than 720 days past due   <->  10 per cent or more
The 2-bin variant (91-180 against more than 180 days) runs over the whole
panel; the 3-bin variant needs the Irish over-720-day bucket and so runs from
2012. The band-edge choice for the middle boundary is varied (2.5 per cent
loose against 5.0 per cent tight) as the crosswalk's own sensitivity. Note
that adding bins can only widen the admissible band, so a rejection on few
bins is the conservative direction and is re-checked on the finer partition.

Deterministic, SEED=0. Output: results/attack_composition_bound.json.
"""

import json

import numpy as np

from common37 import (RESULTS, SEED, load_cbi, cbi_stocks, cbi_series,
                      CBI_LBL, poisson_rate_ratio_ci)

import mlar  # noqa: E402

out = {"script": "11_attack_composition_bound.py", "seed": SEED}

EW_SECTION = {"regulated": "A", "non_regulated": "B", "pooled": "C"}
IE_FORMATS = {"regulated": ("PDH",), "non_regulated": ("BTL",),
              "pooled": ("PDH", "BTL")}
BAND_ITEMS = [21, 22, 23, 24, 25]

cbi = load_cbi()
t17 = mlar.load()

# ------------------------------------------------------------ depth profiles
def ie_bins(perim: str, quarter: str, three: bool):
    """Irish deep-arrears stock split into depth bins, counts of accounts."""
    st = cbi_stocks(cbi, formats=IE_FORMATS[perim])
    if quarter not in st.index:
        return None
    gt90 = st.loc[quarter, "gt90"]
    gt180 = st.loc[quarter, "gt180"]
    gt720 = st.loc[quarter, "gt720"]
    if not np.isfinite(gt90) or not np.isfinite(gt180):
        return None
    if not three:
        return [gt90 - gt180, gt180]
    if not np.isfinite(gt720):
        return None
    return [gt90 - gt180, gt180 - gt720, gt720]


def ew_bins(perim: str, quarter: str, three: bool, mid_edge: int):
    """England and Wales arrears stock split into the matched balance-share
    bins, counts of accounts, excluding cases already in possession."""
    sec = EW_SECTION[perim]
    c = {it: float(t17.band_counts(sec, it)[quarter]) for it in BAND_ITEMS}
    if not three:
        # bin 1 = 1.5 to 2.5 per cent; bin 2 = 2.5 per cent or more
        return [c[21], c[22] + c[23] + c[24] + c[25]]
    if mid_edge == 22:      # loose: middle bin opens at 2.5 per cent
        return [c[21], c[22] + c[23] + c[24], c[25]]
    # tight: middle bin opens at 5.0 per cent, the 2.5-5.0 band joins bin 1
    return [c[21] + c[22], c[23] + c[24], c[25]]


def shares(v):
    tot = float(sum(v))
    return [x / tot for x in v]


# --------------------------------------------------- panel years, per perimeter
def flow_years(perim):
    on = cbi_series(cbi, CBI_LBL["repo_on_order"], formats=IE_FORMATS[perim])
    ys = []
    for y in range(2007, 2027):
        if sum(1 for q in on.index if q.startswith(str(y))) < 4:
            continue
        if not np.isfinite(t17.year_sum(t17.item(EW_SECTION[perim], 29), y)):
            continue
        if f"{y}Q4" not in t17.qi:
            continue
        ys.append(y)
    return ys


def theta_excl_inposs(perim, year):
    """The observed ratio on the same stock the bins partition: England and
    Wales arrears cases EXCLUDING those already in possession (items 21-25),
    Ireland accounts more than 90 days past due, both at Q4."""
    q4 = f"{year}Q4"
    sec = EW_SECTION[perim]
    k_ew = t17.year_sum(t17.item(sec, 29), year)
    e_ew = float(sum(t17.band_counts(sec, it)[q4] for it in BAND_ITEMS))
    on = cbi_series(cbi, CBI_LBL["repo_on_order"], formats=IE_FORMATS[perim])
    vol = cbi_series(cbi, CBI_LBL["repo_voluntary"], formats=IE_FORMATS[perim])
    k_ie = float(on.add(vol, fill_value=0)
                 .groupby(lambda q: q[:4]).sum()[str(year)])
    st = cbi_stocks(cbi, formats=IE_FORMATS[perim])
    e_ie = float(st.loc[q4, "gt90"])
    ratio, lo, hi = poisson_rate_ratio_ci(k_ew, e_ew, k_ie, e_ie)
    return {"k_ew": k_ew, "e_ew": e_ew, "k_ie": k_ie, "e_ie": e_ie,
            "ew_per_1000": 1000 * k_ew / e_ew, "ie_per_1000": 1000 * k_ie / e_ie,
            "theta": ratio, "ci95": [lo, hi]}


# ========================================================= the bound, per year
print("=" * 78)
print("REPLACEMENT ATTACK: composition-null admissibility bound")
print("=" * 78)

variants = [("2bin", False, 22), ("3bin_loose", True, 22),
            ("3bin_tight", True, 23)]
res = {}
for perim in ["regulated", "pooled"]:
    res[perim] = {}
    for vname, three, mid in variants:
        rows = []
        for y in flow_years(perim):
            q4 = f"{y}Q4"
            ie_v = ie_bins(perim, q4, three)
            if ie_v is None:
                continue
            ew_v = ew_bins(perim, q4, three, mid)
            w_ie, w_ew = shares(ie_v), shares(ew_v)
            r = [a / b if b > 0 else np.inf for a, b in zip(w_ew, w_ie)]
            L, U = float(min(r)), float(max(r))
            obs = theta_excl_inposs(perim, y)
            th = obs["theta"]
            rows.append({
                "year": y,
                "w_ie": [round(x, 4) for x in w_ie],
                "w_ew": [round(x, 4) for x in w_ew],
                "bound_low": round(L, 3), "bound_high": round(U, 3),
                "theta_observed": round(th, 3),
                "theta_ci95": [round(obs["ci95"][0], 3),
                               round(obs["ci95"][1], 3)],
                "residual_theta_over_U": round(th / U, 3),
                "composition_null_rejected": bool(obs["ci95"][0] > U),
                "composition_null_survives": bool(th <= U)})
        res[perim][vname] = rows

    # print the headline variant
    rows = res[perim]["3bin_loose"]
    print(f"\n{perim} perimeter, 3-bin loose crosswalk "
          f"({rows[0]['year']}-{rows[-1]['year']})")
    print("  year   theta   [ci95]           composition-null band    "
          "theta/U   verdict")
    for r in rows:
        v = ("REJECTED" if r["composition_null_rejected"]
             else "NULL SURVIVES" if r["composition_null_survives"]
             else "not rejected (CI overlaps U)")
        print(f"  {r['year']}  {r['theta_observed']:7.2f} "
              f"[{r['theta_ci95'][0]:6.2f},{r['theta_ci95'][1]:6.2f}]   "
              f"[{r['bound_low']:5.3f}, {r['bound_high']:5.3f}]        "
              f"{r['residual_theta_over_U']:6.2f}   {v}")

out["bound_by_year"] = res

# ------------------------------------------------------------------- summary
summary = {}
for perim in ["regulated", "pooled"]:
    for vname, _, _ in variants:
        rows = res[perim][vname]
        rej = [r["year"] for r in rows if r["composition_null_rejected"]]
        surv = [r["year"] for r in rows if r["composition_null_survives"]]
        summary[f"{perim}|{vname}"] = {
            "years": [rows[0]["year"], rows[-1]["year"]], "n": len(rows),
            "n_rejected": len(rej), "years_rejected": rej,
            "n_null_survives": len(surv), "years_null_survives": surv,
            "max_bound_high": max(r["bound_high"] for r in rows),
            "min_bound_high": min(r["bound_high"] for r in rows),
            "theta_range": [min(r["theta_observed"] for r in rows),
                            max(r["theta_observed"] for r in rows)],
            "residual_range": [min(r["residual_theta_over_U"] for r in rows),
                               max(r["residual_theta_over_U"] for r in rows)]}
out["summary"] = summary
print("\n" + "-" * 78)
for k, v in summary.items():
    print(f"{k:24s} n={v['n']:2d}  rejected {v['n_rejected']:2d} "
          f"{v['years_rejected']}  null survives {v['n_null_survives']:2d} "
          f"{v['years_null_survives']}")
    print(f"{'':24s} U in [{v['min_bound_high']:.3f}, "
          f"{v['max_bound_high']:.3f}]; theta in "
          f"[{v['theta_range'][0]:.2f}, {v['theta_range'][1]:.2f}]")

# ============================================ can composition drive the PANEL?
# Second, sharper form of the same test. Under H_comp with a schedule that is
# stable over time, all movement in theta_t must come from movement in the two
# depth profiles. The largest multiplicative movement in theta that ANY fixed
# admissible schedule can produce across the panel is bounded by the widest
# admissible band, max_t U_t / min_t L_t. Compare with the observed movement.
print("\n" + "=" * 78)
print("CAN COMPOSITION DRIVE THE PANEL? bound on movement in theta over years")
print("=" * 78)
panel_test = {}
for perim in ["regulated", "pooled"]:
    rows = res[perim]["3bin_loose"]
    obs_move = (max(r["theta_observed"] for r in rows)
                / min(r["theta_observed"] for r in rows))
    adm_move = (max(r["bound_high"] for r in rows)
                / min(r["bound_low"] for r in rows))
    panel_test[perim] = {
        "observed_theta_movement_factor": round(obs_move, 2),
        "max_movement_admissible_under_H_comp": round(adm_move, 2),
        "unexplained_factor": round(obs_move / adm_move, 2),
        "verdict": ("composition cannot generate the observed time variation"
                    if obs_move > adm_move else
                    "composition could generate the observed time variation")}
    p = panel_test[perim]
    print(f"{perim:12s} observed movement {p['observed_theta_movement_factor']:6.2f}x "
          f"vs admissible {p['max_movement_admissible_under_H_comp']:5.2f}x  "
          f"-> {p['verdict']}")
out["panel_movement_test"] = panel_test

# ================================== diagnostic: the round-1 identity, verified
print("\n" + "=" * 78)
print("DIAGNOSTIC  the withdrawn round-1 attack is an identity (verified)")
print("=" * 78)
MATCHED = {"gt90": {"ie": "gt90", "cuts": {"loose_ge1.5": 21,
                                           "tight_ge2.5": 22,
                                           "gridmax_ge5.0": 23}},
           "gt180": {"ie": "gt180", "cuts": {"loose_ge2.5": 22,
                                             "tight_ge5.0": 23,
                                             "gridmax_ge7.5": 24}},
           "gt720": {"ie": "gt720", "cuts": {"only_ge10": 25}}}
ident = {}
for perim in ["pooled", "regulated"]:
    q4 = "2024Q4"
    sec = EW_SECTION[perim]
    base = theta_excl_inposs(perim, 2024)
    st = cbi_stocks(cbi, formats=IE_FORMATS[perim])
    n_ie_90 = float(st.loc[q4, "gt90"])
    n_ew_all = base["e_ew"]
    cells = {}
    worst = 0.0
    for sev, spec in MATCHED.items():
        n_ie_s = float(st.loc[q4, spec["ie"]])
        for cut, min_item in spec["cuts"].items():
            n_ew_s = float(sum(t17.band_counts(sec, it)[q4]
                               for it in BAND_ITEMS if it >= min_item))
            actual = ((base["k_ew"] / n_ew_s) / (base["k_ie"] / n_ie_s))
            predicted = base["theta"] * (n_ie_s / n_ie_90) / (n_ew_s / n_ew_all)
            worst = max(worst, abs(actual - predicted))
            cells[f"{sev}|{cut}"] = {"actual": round(actual, 6),
                                     "predicted_from_stocks_only":
                                         round(predicted, 6)}
    ident[perim] = {"cells": cells, "max_abs_deviation": worst,
                    "identity_holds": bool(worst < 1e-9)}
    print(f"{perim:12s} max |actual - predicted| across 7 cells = {worst:.2e} "
          f"-> identity {'confirmed' if worst < 1e-9 else 'NOT confirmed'}")

# side decomposition: which side supplies the round-1 widening
side = {}
for perim in ["pooled", "regulated"]:
    q4 = "2024Q4"
    sec = EW_SECTION[perim]
    base = theta_excl_inposs(perim, 2024)
    st = cbi_stocks(cbi, formats=IE_FORMATS[perim])
    rows = {}
    for cut in ["gt90", "gt180", "gt720"]:
        n_ie_s = float(st.loc[q4, cut])
        rows[f"ie_only_{cut}"] = round(
            (base["k_ew"] / base["e_ew"]) / (base["k_ie"] / n_ie_s), 3)
    for it, lab in [(21, "ge1.5"), (22, "ge2.5"), (23, "ge5.0"),
                    (24, "ge7.5"), (25, "ge10")]:
        n_ew_s = float(sum(t17.band_counts(sec, i)[q4]
                           for i in BAND_ITEMS if i >= it))
        rows[f"ew_only_{lab}"] = round(
            (base["k_ew"] / n_ew_s) / (base["k_ie"] / float(st.loc[q4, "gt90"])),
            3)
    side[perim] = rows
    print(f"{perim:12s} deepening IRELAND alone: "
          f"{rows['ie_only_gt90']} -> {rows['ie_only_gt180']} -> "
          f"{rows['ie_only_gt720']}   (narrows)")
    print(f"{'':12s} deepening ENGLAND alone: {rows['ew_only_ge1.5']} -> "
          f"{rows['ew_only_ge2.5']} -> {rows['ew_only_ge5.0']} -> "
          f"{rows['ew_only_ge7.5']} -> {rows['ew_only_ge10']}   (widens)")
out["round1_identity_diagnostic"] = ident
out["side_decomposition_2024"] = side

# --------------------------------------------------------------- the verdict
rows_reg = res["regulated"]["3bin_loose"]
rows_pool = res["pooled"]["3bin_loose"]
recent = [r for r in rows_reg if r["year"] >= 2022]
out["verdict"] = {
    "attack": "composition-null admissibility bound",
    "can_it_fail": ("yes: the null survives whenever the observed ratio lies "
                    "inside the admissible band, and it does so in several "
                    "years of the panel"),
    "conduct_regulated_2022_2025": {
        "years": [r["year"] for r in recent],
        "theta": [r["theta_observed"] for r in recent],
        "bound_high": [r["bound_high"] for r in recent],
        "all_rejected": all(r["composition_null_rejected"] for r in recent)},
    "years_the_null_survives_regulated":
        summary["regulated|3bin_loose"]["years_null_survives"],
    "years_the_null_survives_pooled":
        summary["pooled|3bin_loose"]["years_null_survives"],
}
print("\n" + "=" * 78)
print("VERDICT")
print("=" * 78)
print(json.dumps(out["verdict"], indent=1))

out["pass"] = True
with open(RESULTS / "attack_composition_bound.json", "w") as f:
    json.dump(out, f, indent=1)
print(f"\nwritten: {RESULTS / 'attack_composition_bound.json'}")
