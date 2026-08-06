# UK-M2 CreditShift, protocol v2 adversarial run

ANALYST run, 2026-08-06. Register: `attacks/ATTACK-REGISTER-V2.md` (plus Amendment 1,
the A2 stage 1 sha256, appended before any pipeline fold was materialised).
Scripts: `code/v2/`. Numbers: `results/v2_results.json`. SEED = 0 throughout,
shared venv, public data only.

## Verdict table

| attack | PC1 (claim false) | PC2 (claim true) | admissible | verdict |
|---|---|---|---|---|
| A1 boundary placebo | OVERTURNED | SURVIVES | YES | **WEAKENED** |
| A2 rule fidelity | OVERTURNED (x2) | SURVIVES | YES | **SURVIVES** |
| A3 recipe completeness | OVERTURNED, M+1 | SURVIVES, M=0 | YES | **OVERTURNED** |
| A4 marginal lattice | OVERTURNED, N=40 | SURVIVES | YES | **OVERTURNED** |
| A5 repair lattice | OVERTURNED, F=1 | **FAILED** (WEAKENED) | NO | **INADMISSIBLE** |
| A6 subset lattice | OVERTURNED | SURVIVES | YES | **WEAKENED** |
| A7 licence scan | OVERTURNED, L=100 | SURVIVES | YES | **SURVIVES** |

Six of seven attacks admissible. Two SURVIVES, two WEAKENED, two OVERTURNED, one
claim UNTESTED.

Reproduction of the paper as it stands: the pipeline, run against
`_shared-credit-data/data/processed/freddie_sample_parts`, returns 4,750,001
eligible loans and reproduces every headline number in RESULTS.md exactly
(gbm default-class coverage 0.931 control, 0.763 GFC, 0.451 post-GFC calm, 0.321
COVID, 0.520 rate shock). The committed `results/creditshift_gse.json` was never
overwritten; every attack run wrote to a scratch directory.

---

## A1. Boundary placebo. WEAKENED

Placebo benchmark inside `pre_gfc`: train 300,000 / calibrate 60,000 / control
50,000 from 1999 to 2001 (599,999 rows, 36m default rate 0.739 per cent),
out-of-time fold of 60,000 from 2002 to 2004 (600,000 rows, 0.464 per cent).
No regime boundary is crossed. Placebo out-of-time defaulter count 283, inside
the 331 to 2,006 of the real cells, so the placebo is powered as registered.

Controls. PC1 (late fold swapped for a `gfc` draw): OVERTURNED, worst cut mlp
alpha 0.1, T - D_min = +0.2247. PC2 (late fold swapped for a fresh exchangeable
draw from the same 1999 to 2001 block): SURVIVES, gbm alpha 0.1 T = -0.0278.
The attack fires on a real boundary and does not fire on exchangeable data.

Result. `T_placebo` is positive in all 10 (model, alpha) cells, from +0.178 to
+0.449. It exceeds `0.5 * D_min + tol` in 2 cells (mlp at both alphas), so
WEAKENED fires. It does not clear `D_min + tol` in any cell, so OVERTURNED does
not fire.

The substance is larger than the verdict. `T_placebo` EXCEEDS `D_min` outright in
7 of 10 cells (gbm 0.178 vs 0.167; xgboost 0.221 vs 0.194; lightgbm 0.258 vs
0.190; mlp 0.375 vs 0.339 at alpha 0.1, and three more at alpha 0.2). The
smallest genuine cross-regime decay is always the GFC. So a displacement of three
origination years inside one regime already produces as much default-class
coverage decay as the smallest real regime boundary. The abstract's operative
word BOUNDARY is not carrying the mechanism; ordinary out-of-time displacement
is. Section 5.1 concedes exactly this mechanism, but the abstract and Highlight 2
still quantify over "every regime boundary".

The OVERTURNED gate is not reached only because the tolerance is wide: the
placebo folds carry 283 and about 370 defaulters, giving `tol` of 0.17 to 0.20.

