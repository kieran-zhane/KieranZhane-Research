# Response to reviewers and reverification record, UK-M3

This document has two parts. Part A responds to the three-referee red team convened
on the earlier draft and records what changed then; where an entry from that round
has since been superseded by the adversarial reverification, the entry says so.
Part B records the protocol-v2 reverification (attacks/ATTACK-REGISTER-V2.md,
attacks/V2-RUN.md), the specification-envelope check (attacks/ENVELOPE-CHECK.md)
and the within-calm vintage-displacement placebo (results/placebo_within_regime.json),
and the reframe they forced: the earlier draft's crisis attribution of the recourse
collapse is withdrawn, and the paper now reports recourse invalidation as tracking
out-of-time vintage displacement, which the crisis boundary instantiates. Every
number in this letter traces to manuscript/MANUSCRIPT.md or RESULTS.md. The
manuscript has been retargeted to Decision Support Systems.

## Part A. The three-referee red team on the earlier draft

### R1-Major-1. The gradient-boosted tree's recourse effect was overclaimed as decisive. ADDRESSED, then superseded.
At the red-team round we recharacterised that arm as suggestive on its sigma
multiple (drop 0.180 against a bootstrap standard deviation of 0.092, about two,
versus 0.429 against 0.024 for the scorecard and 0.266 against 0.045 for the
neural network). The reverification then showed the per-arm verdict machinery
itself was unsound: the eight-draw sigma denominator is unstable (Part B, item 5),
and at the least-favourable admissible cell of the envelope the gradient-boosted
tree's drop is 1.11 bootstrap standard deviations. The current version therefore
reports every sigma multiple descriptively, draws no decisive-versus-suggestive
verdict from them, and rests on the space-wide positive sign and the placebo
instead (Section 5.3).

### R1-Major-2. Finding 3 had no dispersion statistic. ADDRESSED.
The declination in the earlier letter is obsolete: the global-importance arm was
re-run at the pre-registered ten retrains with every per-bootstrap Kendall value
retained. Table 4b now carries bootstrap standard deviations 0.053, 0.158 and
0.172 and drops 0.298, 0.511 and 0.324, multiples 5.6, 3.2 and 1.9, read
descriptively; the first eight per-bootstrap values reproduce the published
eight-retrain means exactly.

### R1-Major-3. B equal to eight departs from the pre-registered ten. ADDRESSED, then extended.
The deviation is disclosed in Sections 4.1 and 5.2 with its consequence, a
one-in-nine nonparametric resolution floor, about 0.11. The reverification
extended the remedy beyond disclosure: the specification envelope now evaluates
the statistic at both counts, and restricting to the pre-registered count alone
the envelope runs from 0.108511 to 0.420068 with winning cells named (Table 2c),
so no conclusion depends on the choice of count.

### R1 minors. ADDRESSED.
The area-under-the-curve trace is reconciled at 0.815. The regime-versus-noise
wording was rewritten once at the red-team round and has since been superseded by
the stronger displacement reattribution (Part B, item 7). The
gradient-boosted-tree grouping in Finding 2 is sharpened: its SHAP reasons move
0.136 against a bootstrap standard deviation of 0.027, about five multiples,
while the neural network's per-instance reasons are null across methods. The robustness
figures rest on 294, 224 and 260 valid counterfactuals, reported in Section 5.3
and the Table 2 caption.

### R2-Major-1. The differentiation against the nearest wedge competitor was invalid as first stated. ADDRESSED.
Section 2.3 concedes that the nearest competitor already measures counterfactual
robustness under retraining, rests the delta on the shift type (a real dated
externally defined boundary rather than within-dataset drift) and the supervisory
mapping, and now adds that the boundary effect is disciplined by a within-calm
displacement placebo, which no nearest work runs.

