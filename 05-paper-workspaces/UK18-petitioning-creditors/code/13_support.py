#!/usr/bin/env python3
"""UK18 (CR-3) step 4: supporting findings, run after the attack.

S1 full creditor-type composition, census-weighted, with the residual "other"
   bucket stated as an unresolved measurement problem rather than a result.
S2 RQ4 as the Stage-0 gate forced it to be restated: order versus no order, by
   HMRC and non-HMRC, right-censored, with the selection caveat and a
   name-match arm that does not depend on the snippet company number.
S3 aggregate reconciliation against the Insolvency Service June 2026 release,
   recomputed inside this pipeline.
S4 the census-level monthly HMRC series, which is the paper's actual product.
S5 coverage, the dissolved-firm constraint, and the jurisdiction-coverage
   finding that forced the v2 parser.
S6 minimum detectable effects for the two nulls this paper states.

Outputs: results/support.json
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import uk18lib as L  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"
RESULTS = ROOT / "results"
YEARS = ["2022", "2023", "2024", "2025", "2026"]
CENSOR_END = "2024-06-30"


def main() -> None:
    cen = pd.read_parquet(PROC / "census_petitions.parquet")
    lab = pd.read_parquet(PROC / "labelled_sample.parquet")
    core = lab[~lab.stratum.str.contains("backfill")]
    parsed = core[core.pet_v2.notna()].copy()
    orders = pd.read_parquet(PROC / "orders_census.parquet")
    official = pd.read_parquet(PROC / "official_compulsory.parquet")
    head = json.loads((RESULTS / "headline.json").read_text())
    e2_year = head["headline"]["year_profile_E2"]
    rates = {t: head["E2_poststratified_on_census_template"]["template_rates"][t]["rate_census_weighted"]
             for t in L.TEMPLATE_ORDER}
    cen = cen.assign(r_hmrc=cen.template.map(rates))
    Ny = cen.groupby("year").size()

    out: dict = {"paper": "UK18", "step": "13_support", "seed": L.SEED}

    # ------------------------------------------------------------------- S1
    types = sorted(parsed.ctype_v2.unique())
    comp = {}
    for t in types:
        cells = []
        per_year = {}
        for y in YEARS:
            g = parsed[parsed.year == y]
            k, n = int((g.ctype_v2 == t).sum()), int(len(g))
            cells.append((int(Ny[y]), k, n))
            per_year[y] = round(k / n, 4)
        pt, se, lo, hi, _ = L.strat_estimate(cells)
        kk = int((parsed.ctype_v2 == t).sum())
        comp[t] = {"census_weighted_share": round(pt, 4), "se": round(se, 4),
                   "normal95": [round(lo, 4), round(hi, 4)],
                   "sample_k": kk, "sample_n": int(len(parsed)),
                   "unweighted_share": round(kk / len(parsed), 4),
                   "by_year_sample": per_year}
    out["S1_creditor_type_composition"] = {
        "estimator": "year-stratified design estimate, census year weights, n=298 parsed notices",
        "types": comp,
        "residual_other_bucket": comp.get("other_trade_landlord_individual", {}).get(
            "census_weighted_share"),
        "caveat": "the residual bucket mixes trade creditors, landlords, insurers and individuals. "
                  "Separating them needs a Companies House name match on the petitioner, which is "
                  "not done here and is not attempted on 298 notices.",
    }

    # ------------------------------------------------------------------- S2
    order_nums = set(orders.company_number.dropna())
    off_nums = set(official.company_number.dropna())
    q = cen[(cen.published_date <= CENSOR_END)].copy()
    q_num = q[q.company_number_snip.notna()].copy()
    q_num["order"] = q_num.company_number_snip.isin(order_nums)
    q_num["official"] = q_num.company_number_snip.isin(off_nums)
    q_num["either"] = q_num.order | q_num.official

    # name-match arm: does not use the snippet company number at all
    ord_names = set(orders.company_name.dropna().map(L.norm_coname))
    q["name_key"] = q.company_name.map(L.norm_coname)
    q["order_by_name"] = q.name_key.isin(ord_names)

    def conv(df, col):
        hm = df[df.template == "ChD_CompaniesCourt"]
        nh = df[df.template != "ChD_CompaniesCourt"]
        z, p = L.two_prop_z(int(hm[col].sum()), len(hm), int(nh[col].sum()), len(nh))
        return {"hmrc_template_n": int(len(hm)), "hmrc_template_rate": round(float(hm[col].mean()), 4),
                "hmrc_wilson95": [round(x, 4) for x in L.wilson(int(hm[col].sum()), len(hm))],
                "other_n": int(len(nh)), "other_rate": round(float(nh[col].mean()), 4),
                "other_wilson95": [round(x, 4) for x in L.wilson(int(nh[col].sum()), len(nh))],
                "diff_pp": round(100 * (float(nh[col].mean()) - float(hm[col].mean())), 2),
                "z": round(z, 2), "p": round(p, 4)}

    out["S2_rq4_order_vs_no_order"] = {
        "restatement": "the Stage-0 gate showed only 4.1% of petitions attract a 2461 dismissal "
                       "notice, so RQ4 measures order versus no observed order and cannot "
                       "decompose the no-order branch into dismissed, withdrawn or paid",
        "censoring": f"petitions published 2022-01-01..{CENSOR_END}, outcomes observable to 2026-07",
        "numbered_arm": {
            "n": int(len(q_num)),
            "coverage_of_window": round(len(q_num) / len(q), 4),
            "to_gazette_order": round(float(q_num.order.mean()), 4),
            "to_official_compulsory": round(float(q_num.official.mean()), 4),
            "to_either": round(float(q_num.either.mean()), 4),
            "no_observed_order": round(1 - float(q_num.either.mean()), 4),
            "by_creditor_proxy": conv(q_num, "either"),
            "selection_caveat": "the snippet carries a company number for 98.4% of HMRC-template "
                                "notices but 51.8% of the next-largest template, so this arm is "
                                "not comparable across creditor types without the name arm below",
        },
        "name_match_arm": {
            "n": int(len(q)),
            "to_gazette_order_by_name": round(float(q.order_by_name.mean()), 4),
            "by_creditor_proxy": conv(q, "order_by_name"),
            "caveat": "normalised company-name match against the 14,128-order census; no company "
                      "number needed, so it covers 100% of the window, at the cost of name "
                      "collisions and renamed companies",
        },
        "dismissal_branch": {
            "dismissal_notices_2022_2026": 1018,
            "petitions_2022_2026": int(len(cen)),
            "ratio": round(1018 / len(cen), 4),
        },
    }

    # ------------------------------------------------------------------- S3
    gaz_m = orders.assign(month=orders.published_date.str[:7]).groupby("month").size().rename("gazette")
    off_m = official.groupby("month_registered").size().rename("official")
    lr = pd.read_csv(RAW / "insolvency_service" / "long_run_series_jun2026.csv")
    lr_m = pd.to_numeric(lr.set_index("period")["compliq_ew_nsa"], errors="coerce").rename("longrun")
    jm = pd.concat([gaz_m, off_m, lr_m], axis=1).loc["2022-01":"2026-06"].dropna()
    qq = jm.copy()
    qq.index = pd.PeriodIndex(qq.index, freq="M").asfreq("Q")
    qq = qq.groupby(level=0).sum()
    gaz_nums = set(orders.company_number.dropna())
    out["S3_reconciliation"] = {
        "months": int(len(jm)),
        "monthly_r_gazette_vs_official": round(float(jm.gazette.corr(jm.official)), 3),
        "quarterly_r_gazette_vs_official": round(float(qq.gazette.corr(qq.official)), 3),
        "mean_level_ratio": round(float((jm.gazette / jm.official).mean()), 3),
        "case_level_overlap": round(float(np.mean([n in off_nums for n in gaz_nums])), 3),
        "n_gazette_order_numbers": int(len(gaz_nums)),
        "gazette_orders_total": int(len(orders)),
    }

    # ------------------------------------------------------------------- S4
    mon = cen.groupby("month").agg(n=("r_hmrc", "size"), hmrc_share=("r_hmrc", "mean"))
    mon["hmrc_count"] = (mon.n * mon.hmrc_share).round(1)
    ser = {k: {"petitions": int(v.n), "hmrc_share": round(float(v.hmrc_share), 4),
               "hmrc_petitions": float(v.hmrc_count)} for k, v in mon.iterrows()}
    dec = mon[mon.index.str.endswith("-12")].hmrc_share.mean()
    jan = mon[mon.index.str.endswith("-01")].hmrc_share.mean()
    out["S4_monthly_census_series"] = {
        "n_months": int(len(mon)),
        "series": ser,
        "min_month": [mon.hmrc_share.idxmin(), round(float(mon.hmrc_share.min()), 4)],
        "max_month": [mon.hmrc_share.idxmax(), round(float(mon.hmrc_share.max()), 4)],
        "mean_december_share": round(float(dec), 4),
        "mean_january_share": round(float(jan), 4),
        "december_january_gap_pp": round(100 * float(jan - dec), 1),
        "note": "monthly shares are the census template composition carried through the "
                "post-stratified rates, so they carry no month-level sampling error, only the "
                "uncertainty in the nine stratum rates",
    }

    # ------------------------------------------------------------------- S5
    scot = cen.template.isin(["scots_craving", "company_address_frag"])
    v1_fail = core[core.pet_v1.isna()]
    out["S5_coverage_and_constraints"] = {
        "full_text_fetched": int(len(lab)),
        "census_size": int(len(cen)),
        "labelled_share_of_census": round(len(core) / len(cen), 5),
        "hours_to_complete_full_text_census_at_4s": round(len(cen) * 4.0 / 3600, 1),
        "scottish_route_share_of_census": round(float(scot.mean()), 4),
        "scottish_route_share_by_year": {y: round(float(scot[cen.year == y].mean()), 4) for y in YEARS},
        "v1_parser_failure_rate": round(float(core.pet_v1.isna().mean()), 4),
        "v1_failures_that_are_scottish_route": round(
            float(v1_fail.template.isin(["scots_craving", "company_address_frag"]).mean()), 4),
        "hmrc_share_of_scottish_route_notices": round(
            float(parsed[parsed.template.isin(["scots_craving", "company_address_frag"])].hmrc_v2.mean()), 4),
        "dissolved_firm_constraint": json.loads((RESULTS / "panel.json").read_text())[
            "dissolved_firm_constraint"],
        "northern_ireland_share_by_year": {
            y: round(float((cen[cen.year == y].template == "NI").mean()), 4) for y in YEARS},
    }

    # ------------------------------------------------------------------- S6
    n23, n24 = int((parsed.year == "2023").sum()), int((parsed.year == "2024").sum())
    out["S6_mde_for_stated_nulls"] = {
        "null_1": "no change in the HMRC share between 2023 and 2024",
        "null_1_observed_pp": round(100 * (e2_year["2024"] - e2_year["2023"]), 1),
        "null_1_mde_pp_sample_n60": round(100 * L.mde_two_prop(0.5, n23, n24), 1),
        "null_1_mde_pp_census_strata": round(100 * 2 * float(np.sqrt(
            sum((head["E2_poststratified_on_census_template"]["by_year"][y]["se"]) ** 2
                for y in ["2023", "2024"]))), 1),
        "null_2": "no change in the HMRC share between 2025 and 2026 to date",
        "null_2_observed_pp": round(100 * (e2_year["2026"] - e2_year["2025"]), 1),
        "null_2_mde_pp_census_strata": round(100 * 2 * float(np.sqrt(
            sum((head["E2_poststratified_on_census_template"]["by_year"][y]["se"]) ** 2
                for y in ["2025", "2026"]))), 1),
        "null_3": "no difference in petition-to-order conversion between HMRC and other creditors",
        "null_3_numbered_arm_pp": out["S2_rq4_order_vs_no_order"]["numbered_arm"][
            "by_creditor_proxy"]["diff_pp"],
        "null_3_name_arm_pp": out["S2_rq4_order_vs_no_order"]["name_match_arm"][
            "by_creditor_proxy"]["diff_pp"],
        "null_3_mde_pp_numbered_arm": round(100 * L.mde_two_prop(
            0.667,
            out["S2_rq4_order_vs_no_order"]["numbered_arm"]["by_creditor_proxy"]["hmrc_template_n"],
            out["S2_rq4_order_vs_no_order"]["numbered_arm"]["by_creditor_proxy"]["other_n"]), 2),
        "null_3_verdict": "the two arms disagree in sign at similar p values, so the difference is "
                          "an artefact of which matching key is used, not a finding",
        "note": "the census-strata MDE is small because the template mix is measured on the whole "
                "census; the binding uncertainty is the nine stratum rates estimated on 298 notices, "
                "which is common to all years and therefore largely differences out",
    }

    (RESULTS / "support.json").write_text(json.dumps(out, indent=2))

    print("UK18 step 13: supporting findings")
    print("  S1 creditor-type composition (census-weighted):")
    for t, d in sorted(comp.items(), key=lambda kv: -kv[1]["census_weighted_share"]):
        print(f"    {t:34s} {d['census_weighted_share']:6.1%}  95% "
              f"[{d['normal95'][0]:.1%},{d['normal95'][1]:.1%}]  k={d['sample_k']}/{d['sample_n']}")
    s2 = out["S2_rq4_order_vs_no_order"]
    print(f"  S2 RQ4: numbered arm n={s2['numbered_arm']['n']:,} "
          f"({s2['numbered_arm']['coverage_of_window']:.1%} of the window), "
          f"order or official CL {s2['numbered_arm']['to_either']:.1%}, "
          f"no observed order {s2['numbered_arm']['no_observed_order']:.1%}")
    b = s2["numbered_arm"]["by_creditor_proxy"]
    print(f"      HMRC template {b['hmrc_template_rate']:.1%} (n={b['hmrc_template_n']:,}) vs "
          f"other {b['other_rate']:.1%} (n={b['other_n']:,}), diff {b['diff_pp']:+.1f} pp, p={b['p']}")
    bn = s2["name_match_arm"]["by_creditor_proxy"]
    print(f"      name arm, all {s2['name_match_arm']['n']:,} petitions: HMRC "
          f"{bn['hmrc_template_rate']:.1%} vs other {bn['other_rate']:.1%}, "
          f"diff {bn['diff_pp']:+.1f} pp, p={bn['p']}")
    s3 = out["S3_reconciliation"]
    print(f"  S3 reconciliation: {s3['months']} months, quarterly r {s3['quarterly_r_gazette_vs_official']}, "
          f"case-level overlap {s3['case_level_overlap']:.1%}, level ratio {s3['mean_level_ratio']}")
    s4 = out["S4_monthly_census_series"]
    print(f"  S4 monthly series: {s4['n_months']} months, min {s4['min_month'][0]} "
          f"{s4['min_month'][1]:.1%}, max {s4['max_month'][0]} {s4['max_month'][1]:.1%}; "
          f"December mean {s4['mean_december_share']:.1%} vs January mean {s4['mean_january_share']:.1%} "
          f"({s4['december_january_gap_pp']:+.1f} pp)")
    s5 = out["S5_coverage_and_constraints"]
    print(f"  S5 coverage: {s5['labelled_share_of_census']:.2%} of the census has full text; "
          f"Scottish route {s5['scottish_route_share_of_census']:.1%} of the census, HMRC share "
          f"within it {s5['hmrc_share_of_scottish_route_notices']:.1%}; v1 would have dropped "
          f"{s5['v1_parser_failure_rate']:.1%} of notices, {s5['v1_failures_that_are_scottish_route']:.1%} "
          f"of them Scottish-route")
    s6 = out["S6_mde_for_stated_nulls"]
    print(f"  S6 MDE: 2023->2024 observed {s6['null_1_observed_pp']:+.1f} pp, MDE on the n=60 sample "
          f"{s6['null_1_mde_pp_sample_n60']:.1f} pp, MDE on census strata "
          f"{s6['null_1_mde_pp_census_strata']:.1f} pp")
    print(f"  wrote {RESULTS/'support.json'}")


if __name__ == "__main__":
    main()
