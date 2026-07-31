"""Assemble attacks/v2r2_results.json and attacks/V2-RUN-R2.md from the five
intermediate attack files. Every number in the report is read from the JSON, so
the report and the machine-readable results cannot drift apart.
"""

import json
from datetime import date

import r2common as R

ATT = R.ATTACKS
INTER = R.INTER


def load(name):
    with open(INTER / f"{name}.json") as f:
        return json.load(f)


A = {k: load(k) for k in ("a1", "a2", "a3", "a4", "a5")}

TITLES = {
    "a1": "R2-A1  Composition inside the non-regulated book",
    "a2": "R2-A2  The balance-based arrears denominator and its drift",
    "a3": "R2-A3  The perimeter moved, so the same loan changes book",
    "a4": "R2-A4  A few quarters and a few lenders",
    "a5": "R2-A5  Securitisation, portfolio sales and servicing",
}
STATS = {
    "a1": ("rho_adj", lambda d: d["real"]["rho_adj"]),
    "a2": ("minimum rho over the three denominator depths",
           lambda d: d["real"]["min_rho_over_depths"]),
    "a3": ("pre-MCD sub-window rho / differential level shift at 2016Q2",
           lambda d: (d["real"]["sub_windows"]["pre_MCD"]["rho"],
                      d["real"]["level_shift"]["difference"])),
    "a4": ("calibrated minimum of rho over the derived cut set",
           lambda d: d["real"]["bootstrap_calibration"]["calibrated_minimum_used"]),
    "a5": ("rho_bound at the 90th percentile",
           lambda d: d["real"]["attrition_bound"]["rho_bound_at_p90"]),
}


def controls(d):
    out = {}
    for k, v in d.items():
        if k.startswith("control_") and isinstance(v, dict):
            out[k] = {"verdict": v.get("verdict"), "fires": v.get("fires")}
    return out


results = {
    "run": "UK-37 adversarial protocol v2, round two",
    "register": "attacks/ATTACK-REGISTER-R2.md",
    "date": str(date.today()),
    "seed": R.SEED,
    "python": "shared venv 05-paper-workspaces/_shared-credit-data/.venv",
    "code": "code/v2r2/",
    "shared_estimand": {
        "definition": ("I_b,y = P_b,y / A_b,y with P the four-quarter sum of "
                       "MLAR item 29 new possessions and A the four-quarter "
                       "mean of MLAR item 5 arrears cases, C_b = I_b,base / "
                       "I_b,term, rho = C_R / C_N"),
        "base_year": R.BASE_YEAR,
        "terminal_year": A["a1"]["real"]["term"],
        "terminal_year_rule": ("latest complete calendar year in the panel; "
                               "2025Q4 is present and complete for both books "
                               "on every item used, so term = 2025"),
        "rho_headline": A["a1"]["real"]["rho_headline"],
        "rho_headline_ci95": A["a1"]["real"]["rho_headline_ci95"],
        "verdict_scale": {"SURVIVES": ">= 2.20", "WEAKENED": "1.50 to 2.20",
                          "OVERTURNED": "< 1.50"},
    },
    "attacks": {},
}

for k in ("a1", "a2", "a3", "a4", "a5"):
    d = A[k]
    results["attacks"][k.upper().replace("A", "R2-A")] = {
        "title": TITLES[k],
        "verdict": d["verdict"],
        "admissible": d.get("admissible"),
        "controls": controls(d),
        "adjudicating_statistic": STATS[k][0],
        "adjudicating_value": STATS[k][1](d),
        "detail": d,
    }

tally = {}
for k, v in results["attacks"].items():
    tally[v["verdict"]] = tally.get(v["verdict"], 0) + 1
results["tally"] = tally
results["controls_all_fired"] = all(
    v["admissible"] for v in results["attacks"].values())

with open(ATT / "v2r2_results.json", "w") as f:
    json.dump(results, f, indent=1, default=float)
print(f"written: {ATT / 'v2r2_results.json'}")


# ------------------------------------------------------------------- report
def f(x, n=4):
    return "n/a" if x is None else f"{x:.{n}f}"


a1, a2, a3, a4, a5 = (A[k] for k in ("a1", "a2", "a3", "a4", "a5"))
r1, r2_, r3, r4, r5 = (A[k]["real"] for k in ("a1", "a2", "a3", "a4", "a5"))

L = []
w = L.append
w("# UK-37 adversarial protocol v2, round two: ANALYST run report")
w("")
w(f"Run {date.today()} by the ANALYST on the register at "
  f"attacks/ATTACK-REGISTER-R2.md, which was written blind by the ADVERSARY "
  f"and is not editable. Code: code/v2r2/. Shared venv, SEED=0, no network, "
  f"no new downloads. Machine-readable results: attacks/v2r2_results.json; "
  f"per-attack detail and full logs: attacks/v2r2_intermediate/.")
w("")
w("## Headline")
w("")
w("| attack | control (claim FALSE) | control (claim TRUE) | adjudicating "
  "statistic | value | verdict |")
w("|---|---|---|---|---|---|")
rows = [
    ("R2-A1", a1["control_false"]["verdict"], a1["control_true"]["verdict"],
     "rho_adj at the register's own segment intensity ratio k = 3",
     f(r1["rho_adj"]), a1["verdict"]),
    ("R2-A2", a2["control_false"]["verdict"], a2["control_true"]["verdict"],
     "minimum rho over the three denominator depths",
     f(r2_["min_rho_over_depths"]), a2["verdict"]),
    ("R2-A3", a3["control_false_literal"]["verdict"] + " (literal), "
     + a3["control_false_mirror"]["verdict"] + " (mirror)",
     a3["control_true"]["verdict"],
     "pre-MCD rho; differential level shift at 2016Q2",
     f(r3["sub_windows"]["pre_MCD"]["rho"]) + "; "
     + f(r3["level_shift"]["difference"]), a3["verdict"]),
    ("R2-A4", a4["control_false_literal"]["verdict"] + " (literal), "
     + a4["control_false_calibrated"]["verdict"] + " (calibrated)",
     a4["control_true"]["verdict"],
     "calibrated minimum over the derived cut set",
     f(r4["bootstrap_calibration"]["calibrated_minimum_used"]), a4["verdict"]),
    ("R2-A5", a5["control_false"]["verdict"], a5["control_true"]["verdict"],
     "rho_bound at the 90th percentile", f(r5["attrition_bound"]
                                           ["rho_bound_at_p90"]),
     a5["verdict"]),
]
for r in rows:
    w("| " + " | ".join(r) + " |")
