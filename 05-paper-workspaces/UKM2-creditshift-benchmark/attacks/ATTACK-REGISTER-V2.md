# UK-M2 CreditShift, attack register under adversarial protocol v2

Registered 2026-08-06 by the ADVERSARY. APPEND ONLY. Nothing below may be edited after
registration; amendments are appended with a reason and a date.

Role separation. The ADVERSARY who wrote this file has read only: SPEC.md, SPLITS.md,
RESULTS.md, manuscript/MANUSCRIPT.md, manuscript/DRAFT-STATUS.md,
manuscript/response-to-reviewers.md, manuscript/cover-letter.md, code/BUILD-STATUS.md,
code/README.md, the shared GSE_INGEST_README.md, 00-strategy/SUBMISSION-READINESS.md,
and the parquet SCHEMA plus per-year row counts and 36 month default rates of the
pre-GFC block of the frame at
`_shared-credit-data/data/processed/freddie_sample_parts/` (a feasibility and power
check on the placebo of A1, recorded here in the open). The ADVERSARY has NOT opened
`code/run_creditshift_gse.py`, `code/build_splits.py`, `code/run_multiseed_ci.py`,
`code/04_figures.py`, `_shared-credit-data/code/gse_freddie.py`, or any file under
`results/`.

House rules. Public data only. Python only, shared venv
`_shared-credit-data/.venv/bin/python`. SEED = 0 unless an attack varies the seed by
design. Real computed numbers only. No loan level row may be written to any shared or
git tracked location at any point in any attack; where an attack needs loan identifiers
it writes them to a gitignored local scratch path and deletes them at the end.

---

## Part 1. Audit of the attacks this paper already carries

There is no `attacks/` directory in this workspace prior to this file, and no red team
document. The pre-specified attacks were reconstructed from the places they are
recorded: RESULTS.md section 6, MANUSCRIPT.md sections 4.2 and 4.4 and Appendix D,
manuscript/response-to-reviewers.md item M3, and 00-strategy/SUBMISSION-READINESS.md
under "UKM2. CreditShift, Attack and outcome". Three attacks are recorded there. One is
genuine. Two are not, and two further confounds were substituted rather than tested.

### P1. Wilson 95 per cent intervals on default class coverage. INCAPABLE OF FAILING.

Recorded as the primary uncertainty attack. It computes
`hw = 1.96 * sqrt(p(1-p)/n_def)` from the same point estimate `p` whose gap it is
testing, with `n_def` fixed by the design at 331 to 2,006 defaulters. For the reported
control to crisis gap of 41 to 61 percentage points to fall inside such an interval,
`n_def` would have to be under roughly ten. The design pins the fold sizes at 50,000 and
60,000 rows and the base rates at 0.6 to 3.3 per cent, so `n_def` cannot approach that
value for any realisable draw. There is no state of the data in which this attack
returns a result contradicting the claim. Wave 3 signature: a near algebraic identity
whose comparison threshold is itself a function of the statistic under test.

It is also biased toward survival for a second reason. It conditions on the per class
conformal threshold as if it were known, when that threshold is the ceiling-rank order
statistic of a finite calibration fold and, for the default class, rests on the calm
block's own defaulters. Threshold estimation error is the dominant term for a class
conditional threshold and is excluded from the interval entirely, so the reported
plus or minus 2 to 4 percentage points understates the true uncertainty by an unknown
amount.

Consequence. The claim "the macro collapse is an order of magnitude larger than the
sampling noise" (RESULTS section 6, MANUSCRIPT section 4.2) is UNTESTED by P1. It may
still be true; P2 is the evidence that bears on it, not P1.

### P2. Six seed split and refit re-run (`run_multiseed_ci.py`). GENUINE.

This is the one prior attack capable of returning a contradicting result, and it is a
real one. It re-draws the calm train, calibrate and control partition and all four out
of time draws, and refits the model from scratch, under six seeds. The observed seed
standard deviations of 0.049 to 0.176 demonstrate the statistic had genuine freedom to
move, and at the GFC the reported margin of 11.7 percentage points against a normal CI
half width of 3.9 could plausibly have closed. It did not. Recorded as GENUINE.

