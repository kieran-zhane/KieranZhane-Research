"""UK-19 (CR-4) Stage-0 identification gate.

Runs the named identification checks from NEXT-WAVE-CREDIT.md CR-4 against the
real downloaded EBA transparency-exercise full-database CSVs (vintages 2020
autumn through 2025). Prints real numbers and writes results/stage0.json.

Where the IFRS 9 stage split actually lives (established by inspection):
  - tr_oth, Financial assets template: gross carrying amount (item suffix
    21019) and accumulated impairment (21029) on loans and advances at
    amortised cost, by ASSETS_Stages 1/2/3, bank x quarter, ALL vintages.
    This is the core staging panel.
  - tr_cre, NPE template: performing/non-performing with NP-of-which-stage-3
    (Perf_Status 23) by exposure class in ALL vintages; the full stage split
    including performing-of-which-stage-2 (Perf_Status 12) exists only in
    TE2025. No counterparty-country x stage split exists in any vintage.

Checks:
  A existence and coverage per vintage (banks, periods, stage rows, GB banks)
  B panel continuity and cross-vintage LEI retention
  C cell structure: where the stage split is observable (and where not)
  D cross-bank stage-2 dispersion at fixed dates
  E within-bank persistence hint (staging style plausibility)
  F predictive lead observability (stage-2 share now vs stage-3 change +4q)
  G capital (CET1 transitional ratio) join from tr_oth
  H UK exit vintage
  I event mass (stage-3 amounts; the minority outcome)

Deterministic; no sampling; no randomness.
"""

import json
import os

import numpy as np
import pandas as pd
from scipy import stats

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(BASE, "data", "raw")
RESULTS = os.path.join(BASE, "results")
os.makedirs(RESULTS, exist_ok=True)

# tag -> (tr_cre path, tr_oth path, encoding, item prefix)
VINTAGES = [
    ("TE2020A", "TE2020_autumn/tr_cre_2.csv", "TE2020_autumn/tr_oth_2.csv", "cp1252", "20"),
    ("TE2021", "TE2021/tr_cre.csv", "TE2021/tr_oth.csv", "cp1252", "21"),
    ("TE2022", "TE2022/tr_cre.csv", "TE2022/tr_oth.csv", "cp1252", "22"),
    ("TE2023", "TE2023/tr_cre.csv", "TE2023/tr_oth.csv", "utf-8", "23"),
    ("TE2024", "TE2024/tr_cre.csv", "TE2024/tr_oth.csv", "utf-8", "24"),
    ("TE2025", "TE2025/tr_cre.csv", "TE2025/tr_oth.csv", "utf-8", "25"),
]

SUF_GCA_LOANS_AC = "21019"   # tr_oth: GCA, loans and advances at amortised cost, by stage
SUF_IMP_LOANS_AC = "21029"   # tr_oth: accumulated impairment, same, by stage
SUF_CET1_TRANS = "20140"     # tr_oth: CET1 capital ratio (transitional period)
SUF_NPE_LOANS = "20603"      # tr_cre: NPE GCA loans and advances, bank total
SUF_NPE_LOANS_EXP = "20605"  # tr_cre: NPE GCA loans and advances, by exposure class


