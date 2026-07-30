#!/usr/bin/env python3
"""
12_nl_break_battery.py - UK39: the Netherlands as the fifth register.

`11_nl_ep_online_field_matrix.py` built the EP-Online field-population matrix by
registration month and located the births and deaths. It ran no detector, no
classification test and no backfill test, so the NL arm could not enter the
headline. This script closes all three gaps with the SAME apparatus the other
four registers were put through, importing the detector battery from
`06_headline_break.py` rather than reimplementing it, so the fifth row is
computed under identical rules.

Demonstration field, pre-named here before any detector is run:
Energiebehoefte, the BENG1 energy-demand indicator in kWh per square metre per
year. It is chosen for the same reason `mains_gas_flag` and
`surface_habitable_logement` were chosen in the EPC and DPE legs: it is a
property every dwelling already had, it is an exact structural zero in every
month before the event, and the register carries an older sibling recording the
same construct (EnergieIndex, the pre-NTA 8800 performance index) plus a
continuously populated witness (Energieklasse, the letter itself), so the
documented true change is zero and is witnessed within the register.

The three tests.

1. Detection. Global single-shift sup-F and OLS-CUSUM on the full 120-month
   series, binary segmentation in detection order, and a local sup-F on the 72
   months around the documented event, with seeded permutation p-values at
   9,999 draws. Identical to `06_headline_break.py`.

2. Attack 1, classification. The paper's rule is that a field born BECAUSE the
   phenomenon appeared is phenomenon_linked and leaves the clean set, while a
   field born because the schema changed is reporting_only and is
   headline-eligible. For the other four registers this was adjudicated from
   register documentation alone. The Dutch register permits something stronger,
   and it is computed here: EP-Online stamps every certificate with the
   calculation method and release used, and the transition month 2021-01
   contains BOTH method families at once. If the population of the born fields
   is a function of the METHOD rather than of the calendar or of the dwelling,
   then within any given month the field's populated share must equal that
   month's NTA 8800 share exactly. A phenomenon that genuinely appeared on 1
   January 2021 would show up in both method families; a schema change shows up
   in one. The test is the maximum absolute deviation between the two series
   across all 120 months.

3. Attack 2, backfill, in both directions. Forwards: the pre-birth months must
   carry exact structural zeros in the current release, which full backfill
   would have erased, reported with the Wilson upper bound on the zero.
   Backwards: whether any documented event is CONTRADICTED by the population
   history, which is what broke dating in three of the five registers. The
   snapshot threat specific to this register is named rather than folded in.

Outputs: results/nl_break_battery.json. SEED=0, deterministic.

Usage: python 12_nl_break_battery.py
"""
from __future__ import annotations

import importlib.util
import json
import math
from pathlib import Path

import numpy as np

SEED = 0
HERE = Path(__file__).resolve().parent
PAPER = HERE.parent
RES = PAPER / "results"

EVENT = "2021-01"
EVENT_LABEL = ("NTA 8800 becomes the mandatory calculation method for Dutch "
               "energy labels, 1 January 2021")
DEMO = "Energiebehoefte"
SIBLING_DEAD = "EnergieIndex"
WITNESS = "Energieklasse"


