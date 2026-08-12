"""UK-39 G1/G2: refresh the cross-register field-birthday table (Table 1).

Replaces the Stage-0 prototype with the full-file G1 numbers, the documented
schema events from the chronology, the attack-1 classification and the
attack-2 backfill verdicts. One row per instrument event.

Input: results/*.json. Output: data/processed/table1_field_birthdays.csv
"""
import csv
import json
from pathlib import Path

ROOT = Path("/Users/kieranzhane/Desktop/Desktop - Kieran’s MacBook Air/Portfolio/Summer 2026 Research")
WS = ROOT / "05-paper-workspaces/UK39-field-birthdays"
RES = WS / "results"

headline = json.loads((RES / "headline.json").read_text())
jumps = headline["headline"]["manufactured_jumps_pp"]

ROWS = [
    {"register": "Freddie Mac SFLLD", "country": "US",
     "field_or_event": "borrower_assistance_status_code",
     "documented_schema_event": "Release 25, 2020-09 (backfill horizon 2014-01)",
     "population_birth_computed": "2014-01 (identical in all 15 pre-horizon vintages)",
     "classification": "reporting_only", "in_clean_set": "yes",
     "backfill_test": "pass (0 of 308,661,711 pre-2014 loan-months populated)",
     "manufactured_jump_pp": jumps["freddie"]},
    {"register": "Freddie Mac SFLLD", "country": "US",
     "field_or_event": "payment_deferral_flag",
     "documented_schema_event": "Release 25, 2020-09 (backfill horizon 2016-11)",
     "population_birth_computed": "2016-11",
     "classification": "phenomenon_linked", "in_clean_set": "no",
     "backfill_test": "n/a (excluded)", "manufactured_jump_pp": ""},
    {"register": "Freddie Mac SFLLD", "country": "US",
     "field_or_event": "delinquency_due_to_disaster",
     "documented_schema_event": "Release 25, 2020-09 (backfill horizon 2014-04)",
     "population_birth_computed": "2014-04 (material from 2017)",
     "classification": "phenomenon_linked", "in_clean_set": "no",
     "backfill_test": "n/a (excluded)", "manufactured_jump_pp": ""},
    {"register": "Freddie Mac SFLLD", "country": "US",
     "field_or_event": "estimated_loan_to_value",
     "documented_schema_event": "Release 21, 2018-10 (backfill to 2017-04)",
     "population_birth_computed": "2017-04",
     "classification": "reporting_only", "in_clean_set": "yes",
     "backfill_test": "pass (documented limited backfill)",
     "manufactured_jump_pp": ""},
    {"register": "Freddie Mac SFLLD", "country": "US",
     "field_or_event": "zero_balance_removal_upb, delinquent_accrued_interest,"
                       " current_month_modification_cost",
     "documented_schema_event": "Releases 24 (2020-04) and 28 (2021-07), "
                                "fully backfilled",
     "population_birth_computed": "1999-2000 (lifecycle onset, event invisible)",
     "classification": "lifecycle_mechanical / full backfill",
     "in_clean_set": "no",
     "backfill_test": "FAIL by design: schema event invisible in population "
                      "history", "manufactured_jump_pp": ""},
    {"register": "HMDA LAR", "country": "US",
     "field_or_event": "new 2018 field names, certified minimum 68 over three "
                       "normalisations (demo: applicant_age_above_62)",
     "documented_schema_event": "2015 Regulation C final rule, effective "
                                "2018-01-01",
     "population_birth_computed": "2018",
     "classification": "reporting_only", "in_clean_set": "yes",
     "backfill_test": "pass (2017 schema structurally lacks the fields)",
     "manufactured_jump_pp": jumps["hmda"]},
    {"register": "UK EPC (E&W domestic)", "country": "UK",
     "field_or_event": "mains_gas_flag, photo_supply, glazed_area, "
                       "glazed_type, heat_loss_corridor",
     "documented_schema_event": "RdSAP 2012 (9.92) go-live 2014-12-08",
     "population_birth_computed": "2014-12 (monthly: 0.001 Nov, 0.580 Dec, "
                                  "0.921 Jan)",
     "classification": "reporting_only", "in_clean_set": "yes",
     "backfill_test": "pass (structural zeros 2012-2013 on the full file)",
     "manufactured_jump_pp": jumps["epc"]},
    {"register": "UK EPC (E&W domestic)", "country": "UK",
     "field_or_event": "uprn, uprn_source",
     "documented_schema_event": "added to published extract 2021-11",
     "population_birth_computed": "none (97 to 99 per cent in every "
                                  "lodgement year)",
     "classification": "release event, fully backfilled",
     "in_clean_set": "no",
     "backfill_test": "FAIL by design: event invisible in population history",
     "manufactured_jump_pp": ""},
    {"register": "France DPE (ADEME)", "country": "FR",
     "field_or_event": "register re-versioning, 22 to 230 fields (demo: "
                       "surface_habitable_logement)",
     "documented_schema_event": "arrete 2021-03-31, applicable 2021-07-01",
     "population_birth_computed": "2021-07 (share 0.000 Jun, 0.806 Jul, "
                                  "0.955 Aug)",
     "classification": "reporting_only", "in_clean_set": "yes",
     "backfill_test": "pass (field absent from frozen old-register schema)",
     "manufactured_jump_pp": jumps["dpe"]},
    {"register": "France DPE (ADEME)", "country": "FR",
     "field_or_event": "latitude, longitude, geo_adresse (old register)",
     "documented_schema_event": "publication-time geocoding enrichment",
     "population_birth_computed": "none (flat about 0.82 across 2014-2021)",
     "classification": "enrichment, backfilled", "in_clean_set": "no",
     "backfill_test": "FAIL by design: event invisible in population history",
     "manufactured_jump_pp": ""},
    {"register": "France DPE (ADEME)", "country": "FR",
     "field_or_event": "six new-register fields born after the re-versioning "
                       "(2022 to 2026)",
     "documented_schema_event": "undocumented in the dataset schema page",
     "population_birth_computed": "2022, 2022, 2022, 2022, 2024, 2026",
     "classification": "undocumented", "in_clean_set": "no",
     "backfill_test": "not run", "manufactured_jump_pp": ""},
    {"register": "EP-Online", "country": "NL",
     "field_or_event": "Energiebehoefte (NTA 8800 methodology switch)",
     "documented_schema_event": "RVO: labels from 2021-01-01 under NTA 8800",
     "population_birth_computed": "2021-01",
     "classification": "reporting_only (documented and tested)",
     "in_clean_set": "yes",
     "backfill_test": "pass (exact structural zeros, 54 months, 2,695,634 "
                      "certificates)", "manufactured_jump_pp": "+77.73"},
    {"register": "EP-Online", "country": "NL",
     "field_or_event": "EnergieIndex (retired by the same event)",
     "documented_schema_event": "RVO: EI not issued under NTA 8800",
     "population_birth_computed": "death at 2021-01, largest fall 2021-02",
     "classification": "reporting_only (documented and tested)",
     "in_clean_set": "yes (reported as the paper's only field death)",
     "backfill_test": "pass", "manufactured_jump_pp": "-49.09"},
]

out = WS / "data/processed/table1_field_birthdays.csv"
with open(out, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(ROWS[0].keys()))
    w.writeheader()
    w.writerows(ROWS)
print(f"wrote {out} ({len(ROWS)} rows)")