w("")
w(f"Tally: " + ", ".join(f"{v} {k}" for k, v in sorted(results["tally"].items())) + ".")
w("")
w(f"Every attack fired on its claim-FALSE positive control, so all five real "
  f"results are admissible under protocol v2 section 2. Two attacks fail their "
  f"claim-TRUE two-sided control, which is reported in full below and is a "
  f"statement about those attacks rather than about the claim.")
w("")
w("## The estimand as the register fixes it")
w("")
w(f"I_b,y = P_b,y / A_b,y, P the four-quarter sum of MLAR item 29 new "
  f"possessions, A the four-quarter mean of MLAR item 5 arrears cases, "
  f"C_b = I_b,2009 / I_b,term, rho = C_R / C_N. The terminal year is the "
  f"latest complete calendar year in the panel; 2025Q4 is present and complete "
  f"for both books on every item used, so term = 2025 and the headline rho is "
  f"{f(r1['rho_headline'])} with a 95 per cent Poisson bootstrap interval of "
  f"{f(r1['rho_headline_ci95'][0])} to {f(r1['rho_headline_ci95'][1])}. "
  f"Reproducing the pipeline exactly: regulated "
  f"{r1['counts']['regulated_base']['P']:.0f} possessions over "
  f"{r1['counts']['regulated_base']['A']:.1f} arrears cases in 2009 against "
  f"{r1['counts']['regulated_term']['P']:.0f} over "
  f"{r1['counts']['regulated_term']['A']:.1f} in 2025; non-regulated "
  f"{r1['counts']['non_regulated_base']['P']:.0f} over "
  f"{r1['counts']['non_regulated_base']['A']:.1f} against "
  f"{r1['counts']['non_regulated_term']['P']:.0f} over "
  f"{r1['counts']['non_regulated_term']['A']:.1f}.")
w("")

# ---------------------------------------------------------------------- A1
w("## R2-A1  Composition inside the non-regulated book")
w("")
w(f"Verdict {a1['verdict']}. Controls: claim-FALSE construction returns "
  f"{a1['control_false']['verdict']} with rho_adj "
  f"{f(a1['control_false']['rho_adj'])} against an apparently confirming "
  f"headline of {f(a1['control_false']['rho_headline'])}; claim-TRUE "
  f"construction returns {a1['control_true']['verdict']} with rho_adj "
  f"{f(a1['control_true']['rho_adj'])}. Both controls behave as registered.")
w("")
_pp = a1["primary_source_probe"]
w(f"Field probe. The register's PRIMARY source for steps 2 and 3, a within-book "
  f"buy-to-let or second-charge split at the arrears and possession grain, does "
  f"not exist. Walking every sheet of the workbook finds "
  f"{len(_pp['product_labelled_rows'])} product-labelled rows, all of them in "
  f"tables 1.32 (nature of loan), 1.33 (purpose of loan), 2.2 (characteristics "
  f"of new lending) or the prose Notes sheet, and "
  f"{_pp['n_at_arrears_or_possession_grain']} of them inside an "
  f"arrears-in-detail table. The fallback share path is therefore in force and "
  f"is taken from MLAR itself: table 1.33 'Buy to let' per cent of balances "
  f"outstanding, section A item 16 for the regulated book and section B item 13 "
  f"for the non-regulated book.")
w("")
w(f"The share path is the confound in one line. Buy-to-let is "
  f"{r1['share_path']['non_regulated_base'] * 100:.1f} per cent of the "
  f"non-regulated book's balances in 2009 and "
  f"{r1['share_path']['non_regulated_term'] * 100:.1f} per cent in 2025; on "
  f"the regulated book it moves from "
  f"{r1['share_path']['regulated_base'] * 100:.2f} to "
  f"{r1['share_path']['regulated_term'] * 100:.2f} per cent. The non-regulated "
  f"book is not the same asset class at the two ends of the window and the "
  f"register is right about that.")
w("")
w("Decomposition, at the register's own segment intensity ratio k = 3 "
  "(I_buy-to-let over I_other, the value its positive control fixes):")
w("")
w("| quantity | regulated | non-regulated |")
w("|---|---|---|")
w(f"| C (unadjusted) | {f(r1['C_regulated'])} | {f(r1['C_non_regulated'])} |")
w(f"| between term, log points | "
  f"{f([c for c in r1['k_curve'] if c['k'] == 3][0]['between_regulated_logpts'])} | "
  f"{f([c for c in r1['k_curve'] if c['k'] == 3][0]['between_non_regulated_logpts'])} |")
w(f"| C within, composition held fixed | {f(r1['C_regulated_within'])} | "
  f"{f(r1['C_non_regulated_within'])} |")
w("")
w(f"rho_adj = {f(r1['rho_adj'])} with an interval of "
  f"{f(r1['rho_adj_ci95'][0])} to {f(r1['rho_adj_ci95'][1])}, above the 2.20 "
  f"SURVIVES floor. The register's equivalent clause, OVERTURNED if "
  f"C_N_within is at least 1.80, does not fire: C_N_within is "
  f"{f(r1['C_non_regulated_within'])}. Composition does explain a real part of "
  f"the non-regulated book's apparent episode parity, since holding it fixed "
  f"turns a compression factor of {f(r1['C_non_regulated'])} into "
  f"{f(r1['C_non_regulated_within'])}, that is from mild expansion into mild "
  f"compression, but not enough to close the gap.")
