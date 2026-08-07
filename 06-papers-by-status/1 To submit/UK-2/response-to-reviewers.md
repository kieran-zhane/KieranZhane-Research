# Response to reviewers: UK-2

Manuscript: "Backward-Priced Revenue Rigidity and Energy-Supplier Failure in Great Britain: Evidence from a Verified Census of 56 Failures, 2016 to 2025" (the earlier cap-caused title is withdrawn).

We thank the three referees. Every requested analysis was run. The central change is that the paper's own follow-up computation, the momentum horse race that referees 1 and 3 required, overturned the causal attribution the previous draft gave the cap: a cap-free price-momentum benchmark fits at least as well as the cap allowance in every specification, and better at matched parameter counts. The allowance's regulatory-specific residual returns a hazard ratio of 0.90 (95% CI 0.51 to 1.57, p = 0.70 on SOQ), but the design's minimum detectable effect at 80% power is 2.98, so that interval is uninformative about absence and we do not read it as a null. We have therefore retitled the paper and rebuilt it around backward-priced revenue rigidity, of which the cap is one instance rather than the cause. The margin-versus-level result is robust in direction rather than in significance: over the family of all 33 contiguous three to eight quarter deletions containing 2021 Q4 the point estimate stays above 1.6 and 7 of the 33 return p >= 0.05, but that sentence holds the covariate form, count family and cap dummy fixed, and once those range jointly with the deletion the least-favourable well-identified estimate over the pipeline's own 6,632-cell space is 1.50 (1.02 to 2.22), at SOQ with the signed form, the cap dummy out, Poisson and 2020 Q4 to 2022 Q1 deleted, rather than 1.6 (addendum item 4). The entrant-pool covariate is a deterministic function of the model's own exposure offset, so its fit gain and its interaction are exposure effects and not cohort effects, and the 2022 counterexample is reported as unresolved. All numbers below are from the audited pipeline (RESULTS.md Rev 4; 18/18 referee-supplied expected values reproduced exactly by `code/06_redteam_analysis.py`), with one addition: the specification-space figures in addendum item 4 come from `code/v2/a7_envelope_space.py` and `attacks/ENVELOPE-CHECK.md`, which post-date Rev 4 and are recorded there rather than in RESULTS.md.

Notation: SOQ = start-of-quarter (look-ahead-free) exposure, now the lead convention throughout; EOQ = end-of-quarter (source-labelling) convention.

---

## Addendum, revision after adversarial protocol v2

This addendum governs everything below it. Four claims made in the referee responses that follow were withdrawn after the manuscript was re-verified under adversarial protocol v2 (`attacks/V2-ADJUDICATION.md`, `attacks/ENVELOPE-CHECK.md`). Where a response below still describes the older analysis, the corrected statement is the one given here.

1. "Survives excluding the crisis window entirely." There is no unique crisis window. Over the family of all 33 contiguous three to eight quarter deletions containing 2021 Q4, holding every other specification choice at its headline setting, the point estimate stays above 1.6 but 7 of the 33 return p >= 0.05. The abstract, Highlight 4 and Sections 1, 6.2, 8 and 9 report the family. Item 4 below then withdraws the scope of that sentence in turn.
2. "The regulatory residual carries no signal." The interval is 0.51 to 1.57 and the design's minimum detectable effect at 80% power is a hazard ratio of 2.98 per 500 GBP/yr, so the test is uninformative about absence. The manuscript now reports the minimum detectable effect and states that the decomposition adjudicates nothing. The horse race, which does discriminate, carries the attribution on its own, and it does so more strongly than reported: at matched parameter counts momentum's advantage is 7.6 AIC, not the 6.4 previously quoted from a three-parameter margin model against a two-parameter momentum model.
3. The composition and frailty result. The entrant-pool covariate is identically max(0, active suppliers minus 40), so as a share it is max(0, 1 - 40/N) in the same N that enters every model as the offset log N. The fit gain and the interaction are real and reproduce exactly, but they are a relaxation of the offset's unit exposure elasticity and a margin-by-exposure interaction, not evidence about entrant cohorts. The frailty reading is withdrawn throughout, and the 2022 puzzle is reported as unresolved.