### R2-Major-2. The least-covered-axis superlative was overstated. ADDRESSED, then superseded.
The red-team round rescoped the superlative; the reverification register then
classified it as untestable in any scoped form, and this version removes it
outright rather than rescoping it. The wedge is now stated as what the paper
does, carrying recourse robustness as a pre-specified supervisory-validation test
across a real dated out-of-time boundary, with no superlative over the
literature; the withdrawal is repository-wide (attacks/WITHDRAWN.txt).

### R2 minors. ADDRESSED, one item completed at reverification.
Test 1 now leads with the European Banking Authority determinable-driver-set
anchor and labels the European Central Bank robustness reading secondary
(Section 3.1). The page-anchor reconciliation the earlier letter left incomplete
has been completed against both live PDFs: every quoted clause is verbatim once
inline footnote markers are stripped (a convention Section 3 now discloses),
every clause sits inside its cited paragraph, section or annex, every European
Banking Authority page anchor was correct, and every European Central Bank page
position was one PDF page early and is corrected throughout (Part B, item 2).
The European-anchor novelty claim remains a citation mapping, not headline
novelty (Section 2.2).

### R3-Major. The operating-point channel was an un-isolated confound for Finding 1. ADDRESSED, the declined decomposition since carried out.
The earlier letter reported the threshold shift and declined the decomposition as
new computation. It has since been computed: Table 2b re-thresholds the
crisis-retrained model and every bootstrap to the same reject rate on the common
pre-crisis pool, removing 33 to 44 per cent of the raw drop at the printed cells
(matched drops 0.253, 0.125 and 0.138). Two limits of that instrument, found at
reverification, are disclosed beside it: matching a rate does not match a set
(declined-set Jaccard overlaps 0.57, 0.49 and 0.46), and a rank-reversal control
passes the matched statistic for two of the three model classes, so no
logic-change reading is asserted (Section 5.3).

### R3 minors. ADDRESSED.
Table 3 carries bootstrap standard deviations per cell. Binomial intervals per
regime point remain declined in favour of the valid-counterfactual counts 294,
224 and 260, keeping every printed number traceable. The linear identity check is
worded as close expected agreement (0.94 overlap, 0.91 rank correlation, perfect
sign agreement). No group-conditional or fairness result is claimed on either
dataset. The non-monotone non-linear ordering is stated (gradient-boosted tree
0.436 against neural network 0.678 on overlap at three). The flip is read
cautiously for the neural network, whose bootstrap mean 0.661 is itself far from
one, and Part B, item 6 adds the displacement caveat to the flip's attribution.

## Part B. Protocol-v2 reverification, the envelope, the placebo, and the reframe

The paper was reverified under the programme's adversarial protocol: a blind
attack register (attacks/ATTACK-REGISTER-V2.md), an analyst run with two controls
per attack (attacks/V2-RUN.md, results/v2_results.json), the mandated
specification-envelope stage (attacks/ENVELOPE-CHECK.md, attacks/out/envelope.json),
and the within-calm placebo (results/placebo_within_regime.json). Verdicts: two
attacks OVERTURNED published claims, two returned WEAKENED, and four were
inadmissible because a control failed, leaving their claims UNTESTED, which is
not the same as true. The consequences applied in this version:

1. The one-in-seven principal-reason rate is overturned and corrected to about
one in two. The admissible rank-one attack showed the published rate was a
conversion from mean top-three overlap that had never been computed per
applicant. Computed directly on the same applicants, 0.527, 0.513 and 0.507 of
declined applicants receive a different principal reason under the crisis
retrain under SHAP, gradient and occlusion, against bootstrap-refit rates of
0.118, 0.093 and 0.053, net 0.409 to 0.454 (Section 5.4).

2. The verbatim-quotation claim is overturned as printed and repaired. One
European Central Bank stability clause carries an inline footnote marker inside
the quoted span, so the quotes are verbatim only under a marker-stripping
convention, which Section 3 now discloses; and every European Central Bank page
position was one PDF page early, now corrected, while paragraph, section and
annex anchors were correct throughout. The mapping is restated as verbatim and
paragraph-anchored, with pages a secondary aid.