## A2. Rule fidelity. SURVIVES

Stage ordering honoured. `code/v2/a2_reimplement.py` was written from SPLITS.md,
`SPLIT_RULE.json`, MANUSCRIPT sections 3.1 to 3.3 and Appendix C, and
`code/README.md` only, and its sha256
`df944701db0e6de0884eb6f2a88d56821ed4ab470032d946e2d6218913dea0cd` was appended
to the register BEFORE `run_creditshift_gse.py` or `build_splits.py` was opened
and before any fold identifier existed.

Controls. PC1a (shuffle seed 0 to 1 on a temp rule copy): OVERTURNED, min J =
0.0213. PC1b (train 300,000 to 299,999): OVERTURNED, min J = 0.99996, so the
comparator detects a one-loan difference. PC2 (pipeline against a second run of
itself): SURVIVES, J = 1.0 and ORD = 1 on every fold.

Result. Every one of the seven folds matches as an ORDERED sequence:
train 300,000, calib 60,000, control 50,000, and 60,000 each for gfc,
post_gfc_calm, covid_forbearance, rate_shock. min J = 1.0, min ORD = 1.

This is the first adversarial evidence the deliverable claim has ever carried.
The register recorded it as NEVER ATTACKED (prior audit P5). Given the frame, the
shipped documents do rebuild the paper's partition exactly, including row order.
Loan identifiers existed only under the scratch directory and were deleted.

## A3. Recipe completeness. OVERTURNED, M = 3

`P` derived by `inspect.signature` over the frame-building entry point named in
Appendix C and code/README (`gse_freddie`), giving 7 keyword parameters. Each was
perturbed to a neighbouring admissible value and origination quarter 2000Q1
(117,437 loans, the smallest fully matured quarter) was rebuilt from the licensed
raw archive. `P*` = the 6 that demonstrably change a cell of the rebuilt quarter.

Controls. PC1 (one currently pinned member deleted from a temp `SPLIT_RULE.json`):
OVERTURNED, M rises from 3 to 4 when `numeric_features` is deleted, exactly one
higher, naming the parameter. PC2 (temp copy augmented with all of `P*`):
SURVIVES with M = 0.

Result. M = 3. The three frame-determining parameters not pinned in any shipped
document are:

1. `keep_diagnostics`. Its documented default is `False`. The shipped frame was
   built with `True`, and `default_period` exists only under `True`. The 36-month
   label of SPLITS.md section 2 is a function of `default_period`, so a third
   party who calls the documented entry point with documented defaults obtains a
   frame from which the benchmark label CANNOT be computed. No shipped document
   mentions the parameter.
2. `zb_codes`. The credit-event zero-balance code set is `{02, 03, 09}`. No
   shipped document gives the codes. Worse, `SPLIT_RULE.json` (the hashed,
   machine-readable artefact) describes the event as "short-sale/third-party,
   repurchase/charge-off, REO disposition", and repurchase is NOT in the code set
   (the module comment records that adding `96` would be required to include it).
   MANUSCRIPT section 3.1 states the events correctly. The hashed rule and the
   manuscript disagree, and the hashed rule is the one a reuser runs against.
3. `categorical_fields`. Seven string columns of the frame, pinned nowhere.

`d180_status` is recorded as a HIT only because the bare numeral 6 occurs
somewhere in the document set; under a matcher that requires scalars to be pinned
by name or constant, M = 4. M = 3 is therefore a lower bound.

Outside the registered M, and recorded so it is not lost: the stratified sampling
step that Appendix C names as part of the recipe is not in `gse_freddie` at all.
It is `_shared-credit-data/code/regen_rich_sample.py`, which advances ONE
`np.random.default_rng(0)` sequentially across quarters in `discover_files` order
and applies `np.sort` to the chosen indices. `SPLIT_RULE.json` pins only
`per_origination_quarter_cap = 50000` and `seed = 0`. The generator family, the
single shared stream, the quarter order and the index sort are all unpinned, and
all four change which rows land in a quarter. The abstract's second deliverable
claim, that "the reference numbers regenerate per download on a stratified
sample", is therefore not achievable from the shipped artefacts even though A2
shows the split rule itself is faithful.