4. "The estimate stays above 1.6 in all 33." True, and narrower than it sounds. That sentence varies the deletion while holding every other choice at the headline, and we published its extremes as though they bounded the result. They do not. The analysis code makes five choices that move this number: the exposure convention, the covariate form, the count family, the cap-in-force dummy and the deletion. Their product is 6,640 cells, 6,632 admissible once a degenerate collinearity is removed, 6,393 computable. Over that space the published 1.61 to 3.82 range is not an envelope: the extremes are 0.16 (SOQ, clipped form, dummy in, Poisson, deleting 2021 Q3 to 2024 Q2) and 3,469 (EOQ, clipped form, dummy out, negative binomial with alpha = 1, deleting 2021 Q2 to 2022 Q3), though at both the deletion strips the clipped covariate of nearly all its variation and the intervals span orders of magnitude, so neither is an identified estimate and we quote neither as a bound. The decision-relevant figure is the least-favourable estimate whose 95% interval still excludes 1.0. Over the whole space that is 1.50 (1.02 to 2.22, p = 0.041) at SOQ, signed form, dummy out, Poisson, deleting 2020 Q4 to 2022 Q1. Imposing the cap dummy Section 5.1 requires and staying inside the 33-member deletion family, it is 1.53 (1.16 to 2.02, p = 0.0028) at SOQ, clipped form, dummy in, Poisson, deleting 2021 Q3 to 2022 Q2, on 36 quarters and 25 failures, which is a well-identified cell using the paper's own primary exposure convention, its primary family, the dummy its methods specify, the covariate form Section 6.2 previously called immaterial, and a deletion the abstract already counts as one of its 33. Over those same 33 deletions, 106 of the 504 fits return p >= 0.05 against the 7 of 33 we reported. The abstract, Highlight 4 and Sections 1, 5.5, 6.2, 8 and 9 now state the 6,632-cell space with the 1.50 cell that attains its least-favourable identified estimate, and the Table C2 caption gives the same least-favourable identified estimate over the 504 fits that range the other four choices across those 33 deletions, together with the 1.53 the cap-dummy restriction gives inside them. Three things did not change and are worth stating plainly: the headline 2.73 reproduces exactly and is the least favourable of the 16 full-sample cells, so that figure was conservative rather than cherry-picked; the direction never reverses at any identified cell; and the three registered family statistics (minimum 1.61, 7 of 33 with p >= 0.05, 21.2% covering 1.0) reproduce to the digit. What was wrong was the scope of the robustness sentence, not its arithmetic. The enumeration is `code/v2/a7_envelope_space.py`; its dimensions and levels are read off the pipeline source by inspection rather than listed by hand, and its fitter agrees with the `statsmodels` estimates used elsewhere in the paper to a worst relative difference of 3.6e-06.

Section 6.1's argmin sentence is also corrected: the observed window is the argmin of the 114 seven-month windows, not of the 7,260 windows it was selected from, where the argmin is September to November 2021 at a rate ratio of 27.3. Corrected over all 7,260 windows the observed window still returns p = 1.1e-15, so the concentration finding is unaffected.

---

## Referee 1 (energy economist)

### MAJOR 1: Reframe the joint model; add the margin-restriction test and the momentum horse race
Implemented in full, and it changed the paper.
- "Mediation" and "absorption" vocabulary removed throughout (abstract, introduction, methods, results).
- The joint model M2 is now presented as a direction test only. Its coefficients are never quoted as a gradient; the 9.42 to 11.80 figures are retired from the paper. Section 6.2 states the effective (mu-weighted) collinearity of 0.97 and that the joint magnitude is a noise-inflated tail draw (simulation median 3.15 under a margin-only DGP; observed values range 6 to 24 across covariate form and dispersion assumption).
- The margin-sufficiency restriction is now estimated and tested. Reparameterising into market cost and allowance, the pure-margin restriction beta_cost + beta_allowance = 0 is rejected (chi-square 8.63, p = 0.0033 SOQ; 9.85, p = 0.0017 EOQ), reported in Section 6.2.
- The momentum horse race was run (Section 6.3, Table 4). Momentum fits at least as well as the regulated margin on AIC in every specification, including cap-era-only (70.4 vs 76.1 SOQ; 73.9 vs 82.9 EOQ), and at matched parameter counts momentum's advantage is 7.6 AIC. The allowance's regulatory-specific residual (49% of allowance variance, R-squared 0.51) returns 0.90 (0.51 to 1.57, p = 0.70), an interval too wide to adjudicate absence against a minimum detectable effect of 2.98, so the decomposition is reported as uninformative rather than as a null (see the addendum above). The cross-sectional cap-exposure route you flagged as the alternative is not derivable from Ofgem's aggregated data, which aggregate the per-supplier default-tariff shares away; per your own instruction we bound the cap-specific claim rather than assert it (Sections 7.5, 8).
- The earlier cap-caused title is withdrawn. The paper now claims backward-priced revenue rigidity, of which the regulated cap allowance is one instance.

