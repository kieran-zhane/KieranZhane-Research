"""UK-19 step 2: assemble the bank x quarter IFRS 9 staging panel.

Outputs data/interim/panel.parquet (one row per LEI x reference date) with:
  - the core stage panel: gross carrying amount and accumulated impairment on
    loans and advances at amortised cost, stages 1/2/3 (tr_oth, item *21019
    and *21029);
  - portfolio-mix controls: exposure-class mix of loans and advances
    (tr_cre *20605), NACE sector mix of corporate loans (*21301), counterparty
    country mix and the standardised/IRB split (*20502);
  - observed credit-quality controls: non-performing ratio, performing but
    past-due 30-90 days, non-performing of-which stage 3, forborne share,
    non-performing coverage (tr_cre *20603, *20613, *20703);
  - capital: CET1 ratio transitional and fully loaded, total risk exposure
    amount, leverage ratio, IFRS 9 transitional add-back (tr_oth capital);
  - a TE2025-only by-exposure-class stage cross-section (the validation layer
    the Stage-0 gate specified).

Deterministic. No sampling.
"""

import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (EXP_CORE, EXP_DILUTIVE, EXP_LABELS, EXP_TOP, INTERIM,
                    NACE_LABELS, RESULTS, VINTAGES, qindex, regime_of)

out = {"step": "02_panel"}

oth = pd.concat([pd.read_parquet(os.path.join(INTERIM, f"oth_{t}.parquet"))
                 for t, *_ in VINTAGES], ignore_index=True)
cre = pd.concat([pd.read_parquet(os.path.join(INTERIM, f"cre_{t}.parquet"))
                 for t, *_ in VINTAGES], ignore_index=True)
print(f"loaded tr_oth extract {len(oth):,} rows, tr_cre extract {len(cre):,} rows")

KEY = ["LEI_Code", "Period"]

# ------------------------------------------------------- core stage panel
stage = oth[(oth.item_name.isin(["gca_loans_ac", "imp_loans_ac",
                                 "gca_loans_fvoci", "imp_loans_fvoci"]))
            & oth.ASSETS_Stages.isin(["1", "2", "3"])].copy()
STAGE_PREFIX = {"gca_loans_ac": "gca", "imp_loans_ac": "imp",
                "gca_loans_fvoci": "gcafv", "imp_loans_fvoci": "impfv"}
stage["col"] = stage.item_name.map(STAGE_PREFIX) + "_s" + stage.ASSETS_Stages
p = stage.pivot_table(index=KEY + ["NSA", "vintage"], columns="col",
                      values="Amount", aggfunc="first").reset_index()
p.columns.name = None

# bank-level scalars from tr_oth
scal = oth[oth.item_name.isin(["total_assets", "fin_assets_ac_total", "cet1_capital",
                               "trea", "cet1_ratio_trans", "cet1_ratio_fl",
                               "cet1_ifrs9_adj", "leverage_ratio_trans",
                               "gca_debtsec_ac"])
           & (oth.ASSETS_Stages == "0")]
s = scal.pivot_table(index=KEY, columns="item_name", values="Amount",
                     aggfunc="first").reset_index()
s.columns.name = None
p = p.merge(s, on=KEY, how="left")

# P&L impairment charge; keep the reported year-to-date figure and its horizon
pl = oth[(oth.item_name == "pl_impairment_ac") & (oth.ASSETS_Stages == "0")].copy()
pl["n_quarters"] = pd.to_numeric(pl["n_quarters"], errors="coerce")
pl = pl.groupby(KEY).agg(pl_impairment_ac=("Amount", "first"),
                         pl_n_quarters=("n_quarters", "first")).reset_index()
p = p.merge(pl, on=KEY, how="left")

# ------------------------------------------------- exposure-class portfolio mix
byexp = cre[(cre.item_name == "npe_loans_byexp") & (cre.Status == "0")]
mix = byexp[byexp.Perf_Status == "0"].pivot_table(
    index=KEY, columns="Exposure", values="Amount", aggfunc="first")
mix.columns = [f"l_{c}" for c in mix.columns]
mix = mix.reset_index()
top_cols = [f"l_{c}" for c in EXP_TOP]
mix["loans_top_sum"] = mix[top_cols].sum(axis=1)
for c in EXP_TOP:
    mix[f"w_{EXP_LABELS[c]}"] = mix[f"l_{c}"] / mix["loans_top_sum"]
mix["w_dilutive"] = mix[[f"l_{c}" for c in EXP_DILUTIVE]].sum(axis=1) / mix["loans_top_sum"]
mix["w_core"] = mix[[f"l_{c}" for c in EXP_CORE]].sum(axis=1) / mix["loans_top_sum"]
mix["sme_of_nfc"] = mix["l_311"] / mix["l_301"]
mix["cre_of_nfc"] = mix["l_312"] / mix["l_301"]
mix["rre_of_hh"] = mix["l_431"] / mix["l_401"]
mix["cons_of_hh"] = mix["l_432"] / mix["l_401"]
p = p.merge(mix, on=KEY, how="left")

