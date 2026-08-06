# UK-8 v2 run log (ANALYST)

Role: ANALYST under `00-strategy/ADVERSARIAL-PROTOCOL-V2.md`. Run 2026-08-06 against
`attacks/ATTACK-REGISTER-V2.md` (append-only, unamended). No falsification condition was
altered. Verdicts are mechanical: a computed number against a registered threshold.

Scripts: `code/v2/v2_common.py`, `v2_chart_classes.py`, `v2_attacks.py`, `run_v2.py`,
`run_v2_supplement.py`, `finalise_v2.py`. Results: `results/v2_results.json`.

**Reproduction.** Every script was re-run from a cold cache. `run_v2.py` ran on the shared
venv (`_shared-credit-data/.venv`, numpy 2.4.6, pandas 3.0.3, scipy 1.18.0) and reproduces
the earlier workspace-venv run (numpy 2.5.1) to the last floating-point digit on every
adjudicated statistic. `v2_chart_classes.py` re-recovered the chart partition from pixels
and returned the identical dividers and identical partition. SEED = 0. Grid intermediates
(0.55 MB and 0.19 MB gzipped) are written to the scratch directory, not to `results/`.

---

## 0. A defect in the results object itself, found on re-run

**The file at `results/v2_results.json` was not this paper's results object.** Before this
run it carried `"paper": "UK-7 renewables-spv-credit"` and its seven attack blocks were
UK-7's, byte-identical to `UK07-renewables-spv-credit/results/v2_results.json` (CfD
allocation rounds, GWh, strike prices). A UK-7 process had written to UK-8's path.

Consequences, stated plainly. The machine-readable object an ADJUDICATOR would have read
for UK-8 was another paper's file, so no UK-8 verdict could have been adjudicated from it.
The narrative log was not wrong: every number the previous log reported reproduces exactly
under this run, so the loss was the results object, not the result. This run rewrites the
file with UK-8 content and it now verifies as such. The programme should treat
cross-workspace writes as a live failure mode and check the `paper` field of every v2
results object in batch B before adjudicating.

---

## 1. What this paper inherits, re-established

The register's TASK TWO finding was verified again here without its bounded restriction: a
full grep of every import and every `sys.path` line across `code/*.py` and `code/v2/*.py`
returns stdlib plus `requests`, `numpy`, `pandas`, `pypdfium2`, `scipy`, `statsmodels`,
`matplotlib`, and one `sys.path.insert` that points at `code/v2` itself. No reference to
`_shared-credit-data`, `_shared-infrastructure` or `_shared-tools` anywhere. The batch A
section 3 failure mode has no analogue: there is no shared analysis code to be defective.
The only inherited object is a reading of a document, and section 3 below is about that.

---

## 2. Positive controls, run before any attack touched real data

| Attack | claim FALSE control | claim TRUE control | Admissible |
|---|---|---|---|
| A2 | OVERTURNED (pooled -0.500, union +1.000, block p 1.000) | SURVIVES (pooled -1.000, union -1.000, block p 0.042) | YES |
| A1 | OVERTURNED in 2,000 of 2,000 draws | SURVIVES in 2,000 of 2,000 draws | YES |
| A4 | OVERTURNED (median rho -1.000) | SURVIVES (median rho -0.054) | YES |
| A5 | OVERTURNED (all four ratios 0.899) | **fails, see below** | **NO** |
| A3 | OVERTURNED (count 1) | SURVIVES (count 0) | YES |
| A7 | OVERTURNED (median rho -0.388) | SURVIVES (median rho -0.041) | YES |
| A6 | OVERTURNED (max delta 0.750) | SURVIVES (delta 0.000) | YES |

**A5 is INADMISSIBLE and its claim is UNTESTED, which is not the same as true.** The
registered claim-TRUE control is "counts in which the gap is exactly zero in the
pre-support sub-window". A zero gap is a ratio of proportional rises of exactly 1.000. The
registered verdict map sends ratio <= 1.000 to OVERTURNED or WEAKENED and requires ratio
> 1.000 strictly for SURVIVES, so the registered construction lands on the boundary. Run
at its exact value it returns **WEAKENED**, not the SURVIVES admissibility requires. The
code prints SURVIVES only because the reconstruction lands at 1.0000000000000002, one unit
in the last place above the boundary. A control whose verdict is decided by rounding rather
than by its construction is not a demonstration that the attack can fail. Per protocol
section 2 the control was **not** adjusted. Both values are recorded in
`results/v2_results.json` under `controls.A5.registered_construction_exact`, and every
control and attack block now carries `analyst_admissible` beside the mechanical flag. The
ADJUDICATOR may rule the literal ">" either way; the ANALYST determination is INADMISSIBLE.
A5's real-data numbers are computed and recorded below but carry no verdict.