### MAJOR 2: Confront your own counterexample: 2022 Q1 and 2022 Q3
Implemented as a headline result, not a caveat: Section 6.4 and Table 5 set quarters of near-identical margin depth against their very different realised hazards.
- The dispersion of realised failure rates at deep shortfall is reported: 2021 Q4 (−975 GBP/yr, 14 failures), 2022 Q1 (−976, 2), 2022 Q3 (−925, 1), a hazard gap of 7.6 times on SOQ (12.4 on EOQ, matching your "about 13 times"; the EOQ denominator nets out the failures, so we lead with SOQ).
- The control you specified (cumulative post-2015 net entrants still active) is added. It improves fit sharply (AIC 91.3 vs 106.0, delta 14.7), the margin gradient strengthens rather than weakening (2.73 to 5.69), and the margin-by-exposure interaction is 1.65 (1.28 to 2.13, p = 1.2e-4). That covariate is identically max(0, N minus 40) in the at-risk count N that already enters as the offset, so the gain relaxes the offset's unit exposure elasticity and the interaction is margin-by-exposure; "the entrant pool is zero from 2022 Q1" is the statement N <= 40. It therefore does not resolve the counterexample and cannot speak to the buffer channel (MAJOR 4); Section 6.4 reports the 2022 puzzle as unresolved.
- Section 3.4's earlier claim is corrected in that section itself: the resets did raise the allowance (+499, +1,316), but 2022 Q3 still ran a −925 GBP/yr shortfall; what else differed between those quarters is not identified by the public data (see the addendum above).
- The supervisory indicator is re-read against its within-sample record and demoted (see MAJOR 6 and referee 3 MAJOR 4): the lagged signal dies outside the episode (L1b 1.16, p = 0.42), so we present it as corroboration, not a proposal.

### MAJOR 3: Institutional accuracy: the Energy Price Guarantee cannot be omitted
Implemented (Section 3.5, Appendix B).
- The Energy Price Guarantee [42] is added at Section 3.5: from October 2022 to June 2023 households did not pay the cap level, the government paid suppliers the difference from public funds, so the 3,371 and 4,059 GBP/yr totals were never retail prices. Section 7.1's incidence statement now carries the consequence: for those eight months the wedge was held by neither suppliers nor households, so the 2022 to 2023 leg of the transfer was substantially taxpayer-funded rather than mutualised through bills.
- The April 2022 Market Stabilisation Charge [41] and the staged tightening of the entry regime are added to Section 3.5, with an explicit caveat that the 2023 to 2024 zero-failure record cannot be attributed to quarterly indexation alone.
- The first cap period is now stated as three months (Section 3.2). The April 2017 prepayment safeguard cap is added as an institutional fact bounding the pre-cap baseline (Section 3.5). The full PPM-cap robustness re-estimate remains out of scope for this pass (flagged in BLOCKERS); the prepayment cap data are in the repository for that follow-up.

### MAJOR 4: Is the cap the right villain? Engage the official post-mortem position
Implemented in Section 2.1, which catalogues the official post-mortems that already state the mechanism, and reinforced by the momentum result.
- A dedicated consensus subsection now catalogues NAO [1,2], BEIS Committee [5], PAC [6], Citizens Advice [7], Oxera [8], and Littlechild (2021, Economic Affairs) [9], and states the delta: the mechanism is consensus, the measurement is the gap.
- The trigger-vulnerability interaction is stated explicitly: the margin was the shock, the buffer regime determined who absorbed it, and the population model cannot separate them from market-wide covariates alone. Section 6.4 states why the public data cannot make that separation quantitative: the only available composition covariate is a function of the at-risk count itself.
- Causal language is tempered: the paper now says the failure cluster sits on the margin (a correlation), and explicitly disclaims cap-specific causation given the momentum result.

