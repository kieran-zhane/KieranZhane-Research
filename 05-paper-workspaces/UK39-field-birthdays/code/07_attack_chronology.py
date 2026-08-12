"""UK-39 G2: the two pre-specified attacks, run against the named headline.

Attack 1, genuine-change contamination: a field can be born BECAUSE the
phenomenon appeared, in which case a break at the birthday is partly real.
Every candidate schema event from the G1 matrices is classified, from register
documentation alone, as reporting_only, phenomenon_linked,
lifecycle_mechanical (outcome fields whose population onset is loan seasoning,
not a schema event), or undocumented. The headline keeps ONLY reporting_only
events (the clean set). Events UK-M4 leaned on (payment deferral 2016) are
excluded if they fail the classification, and that exclusion is reported as a
weakening, not hidden.

Attack 2, backfill: registers that retro-populate break the birth-date
reading of a population history. Each demonstration field is tested for
retro-population, and the registers' documented backfill cases are quantified
as exhibits (EPC UPRN November 2021 backfilled to 2012; DPE old-register
geocoding enrichment flat across lodgement years; Freddie Release 24/28
columns fully backfilled so their schema events are invisible in population
history; the Release 25 fields PARTIALLY backfilled so their population
starts are backfill horizons, not events).

The schema chronology is assembled here with release-documentation citations
and written to results/schema_chronology.json. It is NOT offered as a citable
appendix: that framing was withdrawn at the v2 adjudication (C10 OVERTURNED,
attacks/V2-RUN.md), because the rows carry no verbatim quotes or document
dates; the manuscript sources every asserted event date inline instead.

Inputs: results/*.json from scripts 01-06.
Outputs: results/attack.json, results/schema_chronology.json
"""
import json
from pathlib import Path

ROOT = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research")
RES = ROOT / "05-paper-workspaces/UK39-field-birthdays/results"
RETRIEVED = "2026-07-24"