---

## 3. Attacks, registered order A2, A1, A4, A5, A3, A7, A6

The register asks the ANALYST to stop and report if A2 or A1 fires. Both fired. On the
launching agent's instruction all seven were run, which is strictly more information; the
stop rule is noted, not silently overridden.

**Derived candidate space.** Built by iterating the pipeline's own parameter objects, not
by hand: 36 mappings x 2 count definitions x 4 margins x 9 windows x 7 baselines x 2
denominators x 3 arms x 2 weightings = 217,728 nominal cells, of which **74,520 are
defined** and 143,208 structurally undefined (margin variants exist only under the official
definition; the rates denominator exists only for the flat-2019 rate and only while the ONS
active-company series runs, to 2024). Undefined cells are recorded, not dropped.

### A2 risk-channel block pooling. **OVERTURNED** (both conditions fired)

Class partition recovered from the embedded raster (712 x 567, page 43) before any
statistic: seven bar groups at column centres 94, 182, 269, 356.5, 444, 531.5, 619 and two
dashed rules at columns 225.5 and 400, giving {coke and petroleum, utilities}, {extraction
and mining, other manufacturing}, {food manufacturing, crop, forestry}.

- Headline pooled rho -0.3214. Within-class rho: all three classes **+1.000**.
- Transition-exposed union (n = 4) rho **+0.800** at the headline specification. Condition
  1 (>= +0.500) fires.
- Block-stratified exact permutation, labels permuted only within printed classes, 24
  permutations: **p = 1.000**, with both the transition union and the physical class
  strictly positive. Condition 2 (p > 0.500) fires. The observed configuration is the one
  that maximises pooled rho over every within-class relabelling, which is what p = 1.000
  records.
- Over the whole derived grid, Late Action arm: transition union positive in **74.3 per
  cent** of cells (median +0.500), physical class positive in **68.3 per cent** (median
  +0.500), pooled median -0.1495. Identical on Early Action; on No Additional Action the
  transition union is positive in 80.4 per cent.

The pooled negative sign is entirely between-class. The two mixed unions are the only
negative ones: physical plus transition-vulnerable -0.500, physical plus transition-and-
physical -0.100.

### A1 scenario-arm calendar misassignment. **OVERTURNED**

| Arm | headline rho | exact two-sided p | median rho over 24,840 defined cells | share > 0 |
|---|---|---|---|---|
| Early Action | -0.3214 | 0.4976 | -0.1495 | 0.387 |
| Late Action | -0.3214 | 0.4976 | -0.1495 | 0.387 |
| **No Additional Action** | **+0.2143** | 0.6615 | **+0.2078** | **0.750** |

Both registered clauses hold on the calendar-matched arm: headline rho > 0 and median > 0.

Documentary record, extracted from the PDF text layer this run rather than asserted. p. 22:
"In the Late Action scenario, carbon prices remain at US$30 until 2030, and then rise
steeply to over US$1,000 in 2050." p. 21: implementation "assumed to be delayed by a
decade". p. 39: "around 40% is realised during the first five years of transition". p. 42:
losses "significantly more concentrated in time in the late action scenario". The tested
window 2021Q3 to 2024Q4 lies wholly inside the delay decade. The document carries no year
axis on any of its 78 pages.

### A4 pre-shock placebo window. **OVERTURNED**

Six placebo cells derived by iterating the panel's quarter index (baseline year b, start Q1
of b+1, end at or before 2019Q4, length at least four quarters), two count definitions,
twelve Late Action values.

- Median placebo rho **-0.3676** (official definition only, -0.4107). Registered threshold
  is at or below -0.321, that is at least as negative as the crisis-window headline.
- Cell range -0.5357 to +0.2594. The three cells with baseline year 2016 give -0.343 to
  -0.464; the 2018 baseline gives -0.536 official.

The negative correlation is present, and on this measure slightly stronger, in windows
containing no energy shock. Robust to the reading of "median across defined cells": both
the all-values and the official-only medians clear the threshold.

### A5 the abstract's causal "because". INADMISSIBLE, claim UNTESTED

Recorded for completeness, not adjudicated. Sub-windows derived by intersecting the policy
dates with the quarter index, reproducing the register's stated quarter lists exactly:
pre-support 2021Q3 to 2022Q3, EBRS 2022Q4 to 2023Q1, EBDS 2023Q2 to 2024Q1, post-support
2024Q2 to 2024Q4. Flagged-versus-rest ratio of proportional rises: **0.9002**, 0.8951,
0.8724, 0.9301. The flagged group already ran about 10 per cent below the rest of the
economy across the five quarters before any support scheme existed, and the ratio falls by
0.028 from pre-support to EBDS, below the registered 0.050. Poisson DiD with division
clusters: pre-support -0.104 (p = 0.211), EBRS -0.107 (p = 0.198), EBDS -0.137 (p = 0.041),
post-support -0.068 (p = 0.244). Had the control been admissible the registered map would
have returned OVERTURNED; on the ANALYST determination it was not, so it does not.