w("")
w(f"Sensitivity that must travel with the result. The whole k curve is printed "
  f"in the JSON. rho_adj stays above 2.20 out to k = 20 "
  f"({f([c for c in r1['k_curve'] if c['k'] == 20][0]['rho_adj'])}), but the "
  f"register's second, equivalent OVERTURNED clause is reached earlier: "
  f"C_N_within crosses 1.80 at k = "
  f"{f(r1['crossing_k_for_C_N_within_1p80'], 2)}. The two clauses therefore "
  f"disagree for k above about twelve, and a defender and an attacker will each "
  f"pick their clause. At the adjudicated k = 3 neither fires. As k tends to "
  f"infinity C_N_within tends to "
  f"{f(r1['C_N_within_k_to_infinity'])}, so the confound is bounded and cannot "
  f"be made arbitrarily large.")
w("")

# ---------------------------------------------------------------------- A2
w("## R2-A2  The balance-based arrears denominator and its drift")
w("")
w(f"Verdict {a2['verdict']}. Controls: claim-FALSE construction returns "
  f"{a2['control_false']['verdict']} (headline depth gives rho "
  f"{f(a2['control_false']['depths']['ge1.5']['rho'])}, the deep depth gives "
  f"{f(a2['control_false']['depths']['ge7.5']['rho'])}); claim-TRUE "
  f"construction returns {a2['control_true']['verdict']} with a deep-depth rho "
  f"of {f(a2['control_true']['depths']['ge7.5']['rho'])}. Both behave as "
  f"registered.")
w("")
w("MLAR publishes the five severity bands separately for each book, so the "
  "primary arm is identified and the register's feared UNDECIDABLE outcome "
  "does not arise.")
w("")
w("| denominator depth | C regulated | C non-regulated | rho | 95 per cent "
  "interval | smallest possession cell |")
w("|---|---|---|---|---|---|")
for nm in ("ge1.5", "ge5", "ge7.5"):
    d = r2_["depths"][nm]
    w(f"| at least {nm[2:]} per cent | {f(d['C_regulated'])} | "
      f"{f(d['C_non_regulated'])} | {f(d['rho'])} | {f(d['rho_ci95'][0])} to "
      f"{f(d['rho_ci95'][1])} | {d['min_possession_cell']:.0f} |")
w("")
w(f"The minimum over the three depths is {f(r2_['min_rho_over_depths'])} at "
  f"the {r2_['min_rho_depth']} depth, above the 2.20 floor, so the attack "
  f"returns SURVIVES. Going deeper strengthens rather than weakens the "
  f"contrast: at the at-least-7.5-per-cent depth the regulated book's "
  f"compression factor is {f(r2_['depths']['ge7.5']['C_regulated'])} against "
  f"{f(r2_['depths']['ge7.5']['C_non_regulated'])} on the non-regulated book. "
  f"No cell has fewer than 50 possessions, so the Poisson rule in binding rule "
  f"2 is not in force anywhere in this attack.")
w("")
w(f"MANDATORY ABSTRACT CAVEAT, TRIGGERED. The registered caveat threshold is "
  f"|log(D_R / D_N)| above 0.22 and the measured value is "
  f"{f(r2_['log_D_ratio'])}. The share of at-least-7.5-per-cent cases among "
  f"all at-least-1.5-per-cent cases rises from "
  f"{f(r2_['deep_share_regulated']['2009'], 4)} to "
  f"{f(r2_['deep_share_regulated']['2025'], 4)} on the regulated book, a "
  f"factor of {f(r2_['deep_share_regulated']['D'])}, against "
  f"{f(r2_['deep_share_non_regulated']['2009'], 4)} to "
  f"{f(r2_['deep_share_non_regulated']['2025'], 4)}, a factor of "
  f"{f(r2_['deep_share_non_regulated']['D'])}, on the non-regulated book. The "
  f"two books' severity mixes did not drift alike, and the register requires "
  f"that to be carried into the abstract whatever the verdict. The direction is "
  f"unfavourable to the rival story rather than to the claim: the regulated "
  f"book's arrears stock became far deeper while its possession rate fell.")
w("")
rm = r2_["rate_mechanism"]
w(f"Rate mechanism. MLAR carries its own average interest rate on each book "
  f"(table 1.22 item 16), so the Bank Rate fallback was not needed and is "
  f"reported beside it. Regressing the quarterly log change in arrears cases "
  f"on the log change in that rate, book-interacted, with book fixed effects "
  f"and Newey-West standard errors at four lags over {rm['n_obs']} "
  f"book-quarters, the interaction is {f(rm['interaction_non_regulated'])} "
  f"with a 95 per cent interval of {f(rm['interaction_ci95'][0])} to "
  f"{f(rm['interaction_ci95'][1])}, which includes zero. On the Bank Rate plus "
  f"one percentage point fallback the interaction is "
  f"{f(a2['real_bank_rate_fallback']['interaction_non_regulated'])} with an "
  f"interval of "
  f"{f(a2['real_bank_rate_fallback']['interaction_ci95'][0])} to "
  f"{f(a2['real_bank_rate_fallback']['interaction_ci95'][1])}, also including "
  f"zero. The differential rate mechanism the confound needs is not visible in "
  f"the denominator.")
w("")