# ---------------------------------------------------------------- NACE mix
nace = cre[(cre.item_name == "nace_loans") & (cre.Perf_Status == "0")
           & (cre.NACE_codes != "0")]
nm = nace.pivot_table(index=KEY, columns="NACE_codes", values="Amount", aggfunc="first")
nm = nm[[c for c in NACE_LABELS if c in nm.columns]]
nm.columns = [f"nace_{NACE_LABELS[c]}" for c in nm.columns]
nm["nace_total"] = nm.sum(axis=1)
nace_share_cols = []
for c in nm.columns:
    if c == "nace_total":
        continue
    nm[c.replace("nace_", "ns_")] = nm[c] / nm["nace_total"]
    nace_share_cols.append(c.replace("nace_", "ns_"))
nm["nace_hhi"] = (nm[nace_share_cols] ** 2).sum(axis=1)
p = p.merge(nm[nace_share_cols + ["nace_total", "nace_hhi"]].reset_index(), on=KEY, how="left")

# ------------------------------------------------- country mix and IRB share
ctry = cre[(cre.item_name == "orig_exp_byctry") & (cre.Status == "0")].copy()
ctot = ctry[ctry.Country == "0"].groupby(KEY)["Amount"].sum().rename("oe_total_nobreak")
cby = ctry[ctry.Country != "0"].groupby(KEY + ["Country"])["Amount"].sum().reset_index()
cden = cby.groupby(KEY)["Amount"].sum().rename("oe_total_bycountry")
cby = cby.merge(cden.reset_index(), on=KEY)
cby["share"] = cby["Amount"] / cby["oe_total_bycountry"]
# concentration and home-country share
hhi = cby.assign(sq=cby["share"] ** 2).groupby(KEY)["sq"].sum().rename("ctry_hhi")
top1 = cby.groupby(KEY)["share"].max().rename("ctry_top1_share")
# largest counterparty countries pooled, kept as explicit mix controls
pool = cby.groupby("Country")["Amount"].sum().sort_values(ascending=False)
KEEP_CTRY = pool.head(15).index.tolist()
cw = cby[cby.Country.isin(KEEP_CTRY)].pivot_table(index=KEY, columns="Country",
                                                  values="share", aggfunc="first")
cw.columns = [f"cw_{c}" for c in cw.columns]
cw = cw.fillna(0.0)
irb = ctry[ctry.Country != "0"].groupby(KEY + ["Portfolio"])["Amount"].sum().unstack(fill_value=0.0)
irb["irb_share"] = irb.get("2", 0.0) / (irb.get("1", 0.0) + irb.get("2", 0.0))
p = p.merge(hhi.reset_index(), on=KEY, how="left")
p = p.merge(top1.reset_index(), on=KEY, how="left")
p = p.merge(cw.reset_index(), on=KEY, how="left")
p = p.merge(irb[["irb_share"]].reset_index(), on=KEY, how="left")
p = p.merge(cden.reset_index(), on=KEY, how="left")
p = p.merge(ctot.reset_index(), on=KEY, how="left")

# -------------------------------------------------- observed credit quality
tot = cre[(cre.item_name == "npe_loans_total") & (cre.Status == "0")]
q = tot.pivot_table(index=KEY, columns="Perf_Status", values="Amount", aggfunc="first")
q.columns = [f"ps_{c}" for c in q.columns]
q = q.reset_index()
imp = cre[(cre.item_name == "imp_loans_total") & (cre.Status == "0")]
qi = imp.pivot_table(index=KEY, columns="Perf_Status", values="Amount", aggfunc="first")
qi.columns = [f"impps_{c}" for c in qi.columns]
qi = qi.reset_index()
fb = cre[(cre.item_name == "forb_loans_total") & (cre.Perf_Status == "0")
         & (cre.Status == "0")].groupby(KEY)["Amount"].first().rename("forb_loans").reset_index()
p = p.merge(q, on=KEY, how="left").merge(qi, on=KEY, how="left").merge(fb, on=KEY, how="left")

# --------------------------------------------------------- derived measures
p["gca_tot"] = p[["gca_s1", "gca_s2", "gca_s3"]].sum(axis=1)
p = p[p["gca_tot"] > 0].copy()
p["s1_share"] = p["gca_s1"] / p["gca_tot"]
p["s2_share"] = p["gca_s2"] / p["gca_tot"]
p["s3_share"] = p["gca_s3"] / p["gca_tot"]
p["cov_s1"] = p["imp_s1"].abs() / p["gca_s1"]
p["cov_s2"] = p["imp_s2"].abs() / p["gca_s2"]
p["cov_s3"] = p["imp_s3"].abs() / p["gca_s3"]
p["cov_tot"] = p[["imp_s1", "imp_s2", "imp_s3"]].abs().sum(axis=1) / p["gca_tot"]
p["npl_ratio"] = p["ps_2"] / p["ps_0"]
p["pd3090_share"] = p["ps_3"] / p["ps_0"]
p["np_stage3_share"] = p["ps_23"] / p["ps_0"]
p["np_stage3_of_np"] = p["ps_23"] / p["ps_2"]
p["forb_share"] = p["forb_loans"] / p["ps_0"]
p["np_coverage"] = p["impps_2"].abs() / p["ps_2"]
p["log_assets"] = np.log(p["total_assets"].where(p["total_assets"] > 0))
p["cet1_headroom"] = p["cet1_ratio_trans"] - 0.105  # crude: CRR minimum + CCB
p["scope_ratio_oth_vs_cre"] = p["gca_tot"] / p["ps_0"]
p["regime"] = p["Period"].map(regime_of)
p["qidx"] = p["Period"].map(qindex)
p = p.sort_values(KEY).reset_index(drop=True)

