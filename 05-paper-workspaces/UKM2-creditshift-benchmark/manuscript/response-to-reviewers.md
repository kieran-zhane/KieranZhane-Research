# CreditShift (UK-M2) — response to reviewers

We thank the three referees. The reviews were unusually precise and several verified
every reported number against `results/creditshift_gse.json`; we are grateful for
that scrutiny. Below, each major point is answered with the concrete change made or,
where a request would have required fabricating or silently altering a committed
result, an explanation of what we did instead. Minor points follow. Every number in
the revision continues to trace to `results/creditshift_gse.json` (SEED = 0), to the
committed placebo and lattice checks in `results/v2_results.json`, or to
`results/creditshift_multiseed.json`, or is derived from these deterministically; no
result was invented or adjusted to satisfy a
referee, and the honest caveats (COVID forbearance, rate-shock truncation, sampling,
analyst-chosen boundaries, absent protected attributes) are preserved and, in most
cases, strengthened.

A further note on changes made after this response was first drafted. Before
submission the paper went through an internal adversarial audit (a within-calm
placebo, an independent split-rule reimplementation, a recipe-completeness audit,
full marginal and subset lattices, and an envelope check over the paper's own
specification space). Three wording-level claims did not survive it and are changed
in the submitted version rather than defended: the decay is no longer attributed to
the regime boundaries themselves, because a placebo displacement wholly inside the
calm era matches the smallest cross-regime loss (abstract, highlights, Sections 4.2
and 5.2, Conclusion); the earlier claim that the reference numbers regenerate from
each licensed download is withdrawn in favour of the narrower verified property,
namely that the split rule rebuilds byte-identically from a fixed input frame,
confirmed by the independent reimplementation, with the frame-preparation
parameters now pinned in the versioned rule object (Section 3.1); and the
universal-monitor sentence now carries its one-cell exception, since the
split-conformal marginal sits statistically below nominal in one computed cell
(Section 4.1, Appendix A). The two-tier ranking language is correspondingly
stated as a sign holding in every regime subset with the worst-cut margin inside
sampling error (Section 4.4, Appendix D). No computed value changed.

A note on what could and could not change. The reported numbers are the committed
SEED = 0 run on the real data; we do not re-estimate them to produce different point
values. Where a referee asked for evidence the committed data cannot supply without a
new computation that would replace those values (full multi-seed bootstrap across
every cell; an equal-frequency ECE that changes ECE across the shared library and
every companion paper; a fresh alternative-boundary experiment; a post-GFC split),
we decline the specific re-computation and instead supply the strongest evidence the
committed data does support, and say so explicitly. The two re-runs we did perform
(the seed-keying change at this revision, and the rule-version bump to
creditshift-v1.0.1 at the post-review audit) were byte-identical in every computed
value and only added or updated version-provenance keys.

---

## Major issues

### M1. Shipped artefact contradicted the results (all three referees)

Accepted in full; this was the most serious point and is now fixed at the source.
The pre-data scaffold (`build_splits.py` in its three-regime GFC/COVID/RATE_SHOCK
form with a within-regime loan-id sha256 fold, `data/processed/SPLIT_RULE.json`
encoding it, and `splits_manifest_synthetic.json`) encoded a different benchmark from
the one that produced the paper and would have reproduced none of the reported
tables.

- `build_splits.py` is rewritten to serialise the ONE canonical rule that
  `run_creditshift_gse.py` actually executes: temporal out-of-time, five regimes by
  origination vintage via the shared `DEFAULT_REGIME_BINS`, a SEED = 0 shuffle with a
  positional train/calibrate/control partition drawn only from the pre-GFC block, and
  the per-regime out-of-time draws. It emits `SPLIT_RULE.json` with
  `rule_version = creditshift-v1.0.0` and a `rule_hash`; at the post-review audit
  the rule version was bumped to `creditshift-v1.0.1` when the frame-preparation
  parameters were pinned into the rule object, with every computed value unchanged,
  and the hash stamped into the results JSON matches the shipped rule object.
- `data/processed/SPLIT_RULE.json` is regenerated from that canonical rule; the stale
  `splits_manifest_synthetic.json` is deleted.