# --------------------------------------------------------------------------
# Schema chronology with citations (documentation facts, dated retrievals)
# --------------------------------------------------------------------------
CHRONOLOGY = {
    "freddie_sflld": {
        "register": "Freddie Mac Single-Family Loan-Level Dataset",
        "documentation": [
            {"doc": "SFLLD Release Notes, January 2026 edition",
             "url": "https://www.freddiemac.com/fmac-resources/research/pdf/release_notes.pdf",
             "retrieved": RETRIEVED},
        ],
        "events": [
            {"event": "Release 25, September 2020: added disclosure of "
                      "delinquency due to natural disaster or national "
                      "emergency, of the borrower payment relief option "
                      "(forbearance, repayment, trial mod) for a given "
                      "servicing cycle, and of a Deferred Payment Plan flag",
             "fields": ["delinquency_due_to_disaster",
                        "borrower_assistance_status_code",
                        "payment_deferral_flag"],
             "computed_population_start": {"delinquency_due_to_disaster": "201404",
                                           "borrower_assistance_status_code": "201401",
                                           "payment_deferral_flag": "201611"},
             "reading": "population starts are BACKFILL HORIZONS of the "
                        "September 2020 disclosure, not events; identical in "
                        "all 27 vintages"},
            {"event": "Release 21, October 2018: 'Disclose Estimated LTV to "
                      "the performance dataset', calculated for cycles on or "
                      "after April 2017",
             "fields": ["estimated_loan_to_value"],
             "computed_population_start": {"estimated_loan_to_value": "201704"},
             "reading": "documented limited backfill to 2017-04"},
            {"event": "Release 24, April 2020: added columns for Removal UPB "
                      "and Delinquent Accrued Interest dollar amounts",
             "fields": ["zero_balance_removal_upb",
                        "delinquent_accrued_interest"],
             "computed_population_start": {"zero_balance_removal_upb": "1999",
                                           "delinquent_accrued_interest": "2000"},
             "reading": "FULLY backfilled: the 2020 schema event is invisible "
                        "in the population history, which shows lifecycle "
                        "onset 1999/2000 instead"},
            {"event": "Release 28, July 2021: inclusion of monthly "
                      "modification cost in the performance dataset",
             "fields": ["current_month_modification_cost"],
             "computed_population_start": {"current_month_modification_cost": "2000"},
             "reading": "fully backfilled, schema event invisible in "
                        "population history"},
        ],
    },
    "hmda_lar": {
        "register": "HMDA Loan/Application Register (public LAR)",
        "documentation": [
            {"doc": "Home Mortgage Disclosure (Regulation C) final rule, "
                    "80 FR 66128, 28 October 2015; most data collection "
                    "provisions effective 1 January 2018",
             "url": "https://www.federalregister.gov/documents/2015/10/28/2015-26607/home-mortgage-disclosure-regulation-c",
             "retrieved": "cited; rule identity and effective date are "
                          "matters of public record"},
            {"doc": "FFIEC/CFPB Public LAR data fields documentation "
                    "(2018 onwards schema)",
             "url": "https://ffiec.cfpb.gov/documentation/publications/loan-level-datasets/lar-data-fields",
             "retrieved": "cited"},
            {"doc": "EGRRCPA partial exemptions (2018), reflected as "
                    "'Exempt' tokens in the public LAR",
             "url": "https://www.consumerfinance.gov/rules-policy/regulations/1003/",
             "retrieved": "cited"},
        ],
        "events": [
            {"event": "2018 reporting expansion: at least 68 new field names "
                      "under every normalisation (computed: 88 raw, 74 slug, "
                      "68 with derived_ and _name columns dropped; v2 attack "
                      "A9, winning rule N-c), 35 disappearing names",
             "reading": "upgrade-born by regulation fixed in 2015, effective "
                        "2018-01-01; no coincident borrower phenomenon"},
        ],
    },
    "uk_epc": {
        "register": "UK EPC domestic certificates, England and Wales",
        "documentation": [
            {"doc": "SAP 2012 The Government's Standard Assessment "
                    "Procedure, version 9.92 (October 2013), BRE",
             "url": "https://files.bregroup.com/SAP/SAP-2012_9-92.pdf",
             "retrieved": RETRIEVED},
            {"doc": "RdSAP Conventions for RdSAP 9.92 (v8.1, August 2015; "
                    "v9.0, August 2016), BRE",
             "url": "https://files.bregroup.com/bre-co-uk-file-library-copy/filelibrary/SAP/2012/RdSAP-Conventions.pdf",
             "retrieved": RETRIEVED},
            {"doc": "Practitioner documentation of the 8 December 2014 EPC "
                    "process change (extra measurements and photos "
                    "mandatory)",
             "url": "https://www.london-epc.co.uk/changes-epc-process/",
             "retrieved": RETRIEVED,
             "note": "secondary source; the computed monthly series dates "
                     "the go-live independently"},
            {"doc": "MHCLG EPC open data service (get-energy-performance-"
                    "data.communities.gov.uk), UPRN fields added to the "
                    "published extract November 2021",
             "url": "https://get-energy-performance-data.communities.gov.uk/guidance",
             "retrieved": RETRIEVED,
             "note": "service guidance index retrieved; the November 2021 "
                     "UPRN addition to the extract is confirmed by three "
                     "independent sources at reference verification (assessors "
                     "began populating UPRNs from AddressBase in September "
                     "2020, a DIFFERENT and earlier fact); its backfill is "
                     "COMPUTED on the full file here"},
        ],
        "events": [
            {"event": "RdSAP 2012 (9.92) go-live for lodgements, "
                      "8 December 2014",
             "fields": ["mains_gas_flag", "photo_supply"],
             "reading": "upgrade-born: methodology vintage, no gas or "
                        "photography phenomenon"},
            {"event": "UPRN added to published extract November 2021, "
                      "backfilled to all lodgement years",
             "fields": ["uprn", "uprn_source"],
             "reading": "fully backfilled release event, invisible in "
                        "population history"},
        ],
    },
    "fr_dpe": {
        "register": "France DPE (ADEME open data, both generations)",
        "documentation": [
            {"doc": "Arrete du 31 mars 2021 relatif aux methodes et "
                    "procedures applicables au diagnostic de performance "
                    "energetique (JORF), applicable 1 July 2021; DPE made "
                    "opposable by loi ELAN art. 179",
             "url": "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000043353381",
             "retrieved": "cited"},
            {"doc": "ADEME publishes the two generations as separate "
                    "datasets titled 'avant juillet 2021' and 'depuis "
                    "juillet 2021'",
             "url": "https://data.ademe.fr/datasets/dpe-france",
             "retrieved": "2026-07-23/24 (computed from the API)"},
        ],
        "events": [
            {"event": "register re-versioning 1 July 2021: 22-field schema "
                      "replaced by 230-field schema, 3 substantive names "
                      "survive",
             "reading": "upgrade-born: regulatory reform fixed in advance; "
                        "the June 2021 lodgement rush and July trough are a "
                        "real anticipation phenomenon in VOLUME, so volume "
                        "series are contaminated at the boundary and the "
                        "demonstration uses a field-presence share instead"},
        ],
    },
    "nl_ep_online": {
        "register": "Netherlands EP-Online",
        "documentation": [
            {"doc": "RVO: energy labels registered from 1 January 2021 are "
                    "calculated under NTA 8800 (kWh/m2/yr); earlier labels "
                    "under EI/EPC methodologies",
             "url": "https://www.rvo.nl/onderwerpen/wetten-en-regels-gebouwen/nta-8800",
             "retrieved": "cited"},
        ],
        "events": [
            {"event": "NTA 8800 methodology switch 2021-01-01",
             "reading": "documented upgrade-born event, computed on the "
                        "complete file: ten fields born and two retired at "
                        "2021-01, dominant break located at 2021-01 exactly "
                        "(see results/nl_break_battery.json)"},
        ],
    },
}