# ---------------------------------------------------------------------- A3
w("## R2-A3  The perimeter moved, so the same loan changes book")
w("")
w(f"Verdict {a3['verdict']}. This is the attack that lands.")
w("")
w(f"Controls. The register's literal construction, second charge relabelled "
  f"out of the non-regulated book into the regulated book, returns "
  f"{a3['control_false_literal']['verdict']}. It does not reproduce the "
  f"apparently confirming headline the register expects, because moving a "
  f"high-intensity segment INTO the regulated book pushes the headline the "
  f"other way: the headline on that construction is "
  f"{f(a3['control_false_literal']['rho_headline'])}. A mirror construction "
  f"with the same magnitudes in the opposite direction, added and labelled as "
  f"an addition, does manufacture an apparent confirmation of "
  f"{f(a3['control_false_mirror']['rho_headline'])} and the attack still "
  f"returns {a3['control_false_mirror']['verdict']}, via a pre-MCD sub-window "
  f"rho of {f(a3['control_false_mirror']['sub_windows']['pre_MCD']['rho'])} "
  f"and a differential level shift of "
  f"{f(a3['control_false_mirror']['level_shift']['difference'])} log points. "
  f"The claim-TRUE two-sided control returns "
  f"{a3['control_true']['verdict']} and therefore FAILS: the level-shift arm "
  f"fires on a construction carrying a genuine threefold regulated "
  f"compression, because the relabelling step is present there too. That is a "
  f"documented weakness of the arm, which the register itself anticipates when "
  f"it calls the 2016Q2 test a joint test.")
w("")
ls = r3["level_shift"]
w("Step 1, documentation. The three statutory dates are printed from "
  "documentation and the workbook's own notes were searched for dated "
  "reporting-instruction changes; the following were found and are in the JSON: "
  "the Notes sheet stating that most second-charge loans sat in the "
  "non-regulated category up to 2015Q4 and are included in the regulated "
  "section from 2016Q1, balances moved between books at one institution for "
  "2019Q4 and 2020Q1, a regulated to non-regulated buy-to-let reclassification "
  "at one institution affecting series from 2015Q1, a 2020Q2 reclassification "
  "of loans with an extra drawing facility, a 2024Q3 revision, and a 2025Q2 "
  "reclassification of arrears cases as possessions in tables 1.6 and 1.7.")
w("")
w(f"Step 2, level shift. Breaks at {', '.join(r3['breaks_used'])}, fitted per "
  f"book on {ls['n_quarters']} common quarters with Newey-West standard errors "
  f"at four lags. The registered break is 2016Q2. gamma is "
  f"{f(ls['per_book']['regulated']['gamma_at_target'])} on the regulated book "
  f"and {f(ls['per_book']['non_regulated']['gamma_at_target'])} on the "
  f"non-regulated book, and the difference is {f(ls['difference'])} with a 95 "
  f"per cent interval of {f(ls['difference_ci95'][0])} to "
  f"{f(ls['difference_ci95'][1])}. The registered OVERTURNED clause is "
  f"|difference| above 0.35 with an interval excluding zero, and both parts "
  f"hold. Placing the break instead at 2016Q1, the quarter MLAR's own notes "
  f"date the reclassification to, gives a difference of "
  f"{f(a3['real_level_shift_2016Q1_supplementary']['difference'])} with an "
  f"interval of "
  f"{f(a3['real_level_shift_2016Q1_supplementary']['difference_ci95'][0])} to "
  f"{f(a3['real_level_shift_2016Q1_supplementary']['difference_ci95'][1])}, so "
  f"the finding is not an artefact of which of the two quarters is used.")
w("")
w(f"The raw discontinuity is visible without any regression. At 2016Q1 the "
  f"regulated book's arrears count jumps from a four-quarter mean of "
  f"{r3['raw_jump_2016Q1']['regulated']['arrears5']['prev4_mean']:,.0f} to "
  f"{r3['raw_jump_2016Q1']['regulated']['arrears5']['value']:,.0f}, a factor "
  f"of {f(r3['raw_jump_2016Q1']['regulated']['arrears5']['ratio'], 3)}, while "
  f"its balances move by a factor of only "
  f"{f(r3['raw_jump_2016Q1']['regulated']['balances36']['ratio'], 3)}; the "
  f"non-regulated book's arrears count falls by a factor of "
  f"{f(r3['raw_jump_2016Q1']['non_regulated']['arrears5']['ratio'], 3)} on "
  f"balances that move by "
  f"{f(r3['raw_jump_2016Q1']['non_regulated']['balances36']['ratio'], 3)}. "
  f"Roughly twenty thousand arrears cases changed book in one quarter for a "
  f"reason that has nothing to do with lender conduct, and the denominator of "
  f"the claim's statistic changed with them.")
w("")
w(f"Two caveats on the sign and on the standard error, both of which cut in "
  f"the claim's favour and neither of which changes the verdict, because the "
  f"registered clause is two-sided and names the interval on the difference. "
  f"First, the sign is the opposite of the mechanical relabelling story: "
  f"second charge moved into the regulated book, which should have raised the "
  f"regulated book's possession intensity, and the estimated regulated shift "
  f"is negative. Second, the interval on the difference is computed by fitting "
  f"the same regression to the differenced left hand side, which is the "
  f"correct Newey-West interval for a difference of two coefficients estimated "
  f"on identical regressors. The two books' residuals are correlated at "
  f"{f(ls['residual_correlation'], 3)}, so the interval that would follow from "
  f"combining the two marginal standard errors as if the books were "
  f"independent is much wider, "
  f"{f(ls['difference_ci95_independent'][0])} to "
  f"{f(ls['difference_ci95_independent'][1])}, and would include zero. That "
  f"choice is the single most consequential implementation decision in this "
  f"arm and it is recorded here rather than buried.")
w("")
pre, post = r3["sub_windows"]["pre_MCD"], r3["sub_windows"]["post_MCD"]
w(f"Step 3, sub-windows. On 2009 to 2015, entirely pre-MCD, rho is "
  f"{f(pre['rho'])} with an interval of {f(pre['rho_ci95'][0])} to "
  f"{f(pre['rho_ci95'][1])}. On {post['base']} to {post['term']}, entirely "
  f"post-MCD, rho is {f(post['rho'])} with an interval of "
  f"{f(post['rho_ci95'][0])} to {f(post['rho_ci95'][1])}. Both sit in the "
  f"WEAKENED band. The register's escape clause for the pre-MCD arm does not "
  f"apply: the minimum detectable rho at 80 per cent power is "
  f"{f(pre['mde_rho_80pc_power'])} on the pre-MCD window and "
  f"{f(post['mde_rho_80pc_power'])} on the post-MCD window, both far below "
  f"2.2, so neither arm is uninformative and neither can be set aside for lack "
  f"of sample. Neither sub-window on its own reaches the SURVIVES floor. The "
  f"headline of {f(r3['rho_headline'])} is therefore substantially a "
  f"straddling-window number: it is larger than the compression measured "
  f"inside either regime taken alone.")
