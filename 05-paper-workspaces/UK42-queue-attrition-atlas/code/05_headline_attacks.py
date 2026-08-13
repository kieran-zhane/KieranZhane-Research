"""UK-42 G2. The descriptive cross-design atlas, and the recording diagnostic.

REWRITTEN 13 August 2026. An earlier version of this script computed a
"cross-design queue-attrition ratio", attached the verdict words WEAKENED and
OVERTURNED to two attacks on it, and published the largest of a hand-written
list of seven cuts as the least favourable defensible cut. The adversarial
protocol v2 register (attacks/ATTACK-REGISTER-V2.md, Part 0) established that
both attacks were unfailable by construction: each conditioned the attacked
population on not having experienced the counted event, so the attacked rate is
bounded above by the naive rate with probability one and the ratio could only
fall. No numeric threshold separating the three verdict words was ever
registered. Those verdicts and that least-favourable reading are withdrawn and
this script no longer produces them.

What it produces now is a descriptive table. Every rate below is a real
computed number and none of them carries a verdict word, per the register's
Part 3 rule that retained numbers may be printed descriptively only. The
cross-design ratios are printed because readers will otherwise compute them
themselves; attacks/ENVELOPE-CHECK.md shows that the same ratio runs from
0.0000 to 11.1750 over the pipeline's own product space, so no row of this
table is a bound on anything.

It also prints the recording diagnostic that attack A1 turned on: the share of
cohort rows in commercial operation, which necessarily executed an
interconnection agreement, that carry no agreement date. Every statistic
computed over the commitment strata inherits that caveat and it is printed
beside them here rather than in a footnote.

SEED=0. Reads the three panel JSONs plus us_events.parquet; writes
results/headline.json, results/attack.json, results/support.json.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from g2_common import wilson  # noqa: E402

SEED = 0
np.random.seed(SEED)
HERE = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/"
            "Summer 2026 Research/05-paper-workspaces/UK42-queue-attrition-atlas")
RES = HERE / "results"
PROC = HERE / "data" / "processed"

us = json.load(open(RES / "us_panel.json"))
ie = json.load(open(RES / "ie_panel.json"))
gb = json.load(open(RES / "gb_panel.json"))


def r(x, n=3):
    return round(float(x), n)


# reference points -----------------------------------------------------------
US_life_cap = us["A_lifetime_2000_2020"]["withdrawn_cap"]
US_life_cnt = us["A_lifetime_2000_2020"]["withdrawn_count"]
IE_att = ie["tso_leg"]["attrition_loose_share"][0]
IE_lo, IE_hi = ie["tso_leg"]["attrition_loose_share"][1:3]
IE_strict = ie["tso_leg"]["attrition_strict_share"][0]
GB_att = gb["gb_matched_cell"]["attrition_share_loose"][0]

US_all_iso_h = us["B_allrequest_cif_from_request"]["iso_complete"]["3.1"]["A_wd_aj"]
US_all_allreg_h = us["B_allrequest_cif_from_request"]["all_regions"]["3.1"]["A_wd_aj"]
US_com_iso_h = us["C_committed_cif_from_ia"]["iso_complete"]["3.1"]["A_wd_aj"]
US_com_allreg_h = us["C_committed_cif_from_ia"]["all_regions"]["3.1"]["A_wd_aj"]
US_com_solar_h = us["C_committed_by_tech_h3.1"]["Solar"]["A_wd_aj"]

CAVEAT = ("every rate measured from the signed-agreement date inherits the "
          "recording diagnostic below: the agreement date is missing on a "
          "majority of the rows whose true commitment status is known")

# ========================================================== the atlas, no verdicts
atlas = {
    "what_this_is": "a descriptive table of cohort exit rates in three "
                    "registers, printed with no verdict word attached to any "
                    "row and offered as a bound on nothing",
    "us_lifetime_2000_2020": {"withdrawn_capacity": US_life_cap,
                              "withdrawn_count": US_life_cnt},
    "us_from_request_h3.1": {"iso_complete": US_all_iso_h,
                             "all_regions": US_all_allreg_h,
                             "capacity_iso": us["B_allrequest_cap_iso_h3.1"]["A_wd_cap"]},
    "us_from_signed_agreement_h3.1": {"iso_complete": US_com_iso_h,
                                      "all_regions": US_com_allreg_h,
                                      "solar": US_com_solar_h,
                                      "caveat": CAVEAT},
    "ie_batch_h3.1": {"loose": IE_att, "loose_wilson": [IE_lo, IE_hi],
                      "strict": IE_strict, "n": 28},
    "gb_first_seen_h2.9": {"exit_share": GB_att,
                           "caveat": "a disappearance measure, and whether it "
                                     "depends on the entry snapshot is an "
                                     "untested confound, register A5"},
    "ratios_for_the_reader": {
        "us_lifetime_over_ie_loose": r(US_life_cnt / IE_att),
        "us_from_request_iso_over_ie_loose": r(US_all_iso_h / IE_att),
        "us_from_agreement_iso_over_ie_loose": r(US_com_iso_h / IE_att),
        "us_from_agreement_allreg_over_ie_loose": r(US_com_allreg_h / IE_att),
        "us_from_agreement_solar_over_ie_loose": r(US_com_solar_h / IE_att),
        "reading": "these five quotients are five cells of a space whose "
                   "derived product runs from 0.0000 to 11.1750; see "
                   "attacks/ENVELOPE-CHECK.md. None of them is a bound and none "
                   "of them carries a claim about queue design",
    },
}

json.dump({"atlas": atlas}, open(RES / "headline.json", "w"), indent=2)
json.dump({"atlas": atlas}, open(RES / "attack.json", "w"), indent=2)

# ========================================================== SUPPORT
usx = pd.read_parquet(PROC / "us_events.parquet")
for c in ["q_date", "wd_date", "on_date", "ia_date"]:
    usx[c] = pd.to_datetime(usx[c], errors="coerce")
coh = usx[(usx["q_year"] >= 2000) & (usx["q_year"] <= 2020)].copy()

# The registered commitment flag: an agreement date is present. The earlier
# version of this script also counted a row as committed when its status was
# operational, which is the recording repair applied to one status class only.
committed = coh["ia_date"].notna()
oper = coh["q_status"].eq("operational")
fn = float((oper & ~committed).sum()) / float(oper.sum())
fn_region = (coh[oper].assign(miss=~coh.loc[oper, "ia_date"].notna())
             .groupby("region")["miss"].mean().round(4).to_dict())

support = {
    "commitment_stage_table_h3.1_count": {
        "US_request_stage_iso": US_all_iso_h,
        "US_signed_agreement_stage_iso": US_com_iso_h,
        "US_signed_agreement_stage_allreg": US_com_allreg_h,
        "IE_batch_offer_stage": IE_att,
        "GB_transmission_agreement_stage": GB_att,
        "reading": "the four rows are four registers observed at four points "
                   "of the connection journey; two of the three orderings are "
                   "forced by nesting and the ordinal ranking of the stages is "
                   "assigned by hand, so this is a table and not a gradient",
    },
    "agreement_date_recording_diagnostic": {
        "known_positive_class": "cohort rows in commercial operation, which "
                                "necessarily executed an interconnection "
                                "agreement",
        "n_operational": int(oper.sum()),
        "share_missing_agreement_date": round(fn, 4),
        "share_missing_by_region": fn_region,
        "reading": "the commitment flag is not recorded well enough to carry a "
                   "population statistic; see attacks/V2-RUN.md A1, where the "
                   "within-region correction moves the never-committed share "
                   "from 0.8234 to 0.2959",
    },
    "commitment_strata_registered_flag": {
        "n_cohort": int(len(coh)),
        "share_without_agreement_date": r(float((~committed).mean()), 4),
        "withdrawn_share_without_agreement_date": r(
            float(((coh["q_status"] == "withdrawn") & ~committed).sum()
                  / (~committed).sum()), 4),
        "withdrawn_share_with_agreement_date": r(
            float(((coh["q_status"] == "withdrawn") & committed).sum()
                  / committed.sum()), 4),
        "caveat": CAVEAT,
    },
    "us_committed_by_technology_h3.1": us["C_committed_by_tech_h3.1"],
    "us_committed_tech_mix": us["C_committed_tech_mix"],
    "ie_capacity_basis": {
        "tso_leg_attrition_cap_share": ie["tso_leg"]["attrition_loose_cap_share"],
        "tso_leg_mec_total_mw": ie["tso_leg"]["mec_total_mw"],
        "connected_share": ie["tso_leg"]["connected_share"],
    },
    "ie_full_batch_bound": ie["full_batch_attrition_bound"],
    "gb_stock_context": gb["gb_stock_cohort_context"],
    "us_lifetime_2000_2020": {
        "withdrawn_cap": US_life_cap,
        "operational_cap": us["A_lifetime_2000_2020"]["operational_cap"],
    },
    "wd_date_coverage_by_region": us["wd_date_coverage_by_region"],
}
json.dump(support, open(RES / "support.json", "w"), indent=2, default=str)

# ---------------------------------------------------------------- console
print("=" * 74)
print("ATLAS, descriptive, no verdict attached to any row")
print("  US lifetime 2000-2020:", US_life_cnt, "count,", US_life_cap, "capacity")
print("  US from request  h3.1:", US_all_iso_h, "ISO-complete,", US_all_allreg_h,
      "all regions")
print("  US from signed agreement h3.1:", US_com_iso_h, "ISO-complete,",
      US_com_allreg_h, "all regions,", US_com_solar_h, "solar")
print("  IE batch h3.1:", IE_att, "loose,", IE_strict, "strict, n=28")
print("  GB first-seen h2.9:", GB_att, "disappearance measure")
print("RECORDING DIAGNOSTIC: of", int(oper.sum()), "cohort rows in commercial "
      "operation,", round(fn, 4), "carry no agreement date")
print("  by region:", fn_region)
print("The five cross-design quotients are printed in headline.json as cells of "
      "a space that runs from 0.0000 to 11.1750; none is a bound.")
print("written: headline.json, attack.json, support.json")
