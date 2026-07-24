"""UK-40 G2 step 2: the two pre-specified attacks, run BEFORE any defence.

Attack 1 - selection into rating regimes. The overlap cohort's legacy holdouts
are not random: legacy status in 2022 is a renewal-timing artefact (contracts
renewed January-March 2022 stayed legacy, later renewals were rewritten to
RR2.0) plus selective lapse. The attack (a) characterises selection on
observables (state, tract flood zone group, building-age era) with
exposure-weighted composition shares and standardised differences, and
(b) reweights each regime's cells to the pooled overlap-book composition over
state x zone x era strata and recomputes the named statistic on the stratified
subcell panel; (c) recomputes it within tracts that hold BOTH regimes at scale,
holding geography fixed entirely.

Attack 2 - event concentration. Hurricane Ian dominates 2022-window claims.
The named statistic and the calibration tilts are recomputed (a) without Ian
claims, (b) without all named-event claims, and (c) on the W1x window
(losses to 2023-03) as a window sensitivity.

The combined cut (reweighted AND Ian removed) is also computed. Under the
standing rule the LEAST FAVOURABLE cut is the abstract's number.
"""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from g2lib import CellArrays, bootstrap_ci, regime_eval  # noqa: E402

SEED = 0
B = 500
MIN_POL = 20
WS = Path(__file__).resolve().parents[1]
PROC = WS / "data" / "processed" / "g1"
RESULTS = WS / "results"

COLS = ["score", "expo", "earned", "n_pol", "clm_n", "clm_paid",
        "clm_noian_n", "clm_noian_paid", "clm_nonamed_n", "clm_nonamed_paid"]

panel = pd.read_parquet(PROC / "panel_w1.parquet")
sub = pd.read_parquet(PROC / "panel_w1_sub.parquet")
bg = pd.read_parquet(PROC / "panel_w1_bg.parquet")
w1x = pd.read_parquet(PROC / "panel_w1x.parquet")
strata = pd.read_parquet(PROC / "strata_w1.parquet")

out = {"seed": SEED, "bootstrap_draws": B, "attacks": {}}

print("=" * 78)
print("UK-40 G2 STEP 2  -  pre-specified attacks (before any defence)")
print("=" * 78)

# ---------------------------------------------------------------- attack 1a:
# composition of the two regime books over observables, exposure-weighted
print("\n[ATTACK 1a] selection on observables (exposure-weighted shares)")
sel = {}
for margin in ("state", "zg", "era"):
    piv = (strata.groupby([margin, "regime"], observed=True)["expo"].sum()
           .unstack(fill_value=0.0))
    sh = piv / piv.sum(axis=0)
    sd = {}
    for cat in sh.index:
        p1, p2 = float(sh.loc[cat, "legacy"]), float(sh.loc[cat, "RR2"])
        denom = np.sqrt((p1 * (1 - p1) + p2 * (1 - p2)) / 2)
        sd[cat] = {"legacy_share": round(p1, 4), "rr2_share": round(p2, 4),
                   "std_diff": round((p2 - p1) / denom, 4) if denom > 0 else None}
    sel[margin] = sd
    print(f"  {margin}:")
    for cat, v in sorted(sd.items(), key=lambda kv: -abs(kv[1]["std_diff"] or 0)):
        print(f"    {cat:>8}: legacy {v['legacy_share']:.3f} "
              f"RR2 {v['rr2_share']:.3f}  std diff {v['std_diff']:+.3f}")
mean_rate = (strata.groupby("regime", observed=True)
             .apply(lambda d: float((d["mean_rate"] * d["n_pol"]).sum()
                                    / d["n_pol"].sum()), include_groups=False))
sel["mean_premium_rate"] = {k: round(v, 5) for k, v in mean_rate.items()}
out["attacks"]["selection_observables"] = sel

# ---------------------------------------------------------------- reweighting:
# stratum weights: pooled exposure share over (state, zg, era) versus each
# regime's own share; weight w_r(s) = pooled_share(s) / regime_share(s)
KEYCOLS = ["state", "zg", "era"]
for c in KEYCOLS + ["regime"]:
    strata[c] = strata[c].astype(str)
    sub[c] = sub[c].astype(str)