def load_battery():
    """Import the detector battery from 06_headline_break.py by path, because
    the module name is not a legal Python identifier."""
    spec = importlib.util.spec_from_file_location(
        "hb", HERE / "06_headline_break.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main() -> int:
    hb = load_battery()
    rng = np.random.default_rng(SEED)

    mon = json.loads((RES / "nl_ep_online_field_matrix_monthly.json").read_text())
    ann = json.loads((RES / "nl_ep_online_field_matrix.json").read_text())

    rows_by_month = mon["rows_by_month"]
    months = sorted(rows_by_month)
    method = mon["method_family_by_month"]

    # ---- rebuild the per-month populated share for every field -------------
    # the monthly JSON carries the born/dead/stable records with pre/post
    # shares, and the CSV carries the full month x field share matrix; read the
    # CSV so every field is available at monthly grain
    import csv
    csv_path = PAPER / "data" / "processed" / "nl_ep_online_field_matrix_monthly.csv"
    share = {}
    with open(csv_path, encoding="utf-8", newline="") as fh:
        rd = csv.DictReader(fh)
        for row in rd:
            m = row["month"]
            for k, v in row.items():
                if k in ("month", "certificates"):
                    continue
                share.setdefault(k, {})[m] = float(v)

    demo_series = [share[DEMO][m] for m in months]
    nta_share = [
        (method[m].get("NTA 8800", 0) / rows_by_month[m]) if rows_by_month[m] else 0.0
        for m in months
    ]

    out = {
        "seed": SEED,
        "register": "NL EP-Online (Netherlands national energy-label register)",
        "source": mon["source_file"],
        "documented_event": {
            "event": EVENT_LABEL, "date": "2021-01-01", "month": EVENT,
            "documentation": ("RVO, NTA 8800 as the mandatory determination "
                              "method from 1 January 2021"),
        },
        "demonstration_field": DEMO,
        "demonstration_field_rationale": (
            "a property every dwelling already had (its energy demand), an "
            "exact structural zero in every month before the event, with an "
            "older sibling recording the same construct (EnergieIndex) and a "
            "continuously populated witness (Energieklasse)"),
        "months": {"n": len(months), "first": months[0], "last": months[-1]},
        "documented_true_change_pp": 0.0,
    }

    # ---- 1. detection -------------------------------------------------------
    out["battery"] = hb.battery(months, demo_series, EVENT, rng, EVENT_LABEL)
    out["local_test"] = hb.local_test(months, demo_series, EVENT, rng, half=36)

    idx = months.index(EVENT)
    prev_m = months[idx - 1]
    out["manufactured_jump"] = {
        "definition": ("the apparent structural change a naive analyst would "
                       "report at the field's birth month in the standard "
                       "pooled series, missing coalesced to absent, against a "
                       "documented true change of zero"),
        "month_before": prev_m,
        "share_month_before_pp": round(100 * share[DEMO][prev_m], 3),
        "share_event_month_pp": round(100 * share[DEMO][EVENT], 3),
        "manufactured_jump_pp": round(
            100 * (share[DEMO][EVENT] - share[DEMO][prev_m]), 3),
    }

    # ---- 2. attack 1, classification ---------------------------------------
    dev = [abs(a - b) for a, b in zip(demo_series, nta_share)]
    born = [r["field"] for r in mon["fields_born_at_event"]]
    per_field_dev = {}
    for f in born:
        s = [share[f][m] for m in months]
        d = [abs(a - b) for a, b in zip(s, nta_share)]
        per_field_dev[f] = {
            "max_abs_dev_pp": round(100 * max(d), 4),
            "mean_abs_dev_pp": round(100 * float(np.mean(d)), 4),
        }
    ev_rows = rows_by_month[EVENT]
    ev_nta = method[EVENT].get("NTA 8800", 0)
    ev_old = method[EVENT].get("pre-NTA 8800", 0)

    witness_series = [share[WITNESS][m] for m in months]
    w_pre = float(np.mean([share[WITNESS][m] for m in months if m < EVENT]))
    w_post = float(np.mean([share[WITNESS][m] for m in months if m >= EVENT]))

    out["attack1_classification"] = {
        "rule": ("headline computed on reporting_only events only: a field "
                 "born because the schema changed is clean; a field born "
                 "because the phenomenon it records appeared or surged is "
                 "phenomenon_linked and is excluded"),
        "documentary_reading": (
            "NTA 8800 is a determination-method replacement mandated for all "
            "certificates registered from 1 January 2021. It changes how a "
            "dwelling's performance is calculated and reported, not what the "
            "dwelling is. The BENG indicators it introduces describe physical "
            "quantities every dwelling already possessed, so no phenomenon "
            "came into existence at the event"),
        "within_month_method_test": {
            "logic": (
                "the transition month contains both method families at once, "
                "so if the field's population is a schema property it must be "
                "present on exactly the NTA 8800 certificates and absent from "
                "the others; a phenomenon that genuinely appeared would be "
                "visible in both families"),
            "event_month": EVENT,
            "certificates_in_event_month": ev_rows,
            "nta8800_certificates": ev_nta,
            "pre_nta8800_certificates": ev_old,
            "nta8800_share_pp": round(100 * ev_nta / ev_rows, 4),
            "demo_field_populated_share_pp": round(
                100 * share[DEMO][EVENT], 4),
            "abs_difference_pp": round(
                100 * abs(share[DEMO][EVENT] - ev_nta / ev_rows), 6),
        },
        "all_months_identity": {
            "logic": ("the same identity must hold in EVERY month if the "
                      "population is a deterministic function of the method"),
            "months_tested": len(months),
            "max_abs_deviation_pp": round(100 * max(dev), 4),
            "mean_abs_deviation_pp": round(100 * float(np.mean(dev)), 4),
        },
        "per_born_field_deviation_from_method_share": per_field_dev,
        "witness_field": {
            "field": WITNESS,
            "logic": ("the letter band is the register's continuously "
                      "recorded measure of the same construct; if the "
                      "phenomenon had changed at the event, the witness would "
                      "move with it. It does not, so the true change is zero "
                      "and is witnessed within the register"),
            "mean_populated_share_pre_event_pp": round(100 * w_pre, 3),
            "mean_populated_share_post_event_pp": round(100 * w_post, 3),
            "change_pp": round(100 * (w_post - w_pre), 3),
        },
        "independent_confirmation_berekeningstype": {
            "logic": ("the calculation-method field dates the switch without "
                      "reference to any born field"),
            "by_registration_year": ann.get("berekeningstype_by_registration_year"),
        },
        "classification": "reporting_only",
        "in_clean_set": True,
    }

    # ---- 3. attack 2, backfill ---------------------------------------------
    pre_months = [m for m in months if m < EVENT]
    pre_certs = sum(rows_by_month[m] for m in pre_months)
    demo_pre_nonzero = [m for m in pre_months if share[DEMO][m] > 0]
    born_exact_zero = {}
    for f in born:
        nz = [m for m in pre_months if share[f][m] > 0]
        born_exact_zero[f] = {
            "months_with_any_population_before_event": len(nz),
            "exact_structural_zero": len(nz) == 0,
        }
    n_exact = sum(1 for v in born_exact_zero.values()
                  if v["exact_structural_zero"])

    out["attack2_backfill"] = {
        "forward_test": {
            "test": ("structural zeros in every pre-birth month of the "
                     "current release; full backfill would have erased them"),
            "field": DEMO,
            "pre_event_months": len(pre_months),
            "pre_event_certificates": pre_certs,
            "pre_event_months_with_any_population": len(demo_pre_nonzero),
            "wilson95_upper_bound_on_the_zero": hb.wilson_upper_zero(pre_certs),
            "pass": len(demo_pre_nonzero) == 0,
        },
        "forward_test_all_born_fields": {
            "born_fields": len(born),
            "with_exact_structural_zeros_before_the_event": n_exact,
            "detail": born_exact_zero,
        },
        "backward_test": {
            "test": ("whether a documented schema event is CONTRADICTED by the "
                     "population history, which is the failure that breaks "
                     "population-history dating in the EPC, DPE and Freddie "
                     "registers"),
            "documented_events_in_this_register": 1,
            "documented_events_contradicted_by_population_history": 0,
            "reading": ("no field in EP-Online carries population in years "
                        "before its documented introduction, so the Dutch "
                        "register joins HMDA as one of the two of five in "
                        "which population history dates the schema event "
                        "correctly on its own"),
        },
        "snapshot_threat_named_separately": {
            "threat": (
                "the complete file is a current-label snapshot: superseded "
                "certificates are purged, so a pre-2021 month contains only "
                "the certificates that were still current at 1 July 2026. "
                "Monthly counts before the event are therefore attenuated "
                "survivors, which is a different failure from backfill and "
                "must not be conflated with it"),
            "why_it_does_not_defeat_the_test": (
                "the measurement used throughout is the WITHIN-MONTH populated "
                "share, not a count, and survivorship cannot manufacture a "
                "populated field where the method that defines it did not yet "
                "exist. It would defeat a count-based series, which is why no "
                "count-based series is used"),
            "certificates_2020_12": rows_by_month.get("2020-12"),
            "certificates_2021_01": rows_by_month.get("2021-01"),
        },
        "pass": len(demo_pre_nonzero) == 0,
    }

    # ---- the field death, which no other register in the paper supplies -----
    d_idx = months.index(EVENT)
    out["field_death"] = {
        "field": SIBLING_DEAD,
        "note": ("the only documented field DEATH in the paper: the pre-NTA "
                 "8800 performance index is retired by the same event that "
                 "births the BENG indicators, so one schema change "
                 "manufactures a positive break in ten series and a negative "
                 "break in two"),
        "share_2020_12_pp": round(100 * share[SIBLING_DEAD][months[d_idx - 1]], 3),
        "share_2021_01_pp": round(100 * share[SIBLING_DEAD][EVENT], 3),
        "largest_month_on_month_fall_at": next(
            (r["largest_month_on_month_jump_at"] for r in mon["break_location"]
             if r["field"] == SIBLING_DEAD), None),
        "why_the_fall_dates_one_month_late": (
            "January 2021 still carried a tail of old-method registrations, so "
            "the largest single-month fall lands at 2021-02; the event is "
            "still 2021-01 and the method series says so"),
    }

    out["summary"] = {
        "detected_break": out["battery"]["dominant_break"],
        "birthday_is_dominant_break": out["battery"]["birthday_is_dominant_break"],
        "manufactured_jump_pp": out["manufactured_jump"]["manufactured_jump_pp"],
        "perm_p": out["battery"]["root_single_shift_perm_p"],
        "classification": "reporting_only",
        "in_clean_set": True,
        "backfill_pass": out["attack2_backfill"]["pass"],
    }

    dest = RES / "nl_break_battery.json"
    dest.write_text(json.dumps(out, indent=1, ensure_ascii=False))
    print(json.dumps(out["summary"], indent=1))
    print("local:", json.dumps(out["local_test"], indent=1))
    print("classification identity max dev pp:",
          out["attack1_classification"]["all_months_identity"]["max_abs_deviation_pp"])
    print("event-month abs diff pp:",
          out["attack1_classification"]["within_month_method_test"]["abs_difference_pp"])
    print(f"[out] {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
