# Response to reviewers — UK-M3 (EJOR)

We thank the three referees for reviews that are unusually precise and that engage
directly with the results JSON and the code. Every point below was checked against
`results/xai_temporal_gse.json`; no number was invented or adjusted to satisfy a
referee, and where a referee asked for evidence the released data cannot support we
say so plainly rather than fabricate it. Section references are to the revised
manuscript. A recurring theme in our replies is that the honest fix was often to
recharacterise a claim (decisive -> suggestive; logic-change -> operating-point) or
to add a statistic already present in the JSON, and in three cases to disclose a
limitation and defer the full remedy (a global-importance dispersion statistic, a
B >= 10 re-run, and a threshold-neutralised recourse decomposition) because it
requires re-running the pipeline and generating new numbers, which is outside a
manuscript revision.

## Referee 1

### Major 1 — GBM recourse effect overclaimed as "decisive"
ADDRESSED. Verified: scorecard recourse drop 0.429 / SD 0.024 = ~18 sigma; mlp
0.266 / 0.045 = ~5.9; gbm 0.180 / 0.092 = ~1.96, exactly the 2-sigma boundary. We
now recharacterise the gbm recourse effect as suggestive rather than decisive
everywhere it appears (Abstract; Highlight 4; Section 5.3 with a per-model
sigma-multiple breakdown; Table 2 caption; Section 5.7; Section 7.2; Section 8), and
state that the gbm's decisive regime signal is the global driver ranking (Finding
3), not recourse. The contradicted sentence in Section 5.4 ("both of which move
decisively") is rewritten to say the global ranking moves decisively for all three
models while recourse is decisive only for the scorecard and mlp. RESULTS.md was
reconciled to the same characterisation.

### Major 2 — Finding 3 (global driver flip) has no dispersion statistic
PARTLY ADDRESSED, PARTLY DECLINED with disclosure. The remedy the referee proposes
(bootstrap SD and empirical exceedance rank from the g_boot list) requires the
per-bootstrap global Kendall-tau values, which the released results retained only as
a mean (`bootstrap_global_kendall`); the per-retrain spread is not in
`xai_temporal_gse.json`. We do not have the numbers and will not manufacture them, so
we cannot add a standard deviation or exceedance rank for Finding 3 without
re-running the pipeline. Instead we (i) changed the Section 5.5 heading from "far
beyond refit noise" to "well below its bootstrap baseline", (ii) added an explicit
limitation in Section 5.5 and the Table 4 caption that the per-bootstrap dispersion
was not retained, so this finding carries no SD-multiple and the comparison is
regime-value-versus-bootstrap-mean, and (iii) flagged that the mlp bootstrap mean
(0.661) is itself far from 1.0, so the mlp flip is read cautiously. Retaining and
reporting the spread is noted as the clean next-run remedy. Where the gbm/mlp cases
previously "fell back" on the global ranking as decisive, they now do so only for the
scorecard and gbm, whose bootstrap means (0.856, 0.817) are high; the mlp is
qualified.

### Major 3 — B=8 departs from pre-registered B=10; too coarse for the borderline case
ADDRESSED (deviation flagged), re-run DECLINED with disclosure. Verified: Section 4.1
pre-specifies B=10 and `xai_temporal_gse.json` has `B_bootstrap=8`. We now disclose
the deviation in Section 4.1, Section 5.2, Section 5.7, the Limitations (new item 4),
Section 8, and RESULTS.md, and state its only consequence: the finest one-sided
rank-based exceedance probability at B=8 is 1/9 ~ 0.11, so no rank test can reach
0.05 and the parametric sigma-multiples are the primary evidence; the single
borderline arm (gbm recourse) is therefore called suggestive. We did not re-run the
headline arm at B >= 10: that regenerates the source-of-record JSON and every traced
number, which is outside a manuscript revision and risks desynchronising the verified
provenance. The re-run is named as the clean remedy and we note it changes no
non-borderline conclusion (scorecard/mlp recourse and all global-ranking effects are
many SD clear).

### Minor
- AUC trace 0.816 vs 0.815: FIXED. RESULTS.md line 42 reconciled to 0.815 (JSON
  0.81548); manuscript already printed 0.815.
- Causal-attribution wording: FIXED. Section 1 and the Abstract now state once, up
  front, that "regime" denotes the crisis-block retrain as a whole (macro environment
  plus loan mix), so "beyond estimation variance" is not read as "attributable to the
  macro conditional shift".
- Do not lump gbm with mlp as per-instance noise: FIXED. Verified gbm-SHAP drop 0.136
  / SD 0.027 = ~5 sigma. Section 5.4 (and the Abstract) now say the null is the mlp's
  per-instance reasons across all methods (z 0.01-0.76) and the gbm's non-SHAP
  reasons, not the gbm's SHAP reasons.
- Per-model valid-CF counts: FIXED. Section 5.3 and the Table 2 caption now report
  ~294 / 224 / 260 valid counterfactuals (validity x 400).
- Honest nonparametric summary / resolution floor: ADDRESSED qualitatively. We state
  the 1/(B+1) ~ 0.11 resolution floor in Section 5.2 and Section 5.7. The exact rank
  of the regime value among the bootstrap draws needs the retained draws (see Major 2)
  and is deferred to the next run.

## Referee 2

### Major 1 — Section 2.3 delta 2 is invalid ([4] already measures counterfactual robustness)
ADDRESSED. Section 2.3 is rewritten: we concede explicitly that [4] measures
counterfactual robustness under retraining and that a counterfactual is the basis of
recourse [6], and we drop "object under test" as a differentiator. The delta now
rests on (i) shift type, a real dated externally-defined macroeconomic boundary
versus within-dataset concept drift or resampling, and (ii) the supervisory mapping
plus bootstrap-isolation baseline. We characterise [4]'s setup as measuring
robustness under within-dataset drift of an evolving population, not tied to a named
dated macro event; we deliberately do not assert dataset-level specifics of [4] we
cannot verify. Section 2.5 is updated to match.

### Major 2 — "least-covered axis" overstated
ADDRESSED. Every occurrence (Abstract; Highlights; Section 1 twice; Section 2.5;
Section 7.2; Section 8) is rescoped to "the axis least covered as a
supervisory-validation test carried across a real dated macroeconomic regime boundary
and mapped to European update-monitoring text". Section 1 and Section 7.2 now state
in line with Section 2.4 that recourse invalidation under model update is established
in [8] and measured under drift by [4], and is not claimed as newly discovered.

### Minor
- T1 ECB "robust" double-duty: FIXED. Section 3.1 now foregrounds the EBA
  determinable-driver-set anchor ("detect which risk drivers influence model
  prediction the most") as T1's primary basis and labels the ECB "robust" reading as
  secondary and interpretive, noting the same sentence also serves T4.
- Page anchors: FIXED. Section 3 opening now leads with edition-stable
  paragraph/section/annex anchors as the primary locators and presents PDF page
  positions as a secondary aid, noting they may differ from printed pages. (We did not
  complete the printed-page reconciliation, which requires re-opening both PDFs; the
  paragraph anchors are third-party-resolvable as they stand.)
- Load-bearingness of the EU anchor: FIXED. Section 2.2 and Section 2.5 now state
  that the anchor swap is a citation mapping, not independent methodological novelty,
  and that the real-regime recourse-robustness wedge carries the contribution.
- NOVELTY-GATE.md "adequately explainable": NO CHANGE NEEDED. On inspection the
  durable record already flags the phrase as verified absent from the July 2025 Guide
  ("the phrase 'adequately explainable' is NOT in the July 2025 Guide -- verified
  absent ... earlier drafts wrongly attributed it to the ECB"); it does not assert the
  phrase as an ECB expectation, so it is self-consistent with the clean manuscript. We
  note this rather than edit a record that is already correct.
- AUC trace 0.816 vs 0.815: FIXED (see Referee 1 minor).

## Referee 3

### Major — threshold/operating-point recomputation is an un-isolated confound for Finding 1
ADDRESSED (report + reframe), full decomposition DECLINED with disclosure. Verified
from the JSON: tau_pre -> tau_gfc is 0.0060->0.0395 (scorecard), 0.0052->0.0407
(gbm), 0.0055->0.0455 (mlp), a 6.6-8.2x shift; and the scorecard AUC drop (0.059) is
~7x smaller than its recourse drop (0.429), the tell the referee identifies. We now
(i) report tau_pre and tau_gfc in the paper (Section 5.3 and the Table 2 caption),
which were previously invisible; (ii) name the operating-point channel as a third
confound in Section 5.7 and a new Limitation (item 2), stating it is arguably the
largest single channel; (iii) reframe Finding 1 as an operating-point and
recourse-survival result and explicitly decline the mechanistic "the model's logic
changed" reading for the recourse number, leaning that reading instead on Finding 3
(the global ranking, which independently moves) in Sections 5.3, the post-Table-2
mapping paragraph, 7.2, and 8. We did not compute the threshold-neutralised or
rank-based recourse decomposition the referee proposes: it requires re-running the
recourse re-check under a matched-reject-rate threshold on a common eval pool, i.e.
new results not in the JSON. We name it as the natural next step and state that until
it is done the operational claim (a lender's promised recourse does not survive a
real retrain under that lender's own rule) is what stands, not the mechanistic claim.

### Minor
- SDs in Tables 3 and 4: PARTLY FIXED. Table 3 bootstrap SDs are in the JSON
  (`rank_overlap@k_std`) and are now added to every cell with a sigma-multiple reading
  in the caption. Table 4 (global Kendall-tau) SD is not in the JSON (see Referee 1
  Major 2) and is declined with disclosure in the caption.
- B=8: ADDRESSED (see Referee 1 Major 3). We state explicitly that the gbm bootstrap
  SD is 0.092 and its 0.180 drop is under 2 SD.
- Binomial sampling error on the regime point: PARTLY ADDRESSED. We now report the
  valid-CF counts (~294/224/260) so the reader can see the regime point rests on that
  many valid recourses and that the borderline gbm point rests on the smallest
  sub-population. We did not attach a formal binomial CI to each point, to avoid
  proliferating derived statistics beyond the traced JSON; the counts make the
  like-for-like comparison legible.
- Linear identity check overclaim (Section 6.2): FIXED. Reworded from "provably
  measuring the same log-odds contributions" to a close-expected-agreement framing,
  with the 0.94/0.91 gap attributed to correlation-aware linear SHAP versus raw
  coef*x and to top-k ties near the boundary.
- Protected-attribute handling asserted but never exercised: FIXED by dropping the
  claim. Section 6.1 and Appendix A no longer say the protected attributes are
  "retained for group-conditional evaluation"; they now state that no group-conditional
  or fairness result is reported (Freddie has no protected attributes; no fairness
  claim is made on Taiwan), and a group-conditional Taiwan extension is named as
  future work. The Freddie honest disclosure is kept.
- "Agreement falls with model complexity" (Section 5.6) non-monotone: FIXED. Verified
  gbm overlap@3 0.436 < mlp 0.678 on Freddie. Section 5.6 now claims only the
  reproducible pattern, linear far above non-linear, and states the non-linear
  ordering is not monotone in flexibility.
- Finding 3 flip robustness: PARTLY ADDRESSED. We cannot show credit_score is rank-1
  in most bootstraps (per-bootstrap top-feature not retained), but Section 5.5 now
  notes the high bootstrap Kendall-tau (0.856/0.817) supports broad rank stability for
  the scorecard and gbm, flags that only 2 of 3 models flip, and reads the mlp flip
  cautiously given its 0.661 bootstrap mean.
- AUC trace 0.816 vs 0.815: FIXED (see Referee 1 minor).

## Items declined, and why (summary)
1. A bootstrap SD / exceedance rank for Finding 3 (global Kendall-tau): the
   per-retrain values were not retained in the released JSON. Disclosed as a
   limitation; deferred to the next run.
2. Re-running the headline arm at B >= 10: regenerates the source-of-record results
   and every traced number; outside a manuscript revision. Deviation disclosed;
   borderline arm recharacterised; remedy named.
3. The threshold-neutralised / rank-based recourse decomposition for Finding 1:
   requires new computation not in the JSON. Substance addressed by reporting tau,
   naming the confound, and reframing the interpretation; full decomposition named as
   future work.
4. Formal binomial CIs on each regime point and the exact nonparametric rank:
   deferred in favour of reporting the valid-CF counts and the resolution floor, to
   keep every printed number traceable to the JSON.

All caveats the programme requires (single crisis boundary; COVID forbearance-label
confound in any multi-crisis extension; origination-mix confound undecomposed;
recourse-actionability analogy; declared monotonicity priors) are preserved and, in
several cases, strengthened by this revision.