### MAJOR 5: The squeeze covariate is misdescribed, and two constructions are silently mixed
Implemented (Sections 4.3, 5.1, Table 3).
- The covariate is correctly described as the signed allowance-minus-cost margin (range −4.21 to +1.95 in units of 500 GBP/yr; negative in 22 of 40 quarters), and it is stated that surplus quarters contribute identifying variation.
- The clipped (shortfall-only) specification is reported alongside: 3.31 (SOQ) / 3.76 (EOQ), slightly stronger. A split specification shows the significance is carried by the shortfall arm (2.53/2.88), the surplus arm being insignificant (0.25). Section 6.2's statement that the result does not depend on the signed form is now explicitly scoped to the full sample, because it is the clipped form combined with a crisis deletion that produces the weakest well-identified estimate in the paper (addendum item 4).
- The stale docstring in `code/02_clean.py` describing a 2.9/12.0 MWh basis is corrected to the 2.7/11.5 basis actually used.
- Figure 3 is redrawn on SOQ; the extrapolated fit across the surplus region is now visually secondary to the labelled off-pattern points.

### MAJOR 6: Inference for the lag results is too fragile
Implemented (Section 5.5, 6.5, Appendix C Table C1).
- Negative binomial with estimated alpha (0.49) is reported; the margin gradient is unchanged (2.79 to 3.18).
- HAC (Newey-West, 4 lags) and moving-block bootstrap are reported. The contemporaneous margin tightens under HAC (2.10 to 3.55, p = 7e-14); the lags weaken (L2b loses significance under HAC, p = 0.089; L1b block-bootstrap interval 1.09 to 9.04).
- Leave-out-crisis is reported for the lags: L1b drops to 1.16 (p = 0.42), L2b to 1.18 (p = 0.27). The introduction and Section 6.5 now state the lagged content is within-episode only, and the abstract makes no early-warning claim at all.

### MINOR 1: Table 3 omits dummy/dispersion; M3/M4 EOQ-only
Table 3 now leads SOQ and reports M1, M2a (signed/clipped/split), M3 (NB with estimated alpha) and M4; full per-model dummy and dispersion detail is in the repository outputs. M4 remains a single-convention falsification check by design.

### MINOR 2: Section 1 "26 + Bulb = 27" reading
Reworded: "twenty-six domestic energy suppliers in Great Britain ceased trading, among them Bulb Energy, the market's seventh-largest supplier, which entered a taxpayer-backed special administration."

### MINOR 3: "fixed" versus "capped"
Corrected: the cap caps rather than fixes revenue; suppliers could and did price below it (Section 3.2).

### MINOR 4: Stale `02_clean.py` docstring
Corrected (see MAJOR 5).

### MINOR 5: Bulb customer count 1.5m
The NAO Bulb investigation's lower figure is now recorded as a conflict rather than resolved silently: Section 3.3 gives roughly 1.5 to 1.7 million, and Section 4.1 and the Table A1 caption both carry the compiled lists' 1.7 million against the NAO's count.

### MINOR 6: Section 7.2 tautological "gradient arithmetic"
Cut. Section 7.2 no longer restates the coefficient as a counterfactual; it states the direction and mechanism the reform targets and declines to translate the gradient into a failure count, given that it averages over a population whose size the crisis itself halved (Section 6.4).

### MINOR 7: Texas: GB fixed-tariff customers also insulated
Added (Section 7.4): the GB/Texas contrast concerns the default/variable segment; GB fixed-tariff and Texan fixed-plan customers were both insulated.

### MINOR 8: Figure 3 label 2021 Q3
Figure 3 now labels 2021 Q3, 2021 Q4, 2022 Q1 and 2022 Q3, telling the composition story (Section 6.4).

### MINOR 9: "loads into overdispersion" only for static heterogeneity
Corrected (Section 5.1): static heterogeneity loads into overdispersion; dynamic selection (frail suppliers exiting first) changes the population-average hazard and is not captured by the NB variance. Section 6.4 records that the public data offer no covariate that captures it either, so the violation is reported rather than corrected.

