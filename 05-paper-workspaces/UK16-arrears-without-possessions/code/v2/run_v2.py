"""UK-16 protocol v2 run: controls first, then the registered attacks.

MANDATORY ORDER. For every attack both positive controls are built and run
BEFORE the attack touches real data. An attack whose CONTROL-FALSE does not
return OVERTURNED, or whose CONTROL-TRUE does not return SURVIVES, is
INADMISSIBLE and its result is not reported.
"""
import json
import re
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from uk16v2 import (REF, SECS, WS, load_real, parse_notes, qlist,      # noqa: E402
                    quasi_poisson_phi)
import attacks_v2 as A                                                  # noqa: E402
import controls_v2 as C                                                 # noqa: E402

SEED = 0
RES = WS / "results"
OUT = {"paper": "UK-16", "protocol": "v2", "seed": SEED}


def rng():
    return np.random.default_rng(SEED)


def p(s=""):
    print(s, flush=True)


# ============================================================ context
p("=" * 74)
p("UK-16 ADVERSARIAL PROTOCOL V2")
p("=" * 74)

real = load_real()
books = [WS / "data" / "raw" / f for f in
         ("mlar-statistics-detailed-long-run.xlsx",
          "mlar-statistics-summary-long-run.xlsx")]
D_all, D_counts, note_rows = parse_notes(books)
p(f"\nDocumented change quarters, all note rows: {D_all}")
p(f"Documented change quarters on the count sheets: {D_counts}")
OUT["documentation"] = {"D_all": D_all, "D_counts": D_counts,
                        "n_note_rows": len(note_rows),
                        "rows": [{k: r[k] for k in ("file", "sheet", "row",
                                                    "quarters", "text")}
                                 for r in note_rows]}
assert "2016Q1" in D_counts and "2025Q2" in D_counts, "required members absent"
note_2025 = next((r["text"] for r in note_rows if "2025Q2" in r["quarters"]
                  and "reclassif" in r["text"].lower()), "")
p(f"\n2025Q2 note: {note_2025[:160]}")

# conduct-instrument quarters, assembled in code from the manuscript text
MAN = (WS / "manuscript" / "MANUSCRIPT.md").read_text()
INSTR = ("pre-action protocol", "mcob", "moratorium", "mortgage charter",
         "payment holiday", "mortgage market review", "mortgage credit directive")
from uk16v2 import _quarters_in                                        # noqa: E402
cq = set()
for sent in re.split(r"(?<=[.;])\s+", MAN):
    low = sent.lower()
    if any(k in low for k in INSTR):
        for q in _quarters_in(sent):
            cq.add(q)
            y, n = int(q[:4]), int(q[-1])
            cq.add(f"{y}Q{n + 1}" if n < 4 else f"{y + 1}Q1")
span = set(qlist())
conduct_q = sorted((cq & span) - set(D_all) - {"2016Q1", "2016Q2"})
p(f"\nConduct-instrument quarters from the manuscript: {conduct_q}")
OUT["conduct_quarters"] = conduct_q

phi_obs = quasi_poisson_phi(real, "A", real.q)
p(f"observed quasi-Poisson phi, section A, full span: {phi_obs:.2f}")

# ============================================================ controls
p("\n" + "=" * 74)
p("STEP 1 (MANDATORY, FIRST). POSITIVE CONTROLS, BEFORE ANY REAL DATA")
p("=" * 74)

controls = {}


def gate(tag, false_verdict, true_verdict):
    ok = (false_verdict == "OVERTURNED") and (true_verdict == "SURVIVES")
    controls[tag] = {"control_false": false_verdict, "control_true": true_verdict,
                     "admissible": bool(ok)}
    p(f"  {tag}: CONTROL-FALSE -> {false_verdict} (need OVERTURNED); "
      f"CONTROL-TRUE -> {true_verdict} (need SURVIVES); "
      f"{'ADMISSIBLE' if ok else 'INADMISSIBLE'}")
    return ok


p("\nV2-A1 controls")
cf = A.a1(C.a1_control_false(rng()), D_all, D_counts)
ct = A.a1(C.a1_control_true(rng()), D_all, D_counts)
a1_ok = gate("V2-A1", cf["verdict"], ct["verdict"])
controls["V2-A1"]["detail"] = {
    "false": {k: cf[k] for k in ("rho_pre", "rho_post", "rho_straddle_pooled",
                                 "straddle_over_label_stable",
                                 "arrears_2016Q1_ratio_to_m", "conditions")},
    "true": {k: ct[k] for k in ("rho_pre", "rho_post", "rho_straddle_pooled",
                                "straddle_over_label_stable",
                                "arrears_2016Q1_ratio_to_m", "conditions")}}