Two limits, which bound what it licenses rather than disqualify it. First, it varies one
model (gbm), one alpha (0.1) and only the draw seed, holding fixed the regime bins, the
36 month horizon, the per quarter sampling cap and the calibration fold size. Second,
its falsification condition ("every crisis regime upper bound strictly below the control
lower bound") appears only in the prose written after the run, not as a number
registered before it, so it is a v1 attack in v2 clothing. Its verdict stands for the
gbm at alpha = 0.1 and for nothing wider.

### P3. Regime subset stability check. INADMISSIBLE AS SPECIFIED, truncated candidate space.

The dimension this attack varies is the subset of out of time regimes entering the
robustness mean. The candidate space of that dimension is the 15 non-empty subsets of
the four observable regimes. The attack evaluates three of them: all four, excluding
COVID, and GFC only. It also holds alpha at 0.1 although the pipeline computes alpha =
0.2 as well, so the full lattice is 30 cuts and 3 are examined. The check is a
re-average of already committed per regime decays with no refit, so the only way it can
fail is for one of the 12 omitted subsets to break the ordering, and those are exactly
the cuts not looked at. Wave 3 signature: a hand written candidate list, and a factorial
truncated in the dimension that could lower the number.

The manuscript nevertheless states the conclusion universally. Appendix D: "The three
boosted trees remain a single cluster clearly ahead of the logistic scorecard ... in
every subset". Section 5.2: the subset checks "show that the qualitative headline ...
does not depend on which of the four later regimes enter the average". Both are
universal quantifiers over a space of which a tenth was searched.

In mitigation, and this matters: P3 was not decorative. It produced a real demotion,
from a leaderboard with XGBoost as winner to a boosted tree cluster with no winner
crowned, and that demotion is now load bearing in the abstract. The defect is that the
universal claim resting on it was never checked over the space it quantifies over. A6
below completes the lattice.

### P4. Boundary choice confound. SUBSTITUTED, NOT TESTED.

Two referees raised boundary perturbation sensitivity. response-to-reviewers records:
"we present the regime subset stability checks ... as the composition robustness
evidence and flag a formal boundary perturbation experiment as a later rule version. A
fresh alternative boundary run would produce numbers outside the committed results; we
preferred the checks the committed data supports." Dropping a whole regime from an
average cannot perturb where a boundary falls. The confound the referees named is
untested, and the substitute answers a different question. Since the regime taxonomy is
an analyst choice that the paper concedes Freddie Mac does not publish, and since the
abstract's headline is quantified over "every regime boundary", this is the largest
untested confound in the paper. A1 below tests it in the form that can actually fail.

### P5. The reproducibility claim. NEVER ATTACKED.

All three referees found that the shipped `build_splits.py` encoded a different
benchmark from the one that produced the paper and "would have reproduced none of Tables
2 to 5" (response-to-reviewers M1). The repair was to rewrite `build_splits.py` and then
assert agreement: BUILD-STATUS records "matches `run_creditshift_gse.py` exactly" and
code/README records "There is one benchmark, one rule version, one rule hash." No test
compares the serialised rule against the executed one. The single re-run recorded as
byte identical (RESULTS section 6) re-ran the same code against the same frame, which
establishes determinism and says nothing about whether the shipped rule is the executed
rule. For a paper whose deliverable IS the recipe, and whose abstract asserts "the split
rule reproduces byte identically from a licensed download", the headline deliverable
claim carries zero adversarial evidence. A2 and A3 attack it.

### P6. "The two marginals behave identically." TRUNCATED.

Appendix A supports the construction independence of the headline contrast by reporting
the split conformal marginal beside the class conditional marginal for three of the five
regimes (control, GFC, post-GFC calm), one model and one alpha, and then concludes "the
paper's contrast ... holds under either definition". COVID and rate shock, the two
regimes where the class conditional marginal is highest (0.992 and 0.984), are the two
omitted. Same signature as P3, one level down. A4 completes that lattice.

### Audit summary

| prior attack | verdict | why |
|---|---|---|
| P1 Wilson intervals | INCAPABLE OF FAILING | deterministic function of the statistic tested; n_def bounded below by design |
| P2 six seed split and refit | GENUINE | could have closed the GFC margin; did not. Scope: gbm, alpha 0.1 only |
| P3 regime subset stability | INADMISSIBLE, truncated | 3 of 30 cuts searched; conclusion stated universally |
| P4 boundary perturbation | SUBSTITUTED, not tested | subset dropping cannot perturb a boundary |
| P5 rule fidelity, byte identity | NEVER ATTACKED | repair asserted, never verified; the deliverable claim |
| P6 marginal construction independence | TRUNCATED | 3 of 5 regimes, 1 of 5 models, 1 of 2 alphas |

One of six is a genuine attack. The paper's headline abstract claim and its headline
deliverable claim are both, on this audit, untested to the v2 standard. Untested is not
the same as wrong.

---

## Part 2. Registered attacks

Conventions used by every attack below.

- MODELS is discovered at run time as the set of model keys the pipeline actually fits,
  read from the fitted zoo object, never written out here.
- ALPHAS is discovered at run time as the set of nominal levels the pipeline actually
  computes.
- REGIMES_OOT is discovered at run time as the out of time regimes with at least one
  fully observed vintage at the pinned data release, derived from the shared regime bin
  mapping and the 36 month cutoff, not listed here.
- `hw(p, n)` is the 95 per cent Wilson half width for a proportion `p` on `n`
  observations. Where a falsification condition needs a noise allowance it uses
  `2 * hw` computed from the cells involved, so the allowance is derived from the
  estimator rather than chosen.
- Every attack script prints, beside every number it reports, the exact cut that
  produced it (model, regime or subset, alpha, seed), so an adjudicator can see the
  winning cut without rerunning.
- Verdicts are mechanical. The ADJUDICATOR reads the printed statistic and the
  registered threshold and records SURVIVES, WEAKENED or OVERTURNED. No judgement about
  whether the finding is "really" fine is admissible.

---

### A1. The regime boundary is confounded with plain out of time displacement

TARGET CLAIM (abstract, and the paper's headline): "default class coverage degrades
across every regime boundary ... often where AUC barely moves". The word doing the work
is BOUNDARY. Section 5.1 already concedes the decay is "substantially produced by
holding a calm era per class conformal threshold fixed while the default base rate
shifts". If that is the whole mechanism, then any out of time displacement produces it,
including one that crosses no regime boundary at all, and the benchmark's regime
taxonomy carries no information over "later origination vintage".

CONFOUND. The paper's in distribution control fold is a RANDOM slice of the same calm
block as the calibration fold, so it is exchangeable with calibration by construction and
must hold near nominal. The paper never evaluates an out of time control WITHIN a single
regime. Every reported decay therefore mixes two things: crossing a macroeconomic regime
boundary, and moving forward in origination time at all.

EXACT COMPUTATION. Build a placebo benchmark that is identical to the real one in every
respect except that it crosses no regime boundary.
1. Restrict the frame to `pre_gfc` (origination years 1999 to 2004, 1,200,000 rows in the
   sample, verified present).
2. Early block: origination years 1999 to 2001 (599,999 rows). Shuffle once at SEED = 0
   and slice positionally into placebo train 300,000, placebo calibrate 60,000, placebo
   control 50,000, exactly the sizes and the procedure of SPLITS.md section 3.
3. Placebo out of time fold: draw `min(60000, n)` rows from origination years 2002 to
   2004 (600,000 rows available) with the same regime seeded draw rule as SPLITS.md
   section 4.
4. Fit every model in MODELS on the placebo train fold with the pipeline's own fitting
   entry point, unmodified, and compute per class LAC thresholds on the placebo
   calibrate fold at every alpha in ALPHAS.
5. For each (model, alpha) cell compute
   `T_placebo = cov_default(placebo control) - cov_default(placebo OOT)`.
6. In the same run, and from the same code path, compute for each (model, alpha)
   `D_min = min over REGIMES_OOT of [cov_default(real control) - cov_default(regime)]`,
   the smallest genuine cross boundary decay. `D_min` is computed, never taken from
   RESULTS.md.
7. For each cell compute `tol = 2 * hw(cov_default(placebo control), n_def placebo
   control) + 2 * hw(cov_default(placebo OOT), n_def placebo OOT)`.

The placebo is powered: at a 36 month default rate of 0.46 to 0.74 per cent in the
pre-GFC years a 60,000 row draw yields roughly 280 to 440 defaulters, inside the 331 to
2,006 range of the real cells, so the placebo cannot fail merely for want of defaulters.
The placebo also carries a genuine base rate change (1999 to 2001 at 0.74 per cent
against 2002 to 2004 at 0.46 per cent, a factor of 1.6) with no regime label attached,
which is precisely the confound section 5.1 concedes.

FALSIFICATION CONDITION, as numbers.
- OVERTURNED if in at least one (model, alpha) cell `T_placebo - D_min > tol`, that is a
  no boundary temporal displacement produces MORE coverage decay than the smallest real
  regime boundary, beyond the combined Wilson noise of the two cells involved.
- WEAKENED if OVERTURNED does not fire and in at least one cell
  `T_placebo > 0.5 * D_min + tol`.
- SURVIVES if in every cell `T_placebo <= 0.5 * D_min + tol`.

POSITIVE CONTROL 1, claim false by construction, must return OVERTURNED. Replace step 3's
placebo out of time fold with a 60,000 row draw from the `gfc` regime, changing nothing
else in the attack script, and relabel it as the "late calm" fold. The claim under test
(that within regime displacement is benign) is false by construction on this case,
because the fold now crosses the sharpest real boundary in the data. The attack must
return OVERTURNED. If it does not, the attack cannot detect a boundary and is
inadmissible.

POSITIVE CONTROL 2, claim true by construction, must return SURVIVES. Replace step 3's
placebo out of time fold with a 60,000 row draw taken from the SAME 1999 to 2001 early
block, after the positional slices, at a fresh seed. That fold is exchangeable with the
placebo calibration fold, so there is no displacement of any kind and the claim is true
by construction. The attack must return SURVIVES. If it returns WEAKENED or OVERTURNED
the attack fires on exchangeable data and is inadmissible.

Both controls run the attack script unchanged apart from the one substituted fold.

---

### A2. Rule fidelity: does the shipped recipe rebuild the folds the paper used

TARGET CLAIM (abstract, and the paper's deliverable): "the split rule reproduces byte
identically from a licensed download". Supporting claims: BUILD-STATUS "matches
`run_creditshift_gse.py` exactly"; code/README "one benchmark, one rule version, one rule
hash"; MANUSCRIPT section 3.1 "a third party who accepts the Freddie licence obtains byte
identical splits from the same input frame".

CONFOUND. The shipped rule (`build_splits.py` to `data/processed/SPLIT_RULE.json`) and
the executed rule (`run_creditshift_gse.py`) are two artefacts that were once known to
disagree and were reconciled by rewriting one of them and asserting agreement. Agreement
has never been measured. A third party reads only SPLITS.md and SPLIT_RULE.json.

EXACT COMPUTATION. Two stage, and the order is binding on the ANALYST.
1. FIRST, write `attacks/a2_reimplement.py` from `SPLITS.md`, `data/processed/
   SPLIT_RULE.json` and `manuscript/MANUSCRIPT.md` sections 3.1 to 3.3 and Appendix C
   ONLY. Do not open `run_creditshift_gse.py` or `build_splits.py` while writing it.
   Commit its sha256 to this register as an appended amendment before stage 2 is run.
2. THEN instrument `run_creditshift_gse.py` with a read only hook that writes the
   `loan_sequence_number` sequence of each fold it actually builds to a gitignored local
   scratch directory. Run both.
3. For each fold in the discovered fold set (the calm train, calibrate and control folds
   plus one per regime in REGIMES_OOT, enumerated from the pipeline's own fold mapping,
   not listed here), compute
   - `J = |A intersect B| / |A union B|` between the doc derived fold `A` and the
     pipeline fold `B`, and
   - `ORD = 1` if the two sequences are identical as ORDERED sequences, else 0. Order
     matters because SPLITS.md section 3 slices the calm block positionally, so a fold
     that agrees as a set but not as a sequence does not reproduce the partition.
4. Delete the scratch directory. No identifier is written anywhere shared.

FALSIFICATION CONDITION, as numbers.
- OVERTURNED if `min over folds of J < 1.0`, that is any fold's membership differs.
  "Byte identical" admits no tolerance; a single differing loan falsifies it as stated.
- WEAKENED if every `J = 1.0` but `min over folds of ORD = 0` (sets agree, order does
  not), or if stage 1 could not be completed because a parameter needed to build a fold
  is absent from the documents (record which parameter, and the attack then also feeds
  A3).
- SURVIVES if `J = 1.0` and `ORD = 1` for every fold.

POSITIVE CONTROL 1, claim false by construction, must return OVERTURNED. Take a temporary
copy of `SPLIT_RULE.json`, change exactly one frame independent documented parameter
(the shuffle seed 0 to 1), regenerate the doc derived folds from the altered copy, and
run the comparator unchanged. It must return OVERTURNED. Repeat with the train size
changed by one row (300,000 to 299,999); it must also return OVERTURNED. If either
perturbation does not fire, the comparator cannot detect a rule mismatch and the attack
is inadmissible.

POSITIVE CONTROL 2, claim true by construction, must return SURVIVES. Run the pipeline
twice against the same frame and compare its own fold identifier sequences to each other
with the same comparator. This is a case where the claim is true by construction (the
same code, the same frame, the same seed). It must return SURVIVES with `J = 1.0` and
`ORD = 1` on every fold. If it does not, the comparator is not measuring what it claims.

---

### A3. Recipe completeness: can a third party actually pin the frame

TARGET CLAIM (abstract): "the reference numbers regenerate per download on a stratified
sample"; MANUSCRIPT section 3.1: "This sampling rule is part of the versioned recipe";
code/README: the per quarter cap and the label rule are inside the hashed rule.

CONFOUND. The split rule of A2 operates on a FRAME. The frame is built by a separate
shared step. If any parameter of that step can change the frame and is not pinned in the
shipped, versioned artefacts, then no third party can regenerate the reference scale, and
the version hash pins a rule that does not determine its own input.

EXACT COMPUTATION. The candidate space is derived, never listed.
1. Let `P` be the set of keyword parameters of the frame building entry point named in
   Appendix C and code/README, obtained by `inspect.signature`, together with every
   module level constant those defaults resolve to, obtained by walking the defaults.
2. For each `p` in `P`, perturb it to a neighbouring admissible value and rebuild ONE
   origination quarter of the frame. Let `P*` be the subset of `P` for which at least one
   cell of the rebuilt quarter differs. `P*` is the set of parameters that demonstrably
   determine the frame, established by computation rather than by reading.
3. Let `D` be the union of the text of `data/processed/SPLIT_RULE.json`, `SPLITS.md`,
   `code/README.md` and `manuscript/MANUSCRIPT.md`. For each `p` in `P*`, record HIT if
   the parameter is pinned in `D` by name or by an explicit value that fixes it, else
   MISS.
4. `M = count of MISS`. Print every MISS with the parameter name and the demonstrated
   effect on the rebuilt quarter.

FALSIFICATION CONDITION, as numbers.
- OVERTURNED if `M >= 1`. A frame determining parameter that is not pinned in the shipped
  artefact makes the claimed per download regeneration unachievable, and the rule hash
  then pins a rule whose input is unpinned.
- WEAKENED if `M = 0` but at least one `p` in `P*` is pinned only in `MANUSCRIPT.md` and
  not in `SPLIT_RULE.json`, since the manuscript is not the machine readable artefact a
  reuser runs against and is not covered by the rule hash.
- SURVIVES if `M = 0` and every `p` in `P*` is pinned in `SPLIT_RULE.json`.

POSITIVE CONTROL 1, claim false by construction, must return OVERTURNED. Take a temporary
copy of `SPLIT_RULE.json` with exactly one currently pinned member of `P*` deleted, point
step 3 at the copy, and run unchanged. The checker must return OVERTURNED and must report
`M` exactly one higher than the unperturbed run, naming the deleted parameter. If `M`
does not move, the checker is not reading the document and is inadmissible.

POSITIVE CONTROL 2, claim true by construction, must return SURVIVES. Take a temporary
copy of `SPLIT_RULE.json` augmented with every member of `P*` and its resolved value,
point step 3 at the copy, and run unchanged. The checker must return SURVIVES with
`M = 0`. If it still reports misses on a document that pins everything, it is
inadmissible.

---

### A4. Does marginal coverage really rise, on the whole lattice and under both constructions

TARGET CLAIM (abstract): "marginal coverage rises because the non-default majority
satisfies the guarantee; a monitor watching either reports reliability where the model
has abandoned defaulters". Highlight 3: "it stays high or rises off-distribution".
Appendix A: the two marginal constructions "behave identically", supported on 3 of 5
regimes, 1 of 5 models, 1 of 2 alphas.

CONFOUND. If marginal coverage FALLS below its nominal level in any cell of the zoo, then
a marginal coverage monitor would have fired there, and the claim that such a monitor is
uninformative is not general. The paper's evidence for generality is the gbm row of Table
2 plus three cells of Appendix A.

EXACT COMPUTATION. Enumerate the full lattice programmatically: MODELS by REGIMES_OOT by
ALPHAS, and for each cell extract BOTH marginal quantities the suite already emits, the
marginal coverage of the class conditional sets and the split conformal marginal. Compute
the same two quantities on the control fold. For each crisis cell and each construction
compute `hw` from the cell's own test fold size and:
- `BELOW = 1` if `marginal < (1 - alpha) - 2 * hw`;
- `NOTRISE = 1` if `marginal < marginal_control - 2 * hw`.
Let `N_below` and `N_notrise` be the counts over the full lattice, reported separately
for each construction, with the offending cut printed for every hit.

FALSIFICATION CONDITION, as numbers.
- OVERTURNED if `N_below >= 1` under either construction. A cell in which marginal
  coverage sits below its own nominal level, beyond twice the Wilson noise, is a cell in
  which a marginal monitor fires, contradicting "a monitor watching either reports
  reliability".
- WEAKENED if `N_below = 0` and `N_notrise >= 1` under either construction, since
  "rises" is then not a property of the lattice, only of the reported cells.
- SURVIVES if `N_below = 0` and `N_notrise = 0` under both constructions.

POSITIVE CONTROL 1, claim false by construction, must return OVERTURNED. Run the counter
unchanged on the DEFAULT CLASS coverage array in place of the marginal array, a pure
relabelling of the input. Default class coverage is far below nominal in the crisis
regimes by the paper's own account, so the claim is false by construction on this input
and the counter must return OVERTURNED with `N_below` large. If it does not, the counter
is not comparing against the nominal level and is inadmissible.

POSITIVE CONTROL 2, claim true by construction, must return SURVIVES. Run the counter
unchanged on the NON DEFAULT class coverage array, again a pure relabelling. Appendix A
establishes that the majority class is always included once its threshold saturates, so
non-default coverage is at or near one and the claim is true by construction. The counter
must return SURVIVES with `N_below = 0` and `N_notrise = 0`.

---

### A5. Does the matched repair repair, off the one cell it was demonstrated on

TARGET CLAIM (abstract): "calibration and coverage decay are distinct failures that only
recalibration with a matched conformal re-fit repairs". Section 4.3 concedes the scope
(one boundary, one model, isotonic only) but the abstract, the highlights and the
conclusion carry the universal.

CONFOUND. The adaptation experiment is one cell: the GFC boundary, the gbm, isotonic. The
GFC is described in the paper itself as the sharpest and cleanest break, and it is the
cell with the most defaulters (2,006). It is the most favourable cell in the lattice for a
repair to succeed. Whether the matched repair works where the paper says the model is
worst (COVID, MLP at 0.025 default coverage) is unknown.

EXACT COMPUTATION. Enumerate the full lattice programmatically: REGIMES_OOT by MODELS by
ALPHAS. For each cell run the adaptation comparison exactly as the pipeline runs it at
the GFC (the same in regime slice size, the same held out evaluation size, the same five
strategies, the same code path, with the boundary and the model substituted). For each
cell record, for every strategy:
- `COV_OK = 1` if `cov_default >= (1 - alpha) - 2 * hw(cov_default, n_def)`;
- `ECE_OK = 1` if `ece <= ece(no adaptation)`;
- `BOTH = COV_OK and ECE_OK`.
Let `F` be the count of cells in which the matched strategy (recalibration followed by a
conformal re-fit on the recalibrated scores) has `BOTH = 0`. Let `S` be the count of
cells in which some SINGLE strategy other than the matched one has `BOTH = 1`. Print the
offending cut for every contribution to `F` and to `S`.

FALSIFICATION CONDITION, as numbers.
- OVERTURNED if `F >= 1`. The abstract asserts the matched repair repairs both; one cell
  where it does not falsifies the universal as written.
- WEAKENED if `F = 0` and `S >= 1`. The word "only" is then false in the other
  direction: a single strategy suffices somewhere.
- SURVIVES if `F = 0` and `S = 0`.

POSITIVE CONTROL 1, claim false by construction, must return OVERTURNED. In one cell
chosen by a fixed seeded draw over the lattice, overwrite the matched strategy's
`cov_default` with 0.50, which is below nominal at every alpha in ALPHAS, and run the
counter unchanged. It must return OVERTURNED with `F = 1` and must name that cell. If it
does not, the counter is not evaluating the coverage condition and is inadmissible.

POSITIVE CONTROL 2, claim true by construction, must return SURVIVES. Run the counter
unchanged over the single cell the paper actually reports, the GFC boundary with the gbm
at alpha = 0.1. On the paper's own account the matched strategy repairs both there and no
single strategy does, so the claim is true by construction on this restricted lattice and
the counter must return SURVIVES with `F = 0` and `S = 0`. If it fires on the cell the
paper demonstrates, it is inadmissible.

---

### A6. The boosted tree cluster over the complete subset lattice, not three cuts of it

TARGET CLAIM (abstract): "A reference ranking places the three boosted trees in one
cluster, its internal order within sampling error, ahead of the logistic and neural
baselines". Appendix D asserts it holds "in every subset". P3 above establishes that
"every subset" was checked on 3 of 30 cuts.

CONFOUND. The robustness axis is a mean over a chosen set of regimes. Two of the four
regimes are conceded to be confounded (COVID by forbearance, rate shock by truncation),
so the mean is sensitive to composition by the paper's own argument, and the composition
space was searched at one tenth.

EXACT COMPUTATION. Derive the candidate space, do not list it.
1. `k = len(REGIMES_OOT)` discovered at run time. Enumerate all `2**k - 1` non-empty
   subsets with `itertools.combinations` over the discovered regime list.
2. Cross with ALPHAS discovered at run time. The lattice is `(2**k - 1) * len(ALPHAS)`
   cuts; print the count.
3. For each cut and each model in MODELS compute the mean default class coverage decay
   over the regimes in the subset.
4. Partition MODELS into the boosted set and the rest by the pipeline's own model family
   attribute where one exists, and otherwise by a single explicit mapping printed in the
   output so the adjudicator sees it.
5. For each cut compute the separation margin
   `SEP = min over non-boosted models of mean decay  -  max over boosted models of mean
   decay`. A positive `SEP` means the cluster is ahead of every non-boosted baseline.
6. Compute `tol_cut = 2 * hw` propagated over the regimes in the subset from the
   defaulter counts of the cells entering the mean.

FALSIFICATION CONDITION, as numbers.
- OVERTURNED if `min over cuts of SEP <= 0`, that is at least one cut exists in which a
  non-boosted baseline is at least as robust as the least robust boosted tree. The
  universal in Appendix D is then false.
- WEAKENED if `min over cuts of SEP > 0` but `min over cuts of (SEP - tol_cut) <= 0`,
  that is the separation survives in sign everywhere but falls inside the sampling noise
  in at least one cut.
- SURVIVES if `min over cuts of (SEP - tol_cut) > 0`.

POSITIVE CONTROL 1, claim false by construction, must return OVERTURNED. Swap the per
regime decay vectors of one boosted model and the logistic scorecard, a relabelling that
destroys the claimed ordering while preserving every value, and run the enumerator
unchanged. It must return OVERTURNED. If a relabelling that puts a non-boosted vector
inside the cluster does not fire, the enumerator is not testing separation and is
inadmissible.

POSITIVE CONTROL 2, claim true by construction, must return SURVIVES. Replace the decay
matrix with a synthetic one in which every boosted model has decay 0.30 in every regime
and every non-boosted model has 0.60 in every regime, keeping the real defaulter counts
so `tol_cut` is unchanged, and run the enumerator unchanged. Separation is 0.30 in every
one of the cuts by construction and the enumerator must return SURVIVES.

---

### A7. Licence compliance of the shipped artefacts

TARGET CLAIM (abstract): "Because the licence forbids redistributing loan rows, the
artefact is a versioned build recipe". MANUSCRIPT section 3.1 and Appendix C: "no loan
level row is ever written to a shared location"; code/README: "No loan-level row is ever
committed".

CONFOUND. This paper's deliverable is a licence compliant artefact, so a leak is a
falsification of a headline claim and not a hygiene issue. It has never been checked
mechanically, and A2 deliberately materialises loan identifiers, so the check must run
after A2 as well as before it.

EXACT COMPUTATION.
1. Derive the loan identifier pattern programmatically from the frame's own
   `loan_sequence_number` column: read the first 10,000 values, build the character class
   and length pattern they satisfy, and print it. Do not hand write a regex.
2. Enumerate the shipped set: every file the repository would distribute for this paper,
   that is every git tracked file under the workspace plus `data/processed/
   SPLIT_RULE.json`, `results/*.json` and `figures/*`, excluding anything matched by
   `.gitignore`.
3. Scan each for (a) any string matching the derived identifier pattern, and (b) any JSON
   array or CSV column whose length equals any discovered fold size or any per loan
   length, which would be a materialised row order even without identifiers.
4. Let `L` be the total number of hits, each printed with its file and location.

FALSIFICATION CONDITION, as numbers.
- OVERTURNED if `L >= 1`.
- WEAKENED if `L = 0` but any shipped file contains a per loan length array of derived
  values (for example a per loan score vector), which is a derived redistribution even
  though it carries no identifier.
- SURVIVES if `L = 0` and no such array exists.

POSITIVE CONTROL 1, claim false by construction, must return OVERTURNED. Copy
`results/creditshift_gse.json` to a scratch path, inject 100 real
`loan_sequence_number` values drawn from the frame at a fixed seed, add the scratch path
to the scan set, and run the scanner unchanged. It must return OVERTURNED with `L = 100`.
Delete the scratch file immediately. If the scanner does not fire, it cannot detect a
leak and is inadmissible.

POSITIVE CONTROL 2, claim true by construction, must return SURVIVES. Run the scanner
unchanged over `SPLITS.md` alone, a prose document that carries no identifier by
construction. It must return SURVIVES with `L = 0`.

---

## Part 3. Claims recorded as UNTESTABLE rather than given a decorative attack

U1. PRIORITY. "CreditShift is the first released, versioned, multi-crisis regime out of
distribution benchmark for credit default prediction" (Highlight 1, section 2.1). This is
a negative existential over the literature. No computation on this data can return a
result contradicting it, so any attack registered against it would be unfailable by
construction, which is exactly the wave 3 defect. It is recorded here as untestable by
computation. The correct treatment is a dated, reproducible search protocol (databases,
query strings, date, inclusion rule, the full result set and the exclusion reason for
each near neighbour) shipped as an appendix, so a reader can rerun the search rather than
accept the claim. Section 2.1 currently names four competitors and states the delta for
each, which is a stronger position than most such claims carry, but it is a curated set
and not a reproducible search.

U2. ARCHIVAL DEPOSIT. "a persistent archival deposit with a digital object identifier is
made at acceptance" (section 3.1). A promise about a future action, not a claim about the
present, and untestable now. It is however checkable as a FACT that the repository is
currently private, which SUBMISSION-READINESS.md records, and that fact makes the
artefact unreachable for review today. That is a production blocker rather than a
falsifiable claim and is logged here so it is not lost.

U3. FULL POPULATION AGREEMENT. The paper explicitly declines to claim that the reference
numbers hold on the full 48.6 million loan population and states the sample to population
gap as a limitation (section 5.2, response-to-reviewers M2). Since no claim is made, there
is nothing to falsify, and running the population would test a claim the paper does not
carry. Recorded as correctly scoped, not as untested.

---

## Part 4. What this register does not cover

The register attacks the abstract's four carried claims (coverage collapse across regime
boundaries, marginal coverage misleading, distinct repairs, boosted tree cluster) and the
deliverable claims (byte identical split rule, per download regeneration, licence
compliance). It does NOT attack: the AUC and Brier numbers themselves, the ECE binning
choice (conceded and mitigated in the paper), the alpha = 0.2 appendix figures except
where they enter A4, A5 and A6 as a discovered dimension, or the reference list. Those are
either conceded, out of scope for the headline, or the province of a separate
verification pass.

END OF REGISTRATION. Appended amendments only below this line.

---

## Amendment 1, 2026-08-06, by the ANALYST. A2 stage 1 registration.

The independent doc-derived reimplementation required by A2 stage 1 has been
written and frozen BEFORE any pipeline fold was materialised and BEFORE
`code/run_creditshift_gse.py` or `code/build_splits.py` was opened.

Path (deviation from the registered path, recorded here): the register named
`attacks/a2_reimplement.py`; the run instruction for this workspace requires new
scripts under `code/v2/`, so the file is
`code/v2/a2_reimplement.py`. Content, not location, is what the register binds.

sha256 = df944701db0e6de0884eb6f2a88d56821ed4ab470032d946e2d6218913dea0cd

Sources it was written from, and nothing else: SPLITS.md sections 1 to 5,
data/processed/SPLIT_RULE.json, manuscript/MANUSCRIPT.md sections 3.1 to 3.3 and
Appendix C, code/README.md reproduce block, and the parquet column names of the
frame. Ambiguities the documents left open are recorded in the file itself and
will be reported under A2's WEAKENED clause if they bind.