## A4. Marginal lattice. OVERTURNED, N_below = 1

Full lattice, 5 models x 4 out-of-time regimes x 2 alphas = 40 cells per
construction, both marginals (`cc_marginal` and `split_marginal`).

Controls. PC1 (counter fed default-class coverage, a pure relabelling):
OVERTURNED with N_below = 40 of 40. PC2 (fed non-default class coverage):
SURVIVES with N_below = 0 and N_notrise = 0.

Result. `cc_marginal`: N_below = 0, N_notrise = 0. `split_marginal`: N_below = 1.
The offending cut is **xgboost, gfc, alpha 0.1: split-conformal marginal 0.8935
against a nominal 0.90, with a Wilson half-width of 0.0025**, so it sits 6.5
tenths of a point below nominal and more than two half-widths beneath it. A
monitor watching the split-conformal marginal WOULD have fired in that cell.

The abstract says "a monitor watching either reports reliability where the model
has abandoned defaulters". Under the registered condition that is false in one
cell of eighty. The cell lies in the part of the lattice Appendix A never
examined (Appendix A covers 1 of 5 models, 3 of 5 panels, 1 of 2 alphas).

Supporting number, same run: the largest gap between the two marginal
constructions is 0.0206 (gbm, gfc, alpha 0.1: 0.9204 against 0.8998). Appendix A
prints this very pair and calls the two constructions "identical". A 2.1 point
gap at the sharpest boundary is what produces the failing cell above.

Supporting number, same run: the minimum default-class coverage decay over all 40
cells is 0.1673 (gbm, gfc, alpha 0.1). The abstract's "degrades across every
regime boundary, from a 17 point loss at the GFC" holds on the full lattice.

## A5. Repair lattice. INADMISSIBLE, claim UNTESTED

The adaptation comparison was generalised by editing the regime literal in the
pipeline's own `adaptation_gfc` source into a parameter, so the executed code is
the pipeline's, and run over all 4 x 5 x 2 = 40 cells.

PC1 (matched `cov_default` overwritten with 0.50 in one seeded cell,
`post_gfc_calm|logistic|0.1`): OVERTURNED with F = 1, naming that cell. PASSES.

PC2 (counter restricted to the published GFC / gbm / alpha 0.1 cell, where the
claim is true by construction): **returns WEAKENED, not SURVIVES.** S = 1,
because `platt_recal`, `isotonic_recal` and `conformal_wrapper` all satisfy the
registered `BOTH` condition at that very cell.

