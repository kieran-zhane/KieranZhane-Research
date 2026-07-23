#!/usr/bin/env python3
"""UK18 red-team fixes: recomputation pass after the round-1 review.

Every quantity here answers a specific finding from the review record (one
verifier, two referees). Nothing was conceded on the strength of the reports
alone: each finding is recomputed against the stored panel before any text is
altered. Sections:

  M1  conversion, like for like. The manuscript's Methods 4.4 described both
      arms as testing conversion to "a Gazette winding-up order or an official
      compulsory-liquidation record"; the code's name arm matches Gazette
      orders only. The official record carries no company names (and covers
      England, Wales and Scotland only), so the either-outcome name arm is not
      constructible. Instead the three-way confound (matching key, outcome
      universe, population) is decomposed by holding two of the three fixed at
      a time.
  M2  minimum detectable effects recomputed at the stated 80 per cent power.
      13_support.py computed the census-strata MDEs as 2 x SE (a significance
      bound); the paper's own definition requires the 2.80 multiplier.
  M3  the rise family, base by base, and the withdrawal of the +17.1 joint
      cut, which multiplied the H2-2022 rebase by a firm-mix attenuation
      factor that attack A4 itself shows is mostly a dissolved-firm artefact.
  M4  uncertainty on the recovery decomposition (A1) by Jeffreys Monte Carlo,
      and the H2-2022-annualised rebase of it, which strengthens A1.
  M5  the rate-homogeneity sensitivity band: year shares recomputed with the
      two genuinely mixed strata at their pooled Wilson bounds.
  M6  audit of the government_other bucket (Advocate General routing) with an
      upper sensitivity recoding functionally-HMRC petitions.
  M7  audit of the bank_or_lender classifications and a false-negative sweep
      of the residual bucket.
  M8  the Edinburgh/Belfast submission-form stratum: company-number coverage
      and the edition-field evidence for the Scottish attribution.
  M9  geographic coverage of the official record in the numbered arm.
  M10 joint chi-square test of the leave-one-year-out divergences (B3).
  M11 mechanical check of the folk-figure claim against every interval the
      paper computes.
  M12 corrected small statements: Northern Ireland window endpoint, the
      degenerate-strata count, the HMRC-over-residual factor.

Deterministic, SEED=0. Reads data/processed/*.parquet and results/*.json;
writes results/redteam_fixes.json. Nothing upstream is modified.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

sys.path.insert(0, str(Path(__file__).resolve().parent))
import uk18lib as L  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
RESULTS = ROOT / "results"
YEARS = ["2022", "2023", "2024", "2025", "2026"]
CENSOR_END = "2024-06-30"
DRAWS = 20000

Z80 = 1.959963985 + 0.841621234  # the multiplier the paper's MDE definition requires


def conv_by_proxy(df: pd.DataFrame, col: str) -> dict:
    hm = df[df.template == "ChD_CompaniesCourt"]
    nh = df[df.template != "ChD_CompaniesCourt"]
    z, p = L.two_prop_z(int(hm[col].sum()), len(hm), int(nh[col].sum()), len(nh))
    return {"hmrc_template_n": int(len(hm)),
            "hmrc_template_rate": round(float(hm[col].mean()), 4),
            "other_n": int(len(nh)), "other_rate": round(float(nh[col].mean()), 4),
            "diff_pp": round(100 * (float(nh[col].mean()) - float(hm[col].mean())), 2),
            "z": round(z, 2), "p": round(p, 4)}


def main() -> None:
    cen = pd.read_parquet(PROC / "census_petitions.parquet")
    lab = pd.read_parquet(PROC / "labelled_sample.parquet")
    core = lab[~lab.stratum.str.contains("backfill")]
    parsed = core[core.pet_v2.notna()].copy()
    orders = pd.read_parquet(PROC / "orders_census.parquet")
    official = pd.read_parquet(PROC / "official_compulsory.parquet")
    head = json.loads((RESULTS / "headline.json").read_text())
    atk = json.loads((RESULTS / "attack.json").read_text())
    sup = json.loads((RESULTS / "support.json").read_text())

    tr = head["E2_poststratified_on_census_template"]["template_rates"]
    rates_cw = {t: tr[t]["rate_census_weighted"] for t in L.TEMPLATE_ORDER}
    cen = cen.assign(r_hmrc=cen.template.map(rates_cw))

    out: dict = {"paper": "UK18", "step": "9x_redteam_fixes", "seed": L.SEED}

    # ================================================================== M1
    # Conversion, like for like. Both arms rebuilt exactly as 13_support.py
    # builds them, then the three confounded differences are separated.
    order_nums = set(orders.company_number.dropna())
    off_nums = set(official.company_number.dropna())
    ord_names = set(orders.company_name.dropna().map(L.norm_coname))

    q = cen[cen.published_date <= CENSOR_END].copy()
    q["name_key"] = q.company_name.map(L.norm_coname)
    q["order_by_name"] = q.name_key.isin(ord_names)
    q_num = q[q.company_number_snip.notna()].copy()
    q_num["order"] = q_num.company_number_snip.isin(order_nums)
    q_num["official"] = q_num.company_number_snip.isin(off_nums)
    q_num["either"] = q_num.order | q_num.official

    # contamination of the template proxy: HMRC petitions outside the ChD arm
    p_e2 = head["E2_poststratified_on_census_template"]["overall"]["point"]
    w_chd = tr["ChD_CompaniesCourt"]["census_share"]
    contam = (p_e2 - w_chd) / (1 - w_chd)  # share of the non-ChD arm that is HMRC
    atten = 1 - contam                      # measured diff = atten x true diff
    mde_measured = sup["S6_mde_for_stated_nulls"]["null_3_mde_pp_numbered_arm"]

    out["M1_conversion_like_for_like"] = {
        "finding": "Methods 4.4 described the name arm as matching against the official "
                   "record as well; the code matches Gazette orders only. The official "
                   "file carries company numbers but no names, so an either-outcome name "
                   "arm cannot be built. The comparison is restated like for like.",
        "as_published": {
            "numbered_arm_either_outcome": sup["S2_rq4_order_vs_no_order"]["numbered_arm"]["to_either"],
            "name_arm_order_only": sup["S2_rq4_order_vs_no_order"]["name_match_arm"]["to_gazette_order_by_name"],
        },
        "overall_rates": {
            "numbered_subset_order_only": round(float(q_num.order.mean()), 4),
            "numbered_subset_official_only": round(float(q_num.official.mean()), 4),
            "numbered_subset_either": round(float(q_num.either.mean()), 4),
            "numbered_subset_name_key_order_only": round(float(q_num.order_by_name.mean()), 4),
            "full_window_name_key_order_only": round(float(q.order_by_name.mean()), 4),
            "n_numbered": int(len(q_num)), "n_window": int(len(q)),
        },
        "by_template_proxy": {
            "numbered_number_key_order_only": conv_by_proxy(q_num, "order"),
            "numbered_number_key_either": conv_by_proxy(q_num, "either"),
            "numbered_name_key_order_only": conv_by_proxy(q_num, "order_by_name"),
            "full_window_name_key_order_only": conv_by_proxy(q, "order_by_name"),
        },
        "decomposition_note": "holding population (numbered subset) and outcome (Gazette "
                              "order) fixed and switching only the key isolates the key "
                              "effect; switching outcome on the numbered arm isolates the "
                              "outcome-universe effect; extending the name arm to the full "
                              "window isolates the population effect.",
        "proxy_misclassification": {
            "hmrc_share_of_census": p_e2,
            "chd_template_census_share": w_chd,
            "hmrc_share_of_non_chd_arm": round(contam, 4),
            "attenuation_factor_on_true_creditor_diff": round(atten, 4),
            "mde_pp_on_template_split": mde_measured,
            "mde_pp_on_creditor_scale_after_attenuation": round(mde_measured / atten, 2),
            "note": "the split is HMRC-template versus non-HMRC-template, not HMRC versus "
                    "others: about one HMRC petition in ten (Advocate General and NI "
                    "filings) sits in the comparison arm, attenuating any true creditor "
                    "difference toward the null",
        },
    }

    # ================================================================== M2
    e2y = head["E2_poststratified_on_census_template"]["by_year"]
    se = {y: e2y[y]["se"] for y in YEARS}
    mde1 = Z80 * float(np.sqrt(se["2023"] ** 2 + se["2024"] ** 2))
    mde2 = Z80 * float(np.sqrt(se["2025"] ** 2 + se["2026"] ** 2))
    out["M2_mde_recomputed_at_80pc_power"] = {
        "finding": "13_support.py computed the census-strata MDEs as 2 x SE, a 5 per cent "
                   "significance detectability bound, while Methods 4.2 states 80 per cent "
                   "power; the correct multiplier is 2.80.",
        "null_2023_2024": {"observed_pp": sup["S6_mde_for_stated_nulls"]["null_1_observed_pp"],
                           "mde_pp_as_published": 3.6, "mde_pp_corrected": round(100 * mde1, 1)},
        "null_2025_2026": {"observed_pp": sup["S6_mde_for_stated_nulls"]["null_2_observed_pp"],
                           "mde_pp_as_published": 3.6, "mde_pp_corrected": round(100 * mde2, 1)},
        "both_nulls_survive": bool(abs(sup["S6_mde_for_stated_nulls"]["null_1_observed_pp"]) < 100 * mde1
                                   and abs(sup["S6_mde_for_stated_nulls"]["null_2_observed_pp"]) < 100 * mde2),
        "n60_mde_reconciliation": {
            "attack_B5_n60_n60": round(100 * L.mde_two_prop(0.5, 60, 60), 1),
            "support_S6_n60_n59": round(100 * L.mde_two_prop(0.5, 60, 59), 1),
            "note": "both are correct at their own sample sizes; the manuscript quoted the "
                    "two without saying so",
        },
    }

    # ================================================================== M3
    # The rise family. Monthly census shares under the pooled census-weighted
    # rates (identical to S4), aggregated to the bases the referees name.
    mon = cen.groupby("month").agg(n=("r_hmrc", "size"), s=("r_hmrc", "mean"))
    mon["hmrc"] = mon.n * mon.s

    def window_share(months: list[str]) -> tuple[float, int]:
        w = mon.loc[months]
        return float(w.hmrc.sum() / w.n.sum()), int(w.n.sum())

    h2_22, n_h2_22 = window_share([f"2022-{m:02d}" for m in range(7, 13)])
    h2_25, n_h2_25 = window_share([f"2025-{m:02d}" for m in range(7, 13)])
    y22 = e2y["2022"]["point"]
    y23 = e2y["2023"]["point"]
    y25 = e2y["2025"]["point"]
    att_h2 = atk["attack_A_composition"]["A6_joint_least_favourable_cut"]["firm_mix_attenuation_factor"]
    att_cal = atk["attack_A_composition"]["A4_firm_mix_standardisation"]["attenuation_by_year_pair"]["2022->2025"]

    out["M3_rise_family_and_withdrawal"] = {
        "finding": "the abstract's +17.1 pp (1.48x) multiplied the H2-2022 rebased rise by "
                   "a firm-mix attenuation factor that A4 itself shows is mostly the "
                   "dissolved-firm selection artefact (coverage-stable pairs give 0.94 to "
                   "1.11); it is also not the smallest member of the paper's own menu. The "
                   "single number is withdrawn and the family is reported instead.",
        "family_pp": {
            "calendar_2022_to_2025_crude": round(100 * (y25 - y22), 1),
            "calendar_crude_jeffreys95": head["headline_change_2022_to_2025"]["E2_change_mc95_pp"],
            "H2_2022_to_calendar_2025": round(100 * (y25 - h2_22), 1),
            "H2_2022_to_H2_2025_like_for_like": round(100 * (h2_25 - h2_22), 1),
            "plateau_2023_to_2025": round(100 * (y25 - y23), 1),
        },
        "bases": {
            "H2_2022": {"share": round(h2_22, 4), "n": n_h2_22},
            "H2_2025": {"share": round(h2_25, 4), "n": n_h2_25},
            "note_on_H2_2022": "still inside the resumption transient: the monthly series "
                               "keeps rising through H1 2023 (44.8 per cent in 2023-01 to "
                               "58.6 in 2023-06) before plateauing",
        },
        "withdrawn": {
            "joint_cut_pp": 17.1, "joint_cut_ratio": 1.48,
            "reason_1": "multiplies a valid rebase by an attenuation factor the paper's own "
                        "A4 invalidates as mostly dissolved-firm selection",
            "reason_2": "not least favourable even within the paper's own menu: the "
                        "like-for-like H2-to-H2 rise is smaller before attenuation, and a "
                        "2023 plateau base gives a far smaller figure",
            "attenuation_factor_applied_in_A6": att_h2,
            "attenuation_factor_quoted_in_A4": att_cal,
            "note": "A4's text quoted the calendar-pair factor 0.764 while A6 applied the "
                    "H2-based 0.7509; the discrepancy was undisclosed",
        },
    }

    # ================================================================== M4
    # Jeffreys Monte Carlo uncertainty on the A1 recovery decomposition.
    def year_cells(year: str | None):
        sub = cen if year is None else cen[cen.year == year]
        N = sub.template.value_counts()
        cells = []
        for t in L.TEMPLATE_ORDER:
            N_t = int(N.get(t, 0))
            if N_t == 0:
                continue
            g = parsed[parsed.template == t]
            cells.append((N_t, int(g.hmrc_v2.sum()), int(len(g))))
        return cells

    rng = np.random.default_rng(L.SEED)

    def draws_for(cells):
        N = sum(c[0] for c in cells)
        acc = np.zeros(DRAWS)
        for N_h, k_h, n_h in cells:
            acc += (N_h / N) * L.jeffreys_draws(k_h, n_h, DRAWS, rng)
        return acc

    d22 = draws_for(year_cells("2022"))
    d25 = draws_for(year_cells("2025"))
    N22, N25 = 3336, 6881
    rec = (N25 * d25 - N22 * d22) / (N25 - N22)
    # H2-2022-annualised base: template mix of the H2-2022 census rows
    h2_rows = cen[(cen.year == "2022") & (cen.month >= "2022-07")]
    d_h2 = draws_for([(int((h2_rows.template == t).sum()),
                       int(parsed[parsed.template == t].hmrc_v2.sum()),
                       int(len(parsed[parsed.template == t])))
                      for t in L.TEMPLATE_ORDER if (h2_rows.template == t).sum() > 0])
    N_h2_ann = 2 * len(h2_rows)
    rec_h2 = (N25 * d25 - N_h2_ann * d_h2) / (N25 - N_h2_ann)
    out["M4_recovery_share_uncertainty"] = {
        "finding": "the abstract's 87.4 per cent recovery share carried no interval, and "
                   "the H2-rebase objection to the 2022 base was never applied to it.",
        "calendar_2022_base": {
            "point": atk["attack_A_composition"]["A1_level_decomposition"]["share_of_recovery_that_is_hmrc"],
            "jeffreys_mc95": [round(float(np.quantile(rec, 0.025)), 4),
                              round(float(np.quantile(rec, 0.975)), 4)],
        },
        "H2_2022_annualised_base": {
            "annualised_base_petitions": N_h2_ann,
            "recovery_petitions": N25 - N_h2_ann,
            "point": round((N25 * y25 - N_h2_ann * h2_22) / (N25 - N_h2_ann), 4),
            "jeffreys_mc95": [round(float(np.quantile(rec_h2, 0.025)), 4),
                              round(float(np.quantile(rec_h2, 0.975)), 4)],
            "note": "a share above one means non-HMRC volume fell on this base",
        },
        "least_favourable_base": "calendar 2022; every rebase that answers the CIGA-taper "
                                 "objection raises the HMRC share of the recovery, so the "
                                 "calendar figure is the one the abstract carries",
    }

    # ================================================================== M5
    # Rate-homogeneity sensitivity: the two genuinely mixed strata at their
    # pooled Wilson bounds, other strata at their pooled rates.
    wl_cf = L.wilson(16, 23)
    wl_ni = L.wilson(1, 6)
    band = {}
    for y in YEARS:
        sub = cen[cen.year == y]
        base = {t: rates_cw[t] for t in L.TEMPLATE_ORDER}
        lo_r = dict(base, company_address_frag=wl_cf[0], NI=wl_ni[0])
        hi_r = dict(base, company_address_frag=wl_cf[1], NI=wl_ni[1])
        pt = float(sub.template.map(base).mean())
        lo = float(sub.template.map(lo_r).mean())
        hi = float(sub.template.map(hi_r).mean())
        band[y] = {"point": round(pt, 4), "lo": round(lo, 4), "hi": round(hi, 4),
                   "half_width_pp": round(100 * (hi - lo) / 2, 1)}
    out["M5_rate_homogeneity_band"] = {
        "finding": "year and month profiles hold the nine stratum rates fixed across the "
                   "window (an assumption Methods never stated); the band lets the two "
                   "mixed strata move anywhere in their pooled Wilson intervals in any "
                   "year, which is the worst case the labelled data admit.",
        "mixed_strata_wilson": {"company_address_frag": [round(x, 4) for x in wl_cf],
                                "NI": [round(x, 4) for x in wl_ni]},
        "year_bands": band,
        "rise_2022_2025_band_pp": [round(100 * (band["2025"]["lo"] - band["2022"]["hi"]), 1),
                                   round(100 * (band["2025"]["hi"] - band["2022"]["lo"]), 1)],
        "note": "the band widens each year interval by about plus or minus 1.5 to 2 pp "
                "beyond the quoted sampling intervals; the 2023-2024 and 2025-2026 nulls "
                "and the direction of every step survive, and the plateau reading holds",
    }

    # ================================================================== M6
    # Advocate General routing audit.
    gov = parsed[parsed.ctype_v2 == "government_other"]
    ag_mask = gov.pet_v2.str.upper().str.contains("ADVOCATE GENERAL", na=False)
    ag = gov[ag_mask]
    scots_hmrc = parsed[(parsed.template.isin(["scots_craving", "company_address_frag"]))
                        & (parsed.hmrc_v2 == 1)]
    ag_in_hmrc = scots_hmrc.pet_v2.str.upper().str.contains("ADVOCATE GENERAL", na=False)
    # sensitivity: recode AG-classified government_other rows as HMRC
    parsed_s = parsed.copy()
    parsed_s.loc[ag.index, "hmrc_v2"] = 1
    cells_s = []
    N = cen.template.value_counts()
    for t in L.TEMPLATE_ORDER:
        N_t = int(N.get(t, 0))
        if N_t == 0:
            continue
        g = parsed_s[parsed_s.template == t]
        cells_s.append((N_t, int(g.hmrc_v2.sum()), int(len(g))))
    pt_s, _, _, _, _ = L.strat_estimate(cells_s)
    mc_s, lo_s, hi_s, _ = L.poststrat_posterior(cells_s, DRAWS, L.SEED)
    gov_up = gov.pet_v2.str.upper()
    out["M6_advocate_general_audit"] = {
        "finding": "a bare Advocate General petitioner string would route to "
                   "government_other under the classifier's pattern order; Advocate "
                   "General petitions are HMRC's Scottish filing route, so the headline "
                   "could be biased down. The audit finds the risk is empirically empty "
                   "in the labelled sample.",
        "government_other_n": int(len(gov)),
        "advocate_general_in_government_other": int(ag_mask.sum()),
        "government_other_composition": {
            "secretary_of_state": int(gov_up.str.contains("SECRETARY OF STATE").sum()),
            "ni_department_of_finance_rating": int(gov_up.str.contains(
                "DEPARTMENT OF FINANCE").sum()),
        },
        "scottish_hmrc_notices_labelled": int(len(scots_hmrc)),
        "of_which_advocate_general_string": int(ag_in_hmrc.sum()),
        "audit_verdict": "every one of the 16 Scottish-route HMRC notices is an Advocate "
                         "General filing whose extracted string retains the Commissioners "
                         "for HM Revenue and Customs phrase, so the HMRC pattern (checked "
                         "first) classifies it correctly; no bare Advocate General string "
                         "occurs anywhere in the labelled sample, and the eight "
                         "government_other notices are three Secretary of State petitions "
                         "and five Northern Ireland rating-authority petitions",
        "sensitivity_recode_ag_as_hmrc": {
            "E2_point": round(pt_s, 4),
            "jeffreys_mc95": [round(lo_s, 4), round(hi_s, 4)],
            "shift_pp_vs_published": round(100 * (pt_s - p_e2), 2),
        },
    }

    # ================================================================== M7
    # Bank classifier audit.
    bank = parsed[parsed.ctype_v2 == "bank_or_lender"]
    named = bank.pet_v2.str.upper().str.contains(
        "HSBC|BARCLAY|LLOYDS|NATWEST|NATIONAL WESTMINSTER|SANTANDER|CLYDESDALE|"
        "HANDELSBANKEN|CLOSE BROTHERS|FUNDING CIRCLE|IWOCA|ALLICA|OAKNORTH|SHAWBROOK|"
        "ALDERMORE|PARAGON|METRO BANK|STARLING|BIBBY|ULTIMATE FINANCE|INVESTEC|"
        "TRIPLE POINT|LEUMI|ARBUTHNOT|CYNERGY|RECOGNISE|BANK", na=False, regex=True)
    resid = parsed[parsed.ctype_v2 == "other_trade_landlord_individual"]
    sweep = resid.pet_v2.str.upper().str.contains(
        r"\bBANK|FUNDING|\bLOANS?\b|\bCREDIT\b|LEASING|FACTORING|ASSET FINANCE|"
        r"MERCANTILE|HIRE PURCHASE|BRIDGING", na=False, regex=True)
    # sensitivity: recode the sweep matches as lenders in the S1 estimator
    is_lender = (parsed.ctype_v2 == "bank_or_lender") | sweep.reindex(parsed.index,
                                                                      fill_value=False)
    Ny = cen.groupby("year").size()
    cells_l = []
    for y in YEARS:
        gy = parsed[parsed.year == y]
        cells_l.append((int(Ny[y]), int(is_lender[gy.index].sum()), int(len(gy))))
    pt_l, se_l, lo_l, hi_l, _ = L.strat_estimate(cells_l)
    out["M7_bank_classifier_audit"] = {
        "finding": "the bank_or_lender pattern mixes named institutions with generic "
                   "suffix patterns (FINANCE LTD, CAPITAL LTD, LENDING) on a 14-notice "
                   "cell, and the classifier has no reported audit unlike the parser.",
        "bank_cell_n": int(len(bank)),
        "matched_by_named_institution_or_bank": int(named.sum()),
        "matched_by_generic_suffix_only": int((~named).sum()),
        "residual_bucket_n": int(len(resid)),
        "residual_lender_like_names_on_wider_sweep": int(sweep.sum()),
        "hand_audit": "all 14 in-cell strings inspected in session: each is a "
                      "deposit-taking bank, a named non-bank lender, or an equipment or "
                      "invoice finance company by name; no false positive found. The "
                      "wider sweep of the residual bucket finds petitions by an insurance "
                      "premium finance lender (five notices), an equipment lessor and a "
                      "bridging lender that the pattern missed, so the classifier's "
                      "recall is imperfect in exactly the direction the paper assumed: "
                      "4.5 per cent is a lower bound on lender-initiated petitions, "
                      "before counting assignees and debt purchasers petitioning in "
                      "their own names, which no regex can recover.",
        "sensitivity_recode_sweep_matches_as_lenders": {
            "sample_k": int(is_lender.sum()), "sample_n": int(len(parsed)),
            "census_weighted_share": round(pt_l, 4),
            "normal95": [round(lo_l, 4), round(hi_l, 4)],
        },
    }

    # ================================================================== M8
    # The Edinburgh/Belfast submission-form stratum.
    cf_cen = cen[cen.template == "company_address_frag"]
    cf_lab = core[core.template == "company_address_frag"]
    out["M8_submission_form_stratum"] = {
        "finding": "the census-level 'Scottish submission form' label resolves the "
                   "Edinburgh/Belfast ambiguity by assertion; the labelled notices' "
                   "edition field settles it for the sample.",
        "census_n": int(len(cf_cen)),
        "census_rows_with_snippet_company_number": int(cf_cen.company_number_snip.notna().sum()),
        "labelled_n": int(len(cf_lab)),
        "labelled_edition_counts": {str(k): int(v)
                                    for k, v in cf_lab.edition.value_counts(dropna=False).items()},
    }

    # ================================================================== M9
    # Geography of the official record in the numbered arm.
    q_num["juris"] = q_num.jurisdiction
    by_j = {}
    for j, g in q_num.groupby("juris"):
        by_j[j] = {"n": int(len(g)),
                   "to_official": round(float(g.official.mean()), 4),
                   "to_gazette_order": round(float(g.order.mean()), 4)}
    out["M9_official_record_geography"] = {
        "finding": "the record-level official file covers England, Wales and Scotland "
                   "(manifest), so the numbered arm's either-outcome is differentially "
                   "weaker for Northern Ireland petitions.",
        "numbered_arm_by_jurisdiction": by_j,
    }

    # ================================================================== M10
    loo = atk["attack_B_parser_coverage"]["B3_template_map_stability"]["leave_one_year_out"]
    zs = np.array([loo[y]["z"] for y in YEARS])
    chi2 = float((zs ** 2).sum())
    out["M10_loo_joint_test"] = {
        "z_by_year": {y: loo[y]["z"] for y in YEARS},
        "chi2": round(chi2, 2), "df": 5,
        "p": round(float(stats.chi2.sf(chi2, 5)), 3),
        "note": "closes the ex-post sampling-error objection to the Stage-0-to-census "
                "divergences jointly rather than year by year",
    }

    # ================================================================== M11
    e1 = head["E1_year_stratified_design"]
    e2o = head["E2_poststratified_on_census_template"]["overall"]
    b6 = atk["attack_B_parser_coverage"]["B6_day_clustered_bootstrap_of_headline"]
    intervals = {
        "E0_wilson": head["E0_pooled_sample_unweighted_incl_backfill"]["wilson95"],
        "E1_normal": e1["normal95"], "E1_jeffreys": e1["jeffreys_mc95"],
        "E2_jeffreys": e2o["jeffreys_mc95"], "E2_day_clustered": b6["overall_cluster_95"],
        "E2_manski": e2o["manski_bounds"],
        "year_2025_jeffreys": e2y["2025"]["jeffreys_mc95"],
        "year_2025_day_clustered": b6["by_year_cluster_95"]["2025"],
        "year_2026_jeffreys": e2y["2026"]["jeffreys_mc95"],
        "year_2026_day_clustered": b6["by_year_cluster_95"]["2026"],
        "E1_2025_wilson": e1["per_year"]["2025"]["wilson95"],
        "anchor_2016_wilson": atk["attack_A_composition"]["A3_pre_covid_anchor"][
            "backfill_labelled"]["2016"]["wilson95"],
    }
    contains = {k: bool(v[0] <= 0.60 <= v[1]) for k, v in intervals.items()}
    out["M11_folk_figure_check"] = {
        "finding": "the abstract claimed 60 per cent 'lies outside every interval computed "
                   "here'; mechanically false as a universal.",
        "intervals": intervals,
        "contains_60pc": contains,
        "corrected_claim": "60 per cent lies outside every 95 per cent interval for the "
                           "2022-2026 window share, and inside the 2025 and 2026 year "
                           "intervals: the folk figure fails as a description of the "
                           "window average and cannot be rejected as a description of "
                           "the current period",
    }

    # ================================================================== M12
    ni = sup["S5_coverage_and_constraints"]["northern_ireland_share_by_year"]
    s1 = sup["S1_creditor_type_composition"]["types"]
    factor = s1["hmrc"]["census_weighted_share"] / s1["other_trade_landlord_individual"][
        "census_weighted_share"]
    out["M12_small_statement_corrections"] = {
        "northern_ireland_share_by_year": ni,
        "ni_correction": "3.8 per cent is the 2025 peak; the window endpoint (2026 to 19 "
                         "July) is 2.9 per cent",
        "degenerate_strata": "six of the nine strata are degenerate in the labelled "
                             "sample: five at exactly 0 (BPC 0/85, HCJ_other 0/40, "
                             "scots_craving 0/12, county_court 0/5, district_registry "
                             "0/2) and one at exactly 1 (ChD Companies Court 125/125); "
                             "the manuscript said five",
        "hmrc_over_residual_factor": round(factor, 2),
        "factor_correction": "1.36 unrounded (0.5025/0.3706); the manuscript's 1.35 came "
                             "from the rounded display values",
        "abstract_sample_description": "E2 rates rest on the 298 parsed in-window "
                                       "notices, not the 360-notice fetched sample",
    }

    (RESULTS / "redteam_fixes.json").write_text(json.dumps(out, indent=2))

    # ------------------------------------------------------------------ report
    m1 = out["M1_conversion_like_for_like"]
    print("UK18 9x red-team fixes")
    print("  M1 conversion rates: numbered/number/order "
          f"{m1['overall_rates']['numbered_subset_order_only']:.1%}, "
          f"numbered/number/either {m1['overall_rates']['numbered_subset_either']:.1%}, "
          f"numbered/name/order {m1['overall_rates']['numbered_subset_name_key_order_only']:.1%}, "
          f"full/name/order {m1['overall_rates']['full_window_name_key_order_only']:.1%}")
    for k in ["numbered_number_key_order_only", "numbered_number_key_either",
              "numbered_name_key_order_only", "full_window_name_key_order_only"]:
        d = m1["by_template_proxy"][k]
        print(f"      {k:34s} diff {d['diff_pp']:+.2f} pp  p={d['p']}")
    print(f"      proxy contamination {m1['proxy_misclassification']['hmrc_share_of_non_chd_arm']:.1%}, "
          f"MDE on creditor scale {m1['proxy_misclassification']['mde_pp_on_creditor_scale_after_attenuation']} pp")
    m2 = out["M2_mde_recomputed_at_80pc_power"]
    print(f"  M2 MDEs: 2023-24 {m2['null_2023_2024']['mde_pp_corrected']} pp, "
          f"2025-26 {m2['null_2025_2026']['mde_pp_corrected']} pp (was 3.6); both nulls survive: "
          f"{m2['both_nulls_survive']}")
    m3 = out["M3_rise_family_and_withdrawal"]["family_pp"]
    print(f"  M3 rise family: crude {m3['calendar_2022_to_2025_crude']}, H2->2025 "
          f"{m3['H2_2022_to_calendar_2025']}, H2->H2 {m3['H2_2022_to_H2_2025_like_for_like']}, "
          f"2023->2025 {m3['plateau_2023_to_2025']}; +17.1 (1.48x) WITHDRAWN")
    m4 = out["M4_recovery_share_uncertainty"]
    print(f"  M4 recovery share: calendar base {m4['calendar_2022_base']['point']:.1%} "
          f"{m4['calendar_2022_base']['jeffreys_mc95']}, H2-annualised base "
          f"{m4['H2_2022_annualised_base']['point']:.1%} {m4['H2_2022_annualised_base']['jeffreys_mc95']}")
    m5 = out["M5_rate_homogeneity_band"]
    print(f"  M5 homogeneity band 2025: {m5['year_bands']['2025']['lo']:.1%} to "
          f"{m5['year_bands']['2025']['hi']:.1%}; rise band {m5['rise_2022_2025_band_pp']}")
    m6 = out["M6_advocate_general_audit"]
    print(f"  M6 Advocate General: {m6['advocate_general_in_government_other']} of "
          f"{m6['government_other_n']} government_other; recode shifts E2 by "
          f"{m6['sensitivity_recode_ag_as_hmrc']['shift_pp_vs_published']:+.2f} pp to "
          f"{m6['sensitivity_recode_ag_as_hmrc']['E2_point']:.1%}")
    print("      bank cell names for hand audit:")
    for s in sorted(bank.pet_v2):
        print(f"        {s}")
    print("      residual-bucket wider-sweep matches:")
    for s in sorted(resid[sweep].pet_v2):
        print(f"        {s}")
    m8 = out["M8_submission_form_stratum"]
    print(f"  M8 submission form: {m8['census_rows_with_snippet_company_number']} of "
          f"{m8['census_n']} census rows carry a number; editions {m8['labelled_edition_counts']}")
    print(f"  M9 numbered arm by jurisdiction: "
          + ", ".join(f"{j} n={d['n']} official {d['to_official']:.1%}"
                      for j, d in out['M9_official_record_geography'][
                          'numbered_arm_by_jurisdiction'].items()))
    print(f"  M10 LOO joint chi2 {out['M10_loo_joint_test']['chi2']} on 5 df, "
          f"p={out['M10_loo_joint_test']['p']}")
    print(f"  M11 intervals containing 60%: "
          + ", ".join(k for k, v in out['M11_folk_figure_check']['contains_60pc'].items() if v))
    print(f"  wrote {RESULTS/'redteam_fixes.json'}")


if __name__ == "__main__":
    main()