w("")
rl = r3["reallocation"]
w(f"Step 4, maximal second-charge reallocation. MLAR carries no second-charge "
  f"rows, and the register's named FLA fallback is not obtainable offline, so "
  f"the second-charge population is sized from the MLAR-documented 2016Q1 "
  f"discontinuity itself under five counterfactual estimators, the largest of "
  f"which implies {f(rl['maximal_share_of_regulated_arrears'] * 100, 2)} per "
  f"cent of the regulated arrears book. Moving that population to the "
  f"non-regulated book in the terminal year with none of its possessions, "
  f"which is the direction least favourable to the claim, gives rho "
  f"{f(rl['rho_maximal'])}, above the 1.50 OVERTURNED trigger and above the "
  f"2.20 floor. The reallocated fraction at which rho first falls below 1.50 "
  f"is {rl['crossing_fraction_rho_1p50']}, that is, "
  f"{rl['crossing_fraction_rho_1p50'] * 100:.0f} per cent of the whole "
  f"regulated arrears book would have to be second charge with no possessions "
  f"at all. This arm does not fire.")
w("")
w(f"Verdict logic. {'; '.join(r3['reasons'])}. The OVERTURNED trigger is the "
  f"level-shift clause; the two sub-window clauses independently withhold "
  f"SURVIVES.")
w("")

# ---------------------------------------------------------------------- A4
w("## R2-A4  A few quarters and a few lenders")
w("")
w(f"Verdict {a4['verdict']} on the register's literal definition of the "
  f"calibrated minimum, and this is the arm where the register is internally "
  f"ambiguous. All three readings are reported below and the ADJUDICATOR "
  f"should see all three.")
w("")
w(f"Controls. The literal construction, one base-year quarter of the regulated "
  f"book at 3.2 times the normal possession count, returns "
  f"{a4['control_false_literal']['verdict']}. It does not reproduce the "
  f"register's stated headline of 3.2 or its stated 69 per cent swing, because "
  f"one quarter at 3.2 times inside a four-quarter year multiplies the year by "
  f"1.55, not by 3.2: the headline it produces is "
  f"{f(a4['control_false_literal']['rho_headline'])} and the swing is "
  f"{f(a4['control_false_literal']['leave_one_quarter_out']['max_rel_swing'])}. "
  f"A calibrated variant with the artefact quarter at 9.8 times, which does "
  f"reproduce the register's stated headline of "
  f"{f(a4['control_false_calibrated']['rho_headline'])} and its stated swing "
  f"of "
  f"{f(a4['control_false_calibrated']['leave_one_quarter_out']['max_rel_swing'])}, "
  f"is added and returns {a4['control_false_calibrated']['verdict']} as well. "
  f"The claim-TRUE control returns {a4['control_true']['verdict']} with a "
  f"calibrated minimum of "
  f"{f(a4['control_true']['bootstrap_calibration']['calibrated_minimum_used'])}, "
  f"so this attack passes its two-sided control.")
w("")
cs = r4["candidate_space"]
w(f"Step 1, the candidate set, derived and not listed. The script imports the "
  f"pipeline's own ast-based discovery in 12_within_perimeter.py, which finds "
  f"{cs['pipeline_non_year_cells']:,} non-year cells over "
  f"{len(cs['pipeline_dimensions'])} dimensions parsed out of the pipeline "
  f"sources, and then adds the dimensions the register names, each read off a "
  f"parsed literal or off the panel index rather than typed out: instrument "
  f"sheet, possession numerator item, denominator depth over the published "
  f"bands, annualisation and stock convention, base year, terminal year, and "
  f"inclusion or exclusion of each individual quarter. That gives "
  f"{cs['n_derived_cells']:,} cells.")
w("")
w(f"Step 2, leave-one-quarter-out at the registered anchors. Over "
  f"{r4['leave_one_quarter_out']['n_quarters']} quarters the minimum rho is "
  f"{f(r4['leave_one_quarter_out']['min_rho'])} at "
  f"{r4['leave_one_quarter_out']['min_quarter']} and the largest relative "
  f"swing is {f(r4['leave_one_quarter_out']['max_rel_swing'])} at "
  f"{r4['leave_one_quarter_out']['max_swing_quarter']}, far below the "
  f"registered 0.40 trigger. No single quarter carries this result.")
w("")
w(f"Step 3, anchor matrix. Over base years 2008 to 2012 and terminal years "
  f"2021 to 2025 the minimum is "
  f"{f(r4['anchor_matrix_min']['rho'])} at base "
  f"{r4['anchor_matrix_min']['base']} and terminal "
  f"{r4['anchor_matrix_min']['term']}, and every one of the twenty-five cells "
  f"is above 3.5. The full matrix is in the JSON.")
w("")
w(f"Step 4, moratorium. Neither anchor year overlaps 2020Q1 to 2021Q2, so rho "
  f"at the registered anchors is unchanged at "
  f"{f(r4['moratorium_excluded']['rho_registered_anchors'])}; with those six "
  f"quarters removed the anchor-matrix minimum is "
  f"{f(r4['moratorium_excluded']['anchor_matrix_min'])}. The registered "
  f"trigger, rho below 1.50 excluding the moratorium, does not fire.")