3. The same-applicants sentence is withdrawn as false. Matching a reject rate
matches a rate, not a set: the declined sets share 0.57, 0.49 and 0.46 of their
members by Jaccard overlap, and Section 5.3 now says so where the earlier draft
said the matched scorecard was forced to decline the same applicants.

4. The worst-for-the-scorecard ordering is kept with its thin margin stated. On
the like-for-like common set of 9,931 applicants declined by all three
pre-crisis models with valid counterfactuals under all three, the scorecard's
drop is largest under both rules, but its matched margin over the neural network
is 0.041 (Section 5.3).

5. The sigma-multiple machinery is demoted to description. The sigma attack's
controls failed in a way that indicts the instrument: sixty-four draws of the
identical bootstrap construction widen the scorecard standard deviation from
0.0236 to 0.0348, 47 per cent, and a leave-one-draw-out check declares an
ordinary draw up to 2.7 standard deviations out for the scorecard and 4.3 for
the gradient-boosted tree. All sigma multiples are now descriptive (Section 5.3),
and the least-favourable admissible cell sits at 1.11.

6. The untested claims are carried as such. The matched-threshold pooled
statistic is disclosed as an insensitive instrument: a rank-reversed refit with
area under the curve collapsed to between 0.386 and 0.585 and declined-set
Jaccard 0.13 to 0.19 still passes it for two of three model classes
(Section 5.3). The top-driver flip keeps its published Kendall values 0.556,
0.244 and 0.289 and gains an attribution caveat, since the placebo covers the
recourse statistic only (Section 5.5).

7. The envelope replaces the star-read range. The full 24-cell product space of
the recourse-drop statistic was derived from the released code by
abstract-syntax-tree inspection, anchored to the published JSONs to 1e-9; a
one-at-a-time star reaches 6 of 24 cells. All 24 drops are positive; the
published maximum 0.429422 is the true space maximum at its own cell (scorecard,
raw rule, full action set, eight retrains); the earlier printed matched range
was not a bound over its own sub-space and is withdrawn, the true matched
envelope running from 0.097074 (gradient-boosted tree, matched rule,
credit-score action alone, eight retrains) to 0.261905 (scorecard, matched rule,
full action set, eight retrains), with the floor failing even at the paper's own
action cap (0.118862) and within the pre-registered count alone (0.108511).
Section 5.3 and Table 2c print every extreme with its winning cell, and the
envelope also surfaces a regularity the paper now reports: in eleven of twelve
rule-model-count pairs the credit-score-only counterfactual outlives the full
action set, the one inversion by 0.001.

8. The placebo reattributes the headline, which is the reframe. Ten vintage
boundaries lying wholly inside the calm block, derived programmatically and run
through the identical released construction with the crisis boundary re-anchored
to 1e-9 first, remove more raw recourse than the crisis boundary in 29 of 30
model-boundary pairs: scorecard 0.702 to 0.941 against its 0.429, gradient-boosted
tree 0.308 to 0.679 against 0.180, neural network nine of ten against 0.266. A
base-rate control, calm rows reweighted to the crisis default rate of 0.033,
produces no collapse at all (drops of minus 0.057, minus 0.016 and minus 0.061).
Under the matched rule the crisis drop sits inside the calm range for the
scorecard and the gradient-boosted tree and above it only for the neural network
(0.151 against a calm maximum of 0.134), the one arm with room for an
unquantified crisis-specific component. The crisis attribution is therefore
withdrawn repository-wide (attacks/WITHDRAWN.txt), the abstract, Sections 5.3
and 5.7, the discussion and the conclusion are rewritten to claim a displacement
effect that the crisis boundary instantiates, and the supervisory reading
widens: the recourse check belongs at every model update, not at crisis updates
alone.

All caveats the programme requires (one dataset and one displacement family; the
placebo is a measurement with no distributional test; the COVID forbearance-label
confound in any multi-crisis extension; the origination-mix confound
undecomposed; the recourse-actionability analogy; declared monotonicity priors)
are preserved in Sections 5.7 and 7.5.