### MINOR 10: Thin GB cap-evaluation literature
Section 2.2 retains the GB intervention-evaluation strand and Section 2.1 now adds the GB post-mortem and cap-critique literature (Littlechild 2021; the official reviews).

### MINOR 11: Abstract "dominant correlate"
The abstract now states the margin (not the price level) is the state variable and is consistent with the reframed Section 6.2; no joint-model "strengthening" claim remains.

### MINOR 12: everviz provenance in the data statement
Added to Section 4 (chart data served via everviz, verified byte-identical to the live portal).

---

## Referee 2 (applied econometrician)

### MAJOR 1: The central covariate is not what the paper says it is
Implemented (Sections 4.3, 5.1, Table 3). The covariate is relabelled as the signed allowance-minus-cost margin; the clipped (3.31 SOQ / 3.76 EOQ) and split (shortfall 2.53/2.88; surplus 0.25 n.s.) specifications are reported; the `02_clean.py` docstring basis error is fixed. Your computed values reproduce exactly and are the ones now in the paper.

### MAJOR 2: The joint model: identified, but defended with the wrong diagnostics, over-quantified, and its mediation reading is rejected
Implemented, following your four-part analysis.
- (a) We report the identification simulation as the reason the margin-versus-level contrast is credible: under a gas-only DGP the observed configuration with both terms significant occurs in 0 of 2,000 draws; under a margin-only DGP the sign pattern occurs 53.2% of the time (Section 6.2).
- (b) The unweighted VIF/correlation sentence is replaced by the mu-weighted correlation of 0.97; the joint magnitudes are described as unstable and noise-inflated, and 9.42 to 11.80 is never quoted as a gradient.
- (c) "Absorption" is dropped; we no longer describe a significantly-below-one conditional gas coefficient as absorption.
- (d) The margin-sufficiency restriction is reported and rejected (chi-square 8.63/9.85, p = 0.0033/0.0017); M2 is reframed as a margin-sufficiency test. The margin also survives the exposure-composition control of Section 6.4: adding the entrant-pool term strengthens the gradient from 2.73 to 5.69 rather than weakening it.
- Per the momentum result (Section 6.3), we do not read the rejection as evidence that the allowance is a privileged regulatory lever; the allowance's apparent dominance is a backward-looking-price property, and its regulatory residual is not measured with enough power to adjudicate (see the addendum above).

### MAJOR 3: Inference: HC0 on serially dependent quarters; fragile lags
Implemented (Section 5.5, 6.5, Appendix C). Residual lag-1 autocorrelation (0.17 to 0.18) is reported; HAC and moving-block bootstrap are reported; HC0 coverage of 91% is stated. The leave-out-crisis lag results are reported and the early-warning claim is re-scoped to within-episode. Per your instruction we also report the crisis-window deletion the paper had omitted. Because "the crisis window" is a family of admissible definitions rather than one, we report the family of all 33 contiguous three to eight quarter deletions containing 2021 Q4: the point estimate stays above 1.6 in all 33 and 7 return p >= 0.05, and the paper's own deletion is a member returning 1.66 (1.23 to 2.25, p = 8.9e-4). Your instruction turned out to generalise further than the deletion axis, and addendum item 4 above reports where it led. Enumerating the product of the deletion with the four other choices the code makes gives 6,632 admissible specifications; over those, 106 of the 504 crisis-deletion fits return p >= 0.05 and the least-favourable estimate whose interval excludes 1.0 is 1.50 (1.02 to 2.22, p = 0.041), at SOQ with the signed form, the cap dummy out, Poisson and 2020 Q4 to 2022 Q1 deleted; imposing the cap dummy and holding the deletion inside the 33 lifts it only to 1.53 (1.16 to 2.02, p = 0.0028), at SOQ with the clipped form, Poisson and 2021 Q3 to 2022 Q2 deleted. The space, not the family and not the single deletion, is what now appears in the abstract, introduction and Sections 5.5 and 6.2 (see the addendum above).

### MINOR m1: Report the scan-corrected concentration p
Added (Table 2): scan-corrected p = 1.7e-17 (SOQ) / 2.6e-20 (EOQ), Bonferroni over the 114 seven-month windows, and, because the window length was also chosen, p = 1.1e-15 over all 7,260 candidate windows. Both rows are printed; the abstract, the conclusion and the post-hoc concentration paragraph of Section 8 lead with the scan-corrected 7,260-window figure.