- `code/README.md` and `code/BUILD-STATUS.md` are rewritten so that a reuser is
  pointed at `run_creditshift_gse.py` as the one benchmark, with an explicit
  reconciliation note that the earlier scaffold is retired. There is now one
  benchmark, one rule version, one rule hash.
- The manuscript (Sections 3.1, 3.3, Appendix C) describes the temporal out-of-time
  five-regime design and its version identity, and no longer references any
  hash-fold construction.

### M2. Reproduction recipe incomplete; sampling undisclosed; "byte-identical" overreach (all three)

Accepted. The reference numbers are computed on a stratified sample (per-origination-
quarter cap of 50,000 loans at SEED = 0, 4,750,001 eligible loans), which was
previously undisclosed and lived in an unreferenced shared-infra step.

- Section 3.1 now states the sampling rule explicitly, notes that the cap equalises
  quarters and re-weights the within-regime time composition relative to the
  population, and separates two guarantees: the split logic reproduces byte-identically
  from a fixed frame (a property since confirmed by an independent reimplementation at
  the post-review audit), while the frame and sample rebuild depends on
  frame-preparation parameters that the audit found unpinned and that rule version
  creditshift-v1.0.1 now pins; Section 3.1 accordingly no longer claims that the
  reference numbers regenerate from each download, only the verified split-stage
  guarantee plus the pinned recipe. The old "recomputes every number byte-identically
  from a licensed download" wording is removed.
- The sampling rule is made part of the versioned recipe (Section 3.1, Appendix C,
  `SPLIT_RULE.json`).
- `run_creditshift_gse.py` no longer hard-codes the frame path: a `--frame` argument
  (documented in Appendix C and SPLITS.md) points the loader at any conforming
  licensed frame, so the reproduction command is turn-key.
- Appendix C now documents both stages (build the stratified frame from the licensed
  download, then run the suite against it) and states that running on the full
  population reproduces the split logic but not the sample-based point estimates.

We did not regenerate the headline on the full 48,597,636-loan population. Doing so would
produce a different set of point estimates that are not the committed results and that
we cannot verify at the same adversarial standard within this revision; Section 5.2
already concedes the sample-versus-population gap, and we have upgraded that caveat
from "may differ slightly" to "could differ by more than a negligible amount" with the
re-weighting mechanism stated. This is the honest position rather than a claim the data
does not support.

### M3. No uncertainty quantification; unstable leaderboard ordering (all three)

Accepted in substance; addressed without fabricating intervals.

- We add analytic 95 per cent Wilson confidence intervals for default-class coverage,
  computed from the actual per-regime defaulter counts in the JSON (n_default = n ×
  default_rate): control 331, GFC 2,006, post-GFC 556, COVID 529, rate-shock 800,
  giving half-widths of roughly 2 to 4 percentage points (Section 4.2, RESULTS.md
  §6). The macro collapse dwarfs this noise and is safe; the boosted-tree cov-decay
  gaps of 1 to 3 percentage points are inside it and the fine order is therefore not
  defended.
- The leaderboard is reframed throughout as a reference ranking read as a Pareto
  cluster: the two-tier separation (boosted trees far ahead of the logistic and neural
  baselines) is robust, but the single ordinal winner is not crowned (Sections 3.7,
  4.4, 5.3, Conclusion). The section and figure language is changed from "leaderboard /
  XGBoost wins" to "reference ranking / boosted-tree cluster."
- We add regime-subset stability checks (Section 4.4, Appendix D, RESULTS.md §6),
  derived deterministically from the JSON: excluding COVID, XGBoost 0.334, gbm 0.352,
  LightGBM 0.365, so gbm and LightGBM swap and the combined order ties XGBoost and gbm;
  GFC-only, gbm (0.167) is the most robust, not XGBoost (0.194). This confirms the
  referees' recomputations exactly and motivates the cluster framing.

We declined a full multi-seed bootstrap across every cell and multi-seed split draws.
That is a legitimate future extension, but it would replace the committed SEED = 0
point estimates with a new distribution of numbers we cannot re-verify to the same
standard here, and the analytic binomial intervals already establish the one thing the
referees needed established: that the macro collapse is real and the fine order is not.
The claim that a genuinely robust method must close the gap is stated on the cluster,
not on a single winner.