# ------------------------- TE2025-only by-exposure-class stage cross-section
b25 = cre[(cre.item_name == "npe_loans_byexp") & (cre.Status == "0")
          & (cre.vintage == "TE2025")]
cl = b25.pivot_table(index=KEY + ["Exposure"], columns="Perf_Status",
                     values="Amount", aggfunc="first").reset_index()
cl.columns.name = None
for c in ["0", "1", "12", "2", "222", "23"]:
    if c not in cl.columns:
        cl[c] = np.nan
cl["gca"] = cl["0"]
cl["stage2"] = cl["12"].fillna(0) + cl["222"].fillna(0)
cl["stage3"] = cl["23"]
cl["s2_share_cls"] = cl["stage2"] / cl["gca"]
cl["s3_share_cls"] = cl["stage3"] / cl["gca"]
cl = cl[cl["gca"] > 0].copy()
cl.to_parquet(os.path.join(INTERIM, "te2025_byclass.parquet"), index=False)

p.to_parquet(os.path.join(INTERIM, "panel.parquet"), index=False)

# ------------------------------------------------------------------ report
per = p.groupby("Period")["LEI_Code"].nunique()
nq = p.groupby("LEI_Code")["Period"].nunique()
cov_cols = ["s2_share", "w_core", "ns_F_construction", "cw_" + KEEP_CTRY[0],
            "npl_ratio", "pd3090_share", "forb_share", "cet1_ratio_trans",
            "irb_share", "log_assets"]
out["panel"] = {
    "rows": int(len(p)),
    "banks": int(p["LEI_Code"].nunique()),
    "periods": sorted(p["Period"].unique().tolist()),
    "banks_per_period_min": int(per.min()),
    "banks_per_period_median": float(per.median()),
    "banks_per_period_max": int(per.max()),
    "banks_ge8q": int((nq >= 8).sum()),
    "banks_ge16q": int((nq >= 16).sum()),
    "banks_all22q": int((nq == p["Period"].nunique()).sum()),
    "nsa_countries": int(p["NSA"].nunique()),
    "kept_counterparty_countries": KEEP_CTRY,
    "nonmissing_rate": {c: round(float(p[c].notna().mean()), 4) for c in cov_cols},
    "regime_counts": {k: int(v) for k, v in p["regime"].value_counts().items()},
}
out["scope_check_oth_stage_total_vs_cre_loans_total"] = {
    "median_ratio": round(float(p["scope_ratio_oth_vs_cre"].median()), 4),
    "p05": round(float(p["scope_ratio_oth_vs_cre"].quantile(0.05)), 4),
    "p95": round(float(p["scope_ratio_oth_vs_cre"].quantile(0.95)), 4),
    "note": ("tr_oth *21019 is loans and advances at amortised cost only; tr_cre "
             "*20603 is loans and advances at amortised cost and fair value. The "
             "ratio is the scope gap; mix controls built on tr_cre are therefore "
             "proxies for the amortised-cost book, not identities."),
}
out["te2025_byclass"] = {
    "rows": int(len(cl)),
    "banks": int(cl["LEI_Code"].nunique()),
    "periods": sorted(cl["Period"].unique().tolist()),
    "exposure_classes": sorted(cl["Exposure"].unique().tolist()),
}

print("\n== panel")
print(f"  rows={len(p):,} banks={p['LEI_Code'].nunique()} periods={p['Period'].nunique()} "
      f"({p['Period'].min()}..{p['Period'].max()})")
print(f"  banks/period min={per.min()} median={per.median()} max={per.max()}; "
      f">=8q {(nq>=8).sum()}, >=16q {(nq>=16).sum()}, all-22q {(nq==p['Period'].nunique()).sum()}")
print(f"  home supervisors (NSA): {p['NSA'].nunique()}")
print("  non-missing rates:", out["panel"]["nonmissing_rate"])
print(f"  scope ratio tr_oth stage total / tr_cre loans total: median "
      f"{p['scope_ratio_oth_vs_cre'].median():.4f} "
      f"[p05 {p['scope_ratio_oth_vs_cre'].quantile(.05):.4f}, "
      f"p95 {p['scope_ratio_oth_vs_cre'].quantile(.95):.4f}]")
print(f"  TE2025 by-class cells: {len(cl):,} over {cl['LEI_Code'].nunique()} banks")
print("  regimes:", out["panel"]["regime_counts"])

with open(os.path.join(RESULTS, "panel.json"), "w") as f:
    json.dump(out, f, indent=2)
print(f"\nwrote {os.path.join(INTERIM, 'panel.parquet')} and {os.path.join(RESULTS, 'panel.json')}")