### MINOR m2: Lead with SOQ; redraw Figure 3 on SOQ; SOQ M3/M4
Implemented: Tables 2 to 5 lead on start-of-quarter exposure; Figure 3 is redrawn on that convention (the 2021 Q4 point falls from about 18 to about 11 domestic failures per 100 supplier-months); the visual abstract's panel 3 uses it too.

### MINOR m3: NB fixes alpha = 1 arbitrarily
Corrected: M3 now uses estimated alpha (0.49), margin 2.79 to 3.18.

### MINOR m4: KM subsample additions
Implemented (Sections 5.6, 6.6): the competing-risks/informative-censoring point is stated (the two distressed trade exits are 2015+ spells, so censoring them biases the contrast toward strengthening it); the S(10y) = 1.00 knife-edge is flagged (Solarplicity 10.12 years); the small middle cohort is acknowledged.

### MINOR m5: "Not a collinearity artifact" sentence
Removed and replaced with the statement in Section 6.2 that the mu-weighted correlation leaves the joint coefficients unquotable as a gradient.

### MINOR m6: Small text/consistency items
(a) docstring fixed; (b) the lagged models' use of the contemporaneous cap-in-force dummy is now noted as deterministic and known in advance (Section 5.5); (c) the abstract relabel is done; (d) the 2025 margin anchors and census counts are retained as verified; (e) RESULTS.md (now Rev 4) documents that the numbers were re-verified post-correction.

---

## Referee 3 (editor's-eye review)

### MAJOR 1: Reposition the contribution against the consensus; engage the rival explanation
Implemented (Section 2.1). The consensus subsection catalogues each prior conclusion (NAO, BEIS, PAC, Citizens Advice, Oxera, Littlechild 2021) and states the load-bearing claim: the first peer-reviewed estimate of a consensus mechanism. The rival buffer explanation is engaged as a complement, with the paper's own 2018 to 2019 baseline of fifteen failures under benign prices cited as evidence for the buffer channel. Section 6.4 explains why the public data cannot put a number on that channel (see the addendum above).

### MAJOR 2: Identification: run the momentum placebo
Implemented (Section 6.3). Outcome is your (ii)/(iii): momentum outperforms without the exposure control and is indistinguishable with it. The cap-specific residual is not measured with enough power to adjudicate (0.90, 0.51 to 1.57, against a minimum detectable effect of 2.98), so it is reported as uninformative rather than as a null (see the addendum above). The paper is reframed accordingly (title, abstract, mechanism section), and the cap's distinctive property is stated as the ex-ante observability of its backward-looking side (a policy-observability point), not a causal one.

### MAJOR 3: Inference: serial correlation unaddressed
Implemented (see referee 2 MAJOR 3): HAC and block bootstrap in the main appendix table; the contemporaneous margin survives comfortably, the lags weaken, and the claims are recalibrated to what survives. M2 joint CIs are reported with the explicit statement that M2 is a direction test, not an estimate to quote.

### MAJOR 4: Early-warning/supervisory-indicator overreach
Implemented (Section 7.3). The proposal is demoted to corroboration: the lagged signal is within-episode (L1b 1.16, p = 0.42 outside the crisis), "implementable in real time" is removed as a novelty claim, and the section positions the margin path against Ofgem's existing stress-testing since the December 2021 action plan. The abstract and highlights are softened to match.

### MAJOR 5: The 2022 Q3 anomaly and depletion of susceptibles
Implemented (Section 6.4; see referee 1 MAJOR 2). The hazard dispersion at near-identical margin depth, the added specification, the interaction and the correction to the 2022 Q3 shortfall account in Section 3.4 are all in the text. The addendum above sets out what that covariate can and cannot carry: it is a function of the exposure offset, so the 2022 anomaly is reported as unresolved rather than as a depletion result.

### MAJOR 6: Treat the census as the durable asset
Implemented. The census is named in the abstract's opening sentence, in the title's subtitle, and in the first highlight; the "five contributions" are trimmed to four (census, measurement of the state variable, attribution, exposure); independent DOI deposit is noted as in progress in the data-availability statement.