### A3 unscoped universal in the abstract. **OVERTURNED**

Twelve output files scanned (`rank_correlations.csv` plus eleven `redteam_*.csv`). **Eight
strictly positive Spearman rho values, maximum +0.357**: +0.214, +0.179, +0.036 and +0.357
in `rank_correlations.csv`, +0.143 twice in `redteam_baseline_family_rho.csv`, +0.036 twice
in `redteam_mapping_grid.csv`. Registered threshold is one.

### A7 pre-shock placebo on the intensity gradient. **SURVIVES**

Same six derived cells, 18 SIC sections, ONS 2019 intensity.

- Median placebo rho **+0.1311** (official only +0.1517), against a SURVIVES threshold of
  greater than -0.100. Cell range -0.3395 to +0.4791.
- Nothing resembling the crisis-window -0.189 appears before the shock. The gradient is not
  a standing feature of the sectoral insolvency distribution.

This is the paper's one clean survival and it is worth the paper saying so: the claim in
sections 6.5 and 6.8 that the gradient is the more robust of the two findings is the claim
that survived the harder test.

### A6 gross versus net of counterfactual. **SURVIVES**

- Late Action minus No Additional Action: increment vector (16.97, 11.40, 25.89, 18.84,
  1.78, 0.77, 0.08), rank ordering identical to the gross arm. Headline rho -0.3214,
  **delta 0.0000**. Extended as registered to every defined cell: **12,420 outcome cells,
  49,680 predictor comparisons, maximum absolute delta 0.0000, zero cells exceeding the
  0.200 threshold.** A real robustness rather than an assertion.
- Late Action minus Early Action, the register's second required predictor: increment
  vector (-0.93, -1.94, 6.04, 0.23, 0.23, 1.86, 0.62). Headline rho **+0.7143** (exact
  two-sided p 0.0881), delta +1.0357; over the grid median absolute delta 0.600, maximum
  1.800, 20,958 cells past 0.200. This is the largest-magnitude and lowest-p rank statistic
  anywhere in the paper and it points the opposite way. It carries no verdict, because the
  registered condition names the other predictor, but it is on the record.

The documentary correction stands regardless of the verdict. Section 3.1 says the bars are
"relative to a counterfactual with no additional climate-related headwinds"; the Chart 4.4
footnote, re-extracted this run, says the bars are the "Cumulative thirty year impairment
rate ... minus year 0 impairment rate" and that "Impairments include both those that might
have been expected in a hypothetical counterfactual scenario in which climate risks did not
worsen further, and those related to climate risks materialising in the CBES scenario."

---

## 4. Claim accuracy against the results object

Checked first per the batch A finding that the abstract is where things go wrong.

**The arithmetic layer is sound.** Every number in the abstract recomputes from
`data/processed/`: headline rho -0.3214; exact one-sided P(rho <= -0.321) = 0.2488, quoted
as 0.249; the pre-trend reversal +0.1429, quoted as +0.14; rates per active company
+0.0357, quoted as +0.04; aggregate 19,694 excess on 58,894.5 expected, +33.44 per cent,
quoted as +33.4; intensity gradient -0.1889 and -0.2219, quoted as -0.19 and -0.222. Unlike
UK-16 this paper's headline range is not wrong on its face. The defects are in what is
being correlated and in how the claim is scoped, not in the arithmetic.

**Register Part 0 items 0.1 to 0.4 all stand,** and the p. 42 sentences were re-extracted
this run: "The sectors most affected by transition risks account for around a third of
banks' total provisions", separate from "Around a quarter of provisions in the NAA scenario
are accounted for by the sectors which are most exposed to physical risks".

**Repository-wide sweep, 50 files.** All four Part 0 sentences appear verbatim in **both**
`manuscript/MANUSCRIPT.md` and the journal-formatted `manuscript/UK08.docx`. Any withdrawal
is a two-file operation at minimum.

**NEW 1. Methods 5.3 is false as written, in 24 of 24 rows.** Section 5.3 states "All
$p$-values for $\rho$ are exact permutation values over the $7! = 5040$ orderings" and Table
4 is captioned "with exact two-sided $p$-values". The pipeline writes scipy's asymptotic
value in every row of `rank_correlations.csv`. **None** agrees with the exact value:
headline 0.4821 written against 0.4976 exact; post-CIGA 0.2532 against 0.2667; broad 0.2152
against 0.2000; broad post-CIGA 0.1194 against 0.1095; compulsory-only 0.9394 against
0.9063; administration-only 0.5441 against 0.5639; CVL-only 0.7040 against 0.7139. The
separately reported one-sided exact null P(rho <= -0.321) = 0.249 is genuinely exact; the
two-sided p-values in the manuscript's tables are not. This is protocol v2's third
mechanical rule, methods checked against code, failing on the paper's headline table.