tot = strata.groupby(KEYCOLS)["expo"].sum().rename("expo_pool").reset_index()
tot["share_pool"] = tot["expo_pool"] / tot["expo_pool"].sum()
wtab = []
for r in ("RR2", "legacy"):
    er = (strata[strata["regime"] == r].groupby(KEYCOLS)["expo"].sum()
          .rename("expo_r").reset_index())
    er["share_r"] = er["expo_r"] / er["expo_r"].sum()
    m = er.merge(tot, on=KEYCOLS, how="left")
    m["regime"] = r
    m["w"] = (m["share_pool"] / m["share_r"]).replace([np.inf, -np.inf], np.nan)
    wtab.append(m[KEYCOLS + ["regime", "w"]])
wtab = pd.concat(wtab, ignore_index=True)

# ---------------------------------------------------------------- configs
CFG = {}
ca_tract = CellArrays(panel, COLS, min_pol=MIN_POL)
ca_sub = CellArrays(sub, COLS, min_pol=MIN_POL)
bg["tract"] = bg["bg"].astype(str).str[:11]
ca_bg = CellArrays(bg, COLS, min_pol=MIN_POL)
ca_x = CellArrays(w1x, ["score", "expo", "earned", "n_pol", "clm_n",
                        "clm_paid"], min_pol=MIN_POL)
sub_kept = sub[sub["n_pol"] >= MIN_POL].reset_index(drop=True)
w_kept = (sub_kept.merge(wtab, on=KEYCOLS + ["regime"], how="left")["w"]
          .fillna(0.0).to_numpy(dtype=float, copy=True))
w_kept[~np.isfinite(w_kept)] = 0.0

CFG["baseline_tract"] = (ca_tract, {})
CFG["A2_no_ian"] = (ca_tract, {"pos": "clm_noian_n", "paid": "clm_noian_paid"})
CFG["A2_no_named"] = (ca_tract, {"pos": "clm_nonamed_n",
                                 "paid": "clm_nonamed_paid"})
CFG["A2_w1x_window"] = (ca_x, {})
CFG["subcell_unweighted"] = (ca_sub, {})
CFG["A1_reweighted"] = (ca_sub, {"w": w_kept})
CFG["A1xA2_reweighted_no_ian"] = (ca_sub, {"w": w_kept, "pos": "clm_noian_n",
                                           "paid": "clm_noian_paid"})
CFG["granularity_blockgroup"] = (ca_bg, {})

# within-tract both-regime cut
both = (panel[panel["n_pol"] >= MIN_POL]
        .groupby("tract", observed=True)["regime"].nunique())
both_tracts = set(both[both == 2].index)
panel_bt = panel[panel["tract"].isin(both_tracts)]
ca_bt = CellArrays(panel_bt, COLS, min_pol=MIN_POL)
CFG["A1_within_tract_both"] = (ca_bt, {})
CFG["A1xA2_within_tract_no_ian"] = (ca_bt, {"pos": "clm_noian_n",
                                            "paid": "clm_noian_paid"})

# min-n sensitivity
for mp in (10, 50):
    CFG[f"minpol_{mp}"] = (CellArrays(panel, COLS, min_pol=mp), {})

BOOT = {"baseline_tract", "A2_no_ian", "A2_no_named", "A1_reweighted",
        "A1_within_tract_both", "A1xA2_reweighted_no_ian",
        "A1xA2_within_tract_no_ian"}

print("\n[CONFIGS] named statistic under each pre-specified cut")
res = {}
for name, (ca, kw) in CFG.items():
    r = regime_eval(ca, **kw)
    row = {"delta_auc": r["delta_auc"],
           "auc_rr2": r["RR2"]["auc"], "auc_legacy": r["legacy"]["auc"],
           "tilt_rr2": r["RR2"]["tilt"], "tilt_legacy": r["legacy"]["tilt"],
           "lr_rr2": r["RR2"]["lr"], "lr_legacy": r["legacy"]["lr"],
           "claims_rr2": r["RR2"]["n_claims"],
           "claims_legacy": r["legacy"]["n_claims"],
           "cells_rr2": r["RR2"]["n_cells"], "cells_legacy": r["legacy"]["n_cells"],
           "quintiles_rr2": r["RR2"]["bins"], "quintiles_legacy": r["legacy"]["bins"]}
    if name in BOOT:
        row["ci"] = bootstrap_ci(ca, b=B, seed=SEED, **kw)
    res[name] = row
    ci = row.get("ci", {}).get("delta_auc", {})
    ci_s = (f"  CI [{ci['p2.5']:+.4f},{ci['p97.5']:+.4f}]" if ci else "")
    t_r = row["tilt_rr2"]
    t_l = row["tilt_legacy"]
    print(f"  {name:<28} dAUC {row['delta_auc']:+.4f}{ci_s}  "
          f"AUC {row['auc_rr2']:.3f}/{row['auc_legacy']:.3f}  "
          f"tilt {'-' if t_r is None else format(t_r, '.2f')}/"
          f"{'-' if t_l is None else format(t_l, '.2f')}  "
          f"claims {row['claims_rr2']:,.0f}/{row['claims_legacy']:,.0f}",
          flush=True)