### M4. Rate-shock truncation more damaging than allowed; data release as version identity (referee 1)

Accepted.

- Sections 3.2 and 5.2 and Table 1 now state plainly that at the 202509 release the
  rate-shock regime contains only its 2022Q1 to 2022Q3 vintages, the leading-edge and
  comparatively low-rate originations, and that the 2023 to 2024 peak-rate vintages are
  absent. The regime is described as an early read on early-2022 vintages, and the
  Table 1 label is changed accordingly.
- The observation window (data release) is pinned as an explicit version axis
  (Sections 3.1, 3.2, 5.2; stamped into the JSON as
  `data_release_latest_reporting_month`).
- Appendix D reports the ranking with COVID excluded and notes that with the two least-
  valid regimes (COVID and truncated rate-shock) carrying half the robustness weight,
  the boosted-versus-linear/neural conclusion survives every subset while the fine order
  does not. We report the rate-shock-excluded direction verbally and give the with/
  without-COVID table; we did not rename the regime key itself (that would break the
  rule hash and the companion-study alignment) but relabelled it in every human-readable
  place.

### Positioning not instantiated; no citable artefact (referee 2)

Partially accepted, with one honest limit.

- The artefact is now genuinely versioned: `rule_version` + `rule_hash` are emitted
  into `results/creditshift_gse.json` and serialised in `SPLIT_RULE.json`, and Section
  3.1 documents how a third party places a new model on the scale (run the released
  scoring suite against their own licensed frame under the same rule version and data
  release, then report default-class coverage decay on the Table 5 axes).
- Section 3.1 states that the versioned artefact is released in the public repository
  under a version tag, with an archival DOI deposit at acceptance. We cannot mint a
  persistent DOI before the paper is accepted and the repository is public; we commit
  to it and pin the version and hash now. This is the one part of the request we can
  only partially satisfy at revision time, and we state it plainly rather than
  fabricate a deposit.
- The leaderboard is reframed as "an initial reference ranking seeded with five
  baselines" with the third-party submission path described (referee 2 minor).

### Undisclosed self-overlap with UK-M1 (referee 2)

Accepted. UK-M1 is added as numbered reference [9] (Zhane, K., 2026, companion
manuscript under review, with its title). Section 2.3 now states the empirical delta
over [9] explicitly: the coverage-collapse headline is consistent with and builds on
[9], and CreditShift's increment is the artefact, namely (i) the five-regime released
split, (ii) the three-axis suite and zoo, (iii) the calibration-decay-versus-coverage-
decay repair distinction that [9] does not draw, and (iv) the seeded reference
ranking. The Introduction, Section 4.3, Section 5.3 and the Conclusion are aligned so
the paper no longer reads as claiming the coverage finding as newly discovered here.

### Central marginal metric undefined / inconsistent across tables (referee 3 major 2; referee 1 minor)

Accepted. Table 2's marginal column is now the marginal coverage of the same class-
conditional prediction sets whose default-class coverage sits beside it (cc_marginal:
0.899, 0.920, 0.987, 0.992, 0.984), so the headline contrast is within one
construction. Appendix A now defines both the class-conditional-set marginal and the
split-conformal marginal, quantifies their agreement (largest gap 2.1 points, at the
sharpest boundary) and its one-cell exception (the split-conformal marginal sits
statistically below nominal in one computed cell of the eighty, stated with its
Wilson half-width), and states that both are emitted to the JSON. The narrative
in Section 4.1 is corrected accordingly.

---

## Minor points

- ECE binning / 40-fold framing (referee 1, referee 3): we now lead with the absolute
  change (0.0007 to 0.0286), drop the multiplicative "40-fold" framing, note that ECE
  is the ten-equal-width-bin estimator and is coarse on a 0.6 per cent base rate where
  almost all predictions fall in the first bin, and lean on the Brier score (a proper
  scoring rule needing no binning, which moves in the same direction). We did not switch
  the shared `metrics.ece` to equal-frequency binning: that changes ECE across every
  companion paper that uses the shared library and would alter committed numbers here;
  the caveat plus Brier addresses the substance without that cascade.