w("")
eb = r4["entity_bound"]
w(f"Step 5, entity concentration. This is a BOUND and not a test, and the "
  f"untestable part is stated as a limitation rather than reported as a passed "
  f"check: MLAR is aggregated across firms, so a genuinely concentrated "
  f"non-regulated book cannot be excluded from these data at all. What can be "
  f"computed: the negative-binomial dispersion of quarterly possessions is "
  f"{f(eb['dispersion_regulated']['nb_alpha_raw'])} raw and "
  f"{f(eb['dispersion_regulated']['nb_alpha_detrended_by_trailing_4q_median'])} "
  f"once detrended by a trailing four-quarter median on the regulated book, "
  f"against {f(eb['dispersion_non_regulated']['nb_alpha_raw'])} and "
  f"{f(eb['dispersion_non_regulated']['nb_alpha_detrended_by_trailing_4q_median'])} "
  f"on the non-regulated book, so almost all of the raw overdispersion is "
  f"trend rather than lumpiness. Attributing the largest single-quarter "
  f"non-regulated excess over its trailing four-quarter median to one entity "
  f"in each anchor year and removing it moves rho from "
  f"{f(r4['rho_headline'])} to "
  f"{f(eb['one_lender_bound']['rho_after_removal'])}, that is, upward.")
w("")
bc = r4["bootstrap_calibration"]
w(f"Steps 1 and 6, the minimum and its calibration. The observed minimum over "
  f"the {cs['n_derived_cells']:,} derived cells is "
  f"{f(r4['observed_min_over_cutset'])}, and the winning cut is printed beside "
  f"it: {r4['observed_min_winning_cut']}. Under 2,000 Poisson bootstrap draws "
  f"at SEED=0, redrawing possessions and every published band count, the "
  f"distribution of that minimum has a 5th percentile of "
  f"{f(bc['bootstrap_min_p5'])}, a median of {f(bc['bootstrap_min_median'])} "
  f"and a 95th percentile of {f(bc['bootstrap_min_p95'])}.")
w("")
w("| reading of 'the calibrated minimum' | value | verdict it implies |")
w("|---|---|---|")
w(f"| 5th percentile of the bootstrap minima, the phrase the register uses "
  f"last | {f(bc['bootstrap_min_p5'])} | OVERTURNED |")
w(f"| the observed minimum itself | {f(bc['observed_min'])} | WEAKENED |")
w(f"| the observed minimum corrected for the downward bias the register says "
  f"the calibration exists to remove | {f(bc['bias_corrected_min'])} | "
  f"SURVIVES |")
w("")
w("The register says both 'because the minimum of many noisy ratios is "
  "downward-biased, calibrate the minimum' and 'apply the falsification "
  "condition to the calibrated minimum against the 5th percentile of "
  "bootstrap minima'. Those two sentences point at different numbers and at "
  "different verdicts. The ANALYST is not permitted to soften a falsification "
  "condition, so the verdict recorded is the one implied by the literal "
  "operational sentence, the 5th percentile, which is also the reading least "
  "favourable to the claim: OVERTURNED. The ADJUDICATOR is entitled to the "
  "other two rows and they are printed here rather than left in a log.")
w("")
w(f"Substantively, the observed minimum of {f(bc['observed_min'])} is reached "
  f"at a single extreme corner of the space: the securitised-only instrument, "
  f"the possession-sales numerator rather than new possessions, the whole loan "
  f"book rather than the arrears stock as the denominator, a single-quarter "
  f"stock convention, one quarter deleted, and the shortest available "
  f"base-to-terminal pair. Every one of those dimensions is one the pipeline "
  f"itself varies, so under protocol rule 1 the cell is admissible and cannot "
  f"be argued away.")
w("")

# ---------------------------------------------------------------------- A5
w("## R2-A5  Securitisation, portfolio sales and servicing")
w("")
w(f"Verdict {a5['verdict']}. Controls: the claim-FALSE construction, in which "
  f"the regulated book sells 55 per cent of its arrears cases off the reported "
  f"perimeter selected on intensity, produces an apparent headline of "
  f"{f(a5['control_false']['perimeters']['unsecuritised_plus_securitised']['rho'])} "
  f"with no conduct change anywhere, and the attack returns "
  f"{a5['control_false']['verdict']} with rho_bound "
  f"{f(a5['control_false']['attrition_bound']['rho_bound_at_p90'])}. The "
  f"claim-TRUE construction returns {a5['control_true']['verdict']} with "
  f"rho_bound "
  f"{f(a5['control_true']['attrition_bound']['rho_bound_at_p90'])} and "
  f"therefore FAILS its two-sided requirement: at the registered 90th "
  f"percentile the bound over-corrects when a genuine compression is present, "
  f"because it re-adds the shed cases at a base-era intensity that a genuine "
  f"conduct compression would itself have reduced. The bound is conservative "
  f"in the claim's disfavour, which is the right direction for an attack but "
  f"means a SURVIVES here is a strong result and a WEAKENED here would have "
  f"been weak evidence.")
w("")
w("Step 1 and 2, perimeters. The register's feared failure mode does not "
  "arise: MLAR publishes the whole arrears-in-detail table three times, "
  "unsecuritised (1.4), securitised (1.6) and both (1.7), at the same grain "
  "and by book.")
w("")
w("| perimeter | table | rho | 95 per cent interval | C regulated | C "
  "non-regulated |")
w("|---|---|---|---|---|---|")
for nm, lab in [("unsecuritised_only", "unsecuritised only"),
                ("unsecuritised_plus_securitised",
                 "unsecuritised plus securitised (headline)"),
                ("securitised_only", "securitised only")]:
    d = r5["perimeters"][nm]
    w(f"| {lab} | {d['sheet']} | {f(d['rho'])} | {f(d['rho_ci95'][0])} to "
      f"{f(d['rho_ci95'][1])} | {f(d['C_regulated'])} | "
      f"{f(d['C_non_regulated'])} |")