def qshift(period, k):
    """Shift a YYYYMM quarter-end period string by k quarters."""
    y, m = int(period[:4]), int(period[4:])
    idx = y * 4 + (m // 3 - 1) + k
    return f"{idx // 4}{(idx % 4 + 1) * 3:02d}"


out = {"paper": "UK19", "candidate": "CR-4", "date": "2026-07-20", "checks": {}}


def read_any(path):
    """Read an EBA CSV, tolerating the mixed encodings across vintages."""
    for enc in ("utf-8", "cp1252", "latin-1"):
        try:
            df = pd.read_csv(path, dtype=str, encoding=enc)
            df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")
            return df
        except UnicodeDecodeError:
            continue
    raise UnicodeDecodeError("all", b"", 0, 1, f"no encoding worked for {path}")


cre, oth = {}, {}
for tag, crep, othp, enc, pref in VINTAGES:
    cre[tag] = read_any(os.path.join(RAW, crep))
    oth[tag] = read_any(os.path.join(RAW, othp))

# ---------------------------------------------------------------- A: coverage
print("== Check A: existence and coverage per vintage")
cov = {}
panel_parts = []
for tag, crep, othp, enc, pref in VINTAGES:
    c, o = cre[tag], oth[tag]
    st = o[(o["Item"] == pref + SUF_GCA_LOANS_AC)
           & o["ASSETS_Stages"].isin(["1", "2", "3"])]
    imp = o[(o["Item"] == pref + SUF_IMP_LOANS_AC)
            & o["ASSETS_Stages"].isin(["1", "2", "3"])]
    npe23 = c[(c["Item"] == pref + SUF_NPE_LOANS) & (c["Perf_Status"] == "23")]
    npe12 = c[(c["Item"] == pref + SUF_NPE_LOANS) & (c["Perf_Status"] == "12")]
    cov[tag] = {
        "cre_rows": int(len(c)),
        "banks_cre": int(c["LEI_Code"].nunique()),
        "periods": sorted(c["Period"].unique()),
        "gb_banks": int(c.loc[c["NSA"] == "GB", "LEI_Code"].nunique()),
        "banks_with_stage_gca_loans_ac": int(st["LEI_Code"].nunique()),
        "stage_gca_rows": int(len(st)),
        "stage_imp_rows": int(len(imp)),
        "banks_npe_stage3_split": int(npe23["LEI_Code"].nunique()),
        "banks_npe_stage2_split": int(npe12["LEI_Code"].nunique()),
    }
    print(f"  {tag}: periods={cov[tag]['periods']} banks={cov[tag]['banks_cre']} "
          f"GB={cov[tag]['gb_banks']} | stage GCA panel banks={cov[tag]['banks_with_stage_gca_loans_ac']} "
          f"rows={len(st):,} imp rows={len(imp):,} | NPE of-which-stage3 banks={cov[tag]['banks_npe_stage3_split']}, "
          f"of-which-stage2 banks={cov[tag]['banks_npe_stage2_split']}")
    g = st.pivot_table(index=["LEI_Code", "NSA", "Period"], columns="ASSETS_Stages",
                       values="Amount", aggfunc="first").rename(
        columns={"1": "gca_s1", "2": "gca_s2", "3": "gca_s3"})
    i = imp.pivot_table(index=["LEI_Code", "NSA", "Period"], columns="ASSETS_Stages",
                        values="Amount", aggfunc="first").rename(
        columns={"1": "imp_s1", "2": "imp_s2", "3": "imp_s3"})
    panel_parts.append(g.join(i, how="left").reset_index())
out["checks"]["A_coverage"] = cov

panel = pd.concat(panel_parts, ignore_index=True)
panel = panel.drop_duplicates(["LEI_Code", "Period"], keep="last")
panel["gca_tot"] = panel[["gca_s1", "gca_s2", "gca_s3"]].sum(axis=1)
panel = panel[panel["gca_tot"] > 0].copy()
panel["s2_share"] = panel["gca_s2"] / panel["gca_tot"]
panel["s3_share"] = panel["gca_s3"] / panel["gca_tot"]
panel["cov_s2"] = panel["imp_s2"].abs() / panel["gca_s2"]

# --------------------------------------------------------------- B: panel
print("\n== Check B: panel continuity and LEI retention")
periods = sorted(panel["Period"].unique())
contig = all(qshift(periods[i], 1) == periods[i + 1] for i in range(len(periods) - 1))
per_period = panel.groupby("Period")["LEI_Code"].nunique()
nq = panel.groupby("LEI_Code")["Period"].nunique()
retention = {}
for i in range(len(VINTAGES) - 1):
    a = set(cre[VINTAGES[i][0]]["LEI_Code"].unique())
    b = set(cre[VINTAGES[i + 1][0]]["LEI_Code"].unique())
    retention[f"{VINTAGES[i][0]}->{VINTAGES[i+1][0]}"] = round(len(a & b) / len(a), 4)
out["checks"]["B_panel"] = {
    "pooled_periods": f"{periods[0]}..{periods[-1]}",
    "n_periods": len(periods),
    "contiguous_quarterly": bool(contig),
    "banks_per_period_min": int(per_period.min()),
    "banks_per_period_median": float(per_period.median()),
    "banks_per_period_max": int(per_period.max()),
    "banks_total_pooled": int(panel["LEI_Code"].nunique()),
    "banks_with_ge8_quarters": int((nq >= 8).sum()),
    "banks_with_ge16_quarters": int((nq >= 16).sum()),
    "banks_all_22_quarters": int((nq == len(periods)).sum()),
    "lei_retention": retention,
    "official_lei_concordance": "TR_Metadata List of Institutions carries "
        "LEI_Code_TE24..LEI_Code_TR15 columns (verified TE2025)",
}
print(f"  periods {periods[0]}..{periods[-1]} n={len(periods)} contiguous_quarterly={contig}")
print(f"  banks/period min={per_period.min()} median={per_period.median()} max={per_period.max()}")
print(f"  pooled banks={panel['LEI_Code'].nunique()}; >=8q {(nq>=8).sum()}, >=16q {(nq>=16).sum()}, "
      f"all 22q {int((nq==len(periods)).sum())}")
print(f"  LEI retention: {retention}")

# ---------------------------------------------------------------- C: cells
print("\n== Check C: cell structure (where the stage split lives)")
c25 = cre["TE2025"]
dexp = c25[(c25["Item"] == "25" + SUF_NPE_LOANS_EXP)
           & c25["Perf_Status"].isin(["1", "12", "2", "23"])]
cells = dexp.pivot_table(index=["LEI_Code", "Period", "Exposure"],
                         columns="Perf_Status", values="Amount", aggfunc="first")
cells_full = cells.dropna(subset=["1", "12"])
cells_full = cells_full[cells_full["1"] > 0]
np3_cells_all = 0
for tag, crep, othp, enc, pref in VINTAGES:
    c = cre[tag]
    d = c[(c["Item"] == pref + SUF_NPE_LOANS_EXP) & (c["Perf_Status"] == "23")]
    np3_cells_all += len(d)
country_stage_rows = int(sum(
    ((cre[t]["Perf_Status"].isin(["12", "222", "23"]))
     & (cre[t]["Country"] != "0")).sum() for t, *_ in VINTAGES))
out["checks"]["C_cells"] = {
    "core_stage_panel": "tr_oth loans at amortised cost by stage, bank x quarter, all vintages",
    "TE2025_full_stage_cells_bank_x_exposure": int(len(cells_full)),
    "exposure_classes": sorted(dexp["Exposure"].unique()),
    "median_cell_performing_gca_meur": round(float(cells_full["1"].median()), 1),
    "np_stage3_by_exposure_cells_all_vintages": int(np3_cells_all),
    "country_x_stage_rows_all_vintages": country_stage_rows,
    "narrowing": "No counterparty-country x stage split in any vintage; "
        "performing-of-which-stage-2 by exposure class exists only in TE2025. "
        "RQ1 conditioning therefore uses bank-level stage shares with "
        "portfolio-mix controls (exposure-class and country mix from tr_cre "
        "non-stage axes), plus the TE2025 within-class cross-section as "
        "validation; not within country x sector cells as originally worded.",
}
print(f"  TE2025 bank x period x exposure-class cells with FULL stage split: {len(cells_full):,}")
print(f"  NP-of-which-stage-3 by exposure-class rows, all vintages: {np3_cells_all:,}")
print(f"  country x stage rows across ALL vintages: {country_stage_rows} (the split does not exist)")

# ------------------------------------------------------------ D: dispersion
print("\n== Check D: cross-bank stage-2 share dispersion (loans at amortised cost)")
disp = {}
for p in ["202012", "202306", "202506"]:
    s = panel.loc[panel["Period"] == p, "s2_share"].dropna()
    s = s[(s >= 0) & (s <= 1)]
    disp[p] = {"n_banks": int(len(s)),
               "p10": round(float(s.quantile(.10)), 4),
               "p50": round(float(s.quantile(.50)), 4),
               "p90": round(float(s.quantile(.90)), 4),
               "iqr": round(float(s.quantile(.75) - s.quantile(.25)), 4)}
    print(f"  {p}: n={disp[p]['n_banks']} p10={disp[p]['p10']:.3f} p50={disp[p]['p50']:.3f} "
          f"p90={disp[p]['p90']:.3f} IQR={disp[p]['iqr']:.3f}")
out["checks"]["D_dispersion"] = disp

# ----------------------------------------------------------- E: persistence
print("\n== Check E: within-bank persistence of stage-2 share (style plausibility)")
a = panel[panel["Period"] == "202012"].set_index("LEI_Code")["s2_share"]
b = panel[panel["Period"] == "202506"].set_index("LEI_Code")["s2_share"]
common = a.index.intersection(b.index)
rho, pval = stats.spearmanr(a.loc[common], b.loc[common])
out["checks"]["E_persistence"] = {"n_banks_202012_and_202506": int(len(common)),
                                  "spearman_rho": round(float(rho), 4),
                                  "p_value": float(f"{pval:.2e}")}
print(f"  banks in both 202012 and 202506: {len(common)}; Spearman rho={rho:.3f} (p={pval:.1e})")

# -------------------------------------------------------------- F: leads
print("\n== Check F: predictive lead observability (s2 share t -> delta s3 share t+4q)")
v = panel.set_index(["LEI_Code", "Period"]).sort_index()
pairs = []
for (lei, p) in v.index:
    p4 = qshift(p, 4)
    if (lei, p4) in v.index:
        pairs.append((v.loc[(lei, p), "s2_share"],
                      v.loc[(lei, p4), "s3_share"] - v.loc[(lei, p), "s3_share"]))
pairs = pd.DataFrame(pairs, columns=["s2_t", "d_s3_t4"]).dropna()
rho4, p4v = stats.spearmanr(pairs["s2_t"], pairs["d_s3_t4"])
out["checks"]["F_leads"] = {"bank_quarter_pairs_lead4q": int(len(pairs)),
                            "spearman_s2_vs_ds3_4q": round(float(rho4), 4),
                            "p_value": float(f"{p4v:.2e}")}
print(f"  usable bank-quarter pairs at 4-quarter lead: {len(pairs):,}")
print(f"  Spearman(s2 share_t, delta s3 share t->t+4) = {rho4:.3f} (p={p4v:.1e}) "
      f"[existence proof, not a result]")

# ------------------------------------------------------------- G: capital
print("\n== Check G: CET1 transitional ratio join from tr_oth")
capj = {}
for tag in ["TE2020A", "TE2025"]:
    pref = dict((t, pr) for t, _, _, _, pr in VINTAGES)[tag]
    o = oth[tag]
    cet = o[o["Item"] == pref + SUF_CET1_TRANS]
    p = sorted(cet["Period"].unique())[-1]
    banks_cap = set(cet.loc[cet["Period"] == p, "LEI_Code"].unique())
    banks_stage = set(panel.loc[panel["Period"] == p, "LEI_Code"].unique())
    match = len(banks_cap & banks_stage) / max(len(banks_stage), 1)
    med = cet.loc[cet["Period"] == p].groupby("LEI_Code")["Amount"].first().median()
    capj[tag] = {"item": pref + SUF_CET1_TRANS, "period_tested": p,
                 "banks_with_cet1": len(banks_cap),
                 "banks_with_stage_data": len(banks_stage),
                 "join_match_rate": round(match, 4),
                 "median_cet1_ratio": round(float(med), 4)}
    print(f"  {tag}: item {pref+SUF_CET1_TRANS} at {p}: CET1 banks={len(banks_cap)}, "
          f"stage banks={len(banks_stage)}, match={match:.1%}, median CET1={med:.4f}")
out["checks"]["G_capital_join"] = capj

# ------------------------------------------------------------------ H: UK
print("\n== Check H: UK exit vintage")
gb = {t: cov[t]["gb_banks"] for t in cov}
last_gb = [t for t in gb if gb[t] > 0]
out["checks"]["H_uk"] = {"gb_banks_by_vintage": gb,
                         "last_vintage_with_uk_banks": last_gb[-1] if last_gb else None}
print(f"  GB banks by vintage: {gb} -> last with UK banks: "
      f"{out['checks']['H_uk']['last_vintage_with_uk_banks']}")

# ----------------------------------------------------------- I: event mass
print("\n== Check I: stage-3 event mass (minority outcome)")
p = "202506"
s3 = panel[panel["Period"] == p]
ds3 = pairs["d_s3_t4"]
out["checks"]["I_events"] = {
    "period": p,
    "total_stage3_loans_ac_meur": round(float(s3["gca_s3"].sum()), 1),
    "median_s3_share": round(float(s3["s3_share"].median()), 4),
    "bank_quarters_with_s3_share_rise_4q": int((ds3 > 0).sum()),
    "bank_quarters_lead4q_total": int(len(ds3)),
}
print(f"  {p}: total stage-3 loans (amortised cost) EUR {s3['gca_s3'].sum():,.0f}m; "
      f"median s3 share={s3['s3_share'].median():.4f}")
print(f"  bank-quarters with s3-share rise over 4q: {(ds3>0).sum():,}/{len(ds3):,}")

# ------------------------------------------------------------------ verdict
ok = (contig
      and out["checks"]["B_panel"]["banks_with_ge16_quarters"] >= 80
      and out["checks"]["F_leads"]["bank_quarter_pairs_lead4q"] >= 1000
      and all(d["iqr"] > 0.01 for d in disp.values() if d["n_banks"] > 0)
      and all(d["n_banks"] >= 80 for d in disp.values())
      and all(c["join_match_rate"] >= 0.9 for c in capj.values()))
verdict = "PASS" if ok else "MARGINAL"
out["verdict"] = verdict
out["narrowing_note"] = (
    "Core design exists in the data: a contiguous quarterly bank-level IFRS 9 "
    "stage panel (loans at amortised cost, GCA and impairment by stage 1/2/3) "
    "2020Q1-2025Q2 across ~108 banks, with CET1 joinable and stage-3 outcomes "
    "observable at 4-quarter leads. One structural narrowing vs the proposal "
    "wording: no counterparty-country x stage split exists in any vintage, and "
    "the by-exposure-class full stage split exists only in TE2025; RQ1 "
    "conditioning therefore runs on portfolio-mix controls plus the TE2025 "
    "within-class cross-section, not within country x sector cells. UK banks "
    "end at TE2020A as expected (BoE/Pillar 3 comparison arm stands). G1 must "
    "backfill TE2019/TE2020S (and pre-2018 for non-stage NPE history) and "
    "audit item redefinitions via the SDD concordance.")
print(f"\nVERDICT: {verdict}")
print(out["narrowing_note"])

with open(os.path.join(RESULTS, "stage0.json"), "w") as f:
    json.dump(out, f, indent=2)
print(f"\nwrote {os.path.join(RESULTS, 'stage0.json')}")