- Prepayment/refinance cross-regime confound (referee 1): added to Section 5.2 as a
  fifth limitation affecting all regimes, with a competing-risks label flagged as a
  later version.
- post_gfc_calm heterogeneity (referee 1): Table 1 now marks the regime heterogeneous
  (post-crisis trough to late-cycle expansion) and Section 4.2 states the
  wide-window caveat on its heterogeneous origination years; a split
  into early-recovery and mid-cycle is flagged as a candidate future rule version. We
  did not split it now, as that changes the committed partition and numbers.
- Regimes assigned by origination vintage (referee 1): stated explicitly at Table 1,
  the Introduction, and Section 3.2.
- Seed from list position (referee 1): the per-regime draw seed is now keyed to the
  regime's canonical position in the fixed `TEST_REGIMES` list rather than its position
  among observable regimes; because all four regimes are observable in canonical order
  at this release, the change is byte-identical to the committed numbers (verified by
  re-run) and future-proofs byte-identity. Documented in Section 3.3 and SPLITS.md.
- Boundary-perturbation sensitivity (referee 1, referee 3): we present the regime-
  subset stability checks (Section 4.4, Appendix D) as the composition-robustness
  evidence and flag a formal boundary-perturbation experiment as a later rule version.
  A fresh alternative-boundary run would produce numbers outside the committed results;
  we preferred the checks the committed data supports.
- Section 3.3 wording (referee 1): corrected so the calm folds are drawn from the
  pre-GFC subset of the sample, not the 4,750,001 eligible total.
- SPLITS.md code/doc mismatch (referee 1): SPLITS.md §5 now matches the `--frame` hook
  in `run_creditshift_gse.py`.
- Intro control/GFC conflation (referee 3): the Introduction now compares within
  regime (post-GFC 0.451 versus GFC 0.763, both against the control 0.931) rather than
  implying 0.931 is the GFC value.
- "Collapse across every boundary" overstatement (referee 3): the GFC boosted-tree
  cells (17 pp) are now called a degradation and "collapse" is reserved for the calmer
  regimes, in the abstract, highlights, Section 4.1 and the Conclusion.
- Adaptation scope (referee 3): Section 4.3 now states the result is single-boundary
  (GFC), single-model (gbm), and that the both-repaired cell used isotonic, so the
  generalisation is to a matched recalibrate-then-refit pipeline; a Platt+conformal cell
  and additional boundaries are flagged as future work rather than run.
- Recalibration "danger" framing (referee 3): Section 4.3, the abstract and the
  highlights now frame the distortion as a stale-threshold pipeline mismatch (recalibration
  requires a matched threshold re-fit), not an intrinsic property of recalibration; the
  clean evidence is the conformal-wrapper row.
- Table 4 vs Table 2 (0.749 vs 0.763) (referee 3): both report default-class conformal
  coverage for the gbm, and a one-line note in Section 4.3 explains that the adaptation
  experiment evaluates its prediction sets on a held-out GFC evaluation subset.
- "Reliability statistic the field should be watching" (referee 3): Section 5.1 and the
  Conclusion reframe class-conditional coverage decay as a stale-threshold and base-rate
  diagnostic rather than a uniquely fundamental property.
- Stratified sample described in the manuscript (referee 3): now in Sections 3.1 and 5.2.
- Leaderboard overclaim vs WILDS/TableShift; common rule not common data (referee 2):
  Sections 2.1, 3.7 and 5.3 now state the common-rule-not-common-bytes asymmetry and
  reframe the ranking.
- "First released" claim defended (referee 2): Section 2.1 names the exact nearest-
  neighbour set searched (TableShift, [3], [4], Drift-Resilient TabPFN) and states what
  each is and why none is the same object.
- Drift-Resilient TabPFN (referee 2): distinguished in Section 2.1 as a robust-method
  contribution rather than a benchmark artefact.
- Section 2.2 "one dataset in one study" (referee 2): tightened so the delta rests on
  the reusable-artefact axis, conceding CreditShift is also one dataset.