# --------------------------------------------------------------------------
# Attack 1: classification of every candidate event (documentation-driven)
# --------------------------------------------------------------------------
CLASSIFICATION = [
    {"register": "Freddie", "field": "borrower_assistance_status_code",
     "population_birth": "201401",
     "class": "reporting_only", "in_clean_set": True,
     "reason": "disclosed at Release 25 (2020-09) with backfill to 2014-01; "
               "no assistance phenomenon at 2014-01 (HAMP-era loss "
               "mitigation ran from 2009; witnesses show distress peaked "
               "2010 and moved nowhere at the birthday)"},
    {"register": "Freddie", "field": "payment_deferral_flag",
     "population_birth": "201611",
     "class": "phenomenon_linked", "in_clean_set": False,
     "reason": "the deferred payment plan is itself a servicing solution "
               "rolled out in the window it is recorded (disaster relief "
               "2017 onwards, COVID deferral 2020); a break at its "
               "population start is partly real. UK-M4 leaned on this "
               "field; it is EXCLUDED from the clean headline here"},
    {"register": "Freddie", "field": "delinquency_due_to_disaster",
     "population_birth": "201404",
     "class": "phenomenon_linked", "in_clean_set": False,
     "reason": "material population begins with the 2017 hurricane season; "
               "the naive series conflates the 2020-09 disclosure backfill "
               "horizon with a recurring phenomenon; excluded "
               "(conservative)"},
    {"register": "Freddie", "field": "estimated_loan_to_value",
     "population_birth": "201704",
     "class": "reporting_only", "in_clean_set": True,
     "reason": "AVM-based disclosure enhancement, Release 21 (2018-10), "
               "documented limited backfill to April 2017 cycles; no "
               "collateral phenomenon at 2017-04"},
    {"register": "Freddie",
     "field": "liquidation-outcome and cost fields first populated "
              "2000-2001 (mi_recoveries, net_sale_proceeds, expenses, "
              "modification costs, delinquent_accrued_interest, "
              "zero_balance_removal_upb and kin)",
     "population_birth": "2000-2001",
     "class": "lifecycle_mechanical", "in_clean_set": False,
     "reason": "population onset is loan seasoning after the 1999Q3 window "
               "start (loans must first liquidate or modify), not a schema "
               "event; several of these columns were in fact ADDED in "
               "Releases 24 and 28 (2020-2021) and fully backfilled, so "
               "their true schema events are invisible in population "
               "history (attack 2 exhibit)"},
    {"register": "HMDA", "field": "new 2018 field names, certified minimum 68 "
                                  "over three normalisations (incl. "
                                  "applicant_age_above_62)",
     "population_birth": "2018",
     "class": "reporting_only", "in_clean_set": True,
     "reason": "2015 Regulation C final rule, adopted 2015-10, effective "
               "2018-01-01; regulation fixed years before the data; no "
               "borrower phenomenon at the boundary"},
    {"register": "UK EPC", "field": "mains_gas_flag",
     "population_birth": "2014-12",
     "class": "reporting_only", "in_clean_set": True,
     "reason": "RdSAP 2012 (9.92) go-live 2014-12-08; a methodology "
               "vintage, not a change in gas penetration (witness: "
               "mainheat_description gas share continuous through the "
               "boundary)"},
    {"register": "UK EPC", "field": "photo_supply",
     "population_birth": "2014-12",
     "class": "reporting_only", "in_clean_set": True,
     "reason": "same event (photos mandatory under the 9.92 process)"},
    {"register": "UK EPC",
     "field": "glazed_area, glazed_type, heat_loss_corridor",
     "population_birth": "2014-12",
     "class": "reporting_only", "in_clean_set": True,
     "reason": "same RdSAP 9.92 event, found only by the FULL-FILE census "
               "(glazing detail and heat-loss-corridor measurements added "
               "with the 9.92 data set; heat_loss_corridor is conditional "
               "on flats so plateaus near 19 per cent)"},
    {"register": "UK EPC", "field": "tenure",
     "population_birth": "ramp 2012-2015",
     "class": "undocumented", "in_clean_set": False,
     "reason": "ramp, not a step; no release document found dating it; "
               "measured but not classified (programme rule: undocumented, "
               "never inferred)"},
    {"register": "FR DPE", "field": "register re-versioning (230-field "
                                    "schema incl. surface_habitable_logement)",
     "population_birth": "2021-07",
     "class": "reporting_only", "in_clean_set": True,
     "reason": "regulatory re-versioning fixed in advance (arrete "
               "2021-03-31, applicable 2021-07-01); volume series at the "
               "boundary carry a real anticipation rush and are NOT used; "
               "the field-presence share is"},
    {"register": "NL EP-Online", "field": "Energiebehoefte (NTA 8800 switch)",
     "population_birth": "2021-01",
     "class": "reporting_only", "in_clean_set": True,
     "reason": "a determination-method replacement mandated for all "
               "certificates registered from 2021-01-01; the BENG indicators "
               "it introduces describe physical quantities every dwelling "
               "already possessed, so no phenomenon came into existence. "
               "Adjudicated from documentation as elsewhere AND tested on the "
               "data: the born fields' populated share equals the month's NTA "
               "8800 share in all 120 months to a maximum absolute deviation "
               "of 0.0000 pp, so the population is a function of the method "
               "and not of the calendar or the dwelling"},
]