### MINOR 1: Spark-spread "original working title" justification
Removed. M4 is now justified solely as a generation-margin falsification check (retail suppliers do not earn the spark spread).

### MINOR 2: Wikipedia subsample
The subsample is retained as explicitly corroborative; the Companies House full-census Cox route is stated as the immediate next step (Section 4.5), and the "user registration pending" phrasing is removed from the limitations proper and framed as a research-programme next step. The subsample no longer carries any primary claim.

### MINOR 3: Abstract length and methodological clutter
The methodological clutter is removed: the abstract leads with the census and SOQ, referee-defence sentences are moved to the body, and dual ranges are reduced in headline sentences (SOQ leads; EOQ bracketed in tables).

On length we must correct an assertion this letter previously made. An earlier draft of this response told you the abstract was "within the 250 cap" for Energy Policy. We can no longer source that cap and we have stopped asserting it. Our own record of this journal's requirements carries no abstract word limit; that is an absence in our notes and we do not represent it as the journal stating that no limit exists. What we can state is the count. The abstract runs 315 words counting every whitespace-separated token, including each symbol inside the four inline equations, and 303 counting each inline equation as one word, which is how Word counts it; the submitted file gives the same 303. It is longer than the abstract of the previous revision, and the whole of the increase is the corrected robustness sentence described in addendum item 4 below, which replaces a shorter claim that overstated the scope of the result. Nothing else in the abstract changed. If you or the production office impose a limit, we will cut to it and will say which sentences go: the exposure-covariate sentence and the momentum horse race detail are the first two, and both are stated in full in Sections 6.3 and 6.4 with their AIC comparisons. We would rather be told a limit than guess one, because the sentence we would have to shorten first is the one that states the weakest specification in the paper.

### MINOR 4: Figure 1 caption 2015 vs 2016
The Figure 1 caption now states panel (a)'s plotted range of monthly domestic supplier failures explicitly as 2015 to 2025, so the axis is no longer mistakable for the analysis window; the analysis span is stated as 2016 to 2025 throughout, including in the title.

### MINOR 5: Bulb 1.5m
Added to the recorded conflict range (see referee 1 MINOR 5).

### MINOR 6: Section 7.2 circular sentence
Cut (see referee 1 MINOR 6).

### MINOR 7: References to add
Added: Littlechild 2021 [9], BEIS HC 236 [5], PAC HC 41 [6], Citizens Advice Market Meltdown [7], Oxera [8]; the NAO reports' HC numbers are in [1] and [2]. Each new citation is verified (DOI-first where available) and logged in `references/verified.csv`.

### MINOR 8: Prudential-regulation-lagged-banking sentence
Added to Section 7.4 (a retail energy supplier is a maturity- and price-risk-transforming intermediary, which explains why prudential regulation lagged banking).

### MINOR 9: Visual abstract
Regenerated from the processed outputs (`manuscript/visual-abstract.py`, all values read programmatically or refit in-script). It now leads with backward-priced revenue rigidity and the census, uses SOQ in panel 3, overlays the cap-free momentum benchmark in panel 2, annotates the hazard dispersion at equal margin depth, and labels the models as hazard associations. The illegible "both at-risk conventions" footer line is removed.

### MINOR 10: Highlights softened
Highlight on the lead time is removed; the highlights now lead with the census, the concentration, the margin gradient, the scope of its crisis-window robustness (rewritten per addendum item 4 to state that the 1.6 floor holds at the headline specification only and that the least-favourable identified estimate over the full 6,632-cell space is 1.50, at SOQ with the signed form, the cap dummy out, Poisson and 2020 Q4 to 2022 Q1 deleted), and the backward-pricing finding.

### MINOR 11: Terminology standardised
Standardised on "regulated margin" for the cap-specific covariate and "backward-priced revenue rigidity" for the general mechanism; "cap-squeeze" is retired because it embeds the cap attribution the paper no longer makes.

### MINOR 12: Reference verification fixes
The [39] URL is corrected to the transparency-document path; the [49] 29-spell count is harmonised; Holford/Laird-Olivier [36,37] are cited at the equivalence claim.

### Journal fit
Per your ranking, the primary target is now Energy Policy (fallbacks Utilities Policy and The Energy Journal). International Journal of Forecasting is dropped from the ladder.
