# UK-M3 measurement stage: envelope check over the derived candidate space

ANALYST run 2026-08-07, after the protocol v2 pass recorded in `attacks/V2-RUN.md`.
This stage measures; the manuscript was not edited and nothing here re-adjudicates
a registered attack. Shared venv, SEED = 0, sequential execution, no installs.

Code: `code/v2/envelope_check.py` (uses `code/v2/common.py`, which repoints only
the parquet source of the released pipeline). Machine output:
`attacks/out/envelope.json`. Console log: `code/v2/envelope.log`.

Programme context, supplied by the orchestrator and not re-derived here: the
within-calm vintage placebo for this paper came back at full magnitude (every
within-calm boundary tested removes more valid recourse, 0.70 to 0.94, than the
crisis retrain's 0.429), so the paper's causal attribution of recourse
invalidation to the crisis is contradicted and the honest reframe is that
recourse invalidation tracks out-of-time vintage displacement. The envelope check
below is orthogonal to that: it asks whether the numeric bounds the abstract
prints are bounds over the paper's own specification space at the crisis
boundary it does test. V2-RUN.md section 2 records that this workspace's own A1
placebo arm was inadmissible (both controls failed), so the placebo evidence
lives at programme level, not in `attacks/out/a1.json`.

---

## 1. Claim measured and the published bound

The abstract carries one statistic, the recourse regime-effect drop
D = (mean bootstrap-retrain survival) minus (crisis-retrain survival):
"scorecard recourse survival falls from 0.943 to 0.514" (raw rule, D = 0.429)
and "Matching reject rates ... leaves a threshold-independent collapse of 0.125
to 0.253". Section 5.3 and Tables 2 and 2b print nine cells of D in total:

- raw rule, action cap 2, B = 8: 0.429422 (scorecard), 0.180246 (gbm), 0.266346 (mlp)
- raw rule, action cap 2, B = 10: 0.420068, 0.187054, 0.254231
- matched rule, action cap 2, B = 10: 0.253401, 0.125446, 0.138462

Published envelope over every printed cell: [0.125446, 0.429422]. Published
matched-arm envelope, the abstract's second sentence: [0.125446, 0.253401].
Published raw-arm envelope: [0.180246, 0.429422].

## 2. The space, derived from the paper's own code

Derived by `_shared-tools/candidate_space.py` v1.0 from the two released
pipeline sources (levels read off the source by AST, none typed):
`code/run_xai_temporal_gse.py` (sha256 10349af7b141fd73) and
`code/run_xai_referee.py` (sha256 f36c3dddb5e6f5b8).

- D_model, 3 levels {scorecard, gbm, mlp}, from the MODELS module literal
  (run_xai_temporal_gse.py:87).
- D_tau_rule, 2 levels {raw, matched}: raw is the own-training-quantile
  threshold re-estimated in fit_single_zoo (run_xai_temporal_gse.py:167);
  matched is the matched-reject-rate threshold defined by matched_threshold
  (run_xai_referee.py:61). Both rules are used by printed numbers.
- D_action_cap, 2 levels {1, 2}, from the recourse escalation loop
  `for level in (1, 2)` (run_xai_temporal_gse.py:231): cap 1 is the
  credit-score raise alone, cap 2 the full released action set.
- D_B, 2 levels {8, 10}, from B_RETRAIN = 8 (run_xai_temporal_gse.py:86) and
  B_REFEREE = 10 (run_xai_referee.py:54). The paper's raw headline is printed
  at B = 8 and its matched arm at B = 10, so both counts carry printed numbers;
  bootstrap draws share seed0 = 1000, so B = 8 is the first eight of the ten.

Full product 24 cells, 0 excluded, 24 admissible, 24 evaluated, 0 skipped.
A one-at-a-time star through the published base cell reaches 6 of 24 cells
(25 per cent). Nine audited varying constructs were dismissed with recorded
reasons (METHODS, FEATURES, GSE_PRIOR_SIGN, RECOURSE_DOWN, the k loop, the
seed and scaler and size keywords, the referee's MODELS loop); each reason is
printed in `attacks/out/envelope.json`.

## 3. Anchoring

Before the sweep, the recomputed statistic was asserted against the paper's own
published JSONs at every printed cell: all nine drops, the bootstrap means, the
crisis survivals, the matched thresholds and the validities match
`results/xai_temporal_gse.json` and `results/xai_referee.json` to 1e-9 (seven
assertions per model class, 21 in all, every one passing; any failure aborts
the run). The cap 2
escalation is asserted byte-identical to the released flip_to_counterfactual.
The envelope is therefore anchored to the paper's own numbers, not to a
reimplementation.

## 4. Extremes, machine-readable

Statistic: drop = bootstrap-mean survival minus crisis survival, per cell.
outside_published = yes when the extreme lies outside the published envelope of
that scope by more than 1e-9, in the direction stated.

The winning cell is given in ONE column, in the words the manuscript uses. It
was spread across four columns until 13 August 2026, which is machine-readable
to a person and not to the gate: the harvest looks for a single named
winning-cell column, found none, fell back to the last column, read the prose
there as no cell at all, and harvested nothing from the whole table. The check
reported SKIP, correctly refusing to pass a file whose content it could not
read. Writing the cell as D_model=gbm pairs fixed the harvest and broke the
cross-check, because the manuscript names these cells in prose (gradient-boosted
tree, matched rule, credit-score action alone) and the gate then demanded
descriptors that appear nowhere in it. The vocabulary here therefore matches the
manuscript's, which is the point: the record and the paper must be checkable
against each other, not merely each internally tidy.

| scope | extreme | value | winning cell | n_cells | published range | outside published |
|---|---|---:|---|---:|---|---|
| full_space | minimum | 0.097074 | gbm, matched, credit-score action alone, B 8 | 24 | 0.125446 to 0.429422 | yes, below by 0.028372 |
| full_space | maximum | 0.429422 | scorecard, raw, full action set, B 8 | 24 | 0.125446 to 0.429422 | no, equals published maximum |
| matched_arm | minimum | 0.097074 | gbm, matched, credit-score action alone, B 8 | 12 | 0.125446 to 0.253401 | yes, below by 0.028372 |
| matched_arm | maximum | 0.261905 | scorecard, matched, full action set, B 8 | 12 | 0.125446 to 0.253401 | yes, above by 0.008504 |
| raw_arm | minimum | 0.170213 | gbm, raw, credit-score action alone, B 8 | 12 | 0.180246 to 0.429422 | yes, below by 0.010033 |
| raw_arm | maximum | 0.429422 | scorecard, raw, full action set, B 8 | 12 | 0.180246 to 0.429422 | no, equals published maximum |
| B10_preregistered_only | minimum | 0.108511 | gbm, matched, credit-score action alone, B 10 | 12 | 0.125446 to 0.420068 | yes, below by 0.016935 |
| B10_preregistered_only | maximum | 0.420068 | scorecard, raw, full action set, B 10 | 12 | 0.125446 to 0.420068 | no, equals published maximum |
| star_through_base_cell | minimum | 0.180246 | gbm, raw, full action set, B 8 | 6 | 0.125446 to 0.429422 | no, star does not reach the true minimum |
| star_through_base_cell | maximum | 0.429422 | scorecard, raw, full action set, B 8 | 6 | 0.125446 to 0.429422 | no |

True full-space range [0.097074, 0.429422] against the published
[0.125446, 0.429422]. The star through the published base cell spans
[0.180246, 0.429422]; the true minimum lies outside it, lower by 0.083171.

## 5. All 24 cells, for the record

Sorted ascending by drop. boot columns are over the first B draws of the shared
seed0 = 1000 sequence; z = drop / boot_std; n_valid is the valid-counterfactual
count of the (model, cap) cell out of 400 rejected applicants.

| D_model | D_tau_rule | D_action_cap | D_B | drop | regime_surv | boot_mean | boot_std | z | n_valid |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| gbm | matched | 1 | 8 | 0.097074 | 0.755319 | 0.852394 | 0.087756 | 1.11 | 188 |
| gbm | matched | 1 | 10 | 0.108511 | 0.755319 | 0.863830 | 0.081894 | 1.33 | 188 |
| gbm | matched | 2 | 8 | 0.118862 | 0.718750 | 0.837612 | 0.092679 | 1.28 | 224 |
| gbm | matched | 2 | 10 | 0.125446 | 0.718750 | 0.844196 | 0.084785 | 1.48 | 224 |
| mlp | matched | 1 | 10 | 0.132927 | 0.686992 | 0.819919 | 0.052628 | 2.53 | 246 |
| mlp | matched | 2 | 10 | 0.138462 | 0.673077 | 0.811538 | 0.052960 | 2.61 | 260 |
| mlp | matched | 1 | 8 | 0.147358 | 0.686992 | 0.834350 | 0.042135 | 3.50 | 246 |
| mlp | matched | 2 | 8 | 0.151442 | 0.673077 | 0.824519 | 0.044603 | 3.40 | 260 |
| gbm | raw | 1 | 8 | 0.170213 | 0.680851 | 0.851064 | 0.086753 | 1.96 | 188 |
| gbm | raw | 2 | 8 | 0.180246 | 0.656250 | 0.836496 | 0.091815 | 1.96 | 224 |
| gbm | raw | 1 | 10 | 0.181915 | 0.680851 | 0.862766 | 0.081186 | 2.24 | 188 |
| gbm | raw | 2 | 10 | 0.187054 | 0.656250 | 0.843304 | 0.084101 | 2.22 | 224 |
| scorecard | matched | 1 | 10 | 0.241573 | 0.707865 | 0.949438 | 0.020870 | 11.58 | 178 |
| scorecard | matched | 1 | 8 | 0.245787 | 0.707865 | 0.953652 | 0.020594 | 11.93 | 178 |
| scorecard | matched | 2 | 10 | 0.253401 | 0.680272 | 0.933673 | 0.028509 | 8.89 | 294 |
| mlp | raw | 1 | 10 | 0.254065 | 0.569106 | 0.823171 | 0.052034 | 4.88 | 246 |
| mlp | raw | 2 | 10 | 0.254231 | 0.561538 | 0.815769 | 0.051729 | 4.91 | 260 |
| scorecard | matched | 2 | 8 | 0.261905 | 0.680272 | 0.942177 | 0.025453 | 10.29 | 294 |
| mlp | raw | 2 | 8 | 0.266346 | 0.561538 | 0.827885 | 0.045090 | 5.91 | 260 |
| mlp | raw | 1 | 8 | 0.267785 | 0.569106 | 0.836890 | 0.042993 | 6.23 | 246 |
| scorecard | raw | 1 | 10 | 0.375843 | 0.573034 | 0.948876 | 0.019855 | 18.93 | 178 |
| scorecard | raw | 1 | 8 | 0.380618 | 0.573034 | 0.953652 | 0.018150 | 20.97 | 178 |
| scorecard | raw | 2 | 10 | 0.420068 | 0.513605 | 0.933673 | 0.028223 | 14.88 | 294 |
| scorecard | raw | 2 | 8 | 0.429422 | 0.513605 | 0.943027 | 0.023611 | 18.19 | 294 |

## 6. Reading, honestly in both directions

Against the published bound.

1. The published lower endpoint is not a bound. The abstract's
   "threshold-independent collapse of 0.125 to 0.253" fails at both of its own
   ends over the matched sub-space the sentence quantifies: the true matched
   envelope is [0.097074, 0.261905]. The floor fails by 23 per cent of itself
   at (gbm, matched, cap 1, B 8), and it fails without the action-cap lever
   too: at the paper's own cap 2, moving B from the referee 10 to the headline
   8, the very count the abstract's raw sentence uses, gives 0.118862, already
   below the printed floor. Restricting to the pre-registered B = 10 only, the
   floor still fails (0.108511 at gbm, matched, cap 1).
2. At the true minimum the gbm collapse is 1.11 bootstrap standard deviations,
   and it stays below 1.5 at every gbm matched cell. The abstract already
   downgrades the gbm to "only suggestive (about two)"; the least-favourable
   admissible cell more than halves that, to a value indistinguishable from
   refit noise. The A3 finding that the sigma denominator itself is unstable
   (V2-RUN.md section 4) compounds this.
3. The star defect is present in this paper exactly as programme-wide: the
   one-at-a-time star through the published base cell reaches 25 per cent of
   the space and its range [0.180246, 0.429422] does not contain the true
   minimum. The published floor rests on the star.

For the published bound.

4. The published upper endpoint is correct. The true maximum over all 24 cells
   is 0.429422 at exactly the published headline cell (scorecard, raw, cap 2,
   B 8). This is the first envelope check in the programme in which a published
   extreme coincides with the true extreme of the derived space; the headline
   number itself is not inflated by cell choice.
5. Every one of the 24 admissible cells has a positive drop. The direction of
   the finding, that the crisis retrain removes more recourse than refit noise
   at the paper's own operating rules, holds over the whole derived space; the
   dispute the placebo raises is about the cause (vintage displacement versus
   crisis), not about the sign at this boundary.
6. A substantive regularity the paper does not report: in eleven of twelve
   (rule, model, B) pairs the cap 1 counterfactual, the credit-score raise
   alone, survives retraining better than the full cap 2 action set (the one
   inversion is mlp, raw, B 8, by 0.001). The multi-lever counterfactuals that
   lower LTV, CLTV and DTI are the more fragile promises, which matters for
   the paper's policy reading of what a lender should hand a declined
   applicant.

## 7. Limitations

The tool's six limitations are recorded in `attacks/out/envelope.json` and
apply here. In particular: L1, only the two named sources were parsed
(battery.py, models.py, explainers.py define fixed metric and architecture
constants that no printed recourse number varies; the vintage boundary itself
is fixed in the shared regime labels and is not a lever of the released code,
which is exactly the gap the programme placebo attacks); L4, TARGET_REJECT_RATE
0.25, N_RECOURSE 400 and the good-standing median reference are continuous or
single-valued knobs enumerated only at their coded values, so the 24-cell space
is a lower bound on the true specification space. Within what the released code
varies, the enumeration is complete and loud: every varying construct found by
the audit is either a claimed dimension or carries a recorded dismissal.

Gate: not run at this stage (measurement only, manuscript untouched). Before
any gate run, `attacks/WITHDRAWN.txt` must be written from the correction
decisions; V2-RUN.md section 11 lists the surviving strings the sweep must
cover.