**NEW 2. The scoped restatement is also false, and its quoted range is not a range of the
space it names.** Section 7.1 and RESULTS section 12 write "Measured against pre-pandemic
levels, every estimate is negative (rho = -0.321 headline; -0.04 to -0.71 across four level
baselines, nine windows, 36 sector mappings, seven leave-one-out deletions and four
procedure margins)". The paper varied those dimensions one at a time. Enumerated jointly,
restricted exactly as the sentence scopes it (four level baselines, counts denominator,
Late Action arm): **12,960 cells, range -0.9484 to +0.5501, 2,041 positive, 15.7 per cent**.
Unweighted only: 6,480 cells, -0.9429 to +0.5429, 944 positive. Unweighted at margin = all:
2,592 cells, -0.8571 to +0.2500, 30 positive. Positives concentrate in the compulsory-only
margin and spread across all four level baselines. The paper's own published output already
contains two of them: `redteam_mapping_grid.csv` reports +0.0357 twice under the broad
definition at the flat-2019 baseline, a level baseline inside the headline window. So the
scoped sentence, not only the abstract's unscoped one, is contradicted by the paper's own
files. This is the UK-16 signature a second time: a one-dimension-at-a-time envelope
published as a product-space bound.

---

## 5. Deviations from the register as written

1. **A5 control at the boundary.** As section 2. Not adjusted, per protocol section 2. The
   closest faithful alternative, building the pre-support gap at ratio 1.001 rather than
   exactly zero, would have made the control pass on its own terms; it was not run as a
   substitute and is recorded here only so the ADVERSARY can amend the register in the open.
2. **A5 sub-window derivation corrected mid-run.** The first implementation compared each
   quarter's period end (which carries a nanosecond tail) against the policy end date, so
   every sub-window silently lost its last quarter. The register states the intended quarter
   lists explicitly, so this was an infidelity to the register and was fixed; the corrected
   derivation reproduces those lists exactly. Ratios shifted (pre-support 0.8987 to 0.9002,
   EBDS 0.8715 to 0.8724) and the would-be verdict did not change. No other attack uses them.
3. **A1 controls evaluate one rho, not the grid median.** The registered control is 2,000
   noise draws with the attack "run unchanged"; re-enumerating the 24,840-cell grid 2,000
   times is not tractable, so each draw applies the registered sign condition to the single
   vector rho. The grid median is computed on real data. Both controls returned 2,000 of
   2,000, so the substitution is not load-bearing.
4. **A2 condition 2, "both individually defined class-level rho values".** Two of the three
   printed classes have n = 2, where Spearman is undefined; those are scored as the sign of
   concordance. The condition is implemented as the transition-exposed union and the
   physical class, the two the register's own text contrasts.
5. **A2 class labels are corroborated, not pixel-recovered.** The partition is recovered
   from the raster. The three printed headers are inside the image and were confirmed this
   run to appear in no page's text layer, so the assignment of the rightmost trio to the
   physical-risk class rests on the left-to-right convention plus the p. 42 body sentence
   naming exactly those sectors. That sentence was extracted and recorded.
6. **A6 claim-false control uses Kendall distance exactly 3**, where the register says "at
   least three adjacent transpositions". Exactly 3 is the stricter case, and it still
   returned OVERTURNED at a maximum delta of 0.750.
7. **Interpreter.** House rule is the shared venv, and all adjudicated statistics were
   produced there. `v2_chart_classes.py` and the PDF-extraction step of the supplement need
   `pypdfium2`, which the shared venv does not carry, so they ran on the workspace's own
   pinned `.venv`, as the register anticipated. Cross-venv equivalence was demonstrated by
   running the whole of `run_v2.py` on both.
8. **Register stop rule.** Part 6 asks the ANALYST to stop after A2 or A1 fires. Both fired;
   all seven were run on instruction from the launching agent.

## 6. What was not attacked, and files

Per register Part 5: the outcome build, the digitised values, the n = 7 power arithmetic,
and the validation-protocol contribution as such. Nothing in this run contradicts any of
them, and A4's placebo is the only result that reaches the outcome build at all.

`results/v2_results.json` (32 kB) carries all numbers above with cell identifiers, a
`summary` block, and `analyst_admissible` beside every mechanical flag. `code/v2/*.py` is
six scripts with no shared-infrastructure imports. Grid intermediates, 0.55 MB and 0.19 MB
gzipped, are in the scratch directory, not `results/`.