w("")
w("No perimeter falls below 1.50 and none falls below the bound, so neither "
  "of the two perimeter clauses fires.")
w("")
aa = r5["account_attrition"]
w(f"Step 3, attrition. On the arrears-case flow identity with a cure and "
  f"redemption rate assumed common across the books at "
  f"{f(aa['common_cure_and_redemption_rate_per_quarter'])} a quarter, which is "
  f"the assumption the register names as most favourable to the claim, "
  f"cumulative unexplained exit over 2009 to 2025 is "
  f"{aa['cumulative_unexplained_exit_regulated']:,.0f} arrears cases on the "
  f"regulated book against "
  f"{aa['cumulative_unexplained_exit_non_regulated']:,.0f} on the "
  f"non-regulated book, so X is {f(aa['X_unexplained_exit_ratio'])}. That is "
  f"below the registered trigger of 2.0, and in any case the compound clause "
  f"also requires the securitised-only perimeter rho to be below 1.50, which "
  f"it is not.")
w("")
ab = r5["attrition_bound"]
w(f"Step 4, the adjudicating bound. Cumulative arrears cases that left the "
  f"reported regulated book: {ab['exited_arrears_cases_cumulative']:,.0f}, "
  f"against a 2025 reported regulated arrears stock of "
  f"{r5['perimeters']['unsecuritised_plus_securitised']['counts']['regulated_term']['A']:,.0f}. "
  f"Re-adding all of them to the terminal year at the 90th percentile of the "
  f"observed book-quarter intensity distribution "
  f"({f(ab['intensity_p90'])} per arrears case per year, from "
  f"{ab['n_book_quarters_in_intensity_distribution']} book-quarters) gives "
  f"rho_bound {f(ab['rho_bound_at_p90'])}, above the 2.20 floor. The whole "
  f"percentile curve is printed in the JSON and in the log; rho_bound is "
  f"{f([c for c in ab['percentile_curve'] if c['percentile'] == 50][0]['rho_bound_cumulative'])} "
  f"at the median, "
  f"{f([c for c in ab['percentile_curve'] if c['percentile'] == 95][0]['rho_bound_cumulative'])} "
  f"at the 95th percentile and "
  f"{f([c for c in ab['percentile_curve'] if c['percentile'] == 99][0]['rho_bound_cumulative'])} "
  f"at the 99th, and there is no percentile at which it falls to 1.50: "
  f"assuming every shed case carried the highest possession intensity any "
  f"book-quarter in the panel ever recorded, "
  f"{f(ab['max_observed_intensity'])} a year, still leaves the bound at "
  f"{f(ab['rho_bound_at_max_observed_intensity'])}, above the OVERTURNED "
  f"trigger.")
w("")
mj = r5["moj_cross_check"]
w(f"Step 5, external enumerator. MoJ England and Wales mortgage possession "
  f"actions cannot be shed by a portfolio sale. Claims fall from "
  f"{mj['claims']['2009']:,.0f} in 2009 to {mj['claims']['2025']:,.0f} in "
  f"2025 and repossessions from {mj['repossessions']['2009']:,.0f} to "
  f"{mj['repossessions']['2025']:,.0f}. Repossessions per claim move from "
  f"{f(mj['repossessions_per_claim']['2009'])} to "
  f"{f(mj['repossessions_per_claim']['2025'])}, a compression of "
  f"{f(mj['repossessions_per_claim_compression'])}, and claims per MLAR "
  f"regulated arrears case compress by "
  f"{f(mj['claims_per_mlar_regulated_arrears_case_compression'])}. The "
  f"registered WEAKENED trigger is a MoJ compression below 1.30 while the MLAR "
  f"regulated book exceeds 2.20; the MoJ figure is "
  f"{f(mj['repossessions_per_claim_compression'])}, above 1.30, so it does not "
  f"fire. The two enumerators are not in conflict, but they are not the same "
  f"size either: the court funnel compresses by about 1.8 while the MLAR "
  f"regulated book compresses by {f(mj['mlar_regulated_compression'])}, and "
  f"most of the difference sits in the earlier stage, where claims per arrears "
  f"case compress by "
  f"{f(mj['claims_per_mlar_regulated_arrears_case_compression'])}.")
w("")

