# UK-33 attack register, adversarial protocol v2

Written by the ADVERSARY, 2026-08-06, before any v2 analysis is run.
APPEND-ONLY from this point. Amendments are appended with reasons, never overwritten.

Blindness declaration. The ADVERSARY read SPEC.md, STAGE0.md, RESULTS.md,
data/raw/MANIFEST.md, and the categorical schema (distinct values of the label columns
only) of data/processed/denominators.csv, regime_coding.csv and registry_g1.csv. The
ADVERSARY did NOT open code/01_g1_registry.py, code/02_denominators.py,
code/03_exposure.py, code/04_headline_attack.py, any results/*.json, or
manuscript/MANUSCRIPT.md.

---

## Part 1. Diagnosis: the four attacks that could not fail

The record shows two attacks named as attacks (RESULTS.md, "Attack 1", "Attack 2") and
two further checks presented in the findings as adversarial robustness. All four are
structurally incapable of returning a verdict against the claim they are said to test.

### U1. Attack 2, "regime-N honesty". Defect: combinatorial identity, no data dependence.

The attack computes that Kendall tau must reach +0.600 for one-sided exact p <= 0.05 at
n = 6, and that the attainable p-floor is 1/720 = 0.00139. Both numbers are properties of
the permutation null of tau-b on six labels. They do not read the exposure series, the
failure counts, or the denominators. Feed the attack a synthetic six-regime dataset in
which incidence is a perfect monotone function of exposure (the claim "there is no
gradient" is FALSE by construction) and it prints the identical two numbers. It is a
power calculation wearing an attack's clothes. It is worse than inert, because RESULTS.md
promotes it to decisive ("the regime-N attack ... is decisive") and uses it to license the
null: an absence of power is converted into evidence of absence, so the claim it is said
to test is guaranteed to survive on every possible dataset.

### U2. Attack 1's least-favourable-cut rule. Defect: monotone selection identity pointed at the claim.

The claim being defended is a null: no cross-regime gradient, and the abstract carries the
most negative tau found. The attack's decision rule is to take the minimum over a set of
cuts. For any candidate set S containing the headline cut, min(S) <= tau_headline by
construction. The operator can only move the statistic in the direction that confirms the
claim. The register also states no falsification condition as a number anywhere: the six
cuts are reported and the verdict OVERTURNED is announced, but no threshold was fixed in
advance that any outcome could have breached. Against a null claim, a
least-favourable-cut search is not an attack; the mirror operator, a MOST-favourable-cut
search, is the one that can fail, and it was not run.

### U3. Attack 1's candidate space. Defect: truncated factorial plus hand-written list.

denominators.csv carries three definitions per jurisdiction (active, registered,
custbase). Attack 1 varies two. This is the UK-35 defect exactly: the dimension omitted
is the one that would move the number, because custbase is the only denominator that is
not a registry-structure artefact and it is the denominator under which Finding 4's own
argument (population size dominates) no longer applies. Beyond that, the pipeline varies
dimensions the factorial never touches: `fuel` (3 values), `confidence` (7 grades),
`date_semantics` (10 values), `event_type` (11 values collapsed to narrow/broad by an
undisclosed mapping), and exposure has two computed columns (momentum_gap_lag,
momentum_gap_12m). The two extra rows in the attack table, DE = 13 and ES = 22, are a
hand-written candidate list: one country at a time, chosen by the same process that owned
the result, never jointly, and with no corresponding sensitivity for GB, NL, CZ or FR.

### U4. Finding 2, "the one ordinal fact that survives every harmonised cut". Defect: verdict written as a definition.

The claim is that ES is lowest under every harmonised cut. The one cut that reverses it,
ES = 22 CNMC cessations, is removed from the tested set by relabelling: "on the
like-for-like crisis-attributable count ES is unambiguously lowest". The set over which
"every cut" ranges is defined as the set on which the claim holds, and the counterexample
is reclassified as not-a-cut. No dataset can falsify a claim whose scope is defined by its
own truth. Separately, the claim is in direct contradiction with Finding 4: Finding 4
argues the per-supplier rate is governed by supplier-population size, and ES has the
second-largest population (397), so Finding 2's mechanism reading of the same rate is
unlicensed by the paper's own analysis.

### Also recorded, not counted in the four

- The SPEC's third pre-specified attack, fiscal-intervention confounding coded from the
  Bruegel dataset, was never run. No Bruegel, Eurostat or ACER file exists in data/raw or
  data/raw/sources. An attack that does not exist cannot fail. It is dropped here as an
  untestable confound (protocol section 2) rather than carried as a promise.
- Finding 3's "lag-free 12-month momentum gap" check has a disjunctive rejection rule: it
  is dismissed for p = 0.235 and, in the same sentence, for moving ES off the bottom. The
  alternative specification is rejected under either outcome.
- The determinism re-run ("reproduced byte-identically") is a tautology on a pipeline that
  RESULTS.md states has no stochastic elements. It is a build check, not a robustness result.

---

## Part 2. Prune: 68 claims to 6

### Kept

- K1 CENSUS. A harmonised failure registry of 191 events across seven jurisdictions, each
  row carrying event type, fuel, explicit date semantics, per-event source and a graded
  confidence field, with name-level coverage against the external EC E-000053/2022 tally.
- K2 DENOMINATOR DOMINANCE. Cross-country dispersion in crisis failure incidence per
  active supplier is driven by the supplier-population denominator, not by rigidity
  exposure.
- K3 DETECTABILITY BOUND. The association between rigidity exposure and per-supplier
  incidence is not specification-robust in either direction, and no admissible
  specification of this six-regime design reaches the tau = 0.600 that exact permutation
  inference at n = 6 requires. Stated as a bound on what the design can establish, never
  as evidence of absence.
- K4 EXPOSURE IS A RELABELLING OF THE LAG CODE. The exposure variable's cross-regime
  ordering is determined by a hand-coded three-level reset lag, so the effective inferential
  n is the number of distinct lag groups, not six, and the true attainable p-floor is
  coarser than the 0.00139 the paper reports.
- K5 ES ORDINAL FACT (conditional; expected to be hard to hold). The single spot-indexed
  regime has the lowest crisis-attributable failure incidence per active supplier.
- K6 DATE-SEMANTICS HETEROGENEITY. Harmonising European supplier-failure events requires
  several distinct date semantics, and crisis-window counts and the cross-regime rank order
  are materially sensitive to which is used.

### Dropped before testing

- D1 "There is no cross-regime incidence gradient" as a finding. Absence of evidence from
  a design its own arithmetic shows cannot reject. Replaced by K3.
- D2 The RQ2 framing as an out-of-sample test of UK-2's mechanism. Six regime points
  cannot test a hazard mechanism; the paper should not claim to have tested it.
- D3 The imported UK-2 hazard ratios (1.665 to 1.679; HR 0.90, p 0.70) as UK-33 claims.
  Not computed in this workspace. Cite, do not claim.
- D4 The least-favourable cut tau = -0.200, p = 0.765 as "the abstract's number". Product
  of U2.
- D5 RQ3 per-customer socialisation comparison (CZ 10.56 per cent, DE 2.12 per cent). Two
  points, and a numerator/denominator unit mismatch (EC "final customers" over
  electricity-plus-gas delivery points).
- D6 RQ4 regime-response and reform-pattern claims. Never computed.
- D7 The DE named 13-supplier list as evidence for anything. Press-grade, undated, 34.2
  per cent of its own bound. Appendix with its grade only.
- D8 Novelty superlatives ("first harmonised cross-jurisdiction registry") and the Nature
  Energy ambition. Not falsifiable by computation on this data; retain at most a
  we-are-not-aware-of statement resting on the G3 scan.
- D9 Finding 3, "the cross-regime null is what the mechanism predicts". Unfalsifiable as
  stated: it reads any outcome as confirmation.
- D10 Byte-identical reproducibility presented as robustness.

### Untestable confounds, recorded as limitations, not registered as attacks

- Fiscal intervention (price freezes, subsidies). Data absent from the workspace, and at
  n = 6 a conditional gradient has no inferential content.
- Novelty of the census relative to the unpublished grey literature.

---

## Part 3. Registered attacks

Common conventions binding on every attack below.
- Python only, shared venv, SEED=0, deterministic. No RNG call may be made without an
  explicit numpy Generator seeded at 0; permutations are exhaustive where stated.
- Crisis window: 2021-09-01 to 2022-06-30 inclusive, applied to registry_g1.csv
  `event_date`.
- Kendall tau-b throughout, exact one-sided permutation p over all 6! = 720 assignments of
  regime labels, upper tail, unless stated otherwise.
- CANDIDATE SETS ARE DERIVED, NEVER LISTED. Every grid dimension is built at runtime from
  the distinct values present in the processed CSVs. Any hand-written membership list in
  the implementation is a protocol breach and the ANALYST must return to the ADVERSARY.
- Every reported extremum prints the winning cut beside it.
- Positive controls are run on the unchanged attack code; only the input table is
  substituted.

---

### A1 attacks K1 (census)

CONFOUND. Apparent completeness is an artefact of which jurisdictions publish
machine-readable gazettes, and the registry's crisis-window mass may rest on press-grade
rows.

COMPUTATION.
1. Build the external reference list of named crisis-window failures from
   data/raw/sources/ec_E-000053-2022_asw.html by parsing supplier names for NL, CZ, BE and
   FR. Print the parsed list.
2. Normalise all names on both sides: NFKD accent strip, casefold, remove punctuation,
   remove trailing legal forms from the token set {bv, nv, sas, sa, sl, sarl, gmbh, ag,
   kg, sro, s r o, as, a s, ltd, plc, limited, energie, energy} only when they are the
   final token, collapse whitespace.
3. recall_j = |registry crisis-window named suppliers in j INTERSECT external names in j|
   / |external names in j|, for j in {NL, CZ, BE-VL, FR}. pooled_recall = sum of
   numerators over sum of denominators.
4. press_share = share of crisis-window registry rows across all jurisdictions whose
   `confidence` is `press`.
5. DE is undated, so DE is reported separately as named_share_DE = named DE rows / 38 and
   is excluded from pooled_recall.

FALSIFICATION CONDITION. K1 is OVERTURNED if pooled_recall < 0.70 or press_share > 0.25.
WEAKENED if pooled_recall is in [0.70, 0.85) or press_share is in [0.15, 0.25].
Otherwise SURVIVES.

POSITIVE CONTROL, CLAIM FALSE. Drop crisis-window rows from registry_g1.csv for NL and CZ
by taking every second row in sorted (jurisdiction, event_date, supplier) order. Expected
recall roughly 0.5. The attack MUST return OVERTURNED.

POSITIVE CONTROL, CLAIM TRUE. Append to the registry every external EC-named supplier not
already matched, dated 2021-12-01, jurisdiction as named, confidence `register`, and set
`confidence` to `register` on all crisis-window rows. pooled_recall = 1.00,
press_share = 0.00. The attack MUST return SURVIVES.

---

### A2 attacks K2 (denominator dominance)

CONFOUND. "The denominator dominates" may be a tautology of any ratio with a variable
denominator rather than a fact about these six registries, and it must be shown to beat
the exposure ordering by a margin rather than merely to exist.

COMPUTATION. Over the six census regimes, with F = crisis-window narrow failure count and
N = active supplier count from denominators.csv definition `active`:
1. L = ln(F), P = ln(N), R = L - P.
2. Population variances and covariance (ddof = 0). The identity var(R) = var(L) + var(P)
   - 2 cov(L, P) holds exactly; assert it to 1e-12 and abort if it fails.
3. s_P = (var(P) - cov(L, P)) / var(R); s_L = (var(L) - cov(L, P)) / var(R); s_P + s_L = 1.
4. tau_RP = tau-b(R, P); tau_RE = tau-b(R, exposure) with exposure = exposure_g1.csv
   `momentum_gap_lag`. margin = |tau_RP| - |tau_RE|.

FALSIFICATION CONDITION. K2 is OVERTURNED if s_P < 0.50 or margin < 0.40. WEAKENED if
s_P is in [0.50, 0.65) or margin is in [0.40, 0.60). Otherwise SURVIVES.

POSITIVE CONTROL, CLAIM FALSE. Six synthetic regimes: N = 100 for all six (var(P) = 0),
F = the six observed exposure ranks scaled to (1, 3, 7, 12, 25, 38) assigned in exposure
order. Then s_P = 0 and tau_RE = 1.0. The attack MUST return OVERTURNED.

POSITIVE CONTROL, CLAIM TRUE. Six synthetic regimes: N = the six observed active counts,
F = 10 for all six (var(L) = 0, cov = 0). Then s_P = 1.00 and tau_RP = -1.0 while tau_RE
is whatever the observed exposure gives, and margin is at least 0.40 unless
|tau_RE| > 0.60, which the control must assert and, if violated, replace exposure with a
constant-plus-index vector orthogonal in rank to N. The attack MUST return SURVIVES.

---

### A3 attacks K3 (detectability bound)

CONFOUND. The reported null may be a property of one chosen specification rather than of
the data. The registered v1 attack searched for the minimum tau, which can only confirm a
null. This attack searches for the MAXIMUM.

COMPUTATION. Build the specification grid programmatically, reading distinct values at
runtime:
- denominator: every distinct value of denominators.csv `definition` for which all six
  regimes carry a non-null value;
- event definition: `narrow` and `broad`, where the mapping from the distinct values of
  registry_g1.csv `event_type` to each is computed by an explicit printed rule (narrow =
  event types entailing involuntary customer transfer; broad = all involuntary types) and
  the resulting membership of every event_type is printed;
- confidence floor: every distinct value of `confidence`, applied as include-at-this-grade
  -or-better on a printed total order from `owned_census` down to `press`;
- fuel: every distinct value of `fuel`, plus `any`;
- exposure variant: `momentum_gap_lag` and `momentum_gap_12m`;
- date basis: as-recorded, and as-recorded-plus-undated-rows-counted-in-window.
For every cell leaving all six regimes with a defined incidence, compute tau-b and exact
one-sided p over 720. Print the full grid and name the argmax cell.

FALSIFICATION CONDITION. K3 is OVERTURNED if max tau over admissible cells >= 0.600 with
exact p <= 0.05, because then this design can detect a gradient and the chosen
specification simply did not. WEAKENED if max tau >= 0.467 at any p, or if sign(tau) is
constant across more than 0.90 of admissible cells. Otherwise SURVIVES.

POSITIVE CONTROL, CLAIM FALSE. Replace each regime's failure count with a value making
incidence a strictly monotone increasing function of exposure in every grid cell (set
F_j = round(N_j * (rank_j / 100)) where rank_j is the regime's exposure rank 1 to 6).
Every cell returns tau = +1.0, p = 0.00139. The attack MUST return OVERTURNED.

POSITIVE CONTROL, CLAIM TRUE. Replace each regime's incidence with a fixed vector whose
tau-b against exposure is +0.067, applied identically in every grid cell. max tau = 0.067.
The attack MUST return SURVIVES.

---

### A4 attacks K4 (exposure is a relabelling of the lag code)

CONFOUND. Exposure is presented as a continuous EUR/MWh measurement. If its cross-regime
ordering is fixed by the hand-coded reset lag, every exposure result is a result about
regime_coding.csv, and the paper's reported p-floor is wrong.

COMPUTATION.
1. tau_EL = tau-b(exposure `momentum_gap_lag`, `reset_lag_months`) across the six regimes.
2. g = number of distinct reset_lag_months values; n_k = group sizes. True attainable
   p-floor with tied groups = prod(n_k!) / 720. Report it against the 0.00139 in the record.
3. Within-group residual ordering: enumerate all regime pairs sharing a reset_lag_months
   value; among those pairs only, count concordant and discordant pairs of (exposure,
   incidence) and report tau_within = (C - D) / (C + D). This is the ordering information
   exposure carries beyond the lag code.
4. Report n_withinpairs.

FALSIFICATION CONDITION. K4 is OVERTURNED if tau_EL < 0.60, since the price data then
materially reorder the regimes relative to the hand code. If n_withinpairs = 0 the claim is
UNTESTABLE and K4 is DROPPED rather than defended. WEAKENED if tau_EL is in [0.60, 0.85).
Otherwise SURVIVES.

POSITIVE CONTROL, CLAIM FALSE. Replace exposure with the fixed vector obtained by applying
the permutation (3, 5, 1, 6, 2, 4) to the observed exposure values in alphabetical regime
order, chosen so that tau_EL is at most 0.10; assert tau_EL <= 0.10 in the control and
abort if not. The attack MUST return OVERTURNED.

POSITIVE CONTROL, CLAIM TRUE. Replace exposure with reset_lag_months + 0.01 * (regime
index in alphabetical order). tau_EL = 1.00. The attack MUST return SURVIVES.

---

### A5 attacks K5 (ES ordinal fact)

CONFOUND. ES may be lowest per active supplier only because it holds the second-largest
supplier population, which is the mechanism K2 establishes, and its crisis count rests on
gazette-title fuel parsing that RESULTS.md records as wrong for at least one order.

COMPUTATION. Three legs, all required.
(a) ABSOLUTE. Rank the six regimes by crisis-window narrow failure count with no
    denominator. Record whether ES has the strictly lowest count.
(b) DENOMINATOR PERMUTATION. Holding the six failure counts fixed to their regimes,
    enumerate all 720 assignments of the six active-supplier counts to the six regimes and
    compute q = share of assignments in which ES has the strictly lowest incidence.
(c) PARSING GRID. Recompute ES's crisis-window narrow count under every ES fuel
    restriction derivable from the distinct `fuel` values ({electricity}, {gas},
    {electricity+gas}, and every union of them), and under both ES numerator sources on
    record (the crisis-attributable gazette orders, and the CNMC calendar-2021 cessation
    count). Record whether ES is lowest per active supplier in every admissible cell.

FALSIFICATION CONDITION. K5 is OVERTURNED if ES is not strictly lowest on the absolute
count in (a), OR q < 0.50 in (b), OR ES fails to be lowest in any cell of (c). WEAKENED if
(a) and (c) hold but q is in [0.50, 0.70). Otherwise SURVIVES.
The ADVERSARY records the expectation that leg (a) fails, since the record shows FR with
one crisis event against ES with three. If so, K5 is withdrawn and the withdrawal sweep
is run repository-wide.

POSITIVE CONTROL, CLAIM FALSE. Set ES's crisis-window narrow failure count to 40, all else
unchanged. ES becomes highest on both absolute and per-supplier. The attack MUST return
OVERTURNED.

POSITIVE CONTROL, CLAIM TRUE. Set ES's crisis-window narrow failure count to 0, leave the
other five at their observed counts, and set all six active-supplier counts to 100. Then
ES is strictly lowest absolutely, q = 1.00, and lowest in every parsing cell. The attack
MUST return SURVIVES.

---

### A6 attacks K6 (date-semantics heterogeneity)

CONFOUND. Sensitivity of a windowed count to dates may be trivial, or driven by one
jurisdiction, in which case the harmonisation warning is decorative rather than a finding.

COMPUTATION. For each of the six census jurisdictions, recompute the crisis-window narrow
count under each treatment, with the treatment set derived from the distinct
`date_semantics` values present:
 (i) as-recorded `event_date`;
 (ii) administrative-lag correction: for each jurisdiction whose semantics string is
      administrative (any of `ACM withdrawal date`, `BOE publication date`, `licence
      cancellation date`), shift dates back by that jurisdiction's median gap in days
      between its administrative dates and its own non-administrative dated events where
      both exist for the same supplier; where no such pair exists, shift by 0 and record
      `unshifted`;
 (iii) window widened to 2021-06-01 to 2022-12-31;
 (iv) window narrowed to 2021-10-01 to 2022-03-31.
Report S_j = (max_j - min_j) / as_recorded_j per jurisdiction, n_sensitive = count of j
with S_j >= 0.25, and tau-b between the as-recorded six-regime incidence rank vector and
the rank vector under each other treatment; report min_tau_rank over treatments.

FALSIFICATION CONDITION. K6 is OVERTURNED if n_sensitive < 3, or if min_tau_rank = 1.00
(the rank order never changes under any treatment). WEAKENED if n_sensitive is 3 or 4 and
min_tau_rank >= 0.87. Otherwise SURVIVES.

POSITIVE CONTROL, CLAIM FALSE. Set every registry row's `date_semantics` to `failure date`
and every `event_date` to 2021-12-01. Then every treatment gives the same counts, S_j = 0
for all j, min_tau_rank = 1.00. The attack MUST return OVERTURNED.

POSITIVE CONTROL, CLAIM TRUE. Shift every NL, ES and CZ `event_date` forward by 120 days
and leave GB, DE, FR untouched. At least three jurisdictions cross S_j = 0.25 and the rank
order changes. The attack MUST return SURVIVES.

---

## Part 4. Standing rules for this paper

1. A registered attack whose claim-false control does not return OVERTURNED, or whose
   claim-true control does not return SURVIVES, is deleted from the register and its claim
   is reported as untestable. No result from a non-discriminating attack is admissible.
2. No least-favourable-cut rule is admissible on a null claim. Where a claim is a null, the
   registered search is over the MOST favourable specification.
3. Every extremum over a grid prints its argmax cell. No hand-written candidate list.
4. On any withdrawal, grep the entire workspace for the withdrawn claim's distinctive
   numbers and phrases and report every surviving instance before the round closes.
5. The ADJUDICATOR reads a number against the thresholds above and records SURVIVES,
   WEAKENED or OVERTURNED. No judgement about whether the finding is really fine is
   admissible.