p("\nV2-A2 controls")
cf2 = A.a2(C.a2_control_false(rng()))
ct2 = A.a2(C.a2_control_true(rng()))
a2_ok = gate("V2-A2", cf2["verdict"], ct2["verdict"])
controls["V2-A2"]["detail"] = {
    "false": {"grid_min_2025": cf2["regulated_2025_grid_min"],
              "grid_argmin": cf2["regulated_grid_min_by_year"]["2025"],
              "paper_six_cut_min_2025": cf2["paper_six_cut_regulated_2025_min"]},
    "true": {"grid_min_2025": ct2["regulated_2025_grid_min"],
             "aggregate_min": ct2["aggregate_fully_attacked_grid_min"]}}

p("\nV2-A3 controls")
cf3 = A.a3(C.a3_control_false(real, phi_obs, rng()), D_counts, rng())
ct3 = A.a3(C.a3_control_true(rng()), D_counts, rng())
a3_ok = gate("V2-A3", cf3["verdict"], ct3["verdict"])
controls["V2-A3"]["detail"] = {
    "false": {"point": cf3["point"], "qp_rho_ci": cf3["quasi_poisson"]["rho"]["ci"],
              "bs_rho_ci": cf3["bootstrap"]["rho"]["ci"]},
    "true": {"point": ct3["point"], "qp_rho_ci": ct3["quasi_poisson"]["rho"]["ci"],
             "qp_CA_ci": ct3["quasi_poisson"]["C_A"]["ci"],
             "bs_CA_ci": ct3["bootstrap"]["C_A"]["ci"],
             "qp_CB_bound_ratio": ct3["quasi_poisson"]["C_B"]["bound_ratio"],
             "bs_CB_bound_ratio": ct3["bootstrap"]["C_B"]["bound_ratio"]}}

p("\nV2-A4 controls")
cf4 = A.a4(C.a4_control_false(rng()), note_2025)
ct4 = A.a4(C.a4_control_true(rng()), note_2025)
a4_ok = gate("V2-A4", cf4["verdict"], ct4["verdict"])
controls["V2-A4"]["detail"] = {
    "false": {"statistics": cf4["statistics"], "reasons": cf4["reasons"]},
    "true": {"pct_moves": ct4["pct_moves"]}}

p("\nV2-A5 controls")
cf5 = A.a5(C.a5_control_false(rng()), D_all, conduct_q, rng())
ct5 = A.a5(C.a5_control_true(rng()), D_all, conduct_q, rng())
a5_ok = gate("V2-A5", cf5["verdict"], ct5["verdict"])
controls["V2-A5"]["detail"] = {
    "false": {k: cf5.get(k) for k in ("detection_floor", "observed_max_abs_step",
                                      "largest_step_quarter", "largest_over_conduct")},
    "true": {k: ct5.get(k) for k in ("detection_floor", "largest_step_quarter",
                                     "top3_steps")}}

OUT["controls"] = controls

# ============================================================ real run
p("\n" + "=" * 74)
p("STEP 2. THE REGISTERED ATTACKS ON THE REAL MLAR TABLE 1.7")
p("=" * 74)

results = {}
if a1_ok:
    r = A.a1(real, D_all, D_counts)
    results["V2-A1"] = r
    p(f"\nV2-A1 rho_straddle(pooled) {r['rho_straddle_pooled']}, "
      f"rho_pre {r['rho_pre']} {r['pre_window']}, "
      f"rho_post {r['rho_post']} {r['post_window']}")
    p(f"  straddle / max(pre,post) = {r['straddle_over_label_stable']}")
    for k, v in r["share_steps"].items():
        p(f"  {k}: 2016Q1 step {v.get('2016Q1', {}).get('step')} "
          f"= {v.get('2016Q1', {}).get('ratio_to_m')} x m (m={v['median_abs_step_off_D']:.6f}); "
          f"2025Q2 step {v.get('2025Q2', {}).get('step')} "
          f"= {v.get('2025Q2', {}).get('ratio_to_m')} x m")
    p(f"  power: {r['power']['passes']} se={r['power'].get('se_log_rho_post')} "
      f"phi={r['power'].get('phi')} poisson-only se={r['power'].get('se_log_rho_post_poisson_only')}")
    p(f"  VERDICT {r['verdict']} (substantive {r['verdict_substantive']})")
else:
    results["V2-A1"] = {"verdict": "INADMISSIBLE"}