Why. The registered `COV_OK` reads default-class coverage only, so Platt scores
`cov_default = 1.000` and passes, even though its prediction set has degenerated
to the singleton default class and non-default coverage is 0.000, which is the
whole of the paper's argument against it. And `ECE_OK` is `ece <= ece(no
adaptation)`, which the conformal wrapper satisfies by equality because it never
touches probabilities. The registered criteria therefore do not encode what the
paper means by "repairs both".

Per protocol the attack is inadmissible and its result is not reported. The claim
"calibration and coverage decay are distinct failures that only recalibration
with a matched conformal re-fit repairs" is UNTESTED, which is not the same as
false. The closest faithful repair would add a non-default coverage condition and
a strict ECE improvement, but that is a change to the falsification condition and
belongs to the ADVERSARY, not to this run.

## A6. Complete subset lattice. WEAKENED

All 2^4 - 1 = 15 non-empty subsets of the discovered out-of-time regimes crossed
with the 2 discovered alphas, 30 cuts against the 3 the paper reports. The
pipeline carries no model-family attribute, so the mapping is explicit and
printed: boosted = {gbm, lightgbm, xgboost}, non-boosted = {logistic, mlp}.

Controls. PC1 (gbm and logistic decay vectors swapped, a relabelling): OVERTURNED,
min SEP = -0.2672. PC2 (synthetic boosted 0.30 / non-boosted 0.60 with the real
defaulter counts): SURVIVES, min SEP = 0.3000, min margin = 0.1067.

Result. min SEP = **+0.0061**, at the single-regime subset `post_gfc_calm` at
alpha 0.2, worst boosted = gbm against best non-boosted = logistic. The sign
survives everywhere, so OVERTURNED does not fire. The propagated tolerance at
that cut is 0.1915, giving a margin of **-0.1854**, so WEAKENED fires.

Appendix D asserts the boosted trees "remain a single cluster clearly ahead of
the logistic scorecard ... in every subset", and section 5.2 states the headline
"does not depend on which of the four later regimes enter the average". On the
complete lattice there is a cut where the worst boosted tree beats the logistic
scorecard by 0.6 of a point inside a 19 point noise band. "Clearly ahead in every
subset" is not supported; "ahead in sign in every subset, inside sampling error
in the worst cut" is.

## A7. Licence scan. SURVIVES

Identifier pattern derived from the frame's own column, not hand written:
`[A-Za-z]\d\d[A-Za-z]\d{8}`, length 12, from the first 10,000 values. Shipped set
enumerated as every file under the workspace that `.gitignore` does not exclude,
35 files, including the `.docx` (unzipped and scanned member by member) and the
figures. Per-loan lengths flagged for arrays: 50,000; 60,000; 300,000; 4,750,001;
5,350,000.

Controls. PC1 (scratch copy of the results JSON with 100 real identifiers
injected): OVERTURNED with L = 100 exactly. PC2 (SPLITS.md alone): SURVIVES with
L = 0.

Result. L = 0 and no per-loan-length array in any shipped file. Run after A2, the
only attack that materialises identifiers; A2's scratch directory was deleted and
no workspace file outside `code/v2/` and `attacks/` was modified during this run.

Note on strictness: the scanner counts every string matching the derived pattern,
not only strings present in the sampled identifier set, so a leaked identifier
from any vintage would be caught. Compressed PNG payloads are scanned as raw
bytes, which would not reveal text hidden inside a deflate stream; the figures
carry aggregate plots only.

---

## Deviations from the register

1. `a2_reimplement.py` lives at `code/v2/a2_reimplement.py`, not
   `attacks/a2_reimplement.py`, because this workspace's run instruction requires
   new scripts under `code/v2/`. Recorded as Amendment 1 in the register with its
   sha256 before stage 2.
2. A2's "read only hook" is implemented as two source substitutions applied to a
   copy of `run_creditshift_gse.py` executed in a fresh namespace: the loaded
   column list gains `loan_sequence_number` (the pipeline otherwise never
   materialises identifiers) and the output directory is redirected to scratch so
   the committed results JSON is not clobbered. No other line differs.
3. A3's interval perturbation is "collapse the first regime bin to its start
   year" rather than "minus one year", because on a single origination quarter a
   one-year shrink cannot move an interior vintage. This can only ADD members to
   `P*`, never remove them. Two harness faults found and fixed mid-run, both in
   the direction that raises M: parameters were being perturbed from the
   signature default rather than from the value the shipped frame was built with,
   which had wrongly excluded `keep_diagnostics`.
4. A7's shipped set is derived from `.gitignore` rather than from `git ls-files`,
   because no git command may be run on this programme. The result is a superset
   of the tracked set, so the scan is stricter than registered.
5. A5's generalisation of the adaptation experiment is a source edit turning the
   regime literal into a parameter, so the executed code is the pipeline's own.

## Claims recorded UNTESTABLE by the register, unchanged by this run

U1 priority (negative existential over the literature), U2 the archival DOI
promise (with the repository private today), U3 full-population agreement
(correctly not claimed). Nothing in this run bears on them.