out["attacks"]["configs"] = res

# Ian concentration facts
for nm, ca in (("tract", ca_tract),):
    r_all = regime_eval(ca)
    r_ni = regime_eval(ca, pos="clm_noian_n", paid="clm_noian_paid")
    conc = {}
    for reg in ("RR2", "legacy"):
        tot_c = r_all[reg]["n_claims"]
        ni = r_ni[reg]["n_claims"]
        conc[reg] = {"claims": tot_c, "ian_claims": tot_c - ni,
                     "ian_share": round((tot_c - ni) / tot_c, 4) if tot_c else None,
                     "paid": r_all[reg]["paid"],
                     "ian_paid_share": round((r_all[reg]["paid"]
                                              - r_ni[reg]["paid"])
                                             / r_all[reg]["paid"], 4)
                     if r_all[reg]["paid"] else None}
    out["attacks"]["ian_concentration"] = conc
    print(f"\n[ATTACK 2 facts] Ian share of W1 claims: "
          f"RR2 {conc['RR2']['ian_share']:.1%} "
          f"(paid {conc['RR2']['ian_paid_share']:.1%}), "
          f"legacy {conc['legacy']['ian_share']:.1%} "
          f"(paid {conc['legacy']['ian_paid_share']:.1%})")

# ---------------------------------------------------------------- verdict
base = res["baseline_tract"]
attack_cuts = ["A2_no_ian", "A2_no_named", "A1_reweighted",
               "A1_within_tract_both", "A1xA2_reweighted_no_ian",
               "A1xA2_within_tract_no_ian"]
deltas = {k: res[k]["delta_auc"] for k in attack_cuts}
least_k = min(deltas, key=lambda k: deltas[k])
base_ci = res["baseline_tract"]["ci"]["delta_auc"]
base_sig = (base_ci["p2.5"] > 0) or (base_ci["p97.5"] < 0)
flips = [k for k, v in deltas.items()
         if np.sign(v) != np.sign(base["delta_auc"])
         and res.get(k, {}).get("ci", {}).get("delta_auc")
         and (res[k]["ci"]["delta_auc"]["p2.5"] > 0
              or res[k]["ci"]["delta_auc"]["p97.5"] < 0)]
nulls = [k for k in attack_cuts
         if res.get(k, {}).get("ci", {}).get("delta_auc")
         and res[k]["ci"]["delta_auc"]["p2.5"] <= 0 <= res[k]["ci"]["delta_auc"]["p97.5"]]
least_fav = deltas[least_k]
sign_flip_leastfav = np.sign(least_fav) != np.sign(base["delta_auc"]) \
    and abs(least_fav) > 1e-6
if flips:
    verdict = "OVERTURNED"
elif not base_sig:
    # the discrimination-gain hypothesis is a POSITIVE delta_AUC. The baseline
    # is already indistinguishable from zero; the pre-specified least-favourable
    # cut (leave-all-named-events-out) reverses the sign. A non-significant
    # positive that reverses under its own attack is overturned to a null, not
    # merely weakened (the UK-38 pattern).
    verdict = "OVERTURNED" if sign_flip_leastfav else "WEAKENED"
elif nulls:
    verdict = "WEAKENED"
else:
    span = max(deltas.values()) - min(deltas.values())
    verdict = "SURVIVES" if span < 0.5 * abs(base["delta_auc"]) else "WEAKENED"
out["attacks"]["verdict"] = {
    "baseline_delta_auc": base["delta_auc"],
    "baseline_significant": bool(base_sig),
    "least_favourable_cut": least_k,
    "least_favourable_delta_auc": deltas[least_k],
    "cuts_with_sign_flip_significant": flips,
    "cuts_null": nulls, "outcome": verdict}
print(f"\n[VERDICT] baseline dAUC {base['delta_auc']:+.4f} "
      f"(significant: {base_sig}); least favourable cut = {least_k} "
      f"({deltas[least_k]:+.4f}); sign-flip cuts: {flips or 'none'}; "
      f"null cuts: {nulls or 'none'}  =>  {verdict}")

with open(RESULTS / "attack.json", "w") as f:
    json.dump(out, f, indent=2, default=float)
print("\nresults/attack.json written")