if a2_ok:
    r = A.a2(real)
    results["V2-A2"] = r
    p(f"\nV2-A2 grid size {r['grid_size']}, contains the paper cuts "
      f"{r['grid_contains_paper_cuts']}")
    p(f"  regulated 2025 grid min {r['regulated_2025_grid_min']} at cut "
      f"{r['regulated_grid_min_by_year']['2025']['cut_w_l']} "
      f"(paper six-cut min {r['paper_six_cut_regulated_2025_min']})")
    p(f"  regulated min any adjudicating year/cut {r['regulated_min_any_year_any_cut']}")
    p(f"  fully attacked aggregate grid min {r['aggregate_fully_attacked_grid_min']} "
      f"(paper six-cut {r['paper_six_cut_aggregate_min']})")
    for y in ("2023", "2024", "2025"):
        p(f"    {y}: regulated min {r['regulated_grid_min_by_year'][y]['value']} "
          f"at {r['regulated_grid_min_by_year'][y]['cut_w_l']}; aggregate min "
          f"{r['aggregate_grid_min_by_year'][y]['value']} at "
          f"{r['aggregate_grid_min_by_year'][y]['cut_w_l']}")
    p(f"  VERDICT {r['verdict']}")
else:
    results["V2-A2"] = {"verdict": "INADMISSIBLE"}

if a3_ok:
    r = A.a3(real, D_counts, rng())
    results["V2-A3"] = r
    p(f"\nV2-A3 phi {r['phi']}")
    p(f"  point {r['point']}")
    p(f"  quasi-Poisson: C_A {r['quasi_poisson']['C_A']['ci']}, "
      f"C_B {r['quasi_poisson']['C_B']['ci']} "
      f"(bound ratio {r['quasi_poisson']['C_B']['bound_ratio']}), "
      f"rho {r['quasi_poisson']['rho']['ci']}")
    p(f"  block bootstrap: C_A {r['bootstrap']['C_A']['ci']}, "
      f"C_B {r['bootstrap']['C_B']['ci']} "
      f"(bound ratio {r['bootstrap']['C_B']['bound_ratio']}), "
      f"rho {r['bootstrap']['rho']['ci']}")
    p(f"  reasons {r['overturn_reasons']}")
    p(f"  VERDICT {r['verdict']}")
else:
    results["V2-A3"] = {"verdict": "INADMISSIBLE"}

if a4_ok:
    r = A.a4(real, note_2025)
    results["V2-A4"] = r
    p(f"\nV2-A4 excess {{'A': {r['excess']['A']['excess_bound']}, "
      f"'B': {r['excess']['B']['excess_bound']}}}")
    for k, v in r["statistics"].items():
        p(f"  {k}: {v}")
    p(f"  moves {r['pct_moves']}")
    p(f"  VERDICT {r['verdict']} {r['reasons']}")
else:
    results["V2-A4"] = {"verdict": "INADMISSIBLE"}

if a5_ok:
    r = A.a5(real, D_all, conduct_q, rng())
    results["V2-A5"] = r
    p(f"\nV2-A5 observed max |step| {r['observed_max_abs_step']}, "
      f"null sigma {r['null_step_sigma_mad']}, detection floor {r['detection_floor']}")
    if r["verdict"] != "UNDERPOWERED":
        p(f"  top three steps {r['top3_steps']}; largest conduct step "
          f"{r['largest_conduct_step']}; ratio {r['largest_over_conduct']}")
    p(f"  VERDICT {r['verdict']} {r.get('reason', '')}")
else:
    results["V2-A5"] = {"verdict": "INADMISSIBLE"}

OUT["attacks"] = results
OUT["verdicts"] = {k: v["verdict"] for k, v in results.items()}

# manuscript-versus-evidence checks the register flags for the ANALYST
p("\n" + "=" * 74)
p("STEP 3. MANUSCRIPT AGAINST EVIDENCE")
p("=" * 74)
grid_A = {}
for y in (2023, 2024, 2025):
    cells = [real.C_flow("A", REF, y, w, l) for w, l in A.PAPER_CUTS]
    cells.append(real.C_stock("A", REF, y))
    grid_A[str(y)] = [round(float(c), 3) for c in cells]
flat = [v for y in grid_A for v in grid_A[y]]
OUT["manuscript_check"] = {
    "regulated_published_grid_by_year": grid_A,
    "regulated_grid_span_all_years": [min(flat), max(flat)],
    "abstract_paraphrase_2_55_to_3_82_is_wrong": bool(max(flat) > 3.82)}
p(f"  published regulated grid spans {min(flat)} to {max(flat)} across cuts; "
  f"3.82 is the pooled figure, not a cut maximum")

with open(RES / "v2_results.json", "w") as fh:
    json.dump(OUT, fh, indent=2, default=str)
p(f"\nwritten: {RES / 'v2_results.json'}")
p("=" * 74)