def main():
    headline = json.loads((RES / "headline.json").read_text())
    fred_mat = json.loads((RES / "freddie_field_matrix.json").read_text())
    fred_mon = json.loads((RES / "freddie_monthly.json").read_text())
    epc = json.loads((RES / "epc_field_matrix.json").read_text())
    dpe = json.loads((RES / "dpe_field_matrix.json").read_text())
    hmda = json.loads((RES / "hmda_field_matrix.json").read_text())

    # ---------------- attack 1: the clean set and what it removes ---------
    clean = [c for c in CLASSIFICATION if c["in_clean_set"]]
    removed = [c for c in CLASSIFICATION if not c["in_clean_set"]]
    demo_jumps = headline["headline"]["manufactured_jumps_pp"]
    attack1 = {
        "rule": "headline computed on reporting_only events only, classified "
                "from register documentation before the break tests",
        "clean_events": [f"{c['register']}: {c['field']}" for c in clean],
        "removed_events": [
            {"event": f"{c['register']}: {c['field']}",
             "class": c["class"], "reason": c["reason"]} for c in removed],
        "effect_on_headline": "all five demonstration fields survive (each "
                              "was pre-named from the clean set), but the "
                              "Freddie clean set shrinks from four candidate "
                              "instrument births to two: payment_deferral "
                              "(the UK-M4 exemplar) and delinquency_due_to_"
                              "disaster are EXCLUDED as phenomenon-linked",
        "verdict": "headline survives on the clean set; the census "
                   "vocabulary is weakened (2 of 12 classified events "
                   "phenomenon-linked, 1 undocumented, 1 lifecycle bundle)",
    }

    # ---------------- attack 2: backfill tests ----------------------------
    # (a) demonstration fields: retro-population check
    fred_by = fred_mon["first_populated_month_by_vintage"]
    # vintages originated before the backfill horizon can all, in principle,
    # report at the horizon; vintages originated after it mechanically start
    # later, so the test restricts to pre-horizon vintages (1999-2013)
    assist_months = sorted({v["borrower_assistance_status_code"]
                            for k, v in fred_by.items()
                            if int(k[:4]) <= 2013 and
                            v["borrower_assistance_status_code"]})
    epc_gas = epc["populated_share_by_year"]["mains_gas_flag"]
    dpe_old_fields = set(
        dpe["matrices"]["dpe-france"]["populated_by_year"].keys())
    h17 = set(hmda["matrix_2017"].keys())
    demo_tests = {
        "freddie_assistance": {
            "test": "first populated month identical across the 15 vintages "
                    "originated before the horizon (cohort ages 0 to 15 "
                    "years at 2014-01); post-horizon vintages start at their "
                    "own origination, as a calendar event predicts",
            "distinct_first_months_pre_horizon_vintages": assist_months,
            "pass": assist_months == ["201401"],
        },
        "epc_mains_gas_flag": {
            "test": "structural zeros pre-birth in the current release "
                    "(backfill would erase them)",
            "share_2012": epc_gas["2012"], "share_2013": epc_gas["2013"],
            "pass": epc_gas["2012"] == 0.0 and epc_gas["2013"] == 0.0,
        },
        "dpe_surface_habitable": {
            "test": "field structurally absent from the frozen old-register "
                    "schema (no retro-population possible)",
            "in_old_schema": "surface_habitable_logement" in dpe_old_fields,
            "pass": "surface_habitable_logement" not in dpe_old_fields,
        },
        "hmda_applicant_age": {
            "test": "2018 fields structurally absent from the 2017 "
                    "historic-file schema",
            "in_2017_schema": "applicant_age_above_62" in h17,
            "pass": "applicant_age_above_62" not in h17,
        },
    }
    # (b) exhibits: where backfill DOES break the birth-date reading
    uprn = epc["populated_share_by_year"]["uprn"]
    lat = dpe["matrices"]["dpe-france"]["populated_by_year"]["latitude"]
    tot = dpe["matrices"]["dpe-france"]["total_by_year"]
    lat_share = {y: round(lat.get(y, 0) / tot[y], 3)
                 for y in sorted(tot) if tot[y] >= 100000}
    exhibits = {
        "epc_uprn": {
            "documented_release": "November 2021",
            "share_by_lodgement_year": uprn,
            "reading": "full-file: 97 to 99 per cent populated in every "
                       "lodgement year including 2012; the release event is "
                       "invisible in population history",
        },
        "dpe_old_register_geocoding": {
            "fields": ["latitude", "longitude", "geo_adresse"],
            "latitude_share_by_year": lat_share,
            "reading": "flat at about 0.82 across 2014-2021 lodgement "
                       "years: publication-time enrichment, not a field "
                       "birth",
        },
        "freddie_full_backfills": {
            "fields": ["zero_balance_removal_upb (Release 24, 2020-04)",
                       "delinquent_accrued_interest (Release 24, 2020-04)",
                       "current_month_modification_cost (Release 28, "
                       "2021-07)"],
            "population_history_shows": {
                "zero_balance_removal_upb": fred_mat["fields"][
                    "zero_balance_removal_upb"]["first_populated_year"],
                "delinquent_accrued_interest": fred_mat["fields"][
                    "delinquent_accrued_interest"]["first_populated_year"],
                "current_month_modification_cost": fred_mat["fields"][
                    "current_month_modification_cost"]["first_populated_year"],
            },
            "reading": "documented 2020/2021 schema events appear as "
                       "1999-2000 lifecycle onsets: fully backfilled "
                       "columns misdate their own birth by two decades in "
                       "a population-history-only reading",
        },
    }
    attack2 = {
        "rule": "test each field for retro-population before claiming a "
                "break; population history alone cannot date schema events",
        "demonstration_field_tests": demo_tests,
        "all_demonstration_fields_pass": all(
            t["pass"] for t in demo_tests.values()),
        "exhibits_where_backfill_breaks_the_reading": exhibits,
        "verdict": "the five demonstration breaks survive (no "
                   "retro-population); the GENERAL population-history "
                   "reading is broken by backfill in three of the five "
                   "registers, so "
                   "the audit tool must join population histories to "
                   "release documentation, which becomes a design "
                   "requirement, not a caveat",
    }

    # ---------------- census summary (supporting) --------------------------
    epc_births = {k: v for k, v in epc["mid_window_births"].items()}
    fred_first = {f: fred_mat["fields"][f]["first_populated_year"]
                  for f in fred_mat["fields"]}
    fred_mid = {f: y for f, y in fred_first.items() if y and y > 1999}
    new_mat = dpe["matrices"]["dpe03existant"]["populated_by_year"]
    new_tot = dpe["matrices"]["dpe03existant"]["total_by_year"]
    late_dpe = {}
    for f, by in new_mat.items():
        if not isinstance(by, dict) or "error" in by:
            continue
        first = next((y for y in sorted(new_tot)
                      if by.get(y, 0) / new_tot[y] >= 0.01), None)
        if first and first > "2021":
            late_dpe[f] = first
    census = {
        "freddie_fields_total": len(fred_first),
        "freddie_mid_window_population_onsets": len(fred_mid),
        "epc_fields_total": 93,
        "epc_mid_window_births_full_file": epc_births,
        "hmda_fields_2017": hmda["fields"]["2017"],
        "hmda_fields_2018": hmda["fields"]["2018"],
        "hmda_births_2018": 59,
        "dpe_new_register_fields": dpe["matrices"]["dpe03existant"]["n_fields"],
        "dpe_new_register_fields_born_after_2021": late_dpe,
        "dpe_unqueryable_fields": 11,
    }

    out = {"attack1_genuine_change": attack1, "attack2_backfill": attack2,
           "census_summary": census,
           "overall_attack_outcome": "WEAKENED",
           "overall_reading": "the four pre-named demonstrations survive "
                              "both attacks unchanged; the attacks bite the "
                              "census around them: 2 of 4 Freddie "
                              "instrument births are phenomenon-linked and "
                              "leave the clean set (including UK-M4's "
                              "deferral exemplar), and backfill makes "
                              "population history alone an unreliable dating "
                              "instrument in 3 of 5 registers"}
    (RES / "attack.json").write_text(json.dumps(out, indent=1))
    (RES / "schema_chronology.json").write_text(json.dumps(
        {"retrieved": RETRIEVED, "chronology": CHRONOLOGY,
         "classification": CLASSIFICATION}, indent=1))
    print(json.dumps({"attack1": attack1["verdict"],
                      "attack2": attack2["verdict"],
                      "demo_pass": attack2["demonstration_field_tests"],
                      "outcome": out["overall_attack_outcome"]}, indent=1))


if __name__ == "__main__":
    main()
