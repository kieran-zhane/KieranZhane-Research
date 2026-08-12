"""A1. The abstract and the response document against the results object.

Registered in attacks/ATTACK-REGISTER-V2.md Part 3 A1. Two positive controls
run first: a seeded-corruption abstract that must be OVERTURNED, and a
mechanically regenerated abstract that must SURVIVE.
"""

import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

WS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(WS / "code"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import binom_p_two_sided, wilson                  # noqa: E402
from prep import INSOLVENT_STATUSES, load_prep                # noqa: E402
from cells import corporate_groups, eval_cell                 # noqa: E402
from silence import SilenceCache, silence_cell                # noqa: E402

R = {p.stem: json.load(open(p)) for p in (WS / "results").glob("*.json")}
MAN = (WS / "manuscript" / "MANUSCRIPT.md").read_text()
RESP = (WS / "manuscript" / "response-to-reviewers.md").read_text()
ABSTRACT = MAN.split("## Abstract")[1].split("## 1 Introduction")[0].strip()
CONCLUSION = MAN.split("## 7 Conclusion")[1].split("## Data and code")[0].strip()
SEC62 = MAN.split("### 6.2")[1].split("### 6.3")[0].strip()

RT = R["redteam_fixes"]
CT = RT["rt3_after_pool_C"]["cut_table"]
GD = RT["rt4_silence_group_dedup"]
PF = RT["rt3_after_pool_C"]["primary_full"]["avg_days"]

# primary-metric (average days) variants actually published
PRIMARY_VARIANTS = {
    "primary": CT["primary avg_days"]["share"],
    "naive event cutoff": CT["naive event cutoff avg_days"]["share"],
    "demeaned": CT["demeaned avg_days"]["share"],
    "sector-matched only": CT["sector-matched only"]["share"],
    "active controls": CT["active controls avg_days"]["share"],
    "strict-valid": RT["rt5_nil_validity"]["strict_avg_days"]["share"],
    "group de-duplicated": RT["rt4_drift_group_dedup"]["share"],
    "baseline-matched": RT["rt9_baseline_matched"]["avg_days"]["share"],
}
ENTITY_SIL = {
    "pool C": RT["rt3_silence_pool_C"],
    "pool D": RT["rt3_silence_pool_D"],
    "ge4 lifetime": RT["rt3_silence_pool_C_ge4"],
    "second-stage excluded": RT["rt4_silence_excl_second_stage"],
}


def f3(x):
    return f"{x:.3f}"


def f2(x):
    return f"{x:.2f}"


# --------------------------------------------------------------- assertions
# (name, regex over the text, expected value(s), formatter, scope note)
def build_asserts():
    A = []

    def add(name, pat, exp, fmt=f3, scope=None):
        A.append({"name": name, "pat": pat, "exp": exp, "fmt": fmt,
                  "scope": scope})

    add("panel reports", r"We join ([\d,]+) reports",
        R["panel"]["panel_reports"], lambda x: f"{x:,}")
    add("reporters", r"reports from ([\d,]+) reporters",
        R["panel"]["firms"], lambda x: f"{x:,}")
    add("failed reporters", r"yielding (\d+) failed reporters",
        R["panel"]["failed_reporters"], str)
    add("corporate groups", r"belonging to (\d+) corporate groups",
        RT["rt4_groups"]["n_groups"], str)
    add("control pool", r"control pool of ([\d,]+) survivors",
        RT["rt3_pool_repair"]["pool_C_repaired"], lambda x: f"{x:,}")
    add("headline share", r"matched surviving controls, is (0\.\d+)",
        CT["primary avg_days"]["share"])
    add("headline wilson lo", r"Wilson 95 per cent interval (0\.\d+) to 0\.\d+",
        CT["primary avg_days"]["wilson_lo"])
    add("headline wilson hi", r"Wilson 95 per cent interval 0\.\d+ to (0\.\d+)",
        CT["primary avg_days"]["wilson_hi"])
    add("n eligible", r"; (\d+) eligible events", CT["primary avg_days"]["n_events"], str)
    add("MDE", r"detects a true share of (0\.\d+) at 80 per cent power",
        PF["mde_share_at_80pct_power"])
    add("nine-cut min", r"pre-specified robustness cuts span (0\.\d+) to 0\.\d+",
        RT["rt3_after_pool_C"]["cut_range"][0])
    add("nine-cut max", r"pre-specified robustness cuts span 0\.\d+ to (0\.\d+)",
        RT["rt3_after_pool_C"]["cut_range"][1])
    add("eight-variant min", r"its eight variants span (0\.\d+) to 0\.\d+",
        min(PRIMARY_VARIANTS.values()))
    add("eight-variant max", r"its eight variants span 0\.\d+ to (0\.\d+)",
        max(PRIMARY_VARIANTS.values()))
    add("least favourable share", r"the share is (0\.\d+) \(0\.\d+ to 0\.\d+",
        RT["rt9_baseline_matched"]["pct_late"]["share"])
    add("least favourable lo", r"the share is 0\.\d+ \((0\.\d+) to 0\.\d+",
        RT["rt9_baseline_matched"]["pct_late"]["wilson"][0])
    add("least favourable hi", r"the share is 0\.\d+ \(0\.\d+ to (0\.\d+)",
        RT["rt9_baseline_matched"]["pct_late"]["wilson"][1])
    add("least favourable p", r"exact binomial p = (0\.\d+)\)",
        binom_p_two_sided(RT["rt9_baseline_matched"]["pct_late"]["k"],
                          RT["rt9_baseline_matched"]["pct_late"]["n"]))
    add("silence k", r"(\d+) of \d+ failed groups", GD["k"], str)
    add("silence n", r"\d+ of (\d+) failed groups", GD["n"], str)
    add("silence share", r"failed groups \((0\.\d+)\) filed nothing", GD["share"])
    add("control rate", r"a (pooled|mean) matched-control silence rate of (0\.\d+)",
        {"pooled": GD["control_pooled"], "mean": GD["control_mean"]},
        f3, scope="silence-rate-denominator")
    add("risk ratio", r"a risk ratio of (\d\.\d+)", GD["risk_ratio_vs_pooled"], f2)
    add("newcombe point", r"difference \(?\+(0\.\d+)",
        GD["newcombe_diff_vs_pooled"][0])
    add("newcombe lo", r"difference \+0\.\d+ \(\+(0\.\d+) to",
        GD["newcombe_diff_vs_pooled"][1])
    add("newcombe hi", r"difference \+0\.\d+ \(\+0\.\d+ to \+(0\.\d+)\)",
        GD["newcombe_diff_vs_pooled"][2])
    add("sim draws", r"with (\d+) of 10,000 seeded draws",
        int(round(GD["simulation_p_one_sided"] * 10000)), str)
    add("entity ratio min",
        r"the pooled-rate ratio runs (\d\.\d+) to \d\.\d+",
        min(v["risk_ratio_vs_pooled"] for v in ENTITY_SIL.values()), f2)
    add("entity ratio max",
        r"the pooled-rate ratio runs \d\.\d+ to (\d\.\d+)",
        max(v["risk_ratio_vs_pooled"] for v in ENTITY_SIL.values()), f2)
    # the two nil-taper regexes below audit an earlier draft's sentence
    add("nil taper k", r"never taper through nil returns \((\d+) of \d+\)",
        RT["rt3_after_pool_C"]["last_report_nil"]["k"], str)
    # (that sentence is withdrawn; the audit is kept as the run that read it)
    add("nil taper n", r"never taper through nil returns \(\d+ of (\d+)\)",
        RT["rt3_after_pool_C"]["last_report_nil"]["n"], str)
    add("lead time", r"a median of (\d+\.\d) months before the event",
        RT["rt6_operating_characteristics"]
          ["lead_time_months_silence_onset_to_event"]["median"],
        lambda x: f"{x:.1f}")
    add("sensitivity", r"sensitivity (0\.\d+) against",
        RT["rt6_operating_characteristics"]["sensitivity"])
    add("false positive rate", r"false-positive rate of (0\.\d+)",
        RT["rt6_operating_characteristics"]["false_positive_rate_matched_dates"])
    add("PPV", r"predictive value near (\d\.\d) per cent",
        RT["rt6_operating_characteristics"]["implied_ppv"] * 100,
        lambda x: f"{x:.1f}")
    add("base rate", r"at the (\d\.\d+) per cent in-window base rate",
        RT["rt6_operating_characteristics"]["in_window_base_rate"] * 100,
        lambda x: f"{x:.2f}")
    add("level intervals", r"all (\w+) level intervals clear one half",
        sum(v["clears_half"] for v in RT["rt3_after_pool_C"]["levels"].values()),
        lambda x: {1: "one", 2: "two", 3: "three", 4: "four"}[x])
    return A


ASSERTS = build_asserts()


def check(text):
    """Return the list of findings for one abstract text."""
    out = []
    for a in ASSERTS:
        m = re.search(a["pat"], text)
        if m is None:
            out.append({"assertion": a["name"], "issue": "not found",
                        "found": None, "expected": None})
            continue
        if a["scope"] == "silence-rate-denominator":
            scope, val = m.group(1), m.group(2)
            exp = a["exp"][scope]
            if val != a["fmt"](exp):
                out.append({"assertion": a["name"],
                            "issue": f"scope '{scope}' value mismatch",
                            "found": val, "expected": a["fmt"](exp),
                            "scope_used": scope})
            continue
        val = m.group(1)
        exp = a["fmt"](a["exp"])
        if val.replace(",", "") != exp.replace(",", ""):
            out.append({"assertion": a["name"], "issue": "value mismatch",
                        "found": val, "expected": exp})
    return out


def regenerate(text):
    """Mechanically rewrite every asserted field from the results object."""
    for a in ASSERTS:
        m = re.search(a["pat"], text)
        if m is None:
            continue
        if a["scope"] == "silence-rate-denominator":
            scope = m.group(1)
            new = a["fmt"](a["exp"][scope])
            s, e = m.span(2)
        else:
            new = a["fmt"](a["exp"])
            s, e = m.span(1)
        text = text[:s] + new + text[e:]
    return text


# ---------------------------------------------------------- positive controls
print("=" * 70)
print("A1 positive controls")
print("=" * 70)
corrupt = (ABSTRACT
           .replace("matched surviving controls, is 0.545",
                    "matched surviving controls, is 0.554")
           .replace("a pooled matched-control silence rate",
                    "a mean matched-control silence rate")
           .replace("a risk ratio of 1.87", "a risk ratio of 2.10"))
f_corrupt = check(corrupt)
names = {f["assertion"] for f in f_corrupt}
ctrl_over = ({"headline share", "control rate", "risk ratio"} <= names)
print(f"OVERTURNED control: {len(f_corrupt)} findings, "
      f"three seeded corruptions caught = {ctrl_over}")
for f in f_corrupt:
    print(f"   {f['assertion']}: found {f['found']} expected {f['expected']}")

regen = regenerate(ABSTRACT)
f_regen = check(regen)
ctrl_surv = (len(f_regen) == 0)
print(f"SURVIVES control: regenerated abstract returns {len(f_regen)} findings "
      f"= {ctrl_surv}")
ADMISSIBLE = ctrl_over and ctrl_surv
print(f"A1 admissible: {ADMISSIBLE}")

# ------------------------------------------------------------------ the run
print()
print("=" * 70)
print("A1 (i)-(ii) the abstract as written")
print("=" * 70)
findings = check(ABSTRACT)
for f in findings:
    print(f"  MISMATCH {f['assertion']}: found {f['found']} "
          f"expected {f['expected']}")
print(f"{len(findings)} abstract findings of {len(ASSERTS)} assertions")

# Wilson and exact-p reproduction from k/n across the manuscript
kn = re.findall(r"(\d+) of (\d+)", MAN) + re.findall(r"(\d+)/(\d+)", MAN)
wil = []
for m in re.finditer(r"\| (\d+)/(\d+) \| (0\.\d+) \| (0\.\d+)-(0\.\d+) \| (\d\.\d+) \|", MAN):
    k, n = int(m.group(1)), int(m.group(2))
    p, lo, hi = wilson(k, n)
    bp = binom_p_two_sided(k, n)
    ok = (abs(p - float(m.group(3))) < 6e-4 and abs(lo - float(m.group(4))) < 6e-4
          and abs(hi - float(m.group(5))) < 6e-4
          and abs(bp - float(m.group(6))) < 6e-4)
    wil.append({"k": k, "n": n, "ok": bool(ok)})
print(f"table rows reproducing exactly from k/n: {sum(w['ok'] for w in wil)}"
      f"/{len(wil)}")

# ------------------------------------------------- D2 section 6.2 scope audit
print()
print("=" * 70)
print("A1 (i) scope audit of section 6.2 and the response document")
print("=" * 70)
m62 = re.search(r"entity-level (\d\.\d+) to (\d\.\d+)", SEC62)
pooled = [v["risk_ratio_vs_pooled"] for v in ENTITY_SIL.values()]
means = [v["risk_ratio_vs_mean"] for v in ENTITY_SIL.values()]
d2 = None
if m62:
    lo62, hi62 = float(m62.group(1)), float(m62.group(2))
    d2 = {"text": [lo62, hi62],
          "pooled_range": [min(pooled), max(pooled)],
          "mean_range": [min(means), max(means)],
          "consistent_with_pooled": abs(lo62 - min(pooled)) < 6e-3 and abs(hi62 - max(pooled)) < 6e-3,
          "consistent_with_mean": abs(lo62 - min(means)) < 6e-3 and abs(hi62 - max(means)) < 6e-3}
    d2["mixed_denominators"] = not (d2["consistent_with_pooled"]
                                    or d2["consistent_with_mean"])
    print(f"  6.2 'entity-level {lo62} to {hi62}': pooled range "
          f"{min(pooled):.2f} to {max(pooled):.2f}, mean range "
          f"{min(means):.2f} to {max(means):.2f}; mixed = {d2['mixed_denominators']}")

m_resp = re.search(r"primary metric under (\w+) cuts spanning (0\.\d+) to (0\.\d+)",
                   RESP)
d3 = None
if m_resp:
    d3 = {"text_count": m_resp.group(1),
          "text_range": [float(m_resp.group(2)), float(m_resp.group(3))],
          "primary_metric_cut_count": len(PRIMARY_VARIANTS),
          "primary_metric_range": [min(PRIMARY_VARIANTS.values()),
                                   max(PRIMARY_VARIANTS.values())],
          "0.564_belongs_to": [k for k, v in
                               {"active controls late share":
                                CT["active controls pct_late"]["share"]}.items()
                               if abs(v - float(m_resp.group(3))) < 6e-4]}
    d3["endpoint_is_secondary_metric"] = bool(d3["0.564_belongs_to"])
    print(f"  response doc: '{d3['text_count']} cuts spanning "
          f"{d3['text_range'][0]} to {d3['text_range'][1]}' against "
          f"{len(PRIMARY_VARIANTS)} primary cuts spanning "
          f"{min(PRIMARY_VARIANTS.values()):.3f} to "
          f"{max(PRIMARY_VARIANTS.values()):.3f}; 0.564 is "
          f"{d3['0.564_belongs_to']}")

# ------------------------------------------------ (iii) register reconciliation
print()
print("=" * 70)
print("A1 (iii) register reconciliation")
print("=" * 70)
prep = load_prep()
firms = prep.firms
insolv = firms["company_status"].isin(INSOLVENT_STATUSES)
absent = ~firms["in_register"]
poolA = firms["control_pool"].to_numpy()
poolC = prep.pool["poolC_repaired"]
recon = {
    "insolvency_adjacent_total": int(insolv.sum()),
    "purged_from_pool": int(RT["rt3_pool_repair"]["removed_by_insolvency_status"]),
    "insolvency_adjacent_failed_or_event": int((insolv & ~poolA).sum()),
    "insolvency_adjacent_in_cvl_census_removed": int(
        (insolv & poolA & ~poolC & ~firms["num_norm"].isin([])).sum()
        - RT["rt3_pool_repair"]["removed_by_insolvency_status"]),
    "absent_total": int(absent.sum()),
    "absent_in_pool_C": int((absent.to_numpy() & poolC).sum()),
    "absent_not_in_pool_C": int((absent.to_numpy() & ~poolC).sum()),
}
recon["residual_237"] = (recon["insolvency_adjacent_total"]
                         - recon["purged_from_pool"]
                         - recon["insolvency_adjacent_failed_or_event"]
                         - recon["insolvency_adjacent_in_cvl_census_removed"])
recon["residual_532"] = (recon["absent_total"] - recon["absent_in_pool_C"]
                         - recon["absent_not_in_pool_C"])
for k, v in recon.items():
    print(f"  {k}: {v}")

# ------------------------------------------------------ (iv) the two 55-sets
print()
print("=" * 70)
print("A1 (iv) the two sets of 55")
print("=" * 70)
groups, evd, _ = corporate_groups(prep)
sc, blk = {}, {}
base = dict(metric="avg_days", cutoff="last_filing", demeaned=False,
            pool="poolC_repaired", validity="presence", dedup="entity",
            matching="cohort_sector", activity="all")
from cells import dedup_rows, event_rows                      # noqa: E402
drift_rows = event_rows(prep, base, sc, blk)
drift_set = {r["num_norm"] for r in drift_rows}
late_rows = event_rows(prep, {**base, "metric": "pct_late"}, sc, blk)
late_k = sum(r["exceeds"] for r in late_rows)
cache = SilenceCache(prep)
sil_cell = dict(dedup="group_first", pool="poolC_repaired",
                matching="cohort_sector", tenure=0, shift=0, window=365,
                duty=550)
from silence import _dedup                                     # noqa: E402
# recover the member list of the group-deduplicated silence set
poolmask = prep.pool["poolC_repaired"]
rows_ent = []
for ev in prep.events:
    d = cache.get(0, 0, ev["num_norm"])
    if (ev["event_day"] - ev["first_filing_day"]) < 550:
        continue
    cand = (poolmask & d["cohort"] & (prep.first_filing_day <= d["t"] - 550)
            & ~prep.failed_mask)
    sel = cand
    if ev["sic"] is not None:
        cs = cand & (prep.sic == ev["sic"])
        if int(cs.sum()) >= 5:
            sel = cs
    idx = np.flatnonzero(sel)
    rows_ent.append({"num_norm": ev["num_norm"],
                     "failed_silent": bool(d["gap"][ev["code"]] > 365),
                     "n_controls": int(len(idx)),
                     "control_silent_share": float((d["gap"][idx] > 365).mean())})
sil_set = {r["num_norm"] for r in _dedup(rows_ent, sil_cell, groups, evd)}
sets55 = {
    "drift_eligible_n": len(drift_set),
    "silence_group_n": len(sil_set),
    "intersection": len(drift_set & sil_set),
    "identical": drift_set == sil_set,
    "in_drift_not_silence": sorted(drift_set - sil_set),
    "in_silence_not_drift": sorted(sil_set - drift_set),
}
print(f"  drift-eligible {len(drift_set)}, silence groups {len(sil_set)}, "
      f"intersection {sets55['intersection']}, identical {sets55['identical']}")
twin = {
    "late_share_drift": {"k": late_k, "n": len(late_rows),
                         "statistic": "share exceeding matched-control median "
                                      "change in late share"},
    "group_silence": {"k": GD["k"], "n": GD["n"],
                      "statistic": "share of failed groups silent at the event"},
    "same_k_n": (late_k == GD["k"] and len(late_rows) == GD["n"]),
    "member_sets_identical": drift_set == sil_set,
}
print(f"  twin 28/55 rows: same k/n {twin['same_k_n']}, "
      f"member sets identical {twin['member_sets_identical']}")

# ------------------------------------------------------------------ (v) D4
print()
print("=" * 70)
# the scope phrase audited on the next line is withdrawn (V2-ADJUDICATION.md 4)
print("A1 (v) 'purged of every identifiable within-window failure'")
print("=" * 70)
gaz = pd.read_parquet(WS.parent / "_shared-infrastructure" / "data" /
                      "processed" / "gazette_events_sample.parquet")
gaz_nums = set(gaz["company_number"].dropna().astype(str).str.strip()
               .str.upper().map(lambda s: s.zfill(8) if s.isdigit() else s))
poolC_nums = set(firms.loc[poolC, "num_norm"])
d4 = {
    "pool_C_size": len(poolC_nums),
    "pool_C_absent_from_2026_07_register": int(
        (absent.to_numpy() & poolC).sum()),
    "pool_C_in_any_gazette_notice": len(poolC_nums & gaz_nums),
}
for k, v in d4.items():
    print(f"  {k}: {v}")

# ------------------------------------------------------------------ verdict
fire = {
    "abstract_number_off_at_claimed_scope": len(findings) > 0,
    "two_55_sets_identical": sets55["identical"],
    "register_residual_gt_3": (abs(recon["residual_237"]) > 3
                               or abs(recon["residual_532"]) > 3),
    "pool_members_absent_from_register_gt_0":
        d4["pool_C_absent_from_2026_07_register"] > 0,
}
verdict = "OVERTURNED" if any(fire.values()) else "SURVIVES"
print()
print(f"A1 falsification conditions fired: {fire}")
print(f"A1 VERDICT: {verdict}")

out = {"admissible": ADMISSIBLE,
       "controls": {"overturned_caught": ctrl_over,
                    "overturned_findings": f_corrupt,
                    "survives_findings": len(f_regen)},
       "abstract_findings": findings,
       "n_assertions": len(ASSERTS),
       "table_rows_reproducing": {"ok": int(sum(w["ok"] for w in wil)),
                                  "n": len(wil)},
       "D2_section62_scope": d2, "D3_response_doc": d3,
       "register_reconciliation": recon, "two_55_sets": sets55,
       "twin_28_55": twin, "D4": d4,
       "falsification_fired": fire, "verdict": verdict}
json.dump(out, open(Path(__file__).resolve().parent / "_a1.json", "w"),
          indent=2, default=str)
