"""A4 robustness record, and the UK-15 analogue check the parent brief names.

Neither alters a registered attack. Both evaluate a registered threshold
against numbers the paper already publishes.

1. A4 on the paper's OWN ceiling. The registered overturn condition is
   `m* <= 3.0`. Applying it to the ceiling the paper itself publishes, rather
   than to the derived ceiling, tests whether A4's verdict depends on any of
   the ANALYST's derivation choices (the TS054 denominators, the T4.3 tenure
   split, the mortgage owned-share substitution).

2. The UK-15 analogue. UK-15 stated an exclusion bound tighter than its
   achieved interval supported. Section 6.2 of this paper states that the
   interval "rules out all but a sixth of the conventional magnitude". Checked
   against the achieved limit.
"""
import json
import os

import _common as C

r = json.load(open(os.path.join(C.RESULTS, "v2_a4_a5.json")))
a3 = json.load(open(os.path.join(C.RESULTS, "v2_a3.json")))

CONVENTIONAL = 1.759
OVERTURN_MULT = 3.0

# --------------------------------------------------------------------------
# 1. A4 on the paper's own ceiling
# --------------------------------------------------------------------------
rows = {}
for m, v in r["A4"]["margins"].items():
    b = abs(float(v["full_battery_coef"]))
    pc = float(v["paper_ceiling_at_1x"])
    dc = float(v["derived_ceiling_at_1x"])
    rows[m] = {"abs_coef": b,
               "paper_ceiling_at_1x": pc,
               "m_star_on_paper_ceiling": b / pc,
               "derived_ceiling_at_1x": dc,
               "m_star_on_derived_ceiling": b / dc,
               "table_a5_infeasible": bool(v["table_a5_infeasible"])}
    print(f"  {m:26s} |b| {b:7.4f}  m* paper {b / pc:5.2f}  "
          f"m* derived {b / dc:6.2f}  TableA5-infeasible "
          f"{v['table_a5_infeasible']}")

flagged = {m: v for m, v in rows.items() if v["table_a5_infeasible"]}
fires_on_paper = {m: v["m_star_on_paper_ceiling"] for m, v in flagged.items()
                  if v["m_star_on_paper_ceiling"] <= OVERTURN_MULT}
fires_on_derived = {m: v["m_star_on_derived_ceiling"] for m, v in flagged.items()
                    if v["m_star_on_derived_ceiling"] <= OVERTURN_MULT}
robust = bool(fires_on_paper and fires_on_derived)
print(f"\n  margins Table A5 calls infeasible: {sorted(flagged)}")
print(f"  overturn fires on the PAPER'S OWN ceiling: "
      f"{ {k: round(v, 2) for k, v in fires_on_paper.items()} }")
print(f"  overturn fires on the DERIVED ceiling:    "
      f"{ {k: round(v, 2) for k, v in fires_on_derived.items()} }")
print(f"  A4 verdict independent of the ANALYST's derivation choices: {robust}")

# --------------------------------------------------------------------------
# 2. UK-15 analogue
# --------------------------------------------------------------------------
L = abs(float(a3["observed_clean_ci"][0]))
frac = L / CONVENTIONAL
stated = CONVENTIONAL / 6.0
print(f"\n  achieved lower limit |L| = {L:.5f} pp")
print(f"  as a fraction of the conventional {CONVENTIONAL}: {frac:.5f} "
      f"= 1/{1 / frac:.3f}")
print(f"  section 6.2 states 'all but a sixth', that is {stated:.5f} pp")
print(f"  the stated bound is tighter than achieved by a factor of "
      f"{frac / (1 / 6):.4f} ({100 * (frac / (1 / 6) - 1):.1f} per cent)")

out = {
    "a4_robustness": {
        "note": ("the registered overturn condition m* <= 3.0 applied to the "
                 "ceiling the paper itself publishes, not to the derived one"),
        "overturn_multiple": OVERTURN_MULT,
        "margins": rows,
        "fires_on_paper_ceiling": fires_on_paper,
        "fires_on_derived_ceiling": fires_on_derived,
        "verdict_independent_of_derivation_choices": robust},
    "uk15_analogue": {
        "claim": ("section 6.2: the interval 'rules out all but a sixth of the "
                  "conventional magnitude'"),
        "conventional_estimate": CONVENTIONAL,
        "achieved_lower_limit_abs": L,
        "achieved_fraction_of_conventional": frac,
        "achieved_reciprocal": 1 / frac,
        "stated_bound_pp": stated,
        "stated_is_tighter_than_achieved": bool(stated < L),
        "overstatement_factor": frac / (1 / 6)},
}
json.dump(out, open(os.path.join(C.RESULTS, "v2_a4_robustness.json"), "w"),
          indent=1)
print("\n  written results/v2_a4_robustness.json")