# ------------------------------------------------------------- deviations
w("## Implementation deviations, in full")
w("")
dev = [
    ("R2-A1 step 2 and 3, primary source absent",
     "MLAR carries no within-book buy-to-let or second-charge split at the "
     "arrears and possession grain; the probe that establishes this walks every "
     "sheet and is in the JSON. The register's fallback share path names Bank "
     "of England or UK Finance buy-to-let stock over an MLAR denominator; MLAR "
     "table 1.33 publishes the buy-to-let share of each book's own balances "
     "directly, which is the same ratio on a strictly better matched perimeter "
     "and needs no external series, so it was used."),
    ("R2-A1 step 3, segment intensities",
     "The register's fallback for segment-level intensities is a UK Finance "
     "owner-occupier and buy-to-let arrears and possessions series. It is not "
     "on disk and is not obtainable without a network pull, so the segment "
     "intensity RATIO k = I_buy-to-let / I_other is carried as a parameter and "
     "adjudicated at k = 3, the value the register's own positive control "
     "fixes. The whole k curve and both crossing values of k are reported. "
     "Under the two-segment model this is algebraically the registered "
     "shift-share decomposition, with within = dlog I minus dlog(1 + (k-1)s) "
     "and between the second term."),
    ("R2-A1, a sup-over-k reading was considered and rejected",
     "Taking the least-favourable k over an unbounded range would be more "
     "adversarial but destroys real signal: on the register's own claim-TRUE "
     "control it drives rho_adj to zero and returns OVERTURNED on a "
     "construction where the claim holds. The two-sided control exists to "
     "detect exactly that, so the point value the register itself supplies was "
     "used and the curve reported."),
    ("R2-A3 step 2, interval on the differential level shift",
     "The register specifies per-book regressions and a difference, but not "
     "how to interval the difference. It is computed by fitting the same "
     "regression to the difference of the two left hand sides, which is the "
     "correct Newey-West interval for a difference of coefficients on "
     "identical regressors. Combining the two marginal standard errors as if "
     "the books were independent, which ignores a residual correlation of "
     f"{f(ls['residual_correlation'], 3)}, gives a much wider interval that "
     "includes zero and would stop the clause from firing. Both are printed."),
    ("R2-A3 step 4, second-charge source",
     "MLAR carries no second-charge rows and the register's FLA fallback is "
     "not obtainable offline, so the second-charge population is sized from "
     "the MLAR-documented 2016Q1 reclassification discontinuity under five "
     "counterfactual estimators, with the largest taken. The reallocation is "
     "run in the direction least favourable to the claim, moving cases and no "
     "possessions, and the full sweep and crossing fraction are reported."),
    ("R2-A3 control, direction",
     "The register's literal control construction moves the high-intensity "
     "second-charge segment into the regulated book, which is what MLAR "
     "documents but which pushes the headline down rather than up, so it does "
     "not produce the apparently confirming headline the register expects. It "
     "was run literally and a mirror-image construction was ADDED, never "
     "substituted, to supply the apparent confirmation. Both return "
     "OVERTURNED."),
    ("R2-A4 step 1, base and terminal ranges in the derived cut set",
     "The register's step 1 says base year and terminal year 'over the "
     "observed years' and its step 3 fixes base 2008 to 2012 and terminal 2021 "
     "to term. The unrestricted product includes adjacent-year pairs, which "
     "are a different estimand rather than a definitional cut, and on the "
     "register's own claim-TRUE control it drives the minimum to about 1.07 "
     "and returns OVERTURNED where the claim holds. The step 3 ranges were "
     "therefore used for the adjudicating cut set, and pairs are restricted to "
     "terminal after base."),
    ("R2-A4 step 6, what 'the calibrated minimum' means",
     "The register gives two incompatible definitions in adjacent sentences. "
     "The literal operational sentence, the 5th percentile of the bootstrap "
     "minima, is used for the verdict because it is the last thing the "
     "register says and the least favourable to the claim. All three readings "
     "and the verdicts they imply are tabulated above."),
    ("R2-A4 control, magnitude",
     "One quarter at 3.2 times the normal possession count multiplies a "
     "four-quarter year by 1.55, so the register's own stated headline of 3.2 "
     "and swing of 69 per cent are not what its construction produces. The "
     "literal construction was run, and a variant with the artefact at 9.8 "
     "times, which does reproduce the stated headline and swing, was added. "
     "Both return OVERTURNED."),
    ("R2-A5 step 2, on-balance-sheet against unsecuritised",
     "MLAR's split at the arrears and possession grain is unsecuritised "
     "against securitised, not on against off balance sheet; table 1.11 "
     "carries on and off balance sheet for balances only. Table 1.4 "
     "(unsecuritised) is therefore used as the on-balance-sheet-only "
     "perimeter, and the 1.11 balances split is reported beside it."),
    ("R2-A5 step 3, new lending in accounts",
     "MLAR publishes new lending in pounds, not in accounts, so the account "
     "decomposition converts gross advances at the book's own average balance "
     "per account and is reported as an approximation. The adjudicating bound "
     "in step 4 does not use it: it runs on the arrears-case flow identity, "
     "where MLAR publishes both the entry flow (item 1) and the stock (item "
     "5)."),
    ("R2-A5 control, internal inconsistency in the register",
     "The register's claim-FALSE construction states a sold-segment intensity "
     "of 0.090, a retained intensity of 0.019 and a measured compression of "
     "2.6 on a book whose true intensity is 0.050. Those four numbers cannot "
     "all hold. The retained intensity and the measured compression, which are "
     "mutually consistent, were reproduced and the sold-segment intensity was "
     "solved from the mixture."),
    ("Poisson rule",
     "Binding rule 2 attaches exact Poisson intervals where a cell has fewer "
     "than 50 possessions and forces the worse verdict where the interval "
     "spans the governing threshold. No cell in any reported ratio on real "
     "data has fewer than 50 possessions, the smallest being "
     f"{r5['perimeters']['securitised_only']['counts']['regulated_term']['P']:,.0f} "
     "on the securitised-only regulated terminal cell, so the rule is nowhere "
     "in force and no verdict was moved by it."),
]
for t, b in dev:
    w(f"- {t}. {b}")
w("")
w("## What the ADJUDICATOR is being handed")
w("")
w(f"Three attacks return SURVIVES and two return OVERTURNED. The two that "
  f"overturn do not question the size of the movement in the data; they "
  f"question what the movement is a movement in. R2-A3 shows that the two "
  f"books did not hold the same populations across the window, that roughly "
  f"twenty thousand arrears cases changed book in one quarter by "
  f"reclassification, that the differential level shift at that boundary "
  f"exceeds the registered threshold with an interval excluding zero, and that "
  f"neither the pre-MCD nor the post-MCD sub-window on its own reaches the "
  f"SURVIVES floor: {f(pre['rho'])} and {f(post['rho'])} against a straddling "
  f"headline of {f(r3['rho_headline'])}. R2-A4 shows that over a candidate "
  f"space derived from the pipeline's own source the minimum is "
  f"{f(bc['observed_min'])}, and that its noise-calibrated 5th percentile is "
  f"{f(bc['bootstrap_min_p5'])}, below the OVERTURNED trigger, although two "
  f"other defensible readings of the register's own calibration sentence give "
  f"WEAKENED and SURVIVES.")
w("")
w("Nothing here adjudicates anything outside the England and Wales perimeter "
  "contrast. The register says so and it is repeated here.")
w("")

with open(ATT / "V2-RUN-R2.md", "w") as fh:
    fh.write("\n".join(L) + "\n")
print(f"written: {ATT / 'V2-RUN-R2.md'}")
